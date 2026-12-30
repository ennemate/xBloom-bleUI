from __future__ import annotations

import asyncio
import time
from typing import Callable, Optional

from xbloom_ble.client import CHAR_COMMAND, CHAR_STATUS

SOH = 0x01
STX = 0x02
EOT = 0x04
ACK = 0x06
NAK = 0x15
CAN = 0x18
ST_C = 0x43

SOH_BLOCK = 128
STX_BLOCK = 1024
BLE_CHUNK_BYTES = 64
CHUNK_PACING_S = 0.020
MAX_TRANSFERS = 3
ABORT_SETTLE_S = 1.5

INSTALL_MODE_PACKET = bytes.fromhex("580101A51F0C00000001FF2A")

def crc16_kermit(data: bytes) -> int:
    crc = 0
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0x8408 if (crc & 1) else (crc >> 1)
    return crc & 0xFFFF

def _data_header(pkt_type: int, seq: int) -> bytes:
    return bytes([pkt_type, seq & 0xFF, (~seq) & 0xFF])

def _block(pkt_type: int, body: bytes, block_size: int, pad_byte: int, seq: int) -> bytes:
    payload = bytearray([pad_byte]) * block_size
    payload[: len(body)] = body
    crc = crc16_kermit(bytes(payload))
    return _data_header(pkt_type, seq) + bytes(payload) + bytes([(crc >> 8) & 0xFF, crc & 0xFF])

def build_filename_packet(name: str, size: int, md5_hex: str = "") -> bytes:
    info = f"{name}\x00{size}\x00{md5_hex}".encode("utf-8")
    return _block(SOH, info, SOH_BLOCK, 0x00, 0)

def build_data_packet(body: bytes, block_size: int, seq: int, pad_byte: int = 0xFF) -> bytes:
    pkt_type = STX if block_size == STX_BLOCK else SOH
    return _block(pkt_type, body, block_size, pad_byte, seq)

def build_end_packet() -> bytes:
    return _block(SOH, b"", SOH_BLOCK, 0x00, 0)

def _is_telemetry(p: bytes) -> bool:
    return bool(p) and p[0] == 0x58

def is_hello_c(p: bytes) -> bool:
    return bool(p) and not _is_telemetry(p) and p[0] == ST_C

def is_ack_c(p: bytes) -> bool:
    return len(p) == 2 and p[0] == ACK and p[1] == ST_C

def is_ack(p: bytes) -> bool:
    return len(p) == 1 and p[0] == ACK

def is_nak(p: bytes) -> bool:
    return len(p) == 1 and p[0] == NAK

def is_can(p: bytes) -> bool:
    return bool(p) and not _is_telemetry(p) and p[0] == CAN

class UpdateRefused(RuntimeError):
    pass

class TransferInterrupted(RuntimeError):
    pass

class InstallUnconfirmed(RuntimeError):
    pass

