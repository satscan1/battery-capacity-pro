"""AC measurement of a whole cycle (3.0.0, klus 4; an experiment; no Home Assistant imports).

A moment measurement, not a trend: how much energy goes into the battery on the AC side from empty to full, how much comes out from full to
empty, and the efficiency of that cycle. It is a separate, switched-off-by-default option. It is not used for the warranty, the colours or
the report, and it does not touch the DC measurement.

"Full" and "empty" are exactly the limits of the DC measurement of the monitor (``calc.FULL_HIGH_PCT``, ``calc.FULL_LOW_PCT``) and a
run is broken in the same way (``calc.HYSTERESIS_PCT``, ``calc.MAX_GAP_S``): nothing extra to set.

Sources, in this order: the AC counters of the battery (energy in, energy out) when there are any; otherwise the AC power (integrated over
time). When both are there the counters count and the power is the check: more than 10 % apart is "afwijkend" (no value).
"""
from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any

from .calc import FULL_HIGH_PCT, FULL_LOW_PCT, HYSTERESIS_PCT, MAX_GAP_S

DEVIATION = 0.10  # counter and power more than 10 % apart: "afwijkend"
MIN_KWH = 0.05  # a run that moved less is not a run


def new_state() -> dict[str, Any]:
    return {"soc": None, "edge": None, "run": None, "last": {"in": None, "out": None}, "latest": None, "recent": [], "note": None}


def _iso(ts: float) -> str:
    return datetime.fromtimestamp(ts, timezone.utc).isoformat(timespec="seconds")


class AcCycleTracker:
    def __init__(self, state: dict[str, Any] | None = None) -> None:
        base = new_state()
        if isinstance(state, dict):
            base.update({k: state[k] for k in base if k in state})
            if not isinstance(base["last"], dict):
                base["last"] = {"in": None, "out": None}
        self.s = base

    # ---- one new set of values (any of them can be None)
    def feed(self, ts: float, soc: float | None, power_w: float | None, c_in: float | None, c_out: float | None) -> dict[str, Any] | None:
        """The values now: charge in %, AC power in W, the AC counters in kWh. Returns the record of a run that was closed, if any."""
        s = self.s
        run = s["run"]
        if run is not None:
            self._integrate(run, ts, power_w)
        if soc is None:
            return None
        edge = "high" if soc >= FULL_HIGH_PCT else "low" if soc <= FULL_LOW_PCT else None
        closed = None
        if run is not None:
            # the run must go one way: a step back of more than the hysteresis breaks it (as in the DC measurement)
            if run["dir"] == "out":
                run["extreme"] = min(run["extreme"], soc)
                if soc - run["extreme"] > HYSTERESIS_PCT:
                    self._break(run, "reversed")
            else:
                run["extreme"] = max(run["extreme"], soc)
                if run["extreme"] - soc > HYSTERESIS_PCT:
                    self._break(run, "reversed")
        if edge is not None:
            if run is not None and edge != s["edge"] and run["dir"] == ("in" if edge == "high" else "out"):
                closed = self._close(run, ts, soc, c_in, c_out)
                run = None
            if run is None or (run["dir"] == ("out" if edge == "high" else "in")):
                # at the boundary the next run starts afresh: it only counts from the moment the battery leaves it
                s["run"] = self._start("out" if edge == "high" else "in", ts, soc, power_w, c_in, c_out)
            s["edge"] = edge
        s["soc"] = soc
        return closed

    # ---- the parts
    @staticmethod
    def _start(direction: str, ts: float, soc: float, power_w: float | None, c_in: float | None, c_out: float | None) -> dict[str, Any]:
        return {"dir": direction, "start_ts": ts, "start_soc": soc, "extreme": soc, "p_kwh": 0.0, "p_gap": False, "last_ts": ts, "last_p": power_w,
                "c_start": c_out if direction == "out" else c_in, "bad": None}

    @staticmethod
    def _integrate(run: dict[str, Any], ts: float, power_w: float | None) -> None:
        dt = ts - run["last_ts"]
        if dt <= 0:
            return
        if dt > MAX_GAP_S:
            run["p_gap"] = True  # no power value for too long: the power cannot be trusted for this run
        elif power_w is not None and run["last_p"] is not None:
            run["p_kwh"] += (power_w + run["last_p"]) / 2 * dt / 3_600_000
        run["last_ts"] = ts
        if power_w is not None:
            run["last_p"] = power_w

    @staticmethod
    def _break(run: dict[str, Any], why: str) -> None:
        run["bad"] = run["bad"] or why

    def _close(self, run: dict[str, Any], ts: float, soc: float, c_in: float | None, c_out: float | None) -> dict[str, Any] | None:
        d = run["dir"]
        s = self.s
        now = c_out if d == "out" else c_in
        counter = None
        if run["c_start"] is not None and now is not None:
            diff = now - run["c_start"]
            counter = diff if diff >= 0 else None  # a counter that went back was reset: not usable for this run
        power = None if run["p_gap"] else abs(run["p_kwh"])
        if run["bad"]:
            counter = power = None
        counter = counter if counter is not None and counter >= MIN_KWH else None
        power = power if power is not None and power >= MIN_KWH else None
        s["recent"] = (s["recent"] + [[d, False]])[-2:]
        if counter is None and power is None:
            s["note"] = run["bad"] or "no_data"
            s["latest"] = None
            return None
        status, kwh, source = "ok", counter if counter is not None else power, "counter" if counter is not None else "power"
        if counter is not None and power is not None and abs(counter - power) / counter > DEVIATION:
            status, kwh = "afwijkend", None
        rec = {"dir": d, "kwh": None if kwh is None else round(kwh, 3), "at": _iso(ts), "source": source, "status": status, "soc_start": run["start_soc"], "soc_end": soc}
        if status == "ok":
            s["recent"][-1][1] = True
        s["last"][d] = rec
        s["latest"] = rec
        s["note"] = None
        return rec

    # ---- what is shown
    def result(self) -> dict[str, Any]:
        s = self.s
        recs = {d: s["last"].get(d) for d in ("in", "out")}
        out: dict[str, Any] = {"phase": s["run"]["dir"] if s["run"] else None, "in_kwh": None, "in_at": None, "out_kwh": None, "out_at": None,
                               "rte_pct": None, "source": None, "status": "wacht", "note": s["note"]}
        for d, rec in recs.items():
            if rec is not None:
                out[f"{d}_kwh"], out[f"{d}_at"] = rec["kwh"], rec["at"]
        if any(recs.values()):
            latest = s.get("latest")
            out["status"] = "afwijkend" if latest and latest["status"] == "afwijkend" else "ok"
        # the efficiency of one cycle only: the two last runs went in the two directions and both gave a good value
        pair = s["recent"]
        if (len(pair) == 2 and {pair[0][0], pair[1][0]} == {"in", "out"} and all(ok for _, ok in pair)
                and recs["in"] and recs["out"] and recs["in"]["kwh"] and recs["out"]["kwh"]):
            out["rte_pct"] = round(recs["out"]["kwh"] / recs["in"]["kwh"] * 100, 1)
            out["source"] = recs["in"]["source"] if recs["in"]["source"] == recs["out"]["source"] else "mixed"
        return out


