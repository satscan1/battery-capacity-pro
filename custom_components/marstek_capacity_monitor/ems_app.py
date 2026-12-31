"""What the whole app shares with EMS: the Home Assistant side of ``ems_delen``.

The open messages, the check of the installation and the report are of the app, not of one battery. Their sensors are added by the first battery that runs (never the demo); when that battery is switched off or removed the next
one takes them over, with the same ids. They read only what the app itself already knows, so a sensor of a battery that is gone does not make them unhealthy: they tell about it. Setting off: the sensors are not there."""
from __future__ import annotations

import logging
import time
from datetime import timedelta
from typing import Any, Callable

from homeassistant.components.sensor import SensorEntity
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import issue_registry as ir
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.event import async_call_later, async_track_time_interval
from homeassistant.helpers.restore_state import ExtraStoredData, RestoreEntity
from homeassistant.util import dt as dt_util

from . import app_report as RAP
from . import controle as CT
from . import controle_ha as CH
from . import ems_delen as D
from . import ems_meldtekst as MT
from .app_instellingen import get_app
from .const import CONF_BATTERY_ID, DASHBOARD_URL, DOMAIN, KIND_CELLS, KIND_SOC

_LOGGER = logging.getLogger(__name__)
OVERNAME_S = 30  # wait before another battery takes the sensors over, so a battery that is only reloaded keeps them
NET_AAN_S = 10  # just after the sensors are placed, a shared value that is not there yet is not called missing
SNEL_S, RAPPORT_S = 2, 10  # changes that come close together are worked out once, after this many seconds
SNEL = ("meldingen", "controle")


def _iso(ts: float | None) -> str | None:
    return dt_util.as_local(dt_util.utc_from_timestamp(ts)).isoformat() if ts else None


