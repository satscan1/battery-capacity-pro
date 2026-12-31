"""What the window with the tiles asks and changes: every change goes in at once.

A change is checked straight away and answered straight away. What the measuring needs is gathered for a moment (``VERZAMEL_S``) and stored in one go, because storing it starts the measuring of that battery again; a value that
goes back to what it was starts nothing. Messages, side bar and everything for the whole app are stored without that. Undo is done here, not on the screen: it puts back exactly what the change replaced, and nothing when
somebody changed it since. Every command that shows or changes settings is for administrators; ``app`` only tells a screen how to draw itself.
"""
from __future__ import annotations

from collections import OrderedDict
import math
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import voluptuous as vol

from homeassistant.components import websocket_api
from homeassistant.const import EVENT_HOMEASSISTANT_STOP
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.event import async_call_later

from . import controle as CT
from . import indeling as IND
from .app_instellingen import get_app
from .const import (
    CONF_BATTERY_ID, CONF_CELL_MAX_ENTITY, CONF_CELL_MIN_ENTITY, CONF_CELL_SENSITIVITY, CONF_CYCLE_COUNTER, CONF_CYCLE_EOL, CONF_INITIAL_CYCLES, CONF_MODEL, CONF_NAME, CONF_NOMINAL_KWH, CONF_PACKS, CONF_POWER_ENTITY,
    CONF_POWER_SIGN, CONF_PROFILE, CONF_PROFILE_VARIANT, CONF_RED_OWN, CONF_RED_PCT, CONF_RESERVE_KWH, CONF_SIDEBAR, CONF_SOC_ENTITY, CONF_SOC_SENSITIVITY, CONF_TOLERANCE_PCT, DEFAULTS, DOMAIN, LIVE_OPTIONS, preset_for,
)
from .dashboard import sidebar_wanted
from .discovery import counter_kwh, find_cell_sensors, find_discharge_counter
from .extras import start_cycles
from .monitor import BACKUP_DIR
from .settings_ws import BOOLS, CELL_SENSORS, CHOICES, NUMBERS, SETTINGS, _current, _ignored_list, _sensor, _share_info, _texts, validate

KEY = f"{DOMAIN}_bewaren"
VERZAMEL_S = 2
ONGEDAAN_MAX = 30
WEG = object()  # the setting was not stored there: the battery used the value it was added with

T = IND.T
REDEN: dict[str, T] = {
    "getal": T("Vul een getal in van {van} tot {tot} {eenheid}.", "Enter a number from {van} to {tot} {eenheid}.", "Gib eine Zahl von {van} bis {tot} {eenheid} ein."),
    "not_a_date": T("Vul een geldige datum in.", "Enter a valid date.", "Gib ein gültiges Datum ein."),
    "sensor_not_found": T("Home Assistant kent deze sensor niet.", "Home Assistant does not know this sensor.", "Home Assistant kennt diesen Sensor nicht."),
    "same_cells": T("Kies voor de hoogste en de laagste cel twee verschillende sensoren.", "Choose two different sensors for the highest and the lowest cell.", "Wähle für die höchste und die niedrigste Zelle zwei verschiedene Sensoren."),
    "other_brand": T("Dit model komt uit het profiel van het merk en is hier niet te wijzigen.", "This model comes from the profile of the brand and cannot be changed here.", "Dieses Modell kommt aus dem Profil der Marke und lässt sich hier nicht ändern."),
    "no_auto": T("De app kan dit niet zelf invullen.", "The app cannot fill this in itself.", "Die App kann das nicht selbst ausfüllen."),
    "unknown": T("Deze keuze bestaat niet.", "This choice does not exist.", "Diese Auswahl gibt es nicht."),
    "gone": T("Deze batterij is er niet meer.", "This battery is no longer there.", "Diese Batterie gibt es nicht mehr."),
}


