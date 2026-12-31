"""EMS connection of Battery Capacity Pro (2.0.0): the Home Assistant side.

The calculations and the contract are in ``ems_koppeling`` (no Home Assistant imports). Here:

* ``EmsHub``    : the one setting for the whole installation (``aan``, ``gevraagd``), kept in its own file in .storage. It looks for another app that shares data
                  and asks once under Repairs: "Shall I connect to EMS?". The answer can be changed later under Configure -> EMS.
* ``EmsRunner`` : per battery, only when the setting is on: the two shared values and their health: at once when there is news, otherwise once every 12 hours.
* the sensors   : ``sensor.marstek_<battery>_ems_capaciteit`` / ``_ems_cycli`` and their ``_health`` (no unit, device_class or state_class on the value).

Off (the default) = no extra sensors (they are also removed from the registry) and the monitor works exactly as in 1.1.0. The monitor only reads its own results and
its own source sensors here; it never changes anything in another app.
"""
from __future__ import annotations

import logging
import time
from datetime import timedelta
from typing import Any

from homeassistant.components.sensor import SensorEntity
from homeassistant.const import EVENT_HOMEASSISTANT_STOP
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import issue_registry as ir
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.event import async_call_later, async_track_time_interval
from homeassistant.helpers.restore_state import RestoreEntity
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from . import ems_koppeling as EK
from . import ems_lezen as EL
from .calc import full_discharges
from .const import CONF_BATTERY_ID, DOMAIN, EXTRAS_RECHECK_S, PROFILE_OF_MODEL

_LOGGER = logging.getLogger(__name__)

HUB_KEY = EK.HUB_KEY
ISSUE_ID = "ems_aansluiten"
FIRST_CHECK_S = 90  # the first search, after the other apps have had time to start

FOUND_TEXT = {
    "nl": {"nothing": "Er is nog geen andere SatScan-app of gedeeld gegeven gevonden.",
           "found": "Gevonden: {apps}{sep}{names} gedeelde gegevens van andere apps.", "none_apps": "geen app"},
    "de": {"nothing": "Es wurde noch keine andere SatScan-App und keine geteilte Angabe gefunden.",
           "found": "Gefunden: {apps}{sep}{names} geteilte Angaben anderer Apps.", "none_apps": "keine App"},
    "en": {"nothing": "No other SatScan app or shared data has been found yet.",
           "found": "Found: {apps}{sep}{names} shared values of other apps.", "none_apps": "no app"},
}


def describe(language: str | None, found: dict[str, Any]) -> str:
    t = FOUND_TEXT.get((language or "en")[:2], FOUND_TEXT["en"])
    if not found.get("gevonden"):
        return t["nothing"]
    apps = ", ".join(found.get("apps") or []) or t["none_apps"]
    return t["found"].format(apps=apps, sep="; ", names=found.get("ems_namen", 0))


def iso(ts: float | None) -> str:
    """Epoch -> ISO text with the time zone of Home Assistant (``onbekend`` without a time)."""
    return dt_util.as_local(dt_util.utc_from_timestamp(ts)).isoformat() if ts else "onbekend"


