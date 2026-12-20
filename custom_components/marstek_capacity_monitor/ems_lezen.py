"""Reading the shared values of another app (3.1.0): the battery profile and the cell temperature. Only when "Connect to the EMS" is on.

Follows "Koppelstandaard SatScan apps v1.0", sections 2a and 5:

* a shared value is found by its attribute ``ems_naam``, never by the name of the sensor;
* a battery is recognised by ``apparaat_id`` (its device in Home Assistant), never by the short name at the end of ``ems_naam``: two apps do not choose the same one;
* a value counts only when ``contract_versie`` is "1.1", ``kwaliteit`` is ``actueel`` and the state is valid. Otherwise the monitor does what it does without the connection;
* a battery without a device (``geen``) is never connected, and two shared values for the same device are not used: it is not clear which one is right.

The first part has no Home Assistant in it; the second part reads the states. With the setting off every function gives "nothing" without looking."""
from __future__ import annotations

import re
from dataclasses import dataclass, field, replace
from typing import Any, Callable, Iterable

try:  # package import (Home Assistant) or flat import (offline tests)
    from . import ems_koppeling as EK
    from .const import (
        CONF_CYCLE_EOL, CONF_CYCLE_LIFE, CONF_NOMINAL_KWH, CONF_POWER_CHARGE_ENTITY, CONF_POWER_DISCHARGE_ENTITY, CONF_POWER_ENTITY, CONF_RESERVE_KWH,
        CONF_SOC_ENTITY, CONF_WARRANTY_YEARS, PROFILE_OF_MODEL,
    )
except ImportError:  # pragma: no cover
    import ems_koppeling as EK  # type: ignore[no-redef]
    from const import (  # type: ignore[no-redef]
        CONF_CYCLE_EOL, CONF_CYCLE_LIFE, CONF_NOMINAL_KWH, CONF_POWER_CHARGE_ENTITY, CONF_POWER_DISCHARGE_ENTITY, CONF_POWER_ENTITY, CONF_RESERVE_KWH,
        CONF_SOC_ENTITY, CONF_WARRANTY_YEARS, PROFILE_OF_MODEL,
    )

PROFIEL = "ems.batterij.profiel_"
CELTEMPERATUUR = "ems.batterij.celtemperatuur_"
SIDES = {"dc": True, "onbekend": None, "alleen_ac": False, "geen": False}  # (the words of the battery profiles)
SPECS = (CONF_NOMINAL_KWH, CONF_RESERVE_KWH, CONF_WARRANTY_YEARS, CONF_CYCLE_LIFE, CONF_CYCLE_EOL)
WARRANTY = {"years": CONF_WARRANTY_YEARS, "cycles": CONF_CYCLE_LIFE, "eol_pct": CONF_CYCLE_EOL}  # ``garantie``: the words of the battery profiles
LEGACY = "marstek"  # this brand has its own steps in the add form
VIA_EMS, EIGEN = "ems", "eigen"  # where a temperature came from
CEL, BATTERIJ = "cel", "batterij"  # ``soort_temperatuur``
# What became of a value of another app, for the explanation of the dot: used / there, but the own choice goes first / there, but from another sensor than the own
# one / not current / there twice / the battery has no device in Home Assistant / not there. None of these is a fault: the monitor then uses what it has itself.
GELEZEN, EIGEN_KEUZE, ANDERE_SENSOR, NIET_ACTUEEL, DUBBEL, GEEN_APPARAAT, ONTBREEKT = (
    "gelezen", "eigen_keuze", "andere_sensor", "niet_actueel", "dubbel", "geen_apparaat", "ontbreekt")

Item = tuple[str, Any, dict[str, Any]]  # entity id, state, attributes


# ---------------------------------------------------------------- without Home Assistant
def known(text: Any) -> bool:
    """A filled-in text: not empty, not ``geen`` or ``onbekend``."""
    return isinstance(text, str) and EK.valid(text) and text not in (EK.GEEN, EK.ONBEKEND)


