from __future__ import annotations

import time
from collections import deque
from dataclasses import dataclass, field
from typing import Any, Callable

from .protocol import drip_drops

__all__ = ["BrewResult", "BrewTracker", "brew_clock"]

BUSY_STATES = {"STARTING", "BREWING", "BYPASS"}
REST_STATES = {"IDLE", "STANDBY", "COMPLETE"}
END_STATES = REST_STATES | {"READY"}
REFUSED_STATES = {"NO_BEANS", "NO_WATER"}

FIRST_WATER_G = 0.2
YIELD_HOLD_SEC = 4.0
YIELD_SETTLE_SEC = 1.0
NEW_BREW_REST_SEC = 3.0

def brew_clock(seconds: float) -> str:
    s = max(0, int(seconds))
    if s < 3600:
        return f"{s // 60:02d}:{s % 60:02d}"
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"

@dataclass
class BrewResult:

    complete: bool
    stopped: bool
    seconds: int
    water: float
    coffee: float
    chart: list[dict[str, Any]]
    markers: list[dict[str, Any]]
    recipe: dict[str, Any] | None

def _number(step: dict[str, Any] | None, *keys: str) -> float:
    for key in keys:
        value = (step or {}).get(key)
        if value:
            return float(value)
    return 0.0

def _drip_interval(step: dict[str, Any] | None) -> float:
    ml = _number(step, "drip_ml")
    if not ml:
        return 0.0
    drops = max(1, drip_drops(_number(step, "water"), ml))
    return int(_number(step, "drip_time") / drops + 0.5)

def _drop_grams(step: dict[str, Any] | None) -> float:
    ml, water = _number(step, "drip_ml"), _number(step, "water")
    return water / max(1, drip_drops(water, ml)) if ml else 0.0

@dataclass
class _Flow:

    water: float = 0.0
    water_at: float = 0.0
    coffee: float = 0.0
    coffee_at: float = 0.0

@dataclass
class _EndSignal:
    state: str
    since: float
    after_water: bool