# ---------------------------------------------------------------- the setting for the whole installation
class EmsHub:
    def __init__(self, hass: HomeAssistant) -> None:
        self.hass = hass
        self.aan = False
        self.gevraagd = False
        self.gevonden: dict[str, Any] = {"gevonden": False, "apps": [], "ems_namen": 0}
        self._store: Store = Store(hass, 1, f"{DOMAIN}.ems")
        self._listeners: list[Any] = []
        self.runners: dict[str, Any] = {}  # battery id -> its runner, only while the setting is on
        self._gelezen: dict[str, dict[str, str]] = {}
        self._klokken: list[Any] = []
        self.deler: Any = None  # what the whole app shares (see ``ems_app``)

    async def async_load(self) -> None:
        data = await self._store.async_load() or {}
        self.aan, self.gevraagd = bool(data.get("aan")), bool(data.get("gevraagd"))

    async def async_set(self, aan: bool | None = None, gevraagd: bool | None = None) -> None:
        """Change the setting. The batteries are reloaded when ``aan`` changes: the sensors come or go with it."""
        changed = aan is not None and bool(aan) != self.aan
        if aan is not None:
            self.aan = bool(aan)
        if gevraagd is not None:
            self.gevraagd = bool(gevraagd)
        await self._store.async_save({"aan": self.aan, "gevraagd": self.gevraagd})
        self.check()
        if changed:
            for entry in self.hass.config_entries.async_entries(DOMAIN):
                self.hass.config_entries.async_schedule_reload(entry.entry_id)

    @callback
    def add_listener(self, cb: Any) -> Any:
        """The switch (and so the card) wants to know when what the hub found changes. Returns the function that removes the listener."""
        self._listeners.append(cb)
        return lambda: self._listeners.remove(cb) if cb in self._listeners else None

    @callback
    def gelezen(self) -> dict[str, dict[str, str]]:
        """What is read from other apps, per battery (3.1.0), for the explanation of the dot. Off: nothing."""
        return {bid: r.read_status() for bid, r in self.runners.items()} if self.aan else {}

    @callback
    def read_changed(self) -> None:
        """Tell the switch (and so the card) only when something changed."""
        now = self.gelezen()
        if now != self._gelezen:
            self._gelezen = now
            for cb in list(self._listeners):
                cb()

    @callback
    def scan(self) -> dict[str, Any]:
        """Another SatScan app installed, or a sensor with the attribute ``ems_naam`` (not our own)."""
        domains = [d for d in EK.APPS if self.hass.config_entries.async_entries(d)]
        items = [(s.entity_id, dict(s.attributes)) for s in self.hass.states.async_all("sensor") if s.attributes.get("ems_naam")]
        self.gevonden = EK.scan(domains, items)
        return self.gevonden

    @callback
    def check(self, _now: Any = None) -> None:
        """Look (also when the setting is off). Found, still off and not asked yet: ask once under Repairs. Otherwise the question goes away."""
        before = dict(self.gevonden)
        found = self.scan()
        if found != before:
            for cb in list(self._listeners):
                cb()
        self.read_changed()
        if found["gevonden"] and not self.aan and not self.gevraagd:
            ir.async_create_issue(self.hass, DOMAIN, ISSUE_ID, is_fixable=True, is_persistent=False, severity=ir.IssueSeverity.WARNING,
                                  translation_key=ISSUE_ID, translation_placeholders={"found": describe(self.hass.config.language, found)})
        else:
            ir.async_delete_issue(self.hass, DOMAIN, ISSUE_ID)

    @callback
    def start(self) -> None:
        self._klokken = [async_track_time_interval(self.hass, self.check, timedelta(seconds=EXTRAS_RECHECK_S)),
                         async_call_later(self.hass, FIRST_CHECK_S, self.check)]
        self.hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STOP, self.stop)

    @callback
    def stop(self, _event: Any = None) -> None:
        """Home Assistant stops: no clock of ours keeps running."""
        while self._klokken:
            self._klokken.pop()()


async def async_setup_hub(hass: HomeAssistant) -> EmsHub:
    hub = EmsHub(hass)
    await hub.async_load()
    hass.data[HUB_KEY] = hub
    hub.start()
    return hub


def get_hub(hass: HomeAssistant) -> EmsHub | None:
    return hass.data.get(HUB_KEY)


def owner_id(entries: Any) -> str | None:
    """The battery that carries the switch: the lowest entry id of the real batteries (not the demo). Entry ids grow over time, so a battery added later never takes it over."""
    ids = sorted(e.entry_id for e in entries if e.data.get(CONF_BATTERY_ID) != "demo")
    return ids[0] if ids else None


@callback
def async_after_remove(hass: HomeAssistant, removed: Any) -> None:
    """A battery was removed. Was it the one with the switch? Then the next battery is reloaded so that the switch comes back there."""
    entries = list(hass.config_entries.async_entries(DOMAIN))
    if owner_id(entries) != removed.entry_id:
        return
    new = owner_id([e for e in entries if e.entry_id != removed.entry_id])
    if new:
        hass.config_entries.async_schedule_reload(new)


