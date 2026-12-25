"""Byte-for-byte protocol tests against the reverse-engineering reference.

These import the *reference* implementation (``parse_btsnoop.py``) and assert
that this package's :func:`build_load_frames` reproduces the reference's first
four frames exactly, for a range of recipes — and that the LOAD frames never
carry a brew-start opcode (starting a brew is a separate, explicit call).

Set the ``XBLOOM_REFERENCE`` environment variable to the path of the
``parse_btsnoop.py`` reference script to enable these comparisons; by default it
is looked for next to the repo (``reference/parse_btsnoop.py``). If the
reference is not present, the comparison tests are skipped (the rest still run).
"""

import importlib.util
import os
import sys
from pathlib import Path

import pytest

from xbloom_ble.protocol import (
    CANCEL_OPCODE,
    COMMIT_OPCODE,
    NO_GRIND_WIRE,
    START_OPCODE,
    build_41,
    build_a6,
    build_cancel,
    build_commit,
    build_load_frames,
    build_start,
    crc16_kermit,
    machine_accepts_ratio,
    wire_dose_and_ratio,
    xbloom_frame,
)

# ---------------------------------------------------------------------------
# Locate and import the reverse-engineering reference (optional).
# ---------------------------------------------------------------------------
# Default to a sibling `reference/` dir; override with $XBLOOM_REFERENCE.
_DEFAULT_REF = str(Path(__file__).resolve().parent.parent / "reference" / "parse_btsnoop.py")