def _reden(code: str, key: str, lang: str) -> str:
    if code in ("not_a_number", "out_of_range") and key in NUMBERS:
        van, tot, _stap = NUMBERS[key]

        def getal(x: float) -> str:
            t = f"{x:,.2f}".rstrip("0").rstrip(".")
            return t if lang == "en" else t.replace(",", "_").replace(".", ",").replace("_", ".")
        return IND.in_taal(REDEN["getal"], lang).format(van=getal(van), tot=getal(tot), eenheid=IND.in_taal(IND.EENHEID[key], lang))
    if code == "same_entity":
        code = "same_cells"
    if code in REDEN:
        return IND.in_taal(REDEN[code], lang)
    return (_texts(lang).get("errors") or {}).get(code) or IND.in_taal(REDEN["unknown"], lang)


class Bewaren:
    """The changes that wait for a moment, and what can be undone."""

    def __init__(self, hass: HomeAssistant) -> None:
        self.hass = hass
        self.wacht: dict[str, dict[str, Any]] = {}  # entry id -> {setting: value or WEG}
        self._klok: dict[str, Any] = {}
        self._oud: OrderedDict[int, dict[str, Any]] = OrderedDict()
        self._nr = 0

    def opties(self, entry: Any) -> dict[str, Any]:
        """The stored options with what still waits."""
        uit = dict(entry.options)
        for k, v in self.wacht.get(entry.entry_id, {}).items():
            if v is WEG:
                uit.pop(k, None)
            else:
                uit[k] = v
        return uit

    def zicht(self, entry: Any) -> Any:
        """The battery as it will be in a moment; enough of a config entry for the functions that read the settings."""
        return SimpleNamespace(entry_id=entry.entry_id, title=entry.title, data=entry.data, options=self.opties(entry))

    @callback
    def zet(self, entry: Any, nieuw: dict[str, Any]) -> None:
        """Let changes wait. When nothing of the measuring is among them they are stored right away."""
        self.wacht.setdefault(entry.entry_id, {}).update(nieuw)
        if (klok := self._klok.pop(entry.entry_id, None)) is not None:
            klok()
        if all(k in LIVE_OPTIONS for k in self.wacht[entry.entry_id]):
            self.schrijf(entry.entry_id)
            return
        self._klok[entry.entry_id] = async_call_later(self.hass, VERZAMEL_S, callback(lambda _nu: self._klaar(entry.entry_id)))

    @callback
    def _klaar(self, entry_id: str) -> None:
        self._klok.pop(entry_id, None)
        self.schrijf(entry_id)

    @callback
    def schrijf(self, entry_id: str) -> None:
        """Store what waits for this battery now."""
        if (klok := self._klok.pop(entry_id, None)) is not None:
            klok()
        entry = self.hass.config_entries.async_get_entry(entry_id)
        if entry is not None and entry_id in self.wacht:
            opties = self.opties(entry)
            self.wacht.pop(entry_id)
            if opties != dict(entry.options):
                self.hass.config_entries.async_update_entry(entry, options=opties)
        self.wacht.pop(entry_id, None)

    @callback
    def alles(self, _event: Any = None) -> None:
        for entry_id in list(self.wacht):
            self.schrijf(entry_id)

    @callback
    def onthoud(self, oud: dict[str, Any]) -> int:
        self._nr += 1
        self._oud[self._nr] = oud
        while len(self._oud) > ONGEDAAN_MAX:
            self._oud.popitem(last=False)
        return self._nr

    @callback
    def terug(self, nr: int) -> bool:
        """Undo change ``nr``: only as a whole, and only when everything still is what that change made of it."""
        w = self._oud.pop(nr, None)
        if w is None:
            return False
        app, paren = get_app(self.hass), []
        for entry_id, (oud, nieuw) in w["batterijen"].items():
            entry = self.hass.config_entries.async_get_entry(entry_id)
            if entry is None or any(self.opties(entry).get(k, WEG) != v for k, v in nieuw.items()):
                return False
            paren.append((entry, oud))
        if any(app.waarde(k) != v for k, v in w["app"][1].items()):
            return False
        for entry, oud in paren:
            self.zet(entry, oud)
        if w["app"][0]:
            app.zet(w["app"][0])
        return True