def usable(state: Any, attrs: dict[str, Any]) -> bool:
    """May this shared value be used (section 5)? The health sensor has the same ``ems_naam`` but no ``kwaliteit``, so it never counts."""
    return (EK.valid(state) and attrs.get("contract_versie") == EK.contract.CONTRACT_VERSIE and attrs.get("kwaliteit") == "actueel"
            and attrs.get("eigenaar") != EK.EIGENAAR)


def by_device(items: Iterable[Item], prefix: str) -> dict[str, Item]:
    """device -> the shared value ``prefix`` of the battery on it. A device with more than one is left out."""
    out: dict[str, Item] = {}
    double: set[str] = set()
    for eid, state, attrs in items:
        if not str(attrs.get("ems_naam") or "").startswith(prefix) or not usable(state, attrs):
            continue
        device = attrs.get("apparaat_id")
        if not known(device):
            continue
        if device in out:
            double.add(device)
        out[device] = (eid, state, attrs)
    return {d: i for d, i in out.items() if d not in double}


def presence(items: Iterable[Item], prefix: str, device: str | None) -> str | None:
    """Why there is no usable value ``prefix`` for the battery on this device; None = there is one."""
    if not device:
        return GEEN_APPARAAT
    here = [(s, a) for _e, s, a in items if str(a.get("ems_naam") or "").startswith(prefix) and a.get("apparaat_id") == device
            and "kwaliteit" in a and a.get("eigenaar") != EK.EIGENAAR]  # (the health sensor has no ``kwaliteit``)
    good = sum(usable(s, a) for s, a in here)
    return None if good == 1 else DUBBEL if good else NIET_ACTUEEL if here else ONTBREEKT


def _number(value: Any) -> float | None:
    v = None if isinstance(value, bool) else EK.to_float(value)
    return v if v is not None and 0 < v < 1e6 else None


def _sensor(value: Any) -> str:
    return value if isinstance(value, str) and value.startswith("sensor.") else ""


def specs_of(attrs: dict[str, Any]) -> dict[str, float]:
    """The numbers that the other app knows, as settings of a battery. What it does not know is left out."""
    out: dict[str, float] = {}
    nominal, usable_kwh = _number(attrs.get("nominale_capaciteit")), _number(attrs.get("bruikbare_capaciteit"))
    if nominal is not None:
        out[CONF_NOMINAL_KWH] = round(nominal, 3)
        if usable_kwh is not None and usable_kwh <= nominal:
            out[CONF_RESERVE_KWH] = round(nominal - usable_kwh, 3)
    warranty = attrs.get("garantie")
    for word, key in WARRANTY.items() if isinstance(warranty, dict) else ():
        value = _number(warranty.get(word))
        if value is not None:
            out[key] = value
    return out


def merge_specs(profile: dict[str, float], shared: dict[str, float]) -> dict[str, float]:
    """The numbers of the profile with those of the other app over them. A reserve belongs to its own capacity: it does not go along with another one."""
    out = {**profile, **shared}
    if CONF_RESERVE_KWH not in shared and CONF_NOMINAL_KWH in shared and shared[CONF_NOMINAL_KWH] != profile.get(CONF_NOMINAL_KWH):
        out.pop(CONF_RESERVE_KWH, None)
    return out


@dataclass(frozen=True)
class SharedBattery:
    """A battery that the other app knows. ``dc``: True = the battery side can be measured, None = not known (ask), False = it can not (never offered)."""

    source: str  # the sensor it was read from
    device: str
    name: str
    soc_entity: str
    power_entity: str
    power_discharge: str
    temp_max: str
    temp_min: str
    profile_id: str
    brand: str
    model: str
    dc: bool | None
    specs: dict[str, float] = field(default_factory=dict)
    variant: str | None = None

    @property
    def legacy(self) -> bool:
        return (self.profile_id.split(".")[0] if self.profile_id else self.brand.lower()) == LEGACY

    @property
    def legacy_model(self) -> str | None:
        """The model in the list of the add form, when the version is known too."""
        return next((m for m, pv in PROFILE_OF_MODEL.items() if pv == (self.profile_id, self.variant)), None)

    @property
    def label(self) -> str:
        return " ".join(x for x in (self.brand, self.model) if x)