@dataclass
class BrewTracker:

    clock: Callable[[], float] = time.monotonic
    marker_mode: str = "weight"
    phase: str = "idle"
    water: float = 0.0
    coffee: float = 0.0
    step: int = 1
    chart: list[dict[str, Any]] = field(default_factory=list)
    markers: list[dict[str, Any]] = field(default_factory=list)

    def __post_init__(self) -> None:
        self._counted = 0.0
        self._last_water: float | None = None
        self._water_is_real = False
        self._raw_coffees: deque[tuple[float, float]] = deque()
        self._coffees: deque[tuple[float, float]] = deque()
        self._rest_since: float | None = None
        self._cooling = False
        self._stopped = False
        self._set_recipe(None)
        self._reset_run()

    @property
    def active(self) -> bool:
        return self.phase != "idle"

    @property
    def elapsed(self) -> int:
        return int(self.clock() - self._started) if self.phase == "pouring" and self._first_pour else 0

    def snapshot(self, chart: bool = False) -> dict[str, Any] | None:
        if not self.active:
            return None
        now = {"phase": self.phase, "elapsed": self.elapsed, "water": self.water, "coffee": self.coffee,
               "step": self.step, "markers": self.markers}
        return {**now, "chart": self.chart} if chart else now

    def begin(self, recipe: dict[str, Any] | None, marker_mode: str = "weight") -> None:
        self.phase = "waiting"
        self.marker_mode = marker_mode
        self._cooling = self._stopped = False
        self._rest_since = None
        self._set_recipe(recipe)
        self._reset_run()

    def drop(self) -> None:
        self.phase = "idle"

    def left(self) -> BrewResult | None:
        result = self._finish() if self.phase == "pouring" else None
        self.phase = "idle"
        return result

    def stop(self) -> BrewResult | None:
        result = self._result(stopped=True) if self.phase == "pouring" else None
        self.phase = "idle"
        self._stopped = True
        self._rest_since = None
        self._forget_water()
        return result if result and (len(result.chart) > 2 or result.water > 0) else None

    def update(self, state: str, water: float, coffee: float,
               recipe: dict[str, Any] | None = None, marker_mode: str = "weight",
               finished: bool = False) -> BrewResult | None:
        now = self.clock()
        busy = state in BUSY_STATES
        rested = self._rest_since is not None and now - self._rest_since >= NEW_BREW_REST_SEC
        ended = None
        if state == "STARTING" and rested and self.phase == "pouring" and self._first_pour:
            ended = self._finish()

        if recipe is not self._recipe:
            self._set_recipe(recipe)
        if not self.active:
            self.marker_mode = marker_mode
        self._counted = self._read_water(water, busy)
        self.water = self._real_water(self._counted) if self.active else self._counted
        self.coffee = self._read_coffee(coffee) if self.phase == "pouring" else coffee
        if self.phase == "pouring":
            self._watch_end(state)

        if state not in REST_STATES:
            self._rest_since = None
        elif self._rest_since is None:
            self._rest_since = now
        if rested and self.phase != "pouring":
            self._stopped = False
            if busy:
                self._cooling = False
        if state in ("IDLE", "STANDBY"):
            self._cooling = False

        if self.phase in ("waiting", "grinding") and self.water >= FIRST_WATER_G:
            self._start_pouring()
        if state in REFUSED_STATES:
            self.phase = "idle"
            self._stopped = True
            return ended
        if self._stopped:
            return ended

        if self.phase != "pouring" and (self.phase == "grinding" or (state == "STARTING" and self._grinds)):
            self.phase = "grinding"
        if self.phase != "pouring" and not self._cooling and (
                state in ("BREWING", "BYPASS") or (state == "STARTING" and self.phase == "waiting")):
            self._start_pouring()
        if self.phase == "pouring":
            result = self._follow_pours()
            if result is None and finished and self._first_pour:
                result = self._finish()
            return result or ended
        return ended

    def tick(self) -> BrewResult | None:
        return self._finish_if_over() if self.phase == "pouring" else None

    def _set_recipe(self, recipe: dict[str, Any] | None) -> None:
        self._recipe = recipe
        self._steps: list[dict[str, Any]] = list((recipe or {}).get("steps") or [])
        self._targets: list[float] = []
        total = 0.0
        for s in self._steps:
            total += _number(s, "water", "ml", "pour")
            self._targets.append(total)
        r = recipe or {}
        self._grinds = recipe is None or (r.get("grind_enabled") is not False and _number(r, "grind_size", "grind") > 0)
        self._bypass = _number(r, "bypass_volume") if r.get("bypass_enabled") else 0.0
        self._timeline = self._step_times(r)

    def _step_times(self, recipe: dict[str, Any]) -> list[tuple[int, float]]:
        times, at = [], 0.0
        for i, s in enumerate(self._steps[:-1]):
            pour = int(_number(s, "water", "ml", "pour") / (_number(s, "flow") or 3.2) + 0.5) + _number(s, "wait")
            if recipe.get("is_advanced"):
                at += _number(s, "drip_time") or _number(s, "step_time") or pour
            else:
                at += _number(s, "wait") if recipe.get("interval_sync") else pour
            times.append((i + 2, at))
        return times

    def _poured(self, water: float) -> bool | None:
        if not self._targets or self._targets[-1] <= 0:
            return None
        drop = _drop_grams(self._steps[-1])
        last = drop * 2 + 0.4 if drop else self._targets[-1] - (self._targets[-2] if len(self._targets) > 1 else 0.0)
        return water >= self._targets[-1] - min(10.0, last / 2)

    def _drop_pending(self, water: float) -> bool:
        drop = _drop_grams(self._steps[-1]) if self._steps else 0.0
        return drop > 0 and water < self._targets[-1] - drop / 2

    def _bypass_pending(self, water: float) -> bool:
        return self._bypass > 0 and water < self._targets[-1] + self._bypass - min(10.0, self._bypass / 2)

    def _read_water(self, value: float, busy: bool) -> float:
        if not self.active and not busy:
            self._last_water, self._water_is_real = value, False
            return value
        if self._water_is_real:
            return value
        last = self._last_water
        if not self.active and last is None:
            self._water_is_real = True
            return value
        if value < FIRST_WATER_G:
            self._last_water = 0.0
            return 0.0
        if last is None or (last < FIRST_WATER_G and value > 3):
            self._last_water = value
            return 0.0
        if last >= FIRST_WATER_G and abs(value - last) <= 1:
            return 0.0
        self._water_is_real = True
        return value

    def _real_water(self, counted: float) -> float:
        if not any(_number(s, "drip_ml") for s in self._steps):
            return counted
        before = real_before = 0.0
        for i, s in enumerate(self._steps):
            real = asked = _number(s, "water", "ml", "pour")
            drop = _number(s, "drip_ml")
            if drop:
                asked = max(1, drip_drops(real, drop)) * drop
            last = i == len(self._steps) - 1
            if counted < before + asked or (last and drop):
                return round(real_before + min(real, (counted - before) * real / asked), 1) if asked else counted
            before += asked
            real_before += real
        return round(real_before + counted - before, 1)

    def _forget_water(self) -> None:
        self._last_water, self._water_is_real = self._counted, False

    def _read_coffee(self, value: float) -> float:
        now = self.clock()
        self._raw_coffees.append((now, value))
        while now - self._raw_coffees[0][0] >= YIELD_SETTLE_SEC:
            self._raw_coffees.popleft()
        self._coffees.append((now, min(v for _, v in self._raw_coffees)))
        while now - self._coffees[0][0] > YIELD_HOLD_SEC:
            self._coffees.popleft()
        return max(v for _, v in self._coffees)

    def _reset_run(self) -> None:
        now = self.clock()
        self._started = now
        self._first_pour = False
        self._max_water = 0.0
        self._raw_coffees.clear()
        self._coffees.clear()
        self._flow = _Flow(water_at=now, coffee_at=now)
        self._end: _EndSignal | None = None
        self._plateau: float | None = None
        self.step = 1
        self.chart, self.markers = [], []

    def _start_pouring(self) -> None:
        self._reset_run()
        self.phase = "pouring"
        if self.marker_mode == "weight":
            self.markers = [{"step": 0, "time": 0}]
        else:
            self._first_pour = True
            self.markers = [{"step": 1, "time": 0}]

    def _follow_pours(self) -> BrewResult | None:
        if not self._first_pour:
            if self.water < FIRST_WATER_G:
                return self._finish_if_over()
            self._first_pour = True
            self._started = self.clock()
            self.markers = [{"step": 1, "time": 0}]
        self._max_water = max(self._max_water, self.water)
        now = self.elapsed
        self._find_step(now)
        self._add_point(now)
        return self._finish_if_over()

    def _find_step(self, now: int) -> None:
        if self.marker_mode != "weight":
            for step, at in self._timeline:
                if now >= at and step > self.step:
                    self._enter_step(step, now)
            return
        if self.step >= len(self._steps):
            return
        target = self._targets[self.step - 1]
        if self._plateau is None:
            if self.water >= max(5.0, target - 2.5):
                self._plateau = self.water
        elif self.water < target + 1.0:
            self._plateau = max(self._plateau, self.water)
        if self._plateau is not None and self.water >= max(target - 2.0, self._plateau) + 1.5:
            self._enter_step(self.step + 1, now)

    def _enter_step(self, step: int, now: int) -> None:
        self.step = step
        self._plateau = None
        self.markers.append({"step": step, "time": now})

    def _add_point(self, now: int) -> None:
        last = self.chart[-1] if self.chart else None
        if last and now - last["time"] < max(1, now // 600):
            last["pour"] = max(last["pour"], self._max_water)
            last["yield"] = max(last["yield"], self.coffee)
        else:
            self.chart.append({"time": now, "pour": self._max_water, "yield": self.coffee})

    def _watch_end(self, state: str) -> None:
        now, flow = self.clock(), self._flow
        if self.water > flow.water + 0.3:
            flow.water, flow.water_at = self.water, now
        if self.coffee > flow.coffee + 0.3:
            flow.coffee, flow.coffee_at = self.coffee, now
        if state not in END_STATES:
            self._end = None
            return
        after_water = (self._poured(flow.water) is True and not self._bypass_pending(flow.water)
                       and not self._drop_pending(flow.water))
        if self._end is None:
            self._end = _EndSignal(state, now, after_water)
        elif self._end.state != state:
            self._end.state = state
            self._end.after_water = self._end.after_water or after_water

    def _is_over(self) -> bool:
        if self._end is None:
            return False
        if self._end.after_water:
            return True
        now, flow = self.clock(), self._flow
        poured = self._poured(flow.water)
        if poured is None:
            return now - flow.water_at >= 45
        quiet = now - max(self._end.since, flow.water_at)
        if poured:
            if self._bypass_pending(flow.water):
                return quiet >= 30
            drop = _drip_interval(self._steps[-1]) if self._drop_pending(flow.water) else 0.0
            return min(quiet, now - flow.coffee_at) >= 20 + drop
        step = 0
        while step < len(self._targets) - 1 and flow.water >= self._targets[step] - 2.5:
            step += 1
        limit = 15.0
        if flow.water < FIRST_WATER_G:
            limit = 60.0
        elif step > 0 and flow.water < self._targets[step - 1] + 2.5:
            limit += _number(self._steps[step - 1], "wait") or _drip_interval(self._steps[step - 1])
        return quiet >= limit + _drip_interval(self._steps[step])

    def _finish_if_over(self) -> BrewResult | None:
        return self._finish() if self._is_over() else None

    def _finish(self) -> BrewResult:
        result = self._result()
        self.phase = "idle"
        self._cooling = True
        self._forget_water()
        return result

    def _result(self, stopped: bool = False) -> BrewResult:
        return BrewResult(
            complete=not stopped and self._poured(self._max_water) is not False, stopped=stopped,
            seconds=self.elapsed, water=round(self._max_water, 1), coffee=round(self.coffee, 1),
            chart=self.chart, markers=self.markers, recipe=self._recipe)