def get_bewaren(hass: HomeAssistant) -> Bewaren | None:
    return getattr(hass, "data", {}).get(KEY)


@callback
def nu_bewaren(hass: HomeAssistant, entry_id: str) -> None:
    """Something else is going to store or read the settings of this battery: what waits goes in first."""
    if (b := get_bewaren(hass)) is not None:
        b.schrijf(entry_id)


# ---------------------------------------------------------------- automatic values
def _pakketten(entry: Any) -> int:
    try:
        return max(1, int(entry.data.get(CONF_PACKS) or 1))
    except (TypeError, ValueError):
        return 1


def _van_het_model(hass: HomeAssistant, entry: Any, model: str | None) -> dict[str, float]:
    """The numbers of the manufacturer: of the profile for another brand, of the model for a Marstek. Empty when they are not known."""
    if entry.data.get(CONF_PROFILE):
        from . import profiles as P
        from .profiles_update import get_catalog

        gevonden = get_catalog(hass).variant(entry.data[CONF_PROFILE], entry.data.get(CONF_PROFILE_VARIANT))
        return P.preset(gevonden[1], _pakketten(entry)) if gevonden else {}
    return preset_for(model, _pakketten(entry)) if model else {}


def _teller(hass: HomeAssistant, zicht: Any, geteld: float) -> dict[str, Any] | None:
    """The cycles from before measuring out of the counter of the battery, the way the app does it when a battery is added."""
    teller = find_discharge_counter(hass, zicht.data[CONF_SOC_ENTITY])
    kwh = counter_kwh(hass, teller)
    if not teller or not kwh:
        return None
    w = {**DEFAULTS, **zicht.data, **zicht.options}
    return {CONF_INITIAL_CYCLES: start_cycles(kwh, float(w[CONF_NOMINAL_KWH]) - float(w[CONF_RESERVE_KWH]), geteld), CONF_CYCLE_COUNTER: teller}


def automatisch(hass: HomeAssistant, zicht: Any) -> dict[str, Any]:
    """What the app would fill in itself, per setting. A setting the app knows nothing about is not in it."""
    waarden = {**DEFAULTS, **zicht.data, **zicht.options}
    uit: dict[str, Any] = {**_van_het_model(hass, zicht, waarden.get(CONF_MODEL)), CONF_POWER_SIGN: DEFAULTS[CONF_POWER_SIGN], CONF_TOLERANCE_PCT: DEFAULTS[CONF_TOLERANCE_PCT],
                           CONF_SOC_SENSITIVITY: DEFAULTS[CONF_SOC_SENSITIVITY], CONF_CELL_SENSITIVITY: DEFAULTS[CONF_CELL_SENSITIVITY]}
    uit[CONF_RED_PCT] = float(waarden[CONF_CYCLE_EOL]) if zicht.data.get(CONF_PROFILE) else DEFAULTS[CONF_RED_PCT]
    cellen = find_cell_sensors(hass, zicht.data[CONF_SOC_ENTITY])
    if "max" in cellen and "min" in cellen:
        uit.update({CONF_CELL_MAX_ENTITY: cellen["max"], CONF_CELL_MIN_ENTITY: cellen["min"]})
    return uit


def _gelijk(a: Any, b: Any) -> bool:
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(a, b, abs_tol=1e-6)
    return a == b


