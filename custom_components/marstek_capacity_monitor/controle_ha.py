"""Check my installation: the facts out of Home Assistant. What they mean, and every word, is in ``controle``. Only reading."""
from __future__ import annotations

from typing import Any, Callable

from homeassistant.core import HomeAssistant
from homeassistant.helpers import issue_registry as ir

from . import controle as CT
from . import ems_koppeling as EK
from .app_instellingen import get_app
from .const import CONF_BATTERY_ID, CONF_CELL_MAX_ENTITY, CONF_CELL_MIN_ENTITY, CONF_MODEL, CONF_POWER_ENTITY, CONF_SOC_ENTITY, DOMAIN
from .indeling import LANGS

SCHAKELAAR = f"switch.{DOMAIN}_ems_aansluiten"
APP_NAMEN = {"hesc_v4": "EV-Control Pro", "batterijplan_pro": "Batterijplan Pro"}  # the official names; an unknown code is shown as it is
METEN, CELLEN = (CONF_SOC_ENTITY, CONF_POWER_ENTITY), (CONF_CELL_MIN_ENTITY, CONF_CELL_MAX_ENTITY)


def _geeft(hass: HomeAssistant, eid: str | None) -> bool:
    s = hass.states.get(eid) if eid else None
    return s is not None and s.state not in ("unknown", "unavailable", "")


def batterij(hass: HomeAssistant, entry: Any, zicht: Any) -> dict[str, Any]:
    """The facts of one battery. ``zicht``: the entry, or the entry with the changes that still wait to be stored."""
    from .indeling_ws import _model_tekst  # noqa: PLC0415 - the names of the models are read there
    from .settings_ws import _current  # noqa: PLC0415

    m, waarden = getattr(entry, "runtime_data", None), _current(zicht)
    sensoren = {**{k: entry.data.get(k) for k in METEN}, **{k: waarden.get(k) for k in CELLEN}}
    model = {lg: _model_tekst(hass, entry, waarden.get(CONF_MODEL), lg) for lg in LANGS}
    return {"id": entry.data.get(CONF_BATTERY_ID), "entry_id": entry.entry_id, "loopt": m is not None, "stand": (m.status or {}).get("state") if m is not None else None, "model": model if any(model.values()) else None,
            "sensoren": sensoren, "geeft": {k: _geeft(hass, e) for k, e in sensoren.items()}}


def open_meldingen(hass: HomeAssistant) -> list[Any]:
    """The reports of this app under Settings -> Repairs that are open and that nobody ignored."""
    return [i for i in ir.async_get(hass).issues.values() if i.domain == DOMAIN and i.active and i.dismissed_version is None]


def ems(hass: HomeAssistant, bats: list[dict[str, Any]], net_aan: bool = False) -> dict[str, Any]:
    """The state of the connection with the EMS, taken from the switch and the health of the shared values. ``net_aan``: just switched on, a shared value that is not there yet is still coming."""
    s = hass.states.get(SCHAKELAAR)
    kern = [hass.states.get(EK.entity_id(b["id"], k, True)) for b in bats if b["id"] != "demo" for k in EK.KEYS]
    return {"ems": s is not None and s.state == "on", "ems_mist": any(not net_aan if h is None else h.state not in CT.FIJN for h in kern), "apps": [APP_NAMEN.get(a, a) for a in (s.attributes.get("apps") if s is not None else None) or []]}


def onderdelen(hass: HomeAssistant, entries: list[Any], zicht: Callable[[Any], Any] = lambda e: e, gedeeld: Any = None, net_aan: bool = False) -> list[dict[str, Any]]:
    """Every part of the check. ``gedeeld``: the hub of the EMS, given when the check is worked out to be shared; the hub then says whether the connection is on, also when the switch itself does not exist yet."""
    bats = [batterij(hass, e, zicht(e)) for e in entries]
    app = {"telefoons": [t["naam"] for t in get_app(hass).lijst() if t["gekozen"]], **ems(hass, bats, net_aan)}
    if gedeeld is not None:
        app |= {"ems": gedeeld.aan, "apps": [APP_NAMEN.get(a, a) for a in gedeeld.gevonden.get("apps") or []]}
    return CT.delen(bats, [{"soort": i.translation_key, "id": i.issue_id} for i in open_meldingen(hass)], app)