# ---------------------------------------------------------------- finding the sources next to a battery
CHARGE_COUNTER_RE = re.compile(r"total_charg(ing|e)_energy|energy_charged|charged_energy_total|total_energy_in")
DISCHARGE_COUNTER_RE = re.compile(r"total_discharg(ing|e)_energy|energy_discharged|discharged_energy_total|total_energy_out")
AC_POWER_RE = re.compile(r"(^|_)ac_power($|_)")
ENERGY_UNITS = ("Wh", "kWh", "MWh")
POWER_UNITS = ("W", "kW")


def suggest(entities: list[dict[str, Any]], soc_entity: str, out_counter: str | None = None) -> dict[str, str]:
    """AC power sensor and the two counters on the same device (or with the same name in front) as the charge sensor.

    ``entities``: dicts with ``entity_id``, ``device_id``, ``unit``. ``out_counter``: the discharge counter the monitor already knows."""
    soc = next((e for e in entities if e["entity_id"] == soc_entity), None)
    device = soc.get("device_id") if soc else None
    object_id = soc_entity.split(".", 1)[1]
    prefix = re.split(r"state_of_charge|(?:^|_)soc(?:$|_)|battery_level|battery_percent", object_id)[0].strip("_")
    found: dict[str, str] = {}
    for e in sorted(entities, key=lambda e: e["entity_id"]):
        eid, oid = e["entity_id"], e["entity_id"].split(".", 1)[1]
        if not eid.startswith("sensor.") or eid == soc_entity:
            continue
        if not ((device and e.get("device_id") == device) or (prefix and oid.startswith(prefix + "_"))):
            continue
        if AC_POWER_RE.search(oid) and e.get("unit") in POWER_UNITS:
            found.setdefault("power", eid)
        elif CHARGE_COUNTER_RE.search(oid) and e.get("unit") in ENERGY_UNITS:
            found.setdefault("charge", eid)
        elif DISCHARGE_COUNTER_RE.search(oid) and e.get("unit") in ENERGY_UNITS:
            found.setdefault("discharge", eid)
    if out_counter:  # the counter the monitor already knows goes before what the name search found
        found["discharge"] = out_counter
    return found