# ---------------------------------------------------------------- checking one battery
def controleer(hass: HomeAssistant, entry: Any, zicht: Any, changes: dict[str, Any]) -> tuple[dict[str, Any], dict[str, str]]:
    """({setting: value to store or WEG}, {setting: code}). ``None`` as a value means: automatic again."""
    nu, fouten, ruw, extra = _current(zicht), {}, {}, {}
    auto = automatisch(hass, zicht) if any(v is None for v in changes.values()) else {}
    merk = bool(entry.data.get(CONF_PROFILE))
    for k, v in changes.items():
        if k not in SETTINGS:
            fouten[k] = "unknown"
        elif v is None and k == CONF_INITIAL_CYCLES:
            m = getattr(entry, "runtime_data", None)
            if (teller := _teller(hass, zicht, m.tracker.cumulative_discharge_kwh if m else 0.0)) is None:
                fouten[k] = "no_auto"
            else:
                ruw[k], extra = teller[k], {CONF_CYCLE_COUNTER: teller[CONF_CYCLE_COUNTER]}
        elif v is None:
            if k in auto:
                ruw[k] = auto[k]
            else:
                fouten[k] = "no_auto"
        elif k in BOOLS and not isinstance(v, bool):
            fouten[k] = "unknown"
        elif k in NUMBERS and isinstance(v, bool):
            fouten[k] = "not_a_number"
        elif k == CONF_MODEL and merk:
            fouten[k] = "other_brand"
        elif k in CHOICES and not isinstance(v, str):
            fouten[k] = "unknown"
        elif k in CELL_SENSORS and v != nu.get(k) and v != "" and (not isinstance(v, str) or not v.startswith("sensor.") or hass.states.get(v) is None):
            fouten[k] = "sensor_not_found"
        else:
            ruw[k] = v
    waarden, mis = validate(nu, ruw)
    # a pair that was not right before (or a sensor refused above) does not stand in the way of another setting
    geraakt = {*changes, *([CONF_CELL_MAX_ENTITY, CONF_CELL_MIN_ENTITY] if {CONF_CELL_MAX_ENTITY, CONF_CELL_MIN_ENTITY} & {*changes} else []), *([CONF_RESERVE_KWH] if CONF_NOMINAL_KWH in changes else [])}
    fouten = {**{k: c for k, c in mis.items() if k in geraakt}, **fouten}
    if fouten:
        return {}, fouten
    nieuw = {k: waarden[k] for k in ruw}
    if CONF_INITIAL_CYCLES in nieuw and not extra and not _gelijk(nieuw[CONF_INITIAL_CYCLES], nu[CONF_INITIAL_CYCLES]):
        extra = {CONF_CYCLE_COUNTER: ""}  # the user's own number, no longer the one of the counter
    if merk and CONF_RED_PCT in changes:
        # 75 stands for "follow the manufacturer" with another brand; 75 as a choice of the user is remembered as such
        if changes[CONF_RED_PCT] is None:
            nieuw[CONF_RED_PCT], extra = float(DEFAULTS[CONF_RED_PCT]), {**extra, CONF_RED_OWN: WEG}
        else:
            extra = {**extra, CONF_RED_OWN: True}
    return {**nieuw, **extra}, {}


# ---------------------------------------------------------------- the commands
def _model_tekst(hass: HomeAssistant, entry: Any, model: str | None, lang: str) -> str:
    """The name of the model as it is in the list of battery profiles or in the list of choices."""
    from .profiles_update import get_catalog

    merk = entry.data.get(CONF_PROFILE)
    if not merk:
        return _texts(lang)["choices"][CONF_MODEL].get(model or "", "")
    cat = get_catalog(hass)
    gevonden = cat.variant(merk, entry.data.get(CONF_PROFILE_VARIANT))
    return cat.label(*gevonden) if gevonden else str(merk)