class AppDeler:
    """Keeps the three shared values of the app up to date, and the battery that carries their sensors."""

    def __init__(self, hass: HomeAssistant, hub: Any) -> None:
        self.hass, self.hub = hass, hub
        self.eenheden = {k: D.AppEenheid(k) for k in D.KEYS}
        self.ents: dict[tuple[str, bool], Any] = {}
        self.weg: dict[str, str | None] = {}  # id of a message that was dismissed -> since when it was open: it stays away as long as it is the same one
        self.drager: str | None = None
        self._bats: dict[str, tuple[Any, Any, list[Any]]] = {}  # entry id -> (entry, how to add sensors, what to stop)
        self._stil: dict[str, tuple[float, str]] = {}  # battery id -> since when it gives nothing (monotonic clock, time as text)
        self._klok: dict[str, Any] = {}
        self._vast: list[Any] = []
        self._gedeeld: dict[str, str] = {}  # what was shared last, to see whether there is news
        self._t0 = self._geplaatst = time.monotonic()
        self.hersteld: set[str] = set()  # the messages that were open before the restart

    # ---- which battery carries the sensors
    @callback
    def erbij(self, entry: Any, monitor: Any, toevoegen: Callable[[list[Any]], None]) -> None:
        """A battery started, with the setting on."""
        self._bats[entry.entry_id] = (entry, toevoegen, [async_dispatcher_connect(self.hass, monitor.signal, self._meting), async_dispatcher_connect(self.hass, monitor.status_signal, self._nieuws)])
        entry.async_on_unload(lambda: self.eraf(entry.entry_id))
        if not self._vast:
            self._vast = [async_track_time_interval(self.hass, self._minuut, timedelta(seconds=60)), self.hass.bus.async_listen(ir.EVENT_REPAIRS_ISSUE_REGISTRY_UPDATED, self._reparatie),
                          get_app(self.hass).luister(self._nieuws), self.hub.add_listener(self._nieuws)]
        if self.drager is None:
            if entry.entry_id == min(e.entry_id for e in self.batterijen()):
                self._plaats(entry.entry_id)
            else:
                self._straks("drager", OVERNAME_S, self._kies)
        self._meting()

    @callback
    def eraf(self, entry_id: str) -> None:
        _entry, _toevoegen, stop = self._bats.pop(entry_id, (None, None, []))
        for f in stop:
            f()
        if self.drager == entry_id:
            self.drager = None
            self.ents.clear()
            if self._bats:
                self._straks("drager", OVERNAME_S, self._kies)
        if self._bats:
            self._meting()
        else:
            for f in [*self._vast, *self._klok.values()]:
                f()
            self._vast.clear()
            self._klok.clear()

    @callback
    def _kies(self) -> None:
        if self.drager is None and self._bats:
            self._plaats(min(self._bats))

    @callback
    def _plaats(self, entry_id: str) -> None:
        reg = er.async_get(self.hass)
        for uid in D.all_unique_ids():  # sensors still registered to another battery (and switched off together with it) move to this one
            eid = reg.async_get_entity_id("sensor", DOMAIN, uid)
            rij = reg.async_get(eid) if eid else None
            if rij is not None and rij.config_entry_id != entry_id:
                reg.async_update_entity(eid, config_entry_id=entry_id, device_id=None, **({"disabled_by": None} if rij.disabled_by is er.RegistryEntryDisabler.CONFIG_ENTRY else {}))
        self.drager, self._geplaatst = entry_id, time.monotonic()
        self._bats[entry_id][1]([(MeldingSensor if k == "meldingen" else AppSensor)(self, k, h) for k in D.KEYS for h in (False, True)])

    @callback
    def ruim_op(self) -> None:
        """Setting off: no orphans in the registry."""
        reg = er.async_get(self.hass)
        for uid in D.all_unique_ids():
            if eid := reg.async_get_entity_id("sensor", DOMAIN, uid):
                reg.async_remove(eid)
        self.eenheden = {k: D.AppEenheid(k) for k in D.KEYS}
        self._gedeeld.clear()

    @callback
    def klaar(self, sensor: AppSensor) -> None:
        """A sensor has its stored value back. When the value and its health are both there, it is calculated for the first time."""
        self.ents[(sensor.key, sensor.health)] = sensor
        if (sensor.key, not sensor.health) in self.ents:
            self.werk_bij(sensor.key, forced=True)

    # ---- when
    @callback
    def _straks(self, wat: str, s: float, doe: Callable[[], None]) -> None:
        if wat in self._klok:
            return

        @callback
        def nu(_now: Any) -> None:
            self._klok.pop(wat, None)
            doe()
        self._klok[wat] = async_call_later(self.hass, s, nu)

    @callback
    def _nieuws(self, *_a: Any) -> None:
        self._straks("snel", SNEL_S, lambda: [self.werk_bij(k) for k in SNEL] and None)

    @callback
    def _meting(self, *_a: Any) -> None:
        self._nieuws()
        self._straks("rapport", RAPPORT_S, lambda: self.werk_bij("rapport"))

    @callback
    def _reparatie(self, event: Any) -> None:
        if event.data.get("domain") == DOMAIN:
            self._nieuws()

    @callback
    def _minuut(self, _now: Any = None) -> None:
        for k in SNEL:
            self.werk_bij(k)
        if self._capaciteiten() != self._gedeeld.get("rapport") or self.eenheden["rapport"].status != "gezond":
            self._straks("rapport", RAPPORT_S, lambda: self.werk_bij("rapport"))

    # ---- the values
    def batterijen(self) -> list[Any]:
        """Every battery of the installation, also one that is being loaded; not the demo and not one that was switched off."""
        return [e for e in self.hass.config_entries.async_entries(DOMAIN) if not e.disabled_by and e.data.get(CONF_BATTERY_ID) != "demo"]

    @property
    def _net_gestart(self) -> bool:
        return time.monotonic() - self._t0 < D.WACHT_S

    def _capaciteiten(self) -> str:
        """What the report goes along with: which batteries run, and the capacity each of them shares."""
        lopend = [str(e.data[CONF_BATTERY_ID]) for e in self.batterijen() if getattr(e, "runtime_data", None) is not None]
        return repr([(b, self.hub.runners[b].units["capaciteit"].inhoud if b in self.hub.runners else None) for b in lopend])

    def _loopt_achter(self) -> bool:
        """A sensor went or came back and the monitor of that battery has not looked yet: it does within a minute, and then the check is told in one time."""
        return any(m.status and m._compute_status()["missing"] != m.status.get("missing") for e in self.batterijen() if (m := getattr(e, "runtime_data", None)) is not None)  # noqa: SLF001

    @callback
    def werk_bij(self, key: str, forced: bool = False) -> None:
        """Work out one value. Shared at once when there is news, otherwise 12 hours after the last time (``forced``); a newer time of calculation alone is not news."""
        if (key, False) not in self.ents or (key, True) not in self.ents:
            return
        u, nu, start = self.eenheden[key], dt_util.now().isoformat(), time.monotonic()
        rustig = not forced and u.status == "gezond"
        try:
            merk = self._capaciteiten() if key == "rapport" else None
            if (rustig and merk is not None and merk == self._gedeeld.get(key)) or (not forced and key == "controle" and self._loopt_achter()):
                return
            uit = getattr(self, f"_{key}")(nu)
            if uit is None:
                return  # just started: not known yet
            if merk is None:
                merk = repr(uit[1])
            if rustig and merk == self._gedeeld.get(key):
                return
            u.update(uit[0], uit[1], nu, nu, time.monotonic() - start)
            self._gedeeld[key] = merk
        except Exception as err:  # noqa: BLE001 - a fault in what is shared must never stop the monitor
            fout = f"fout in de berekening: {type(err).__name__}"
            if not forced and (u.status, u.fout) == ("gefaald", fout):
                return  # still the same fault
            _LOGGER.exception("EMS value %s failed", key)
            u.faal(fout, nu)
        for health in (False, True):
            self.ents[(key, health)].async_write_ha_state()
        if (stop := self._klok.pop(f"12 uur {key}", None)) is not None:
            stop()
        self._straks(f"12 uur {key}", u.cadans[0], lambda: self.werk_bij(key, forced=True))

    def _meldingen(self, nu: str) -> tuple[int, dict[str, Any]]:
        oud = [m for m in self.eenheden["meldingen"].extra.get("meldingen") or [] if isinstance(m, dict)]
        rijen, loopt = [], set()
        for e in self.batterijen():
            if (m := getattr(e, "runtime_data", None)) is not None:
                loopt.add(str(e.data[CONF_BATTERY_ID]))
                rijen += self._van(e, m, {x["id"]: x.get("sinds") for x in oud}, nu)
        alle, ids = {str(e.data[CONF_BATTERY_ID]) for e in self.batterijen()}, {m["id"] for m in rijen}
        for x in oud:  # of a battery that is still being loaded, or that has only just started: what was open stays open until it is known
            bid = next((b for b in sorted(alle, key=len, reverse=True) if str(x.get("id")).endswith(f"_{b}")), None)
            if bid and x["id"] not in ids and x["id"] not in self.weg and (bid not in loopt or (self._net_gestart and x["id"] in self.hersteld)):
                rijen.append(x)
        from .dashboard import sidebar_wanted  # noqa: PLC0415

        lijst = D.op_volgorde(rijen, f"/{DASHBOARD_URL}" if sidebar_wanted(self.hass) else None)
        return len(lijst), {"meldingen": lijst}

    def _van(self, entry: Any, m: Any, was: dict[str, Any], nu: str) -> list[dict[str, Any]]:
        """The facts of one battery, for ``ems_delen.van_batterij``."""
        from .profiles_update import critical_notice  # noqa: PLC0415

        bid, r, taal, reg = str(entry.data[CONF_BATTERY_ID]), m.result or {}, MT.LANGS, ir.async_get(self.hass)
        codes = CT.oordeel(True, (m.status or {}).get("state"), None, {})
        missing, weg = set((m.status or {}).get("missing") or []), None
        if "sensor_weg" in codes:
            weg = "beide" if {m.soc_entity, m.power_entity} <= missing else "lading" if m.soc_entity in missing else "vermogen"
        elif "oude_waarden" in codes:
            weg = "oud"
        if weg is None:
            self._stil.pop(bid, None)
        elif bid not in self._stil:
            self._stil[bid] = (time.monotonic(), was.get(f"geen_gegevens_{bid}") or nu)
        sinds = self._stil.get(bid, (0.0, None))
        rood = None
        if r.get("red_confirmed"):
            w = {}
            for lg in taal:
                sleutel, extra, _todo = critical_notice(m, lg)
                w[lg] = {"pct": MT.getal(r.get("measured_pct"), 1, lg), "red": MT.getal(m.spec.red_pct, 0, lg), "count": r.get("red_count") or 0, **extra}
            rood = {"tekst": sleutel, "sinds": _iso(r.get("red_since")), "woorden": w}
        reparaties = []
        for i in reg.issues.values():
            if i.domain == DOMAIN and i.active and entry.entry_id in i.issue_id and i.translation_key in D.VAN_REPARATIE and i.dismissed_version is None:
                reparaties.append({"soort": i.translation_key, "sinds": dt_util.as_local(i.created).isoformat(), "woorden": self._woorden(i.translation_key, m)})
        gezond = {}
        for k in (KIND_SOC, KIND_CELLS):
            h = m.health_of(k)
            if h.get("level", "ok") != "ok" and not m.is_dismissed(k):
                gezond[k] = {"level": h["level"], "sinds": _iso(h.get("since")), "woorden": MT.advies_woorden(k, h, m.model, m._maker())}  # noqa: SLF001
        self._weggeklikt(bid, "rood", rood["sinds"] if rood else None, reg.async_get_issue(DOMAIN, m.critical_issue_id))
        self._weggeklikt(bid, "geen_gegevens", sinds[1] if weg else None, reg.async_get_issue(DOMAIN, m.b2500_issue_id) if m.b2500_entities else None)
        return D.van_batterij({"bid": bid, "rood": rood, "weg": weg, "weg_sinds": sinds[1], "weg_s": time.monotonic() - sinds[0], "b2500": bool(m.b2500_entities), "reparaties": reparaties,
                               "genegeerd": {k for k in ("rood", "geen_gegevens") if f"{k}_{bid}" in self.weg}, **gezond})

    def _weggeklikt(self, bid: str, soort: str, sinds: str | None, issue: Any) -> None:
        """Ignored under Repairs = dismissed here too, also when the messages of this battery are switched off later (its report under Repairs is gone then)."""
        i = f"{soort}_{bid}"
        if sinds is None or self.weg.get(i, sinds) != sinds or (issue is not None and issue.active and issue.dismissed_version is None):
            self.weg.pop(i, None)
        if sinds is not None and issue is not None and issue.dismissed_version is not None:
            self.weg[i] = sinds

    @staticmethod
    def _woorden(soort: str, m: Any) -> dict[str, dict[str, Any]]:
        """The figures of a report under Repairs, written in each language."""
        r = m.result or {}
        if soort == "check_power":
            return {lg: {"pct": MT.getal(r.get("impossible_last_pct"), 0, lg), "kwh": MT.getal(r.get("impossible_last_kwh"), 0, lg), "limit": MT.getal(r.get("impossible_limit_pct") or 130, 0, lg),
                         "count": r.get("impossible_count") or 0} for lg in MT.LANGS}
        return {lg: {"pct": MT.getal(r.get("measured_pct"), 1, lg), "kwh": MT.getal(m.spec.nominal_kwh, 2, lg)} for lg in MT.LANGS}

    def _controle(self, nu: str) -> tuple[int, dict[str, Any]] | None:
        rijen = CH.onderdelen(self.hass, self.batterijen(), gedeeld=self.hub, net_aan=time.monotonic() - self._geplaatst < NET_AAN_S)
        oud = self.eenheden["controle"].extra.get("onderdelen") or []
        nieuw = [(CT.ems_id(r), r["kleur"]) for r in rijen]
        if self._net_gestart and not self.eenheden["controle"].ooit:  # a restart: sensors and batteries still come in, and that is not a fault
            if any(k in ("oranje", "rood") for _i, k in nieuw):
                return None
        n, lijst = CT.voor_ems(rijen, D.sinds(oud, nieuw, nu))
        return n, {"onderdelen": lijst}

    def _rapport(self, nu: str) -> tuple[str, dict[str, Any]]:
        lopend = [(e, m) for e in self.batterijen() if (m := getattr(e, "runtime_data", None)) is not None]
        delen = RAP.voor_ems([(str(e.data[CONF_BATTERY_ID]), m.export("full"), m.temperature_days()) for e, m in lopend], _iso)
        return nu, {"versie": str(self.hass.data.get(f"{DOMAIN}_version") or (lopend[0][1].app_version if lopend else "")) or None, "delen": delen}