# ---------------------------------------------------------------- per battery
@callback
def drop_entities(hass: HomeAssistant, entry: Any) -> None:
    """Setting off: the shared sensors of this battery leave the registry (no orphans)."""
    reg = er.async_get(hass)
    for uid in EK.all_unique_ids(entry.data[CONF_BATTERY_ID]):
        eid = reg.async_get_entity_id("sensor", DOMAIN, uid)
        if eid:
            reg.async_remove(eid)


class EmsRunner:
    """The two shared values of one battery. Writes at once when there is news, and otherwise 12 hours after the last time. Another time alone is no news;
    the cycles go along with the capacity. The monitor calculates every hour and at every change: that is when the runner looks."""

    def __init__(self, hass: HomeAssistant, entry: Any, monitor: Any) -> None:
        self.hass, self.entry, self.monitor = hass, entry, monitor
        self.bid = str(entry.data[CONF_BATTERY_ID])
        self.units = {k: EK.Eenheid(k, self.bid) for k in EK.KEYS}
        self.ents: dict[tuple[str, bool], Any] = {}
        self._sig: dict[str, Any] = {}
        self.profile_source: str | None = None  # the sensor of another app that gave the battery profile
        self._gedeeld: str | None = None  # the content of the capacity as it was shared last
        self._klok: dict[str, Any] = {}  # per value: sends it again 12 hours after the last time
        self._t0 = time.monotonic()
        self._unsubs: list[Any] = []

    # -- life cycle
    @callback
    def start(self) -> None:
        if (hub := get_hub(self.hass)) is not None:
            hub.runners[self.bid] = self
        self._unsubs.append(async_dispatcher_connect(self.hass, self.monitor.signal, self._on_news))
        self._unsubs.append(async_dispatcher_connect(self.hass, self.monitor.status_signal, self._on_news))
        self._unsubs.append(async_call_later(self.hass, EK.GRACE_S + 5, self._on_news))  # after the grace: a source that is still missing now blocks

    @callback
    def stop(self) -> None:
        for u in self._unsubs:
            u()
        self._unsubs.clear()
        for stop in self._klok.values():
            stop()
        self._klok.clear()
        if (hub := get_hub(self.hass)) is not None and hub.runners.get(self.bid) is self:
            del hub.runners[self.bid]

    @callback
    def register(self, key: str, health: bool, entity: Any) -> None:
        """An entity is ready (its stored value is restored). When both of a value are there: the first calculation (initial run)."""
        self.ents[(key, health)] = entity
        if (key, not health) in self.ents:
            self.tick_key(key, forced=True)

    @callback
    def _on_news(self, *_a: Any) -> None:
        self.tick()

    @callback
    def _wek(self, key: str) -> None:
        """The 12 hours of this value start (again)."""
        if (stop := self._klok.pop(key, None)) is not None:
            stop()

        @callback
        def nu(_now: Any = None) -> None:
            self._klok.pop(key, None)
            self.tick_key(key, forced=True)
        self._klok[key] = async_call_later(self.hass, self.units[key].cadans[0], nu)

    # -- the sources and the calculation
    @property
    def soc(self) -> str:
        return self.monitor.soc_entity

    @property
    def power(self) -> str:
        return self.monitor.power_entity

    @property
    def counter(self) -> str | None:
        return self.monitor.cycle_counter or None

    def _get(self, eid: str) -> tuple[str | None, float | None]:
        s = self.hass.states.get(eid)
        if s is None:
            return None, None
        t = getattr(s, "last_reported", None) or s.last_updated
        return s.state, t.timestamp() if t else None

    def snapshot(self) -> dict[str, Any]:
        r = self.monitor.result or {}
        lm = r.get("last_measurement")
        return {"usable_kwh": r.get("usable_kwh"), "nominal_kwh": r.get("nominal_kwh"), "measured_kwh": r.get("measured_kwh"),
                "last_ts": lm.timestamp() if hasattr(lm, "timestamp") else None, "cycles": r.get("cycles"), "now_ts": time.time(),
                "measured_pct": r.get("measured_pct"), "warranty_end": r.get("warranty_end"), "today": dt_util.now().date(), "warranty_pct": self.warranty_pct(),
                "red_pct": r.get("red_pct"), "metingen": EK.metingen(self.metingen(), iso)}

    def metingen(self) -> list[dict[str, Any]]:
        spec = getattr(self.monitor, "spec", None)
        return full_discharges(self.monitor.records, spec.nominal_kwh, spec.usable_kwh) if spec is not None else []

    def warranty_pct(self) -> float | None:
        """The percentage of the warranty terms of this battery; None when they name none, and for a Marstek (its terms promise no percentage)."""
        profile = getattr(self.monitor, "profile", None)
        if not profile:
            return None
        from .profiles import warranty_limit  # noqa: PLC0415
        from .profiles_update import get_catalog  # noqa: PLC0415

        found = get_catalog(self.hass).variant(*profile)
        return warranty_limit(found[1]) if found else None

    def identity(self) -> dict[str, str]:
        """Which battery this is (section 2a): its device in Home Assistant and its battery profile. The profile of another app is used only when the monitor
        does not know it itself."""
        device = EL.device_of(self.hass, self.soc)
        profile = getattr(self.monitor, "profile", None) or PROFILE_OF_MODEL.get(getattr(self.monitor, "model", None) or "")
        shared = None if profile else EL.shared_profile(self.hass, device)
        self.profile_source = shared[0] if shared else None
        return {"apparaat_id": device or EK.GEEN, "profiel": profile[0] if profile else shared[1] if shared else EK.ONBEKEND}

    def bronnen(self, key: str) -> list[dict[str, Any]]:
        """The own sensors, and what is read from another app for this battery now: never required (section 5)."""
        shared = [self.profile_source] + ([getattr(self.monitor, "temp_shared", None)] if key == "capaciteit" else [])
        return EK.bronnen_lijst(key, self.soc, self.power, self.counter) + EK.contract.bronnen([(e, "canoniek", False) for e in shared if e])

    def read_status(self) -> dict[str, str]:
        """What became of the battery profile and the cell temperature of another app for this battery."""
        return EL.read_status(self.hass, self.soc, self.profile_source is not None, getattr(self.monitor, "temp_max_entity", None))

    @callback
    def tick(self, forced: bool = False) -> None:
        for key in EK.KEYS:
            if (key, False) in self.ents and (key, True) in self.ents:
                self.tick_key(key, forced)
        if (hub := get_hub(self.hass)) is not None:
            hub.read_changed()

    @callback
    def tick_key(self, key: str, forced: bool = False) -> None:
        u = self.units[key]
        nu = dt_util.now().isoformat()
        start = time.monotonic()
        try:
            u.identiteit = self.identity()
            weg, tijden = EK.bronnen_controle(key, self.soc, self.power, self.counter, self._get)
            if weg:
                if time.monotonic() - self._t0 < EK.GRACE_S:
                    return  # just started: the sources may still come; the stored value stays (herstel, overgeslagen)
                u.blokkeer("bron ontbreekt: " + ", ".join(weg), nu)
            else:
                res = EK.bereken(key, self.snapshot(), iso)
                if res is None:
                    u.blokkeer("nog geen berekening van de monitor", nu)
                else:
                    u.update(res["state"], res["extra"], iso(max(tijden)) if tijden else "onbekend", nu, time.monotonic() - start)
        except Exception as err:  # noqa: BLE001 - a fault in this calculation must never stop the monitor
            _LOGGER.exception("EMS value %s of %s failed", key, self.bid)
            u.faal(f"fout in de berekening: {err}", nu)
        self._publish(key, forced)

    def _publish(self, key: str, forced: bool) -> None:
        u, inhoud = self.units[key], self.units["capaciteit"].inhoud
        sig = (u.kwaliteit, u.status, u.fout, repr(sorted(u.identiteit.items())), repr(self.bronnen(key)), inhoud if key == "capaciteit" else "")
        if not forced and sig == self._sig.get(key):
            return
        self._sig[key] = sig
        for health in (False, True):
            ent = self.ents.get((key, health))
            if ent is not None and ent.hass is not None:
                ent.async_write_ha_state()
        self._wek(key)
        if key == "capaciteit":
            nieuw, self._gedeeld = self._gedeeld not in (None, inhoud), inhoud
            if nieuw and ("cycli", False) in self.ents and ("cycli", True) in self.ents:
                self.tick_key("cycli", forced=True)