class FirmwareUpdater:
    def __init__(
        self,
        ble_client,
        image: bytes,
        file_name: str,
        display_version: str,
        progress_cb: Optional[Callable[[int, int, int, str], None]] = None,
        log_cb: Optional[Callable[[str], None]] = None,
    ):
        self.ble_client = ble_client
        self.image = image
        self.file_name = file_name
        self.display_version = display_version
        self.progress_cb = progress_cb
        self.log_cb = log_cb
        self.notify_queue: asyncio.Queue[bytes] = asyncio.Queue()
        self.is_running = False

    def _log(self, msg: str):
        print(f"[OTA] {msg}")
        if self.log_cb:
            try:
                res = self.log_cb(msg)
                if asyncio.iscoroutine(res):
                    asyncio.create_task(res)
            except Exception:
                pass

    def _update_progress(self, sent: int, total: int, status: str):
        pct = min(100, int((sent / total) * 100)) if total > 0 else 0
        if self.progress_cb:
            try:
                res = self.progress_cb(pct, sent, total, status)
                if asyncio.iscoroutine(res):
                    asyncio.create_task(res)
            except Exception:
                pass

    def _on_notify(self, data: bytes):
        try:
            self.notify_queue.put_nowait(bytes(data))
        except Exception:
            pass

    def _flush_queue(self):
        while not self.notify_queue.empty():
            try:
                self.notify_queue.get_nowait()
            except Exception:
                break

    async def _send_raw(self, data: bytes):
        raw = getattr(self.ble_client, "_client", None)
        if not raw:
            raise RuntimeError("BLE client is not connected")
        for i in range(0, len(data), BLE_CHUNK_BYTES):
            await raw.write_gatt_char(CHAR_COMMAND, data[i : i + BLE_CHUNK_BYTES], response=False)
            await asyncio.sleep(CHUNK_PACING_S)

    async def _wait_reply(
        self, matcher: Callable[[bytes], bool], timeout: float, description: str
    ) -> bytes:
        deadline = time.time() + timeout
        while time.time() < deadline:
            remaining = max(0.05, deadline - time.time())
            try:
                pkt = await asyncio.wait_for(self.notify_queue.get(), timeout=min(remaining, 0.4))
            except asyncio.TimeoutError:
                continue
            if _is_telemetry(pkt):
                continue
            self._log(f"[RX] {pkt.hex().upper()} (waiting: {description})")
            if is_can(pkt):
                raise RuntimeError(f"machine cancelled the transfer (CAN) while waiting for {description}")
            if matcher(pkt):
                return pkt
        raise asyncio.TimeoutError(f"timed out waiting for {description}")

    async def _wait_frame_hex(self, substr_hex: str, timeout: float, description: str) -> bytes:
        substr = substr_hex.upper()
        deadline = time.time() + timeout
        while time.time() < deadline:
            remaining = max(0.05, deadline - time.time())
            try:
                pkt = await asyncio.wait_for(self.notify_queue.get(), timeout=min(remaining, 0.4))
            except asyncio.TimeoutError:
                continue
            self._log(f"[RX] {pkt.hex().upper()} (waiting: {description})")
            if substr in pkt.hex().upper():
                return pkt
        raise asyncio.TimeoutError(f"timed out waiting for {description}")

    async def _abort(self):
        try:
            await self._send_raw(bytes([CAN, CAN, CAN, CAN, CAN]))
            self._log("⚠️ 전송 중단(CAN) 신호 전송 — 머신을 업그레이드 모드에서 안전하게 빠져나오게 함")
        except Exception:
            pass

    async def execute(self):
        fw, name = self.image, self.file_name
        total = len(fw)
        self.is_running = True
        self._log(f"🚀 '{self.display_version}' 업데이트 시작 ({total:,}B, {name})")
        self._update_progress(0, total, f"{self.display_version} 핸드셰이크 중...")

        raw = getattr(self.ble_client, "_client", None)
        if not raw or not getattr(raw, "is_connected", False):
            self.is_running = False
            raise RuntimeError("BLE 링크가 끊겨 있습니다 (앱에는 연결됨으로 보여도 실제 링크 없음). 다시 연결한 뒤 시도하세요.")

        uses_client_subscription = hasattr(self.ble_client, "_add_raw_notify_hook")
        try:
            if uses_client_subscription:
                self.ble_client._add_raw_notify_hook(self._on_notify)
                await self.ble_client._ensure_subscribed()
            else:
                await raw.start_notify(CHAR_STATUS, lambda _, b: self._on_notify(b))
        except Exception as e:
            if not raw.is_connected:
                if hasattr(self.ble_client, "_remove_raw_notify_hook"):
                    self.ble_client._remove_raw_notify_hook(self._on_notify)
                self.is_running = False
                raise RuntimeError(f"BLE 링크가 끊겨 있습니다 (start_notify: {e}). 다시 연결한 뒤 시도하세요.") from e
            self._log(f"[WARN] start_notify: {e} (기존 구독으로 계속 진행)")

        try:
            for attempt in range(1, MAX_TRANSFERS + 1):
                try:
                    await self._transfer(fw, name)
                    break
                except TransferInterrupted as e:
                    if attempt == MAX_TRANSFERS or not raw.is_connected:
                        raise
                    self._log(f"{e} — 전송을 취소하고 처음부터 다시 보냅니다 ({attempt}/{MAX_TRANSFERS})")
                    await self._abort()
                    await asyncio.sleep(ABORT_SETTLE_S)
            await self._commit()
            self._update_progress(total, total, f"{self.display_version} 설치 완료! 재부팅 중...")
            self._log(f"🎉 '{self.display_version}' 전송 완료.")

        except Exception:
            await self._abort()
            raise
        finally:
            self.is_running = False
            if hasattr(self.ble_client, "_remove_raw_notify_hook"):
                try:
                    self.ble_client._remove_raw_notify_hook(self._on_notify)
                except Exception:
                    pass
            if not uses_client_subscription:
                try:
                    await raw.stop_notify(CHAR_STATUS)
                except Exception:
                    pass

    async def _transfer(self, fw: bytes, name: str):
        total = len(fw)

        self._log("📡 펌웨어 업그레이드 모드 진입(0x1fa5)...")
        for attempt in range(1, 6):
            self._flush_queue()
            await self._send_raw(INSTALL_MODE_PACKET)
            try:
                await self._wait_frame_hex("580207A51F0C", 5.0, "0x1fa5 accept(A51F 0C)")
                break
            except asyncio.TimeoutError:
                self._log(f"업그레이드 진입 재시도 ({attempt}/5)...")
        else:
            raise UpdateRefused("머신이 0x1fa5(업그레이드 시작)에 응답하지 않았습니다.")
        self._log("✅ 업그레이드 모드 진입 확인(A51F ack).")
        await asyncio.sleep(0.5)

        self._update_progress(0, total, "파일 헤더 전송...")
        await self._send_once(
            build_filename_packet(name, total, ""), is_ack_c, "파일 헤더 ACK(06 43)", timeout=10.0
        )
        await asyncio.sleep(0.4)

        total_blocks = (total + STX_BLOCK - 1) // STX_BLOCK
        self._log(f"⚡ 펌웨어 본체 전송 ({total_blocks} × 1024B STX)...")
        for n in range(1, total_blocks + 1):
            chunk = fw[(n - 1) * STX_BLOCK : n * STX_BLOCK]
            await self._send_once(
                build_data_packet(chunk, STX_BLOCK, n & 0xFF, 0xFF), is_ack, f"블록 #{n} ACK"
            )
            await asyncio.sleep(0.15)
            sent = min(n * STX_BLOCK, total)
            if n % 2 == 0 or sent >= total:
                self._update_progress(
                    sent, total,
                    f"설치 중... ({sent // 1024}/{total // 1024} KB, {int(sent / total * 100)}%)",
                )

        self._log("✅ 본체 전송 완료, EOT 전송([06 43] 대기)...")
        for _ in range(2):
            reply = await self._send_once(
                bytes([EOT]), lambda p: is_ack_c(p) or is_ack(p) or is_nak(p), "EOT 응답"
            )
            if is_ack_c(reply):
                return
        raise TransferInterrupted("EOT 확인([06 43])을 받지 못했습니다")

    async def _commit(self):
        try:
            reply = await self._send_once(
                build_end_packet(),
                lambda p: is_ack(p) or is_nak(p) or b"MD5_OK" in p or b"MD5_ERR" in p,
                "END ACK", timeout=8.0,
            )
        except Exception as e:
            raise InstallUnconfirmed(
                "설치 확인 응답을 받지 못했습니다. 기기를 다시 연결해 펌웨어 버전을 확인해 주세요."
            ) from e
        if is_nak(reply) or b"MD5_ERR" in reply:
            raise UpdateRefused("머신이 받은 펌웨어를 거부했습니다.")
        self._log("✅ 설치 확정(ACK) — 머신이 재부팅하여 적용합니다.")

    async def _send_once(self, packet: bytes, matcher, desc: str, timeout: float = 5.0) -> bytes:
        self._flush_queue()
        await self._send_raw(packet)
        try:
            return await self._wait_reply(matcher, timeout, desc)
        except asyncio.TimeoutError as e:
            raise TransferInterrupted(f"{desc} 없음") from e