def _batterij(hass: HomeAssistant, b: Bewaren, entry: Any, backups: dict[str, str], lang: str) -> dict[str, Any]:
    from .profiles_update import brand_label

    zicht, m = b.zicht(entry), getattr(entry, "runtime_data", None)
    waarden, auto = _current(zicht), automatisch(hass, zicht)
    alles = {**DEFAULTS, **zicht.data, **zicht.options}
    merk, model_tekst = entry.data.get(CONF_PROFILE), _model_tekst(hass, entry, waarden.get(CONF_MODEL), lang)
    staat = {k: {"waarde": v, "is": _gelijk(waarden.get(k), v)} for k, v in auto.items()}
    if merk:
        staat[CONF_RED_PCT]["is"] = not alles.get(CONF_RED_OWN) and staat[CONF_RED_PCT]["is"]
    van_teller = bool(alles.get(CONF_CYCLE_COUNTER))
    if van_teller or _teller(hass, zicht, 0.0):
        staat[CONF_INITIAL_CYCLES] = {"waarde": waarden[CONF_INITIAL_CYCLES] if van_teller else None, "is": van_teller}
    voorstel = {} if merk else {k: p for k in CHOICES[CONF_MODEL] if (p := preset_for(k, _pakketten(entry)))}
    return {
        "entry_id": entry.entry_id, "id": entry.data.get(CONF_BATTERY_ID), "naam": entry.data.get(CONF_NAME) or entry.title, "marstek": not merk and waarden.get(CONF_MODEL) != "other",
        "merk": brand_label(m) if m else "", "model_tekst": model_tekst, "loopt": m is not None, "stand": dict(m.status) if m else {}, "resultaat": (m.result.get("status") if m else None),
        "sensoren": {CONF_SOC_ENTITY: _sensor(hass, entry.data[CONF_SOC_ENTITY]), CONF_POWER_ENTITY: _sensor(hass, entry.data[CONF_POWER_ENTITY]), **{k: _sensor(hass, waarden.get(k)) for k in CELL_SENSORS}},
        "waarden": waarden, "automatisch": staat, "voorstel": voorstel, "backup": backups.get(str(entry.data.get(CONF_BATTERY_ID) or entry.entry_id)), "delen": _share_info(hass, zicht),
    }


def _backups(folder: Path, ids: list[str]) -> dict[str, str]:
    """When the last back-up of each battery was made (the file time), also the ones the app made itself."""
    from datetime import datetime, timezone

    uit: dict[str, float] = {}
    for f in folder.glob("*.html") if folder.is_dir() else []:
        van = max((i for i in ids if f.name.startswith(f"{i}-")), key=len, default=None)
        if van:
            uit[van] = max(uit.get(van, 0.0), f.stat().st_mtime)
    return {k: datetime.fromtimestamp(v, timezone.utc).isoformat(timespec="seconds") for k, v in uit.items()}


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/indeling", vol.Optional("lang"): str})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_indeling(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Everything the window with the tiles shows. Reading it changes nothing."""
    b, app, lang = get_bewaren(hass), get_app(hass), IND.taal_van(msg.get("lang") or hass.config.language)
    entries = hass.config_entries.async_entries(DOMAIN)
    backups = await hass.async_add_executor_job(_backups, Path(hass.config.path(BACKUP_DIR)), [str(e.data.get(CONF_BATTERY_ID) or e.entry_id) for e in entries])
    connection.send_result(msg["id"], {
        "indeling": IND.maak(lang),
        "batterijen": [_batterij(hass, b, e, backups, lang) for e in entries if not e.disabled_by],
        "app": {**app.scherm(), "telefoons": app.lijst(), "telefoons_gekozen": app.telefoons is not None, "soorten": dict(app.soorten), "zijbalk": sidebar_wanted(hass), "genegeerd": _ignored_list(hass)},
        "getallen": {k: list(v) for k, v in NUMBERS.items()}, "keuzes": {k: list(v) for k, v in CHOICES.items()}, "keuzenamen": _texts(lang)["choices"],
        "controle": _nagekeken(hass, b, lang),
    })