# ---------------------------------------------------------------- the sensors
class _EmsBase(RestoreEntity, SensorEntity):
    _attr_should_poll = False
    _attr_has_entity_name = True

    def __init__(self, runner: EmsRunner, key: str, health: bool) -> None:
        self._r, self._key, self._health = runner, key, health
        self._unit = runner.units[key]
        entry = runner.entry
        self._attr_unique_id = EK.unique_id(runner.bid, key, health)
        self.entity_id = EK.entity_id(runner.bid, key, health)
        self._attr_translation_key = ("ems_capacity" if key == "capaciteit" else "ems_cycles") + ("_health" if health else "")
        self._attr_device_info = DeviceInfo(identifiers={(DOMAIN, entry.entry_id)}, name=entry.title, manufacturer="Battery Capacity Pro", model="DC capacity")

    def _version(self) -> str:
        return str(getattr(self._r.monitor, "app_version", "?"))


class EmsValueSensor(_EmsBase):
    """The shared value: no unit, device_class, state_class or display precision (the value is rounded to what the contract asks)."""

    _unrecorded_attributes = frozenset({"metingen"})  # a list is only needed live: it stays out of the database

    def __init__(self, runner: EmsRunner, key: str) -> None:
        super().__init__(runner, key, False)

    @property
    def available(self) -> bool:
        return self._unit.beschikbaar  # never a valid value yet -> unavailable (never None)

    @property
    def native_value(self) -> Any:
        return self._unit.waarde if self._unit.beschikbaar else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        out = self._unit.uitkomst(self._attr_unique_id, self._version(), self._r.bronnen(self._key), dt_util.now().isoformat())
        out.pop("state", None)
        return out

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        last = await self.async_get_last_state()
        waarde = EK.to_float(last.state) if last is not None else None
        if waarde is not None:
            a = dict(last.attributes)
            extra = {k: a[k] for k in EK.DEFS[self._key]["uit"] if k in a and k not in ("ems_naam", "eenheid")}
            self._unit.herstel({"waarde": waarde, "extra": extra, "laatst_berekend": a.get("laatst_berekend"), "bron_tot": a.get("bron_tot"), "succes": self._unit.succes},
                               dt_util.now().isoformat())
        self._r.register(self._key, False, self)