def _load_reference():
    ref_path = os.environ.get("XBLOOM_REFERENCE", _DEFAULT_REF)
    if not Path(ref_path).is_file():
        return None
    sys.path.insert(0, str(Path(ref_path).parent))
    spec = importlib.util.spec_from_file_location("xbloom_reference", ref_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


REFERENCE = _load_reference()
needs_ref = pytest.mark.skipif(REFERENCE is None, reason="reverse-engineering reference not available")


# ---------------------------------------------------------------------------
# Recipes covering the interesting code paths.
# ---------------------------------------------------------------------------
RECIPES = {
    "simple": {
        "dose": 16,
        "grind": 62,
        "pours": [
            {"ml": 35, "temp": 90, "pattern": "spiral", "agitation": False,
             "pause": 40, "rpm": 100, "flow": 3.0},
            {"ml": 115, "temp": 90, "pattern": "spiral", "agitation": False,
             "pause": 5, "rpm": 100, "flow": 3.0},
        ],
    },
    "over_127ml": {  # exercises the 127-ml split path
        "dose": 18,
        "grind": 75,
        "pours": [
            {"ml": 45, "temp": 92, "pattern": "spiral", "agitation": True,
             "pause": 30, "rpm": 90, "flow": 3.0},
            {"ml": 235, "temp": 91, "pattern": "spiral", "agitation": False,
             "pause": 5, "rpm": 120, "flow": 3.2},
        ],
    },
    "center_and_ring": {  # exercises center + ring patterns
        "dose": 20,
        "grind": 50,
        "stage_temps": (108.0, 88.0),
        "pours": [
            {"ml": 40, "temp": 93, "pattern": "spiral", "agitation": True,
             "pause": 35, "rpm": 100, "flow": 2.8},
            {"ml": 80, "temp": 90, "pattern": "ring", "agitation": False,
             "pause": 10, "rpm": 90, "flow": 3.0},
            {"ml": 60, "temp": 88, "pattern": "center", "agitation": False,
             "pause": 0, "rpm": 0, "flow": 3.0},
        ],
    },
}


@needs_ref
@pytest.mark.parametrize("name", list(RECIPES))
def test_load_frames_match_reference(name):
    """build_load_frames == reference build_brew()[:4], byte for byte."""
    recipe = RECIPES[name]
    ours = build_load_frames(recipe)
    ref_frames = REFERENCE.build_brew(recipe)
    assert len(ours) == 4
    assert ours == ref_frames[:4], (
        f"recipe {name}: load frames differ from reference\n"
        f"ours: {[f.hex() for f in ours]}\n"
        f"ref : {[f.hex() for f in ref_frames[:4]]}"
    )


@pytest.mark.parametrize("name", list(RECIPES))
def test_load_frames_are_load_only(name):
    """LOAD frames never carry a brew-start/cancel opcode — loading can't brew.

    Starting a brew is a separate, explicit step (build_commit/build_start), so a
    load sequence must never contain 0x42/0x46/0x47.
    """
    for frame in build_load_frames(RECIPES[name]):
        cmd = frame[3]
        assert cmd not in (COMMIT_OPCODE, START_OPCODE, CANCEL_OPCODE)


def test_commit_start_cancel_frames_match_capture():
    """The commit/start/cancel frames are byte-exact vs the vendor app's capture."""
    assert build_commit().hex() == "580101421f0c000000017fcf"   # 0x42, seq 0x1f
    assert build_start().hex() == "580101469e0c0000000180a1"    # 0x46, seq 0x9e
    assert build_cancel().hex() == "580101479e0c00000001553e"   # 0x47, seq 0x9e


def test_load_frames_opcode_order():
    """The four frames are exactly a4, a6, a8, 41 in order."""
    frames = build_load_frames(RECIPES["simple"])
    assert [f[3] for f in frames] == [0xA4, 0xA6, 0xA8, 0x41]


def test_pours_opcode_and_ratio_byte():
    """The pours frame: opcode 0x41 (grind) / 0x44 (no-grind), and the trailing
    byte is the ratio×10 (derived from Σpours/dose), NOT a fixed 0xa0."""
    r = {"dose": 16, "grind": 55, "pours": [
        {"ml": 40, "temp": 92, "pattern": "spiral", "pause": 30, "rpm": 100, "flow": 3.0},
        {"ml": 200, "temp": 92, "pattern": "spiral", "pause": 5, "rpm": 100, "flow": 3.0}]}
    pours = build_load_frames(r)[-1]
    assert pours[3] == 0x41            # grinder ON → 0x41
    assert pours[-4] == 55             # grind byte
    assert pours[-3] == 0x96           # ratio 240/16 = 15 → 0x96 (was hard-coded 0xa0)

    r["grind"] = 0                     # no-grind
    ng = build_load_frames(r)[-1]
    assert ng[3] == 0x44               # grinder OFF → 0x44 opcode
    assert ng[-4] == NO_GRIND_WIRE     # grind byte = 0xFE
    assert ng[-3] == 0x96              # same ratio byte


def test_ratio_byte_matches_common_ratios():
    def ratio_byte(total, dose):
        r = {"dose": dose, "grind": 55, "pours": [
            {"ml": total, "temp": 92, "pattern": "spiral", "pause": 5, "rpm": 100, "flow": 3.0},
            {"ml": 1, "temp": 92, "pattern": "spiral", "pause": 5, "rpm": 100, "flow": 3.0}]}
        return build_load_frames(r)[-1][-3]
    assert ratio_byte(159, 16) == 0x64   # 160/16 = 10.0 → 0x64  (1:10, seen in app)
    assert ratio_byte(255, 16) == 0xa0   # 256/16 = 16.0 → 0xa0  (1:16)


def test_grind_byte_passthrough_and_no_grind_sentinel():
    """The 0x41 grind byte (2nd-to-last, before the tail) is the grind — except
    grind 0 (no-grind / pre-ground) is emitted as the 0xFE sentinel, not 0x00."""
    pours = RECIPES["simple"]["pours"]
    assert build_41(pours, grind=62)[-2] == 62          # normal grind passes through
    assert build_41(pours, grind=0)[-2] == NO_GRIND_WIRE == 0xFE   # no-grind → 0xFE
    # the tail byte is unaffected
    assert build_41(pours, grind=0)[-1] == 0xA0


def test_crc16_kermit_known_vector():
    """Known CRC-16/KERMIT check value: 0x2189 for b'123456789'."""
    assert crc16_kermit(b"123456789") == 0x2189


def test_crc16_matches_reference_if_available():
    if REFERENCE is None:
        pytest.skip("reference not available")
    for data in (b"", b"\x00", b"123456789", bytes(range(20))):
        assert crc16_kermit(data) == REFERENCE.crc16_kermit(data)


def test_frame_crc_roundtrips():
    """A built frame's trailing CRC validates over the frame minus 2 bytes."""
    frame = xbloom_frame(0xA6, 0x1F, bytes(13))
    import struct

    stored = struct.unpack("<H", frame[-2:])[0]
    assert stored == crc16_kermit(frame[:-2])


def test_build_a6_with_bypass():
    """Verify build_a6 packs the volume and the temperature x 10 (as the official app) into offset 1..9."""
    import struct
    from xbloom_ble.protocol import build_a6
    # 1. No bypass: offset 1..9 are zero
    pl_no_bp = build_a6(18, 0.0, 0.0)
    assert len(pl_no_bp) == 13
    assert pl_no_bp[0] == 0x01
    assert pl_no_bp[1:9] == b"\x00" * 8
    assert pl_no_bp[9] == 18

    # 2. With bypass: 70ml, 85.0°C
    pl_bp = build_a6(18, 70.0, 85.0)
    assert len(pl_bp) == 13
    assert pl_bp[0] == 0x01
    assert struct.unpack("<f", pl_bp[1:5])[0] == 70.0
    assert struct.unpack("<f", pl_bp[5:9])[0] == 850.0
    assert pl_bp[9] == 18
    assert pl_bp[10:13] == b"\x00\x00\x00"


def test_room_temperature_bypass_stays_zero():
    """0 means room temperature; it must not turn into the 85 degree default."""
    import struct
    base = {"dose": 18, "grind": 70, "bypass_enabled": True, "bypass_volume": 70.0,
            "pours": [{"ml": 270, "temp": 92, "pattern": "spiral", "rpm": 100}]}
    for temp, wire in ((0, 0.0), (None, 850.0), (60, 600.0)):
        a6 = build_load_frames({**base, "bypass_temp": temp})[1]
        payload = a6[9:-2]
        assert struct.unpack("<f", payload[5:9])[0] == wire


def test_load_frames_with_bypass():
    """Verify build_load_frames passes bypass parameters to frame 0xA6."""
    import struct
    recipe = {
        "dose": 18,
        "grind": 70,
        "bypass_volume": 70.0,
        "bypass_temp": 88.0,
        "pours": [
            {"ml": 40, "temp": 92, "pattern": "spiral", "pause": 30, "rpm": 100, "flow": 3.0},
            {"ml": 176, "temp": 92, "pattern": "spiral", "pause": 5, "rpm": 100, "flow": 3.0},
        ],
    }
    frames = build_load_frames(recipe)           # 216 ml / 18 g = 1:12, accepted as written
    a6_frame = frames[1]
    assert a6_frame[3] == 0xA6
    # Frame layout: 58 01 01 | CMD | SEQ | LEN(2) | 00 00 | PAYLOAD(13) | CRC(2)
    payload = a6_frame[9:-2]
    assert len(payload) == 13
    assert payload[0] == 0x01
    assert struct.unpack("<f", payload[1:5])[0] == 70.0
    assert struct.unpack("<f", payload[5:9])[0] == 880.0
    assert payload[9] == 18



# ── ratio check of the recipe load (firmware V12.0D.500, 0x22142) ────────────
def _terrero():
    def pour(ml, temp, pause, before=False, after=False, rpm=0):
        return {"ml": ml, "temp": temp, "pattern": "spiral", "pause": pause, "rpm": rpm, "flow": 3.2,
                "agitation_before": before, "agitation_after": after}
    return {"dose": 16, "grind": 75, "pours": [
        pour(60, 93, 18, before=True, after=True, rpm=60), pour(90, 90, 17), pour(100, 88, 1, after=True)]}


def test_wire_bytes_pass_the_machine_check_for_every_total():
    for dose in (8, 12, 15, 16, 18, 20, 25, 30):
        for total in range(dose * 5, dose * 25 + 1):
            wire_dose, tail = wire_dose_and_ratio(dose, total)
            assert machine_accepts_ratio(wire_dose, tail, total), (dose, total)


def test_accepted_recipes_keep_their_dose_and_ratio_byte():
    assert wire_dose_and_ratio(20, 180) == (20, 90)     # 1:9, accepted on hardware as is
    assert wire_dose_and_ratio(16, 256) == (16, 160)    # 1:16
    frames = build_load_frames(RECIPES["simple"])
    assert frames[1] == xbloom_frame(0xA6, 0x1F, build_a6(RECIPES["simple"]["dose"]))


def test_unacceptable_total_moves_only_the_dose_and_ratio_bytes():
    # 16 g / 250 ml has no ratio byte the machine accepts. Sent as 18 g / 1:13.9 it loaded,
    # ground at 75 and poured 60/90/100 ml (checked on hardware, one unit).
    frames = build_load_frames(_terrero())
    assert frames[1].hex() == "580101a61f18000000010000000000000000120000007eb5"
    assert frames[3].hex() == (
        "580101411f2700000001183c5d0203ee003c205a5a0200ef00002064580202ff0000204b8b7863")
    assert frames[3][-4] == 75                          # grind as written
    assert [f[3] for f in frames] == [0xA4, 0xA6, 0xA8, 0x41]


def test_explicit_tail_is_sent_unchanged():
    r = dict(_terrero(), tail=0x9C)
    frames = build_load_frames(r)
    assert frames[3][-3] == 0x9C and frames[1][18] == 16