class _Weg(ExtraStoredData):
    """The dismissed messages, stored with the sensor over a restart."""

    def __init__(self, weg: dict[str, str | None]) -> None:
        self.weg = weg

    def as_dict(self) -> dict[str, Any]:
        return {"weg": dict(self.weg)}


class AppSensor(SensorEntity):
    """A shared value of the whole app, or its health. On the device of the switch "Connect to EMS": it is not of one battery."""

    _attr_should_poll = False
    _attr_has_entity_name = True
    _unrecorded_attributes = D.LIJSTEN

    def __init__(self, deler: AppDeler, key: str, health: bool) -> None:
        self._d, self.key, self.health = deler, key, health
        self._attr_unique_id, self.entity_id = D.unique_id(key, health), D.entity_id(key, health)
        self._attr_translation_key = {"meldingen": "ems_messages", "controle": "ems_check", "rapport": "ems_report"}[key] + ("_health" if health else "")
        self._attr_device_info = DeviceInfo(identifiers={(DOMAIN, "ems")}, name="Battery Capacity Pro", manufacturer="Battery Capacity Pro", model="EMS connection")

    @property
    def _u(self) -> D.AppEenheid:
        return self._d.eenheden[self.key]

    @property
    def available(self) -> bool:
        return self.health or self._u.beschikbaar

    @property
    def native_value(self) -> Any:
        return self._u.status if self.health else self._u.waarde

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        nu = dt_util.now().isoformat()
        uit = self._u.gezondheid(nu) if self.health else self._u.uitkomst(self._attr_unique_id, str(self.hass.data.get(f"{DOMAIN}_version") or "?"), [], nu)
        uit.pop("state", None)
        return uit

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._d.klaar(self)

    async def async_will_remove_from_hass(self) -> None:
        if self._d.ents.get((self.key, self.health)) is self:
            del self._d.ents[(self.key, self.health)]