def _nagekeken(hass: HomeAssistant, b: Bewaren, lang: str) -> dict[str, Any]:
    """Check my installation: worked out here, the screen only draws it."""
    from .controle_ha import onderdelen  # noqa: PLC0415

    return CT.voor_scherm(onderdelen(hass, [e for e in hass.config_entries.async_entries(DOMAIN) if not e.disabled_by], b.zicht), lang)


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/controle", vol.Optional("lang"): str})
@websocket_api.require_admin
@callback
def ws_controle(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Only the check, for when a sensor came or went while the window is open."""
    connection.send_result(msg["id"], _nagekeken(hass, get_bewaren(hass), IND.taal_van(msg.get("lang") or hass.config.language)))


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/wijzig", vol.Optional("batterijen", default=dict): {str: dict}, vol.Optional("app", default=dict): dict, vol.Optional("lang"): str})
@websocket_api.require_admin
@callback
def ws_wijzig(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Change settings: all of them, or none when one of them is wrong. Answers with the reasons, or with the number to undo it."""
    b, app, lang = get_bewaren(hass), get_app(hass), IND.taal_van(msg.get("lang") or hass.config.language)
    fouten: dict[str, dict[str, Any]] = {}
    klaar: list[tuple[Any, dict[str, Any]]] = []
    for entry_id, changes in msg["batterijen"].items():
        entry = hass.config_entries.async_get_entry(entry_id)
        if entry is None or entry.domain != DOMAIN:
            fouten[entry_id] = {"": {"code": "gone", "reden": _reden("gone", "", lang)}}
            continue
        nieuw, mis = controleer(hass, entry, b.zicht(entry), changes)
        if mis:
            fouten[entry_id] = {k: {"code": c, "reden": _reden(c, k, lang)} for k, c in mis.items()}
        klaar.append((entry, nieuw))
    voor_app = dict(msg["app"])
    zijbalk = voor_app.pop("zijbalk", None)
    mis_app = [k for k, v in voor_app.items() if app.fout(k, v)] + (["zijbalk"] if "zijbalk" in msg["app"] and not isinstance(zijbalk, bool) else [])
    if mis_app:
        fouten["app"] = {k: {"code": "unknown", "reden": _reden("unknown", k, lang)} for k in mis_app}
    if fouten:
        connection.send_result(msg["id"], {"fouten": fouten, "ongedaan": None})
        return
    if isinstance(zijbalk, bool):  # one switch: the same setting of every battery
        for entry in hass.config_entries.async_entries(DOMAIN):
            if bool({**DEFAULTS, **entry.data, **b.opties(entry)}[CONF_SIDEBAR]) != zijbalk:
                klaar.append((entry, {CONF_SIDEBAR: zijbalk}))
    oud: dict[str, Any] = {"batterijen": {}, "app": ({}, {})}
    for entry, nieuw in klaar:
        opties, basis = b.opties(entry), {**DEFAULTS, **entry.data}
        # what stays the same is not written: an option that repeats the value says nothing
        anders = {k: v for k, v in nieuw.items() if not _gelijk(opties.get(k, WEG if v is WEG or k not in basis else basis[k]), v)}
        if not anders:
            continue
        was, wordt = oud["batterijen"].setdefault(entry.entry_id, ({}, {}))
        for k, v in anders.items():
            was.setdefault(k, opties.get(k, WEG))
            wordt[k] = v
        b.zet(entry, anders)
    anders = {k: ({**app.soorten, **v} if k == "soorten" else v) for k, v in voor_app.items()}
    anders = {k: v for k, v in anders.items() if app.waarde(k) != v}
    if anders:
        oud["app"] = ({k: app.waarde(k) for k in anders}, anders)
        app.zet(anders)
    connection.send_result(msg["id"], {"fouten": {}, "ongedaan": b.onthoud(oud) if oud["batterijen"] or anders else None})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/ongedaan", vol.Required("nr"): int})
@websocket_api.require_admin
@callback
def ws_ongedaan(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    connection.send_result(msg["id"], {"terug": get_bewaren(hass).terug(msg["nr"])})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/testmelding", vol.Optional("lang"): str})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_testmelding(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    connection.send_result(msg["id"], {"telefoons": await get_app(hass).async_test(IND.taal_van(msg.get("lang") or hass.config.language))})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/app"})
@callback
def ws_app(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """For every screen, also of somebody who is not an administrator: the colours and the button Cell temperature, now and when they change."""
    app = get_app(hass)

    @callback
    def stuur() -> None:
        connection.send_message(websocket_api.event_message(msg["id"], app.scherm()))

    connection.subscriptions[msg["id"]] = app.luister(stuur)
    connection.send_result(msg["id"])
    stuur()


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/temperatuur"})
@callback
def ws_temperatuur(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """For the window Cell temperature, also of somebody who is not an administrator: per battery now, and the lowest and highest of the last 24 hours. It only reads what the monitor keeps already."""
    uit = []
    for entry in hass.config_entries.async_entries(DOMAIN):
        m = getattr(entry, "runtime_data", None)
        p = m.temperature_period() if m is not None else None
        if p is None:
            continue
        nu = m.temperature_now() or {}  # where it comes from: only known when connected to the EMS
        uit.append({"id": entry.data.get(CONF_BATTERY_ID), "naam": entry.data.get(CONF_NAME) or entry.title, "nu": p["now"], "laag": p["low"], "hoog": p["high"], "genoeg": p["enough"], "bron": nu.get("source"), "soort": nu.get("kind")})
    connection.send_result(msg["id"], {"batterijen": uit})


def _controle(entry: Any, m: Any) -> list[str]:
    """What is wrong with the measuring of one battery, as fixed words; never the name of a sensor."""
    codes = CT.oordeel(m is not None, m.status.get("state") if m else None, m.result.get("status") if m else None, {k: m.health_of(k).get("level") for k in ("soc", "cells")} if m else {})
    if m is None:
        return codes
    welke = {entry.data.get(CONF_SOC_ENTITY): "geen_lading", entry.data.get(CONF_POWER_ENTITY): "geen_vermogen"}
    uit = {welke.get(x, "geen_sensor") for x in (m.status.get("missing") or [])}
    if not uit and {"sensor_weg", "oude_waarden"} & {*codes}:
        uit.add("oude_waarden")
    uit |= {w for k, w in (("check_model", "model"), ("critical", "rood"), ("soc", "laadniveaumeter"), ("cells", "cellen")) if any(c.split(":")[0] == k for c in codes)}
    return sorted(uit)


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/meldgegevens", vol.Optional("lang"): str})
@callback
def ws_meldgegevens(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """The data for "Report something": only what is named here, so nothing else can get in. No names, sensor names, addresses, ids or serial numbers."""
    from homeassistant.const import __version__ as ha_versie

    lang, batterijen = IND.taal_van(msg.get("lang") or hass.config.language), []
    for entry in hass.config_entries.async_entries(DOMAIN):
        if entry.disabled_by or entry.data.get(CONF_BATTERY_ID) == "demo":
            continue
        m = getattr(entry, "runtime_data", None)
        r, w = (m.result if m else {}), {**DEFAULTS, **entry.data, **entry.options}
        batterijen.append({"model": _model_tekst(hass, entry, w.get(CONF_MODEL), lang), "kwh": w.get(CONF_NOMINAL_KWH), "pct": r.get("measured_pct"), "metingen": r.get("measurement_count") or 0, "cycli": r.get("cycles"), "controle": _controle(entry, m)})
    connection.send_result(msg["id"], {"app": hass.data.get(f"{DOMAIN}_version") or "", "ha": ha_versie, "temp": bool(get_app(hass).scherm().get("celtemperatuur")), "batterijen": batterijen})


@callback
def async_register(hass: HomeAssistant) -> None:
    b = hass.data[KEY] = Bewaren(hass)
    hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STOP, b.alles)
    for cmd in (ws_indeling, ws_controle, ws_wijzig, ws_ongedaan, ws_testmelding, ws_app, ws_temperatuur, ws_meldgegevens):
        websocket_api.async_register_command(hass, cmd)