class EmsHealthSensor(_EmsBase):
    """The health of one shared value."""

    def __init__(self, runner: EmsRunner, key: str) -> None:
        super().__init__(runner, key, True)

    @property
    def native_value(self) -> str:
        return self._unit.status

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        out = self._unit.gezondheid(dt_util.now().isoformat())
        out.pop("state", None)
        return out

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        last = await self.async_get_last_state()
        if last is not None and self._unit.succes in (None, "onbekend"):
            s = last.attributes.get("laatste_succes")
            if s and s != "onbekend":
                self._unit.succes = s
        self._r.register(self._key, True, self)


@callback
def async_setup_ems(hass: HomeAssistant, entry: Any, monitor: Any, async_add_entities: Any) -> EmsRunner | None:
    """Called by the sensor platform. Off, no hub, or the demo battery (made-up data is never shared): the shared sensors are not there (and are removed from the registry)."""
    hub = get_hub(hass)
    if hub is None or not hub.aan or entry.data.get(CONF_BATTERY_ID) == "demo":
        drop_entities(hass, entry)
        if hub is not None and not hub.aan and hub.deler is not None:
            hub.deler.ruim_op()
        return None
    runner = EmsRunner(hass, entry, monitor)
    async_add_entities([cls(runner, k) for k in EK.KEYS for cls in (EmsValueSensor, EmsHealthSensor)])
    runner.start()
    entry.async_on_unload(runner.stop)
    if hub.deler is not None:
        hub.deler.erbij(entry, monitor, async_add_entities)
    return runner