class MeldingSensor(RestoreEntity, AppSensor):
    """The open messages keep their stored value over a restart: since when they are open and what was dismissed. The check and the report do not: they are made again at once, and are too large to store."""

    @property
    def extra_restore_state_data(self) -> ExtraStoredData | None:
        return None if self.health else _Weg(self._d.weg)

    async def async_added_to_hass(self) -> None:
        last, u = await self.async_get_last_state(), self._u
        if last is not None and not u.ooit:
            a = dict(last.attributes)
            if self.health:
                if (s := a.get("laatste_succes")) and s != "onbekend" and u.succes in (None, "onbekend"):
                    u.succes = s
            elif last.state not in ("unknown", "unavailable"):
                lijst = [x for x in a.get("meldingen") or [] if isinstance(x, dict)]
                u.herstel({"waarde": len(lijst), "extra": {"meldingen": lijst}, "laatst_berekend": a.get("laatst_berekend"), "bron_tot": a.get("bron_tot"), "succes": u.succes}, dt_util.now().isoformat())
                self._d.hersteld = {str(x.get("id")) for x in lijst}
        if not self.health and not self._d.weg and (x := await self.async_get_last_extra_data()) is not None:
            self._d.weg = {str(k): v for k, v in (x.as_dict().get("weg") or {}).items()}
        await super().async_added_to_hass()