def battery_of(item: Item) -> SharedBattery | None:
    """The battery of one profile sensor, or None when it does not say enough (then the own search works as always)."""
    eid, _state, a = item
    roles = a.get("rollen")
    if a.get("meetbaar") not in SIDES or not isinstance(roles, dict):
        return None
    side = SIDES[a["meetbaar"]]
    role = {k: _sensor(roles.get(k)) for k in ("soc", "power_dc", "power_dc_charge", "power_dc_discharge", "cell_temperature_max", "cell_temperature_min")}
    power, second = role["power_dc"], ""
    if not power and role["power_dc_charge"] and role["power_dc_discharge"]:
        power, second = role["power_dc_charge"], role["power_dc_discharge"]
    if side is not False and (not role["soc"] or not power or len({role["soc"], power, second}) < 3):
        return None
    words = {k: str(a[k]) if known(a.get(k)) else "" for k in ("profiel", "merk", "model")}
    return SharedBattery(eid, a["apparaat_id"], " ".join(x for x in (words["merk"], words["model"]) if x) or role["soc"], role["soc"], power, second,
                         role["cell_temperature_max"], role["cell_temperature_min"], words["profiel"], words["merk"], words["model"], side, specs_of(a))


def variant_of(profile: dict[str, Any], device_text: str, specs: dict[str, float]) -> str | None:
    """Which version of the model it is: by the text of the device, otherwise the only version with this capacity, otherwise not known (the user chooses)."""
    text = re.sub(r"\s+", "_", device_text.lower())
    hit = next((v["id"] for v in profile["variants"] if v.get("match") and re.search(v["match"], text)), None)
    if hit:
        return hit
    if len(profile["variants"]) == 1:
        return profile["variants"][0]["id"]
    same = [v["id"] for v in profile["variants"] if v["capacity"]["nominal_kwh"] is not None and v["capacity"]["nominal_kwh"] == specs.get(CONF_NOMINAL_KWH)]
    return same[0] if len(same) == 1 else None


def temperature_of(item: Item, own_max: str, profile: Item | None = None) -> dict[str, Any] | None:
    """The shared temperature ``{"entity", "hoogste", "laagste", "soort"}``, only when it comes from the sensor that the monitor itself would read (``own_max``)."""
    eid, state, a = item
    sources = {b.get("id") for b in a.get("bronnen") or () if isinstance(b, dict)} if isinstance(a.get("bronnen"), (list, tuple)) else set()
    roles = profile[2].get("rollen") if profile else None
    highest = _sensor(roles.get("cell_temperature_max")) if isinstance(roles, dict) else ""
    if not own_max or own_max not in sources or (highest and highest != own_max):
        return None
    hi, lo = EK.to_float(state), EK.to_float(a.get("laagste_celtemperatuur"))
    if hi is None or not -40 <= hi <= 100:
        return None
    if lo is not None and not -40 <= lo <= hi:
        lo = None
    return {"entity": eid, "hoogste": hi, "laagste": lo, "soort": BATTERIJ if a.get("soort_temperatuur") == BATTERIJ else CEL}


# ---------------------------------------------------------------- with Home Assistant
def is_on(hass: Any) -> bool:
    hub = (getattr(hass, "data", None) or {}).get(EK.HUB_KEY)
    return hub is not None and hub.aan is True


def device_of(hass: Any, entity_id: str | None) -> str | None:
    from homeassistant.helpers import entity_registry as er

    entry = er.async_get(hass).async_get(entity_id) if entity_id else None
    return entry.device_id if entry else None


def _items(hass: Any) -> list[Item]:
    return [(s.entity_id, s.state, s.attributes) for s in hass.states.async_all("sensor") if s.attributes.get("ems_naam")]


@dataclass(frozen=True)
class Found:
    """``offered``: the batteries of the other app that can be added here. The own search leaves out everything that the other app knows (``covers``):
    a battery is offered once, and one that can not be measured on the battery side not at all."""

    offered: list[SharedBattery] = field(default_factory=list)
    devices: frozenset[str] = frozenset()
    socs: frozenset[str] = frozenset()
    device: Callable[[str], str | None] = lambda _e: None

    def covers(self, soc_entity: str) -> bool:
        return bool(self.devices or self.socs) and (soc_entity in self.socs or self.device(soc_entity) in self.devices)


def find_shared(hass: Any, entries: Iterable[Any], catalog: Any) -> Found:
    """The batteries that the other app knows and that are not measured here yet (off: nothing, and nothing is read)."""
    if not is_on(hass):
        return Found()
    keys = (CONF_SOC_ENTITY, CONF_POWER_ENTITY, CONF_POWER_CHARGE_ENTITY, CONF_POWER_DISCHARGE_ENTITY)
    measured = {e.data.get(k) for e in entries for k in keys} - {None, ""}
    measured_devices = {device_of(hass, e) for e in measured} - {None}
    offered: list[SharedBattery] = []
    devices: set[str] = set()
    socs: set[str] = set()
    for item in by_device(_items(hass), PROFIEL).values():
        bat = battery_of(item)
        if bat is None:
            continue
        profile = catalog.profiles.get(bat.profile_id)
        if profile is not None and not catalog.can_be_measured(profile):
            bat = replace(bat, dc=False)
        if bat.dc is not False and any(hass.states.get(e) is None for e in (bat.soc_entity, bat.power_entity, bat.power_discharge) if e):
            continue  # a sensor of it is not there (yet): the own search works as always
        devices.add(bat.device)
        if bat.soc_entity:
            socs.add(bat.soc_entity)
        if bat.dc is False or bat.device in measured_devices or {bat.soc_entity, bat.power_entity, bat.power_discharge} & measured:
            continue
        name, text = _device_text(hass, bat.device)
        offered.append(replace(bat, name=name or bat.name, variant=variant_of(profile, text, bat.specs) if profile else None))
    return Found(sorted(offered, key=lambda b: (b.name.lower(), b.soc_entity)), frozenset(devices), frozenset(socs), lambda e: device_of(hass, e))


def _device_text(hass: Any, device_id: str) -> tuple[str, str]:
    from homeassistant.helpers import device_registry as dr

    dev = dr.async_get(hass).async_get(device_id)
    if dev is None:
        return "", ""
    return str(dev.name_by_user or dev.name or ""), " ".join(str(x) for x in (dev.name_by_user, dev.name, dev.model, dev.manufacturer) if x)


def shared_profile(hass: Any, device: str | None) -> tuple[str, str] | None:
    """(the sensor, the profile id) that the other app gives for the battery on this device."""
    item = by_device(_items(hass), PROFIEL).get(device) if device and is_on(hass) else None
    return (item[0], item[2]["profiel"]) if item and known(item[2].get("profiel")) else None


def shared_temperature(hass: Any, device: str | None, own_max: str | None) -> dict[str, Any] | None:
    """The cell temperature of the other app for the battery on this device (see ``temperature_of``)."""
    if not device or not own_max or not is_on(hass):
        return None
    items = _items(hass)
    item = by_device(items, CELTEMPERATUUR).get(device)
    return temperature_of(item, own_max, by_device(items, PROFIEL).get(device)) if item else None


def read_status(hass: Any, soc_entity: str, profile_used: bool, temp_max: str | None) -> dict[str, str]:
    """What became of the values of another app for one battery (see ``GELEZEN`` and the rest). The temperature only when the battery has a temperature sensor."""
    items, device = _items(hass), device_of(hass, soc_entity)
    out = {"profiel": presence(items, PROFIEL, device) or (GELEZEN if profile_used else EIGEN_KEUZE)}
    if temp_max:
        out["celtemperatuur"] = presence(items, CELTEMPERATUUR, device) or (GELEZEN if shared_temperature(hass, device, temp_max) else ANDERE_SENSOR)
    return out
