"""The settings window of the card (0.5.5-rc3).

The gear on a card opens an own window in the house style instead of the
general forms of Home Assistant. These websocket commands give that window
what it shows and store what it changes, with the same checks as the
options flow (that flow stays, as a fallback).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import voluptuous as vol

from homeassistant.components import websocket_api
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.entity import entity_sources

from .const import (
    CONF_BATTERY_ID,
    CONF_CELL_MAX_ENTITY,
    CONF_CELL_MIN_ENTITY,
    CONF_CELL_SENSITIVITY,
    CONF_CYCLE_COUNTER,
    CONF_CYCLE_EOL,
    CONF_CYCLE_LIFE,
    CONF_INITIAL_CYCLES,
    CONF_MODEL,
    CONF_POWER_CHARGE_ENTITY,
    CONF_POWER_DISCHARGE_ENTITY,
    CONF_PROFILE,
    CONF_PROFILE_ENTERED,
    CONF_PROFILE_VARIANT,
    CONF_NAME,
    CONF_NOMINAL_KWH,
    CONF_NOTIFY,
    CONF_POWER_ENTITY,
    CONF_POWER_SIGN,
    CONF_PURCHASE_DATE,
    CONF_RED_PCT,
    CONF_RESERVE_KWH,
    CONF_SIDEBAR,
    CONF_SOC_ENTITY,
    CONF_SOC_SENSITIVITY,
    CONF_TEMP_MAX_ENTITY,
    CONF_TEMP_MIN_ENTITY,
    CONF_TOLERANCE_PCT,
    CONF_WARRANTY_YEARS,
    DEFAULTS,
    DOMAIN,
    HIDDEN_OPTIONS,
    MAX_BATTERIES,
    MODELS,
    REPORT_MADE_KEY,
    RESTORE_MODES,
    SENSITIVITIES,
    SIGN_MODES,
)
from .discovery import find_candidates, looks_like_ac
from .ignored import KEY as IGNORED_KEY, ignored_ids
from .monitor import entry_setting, red_pct_of
from .ems_lezen import find_shared
from .profiles_update import find_profile_candidates, get_catalog, not_measurable_sensors

# Number fields: (min, max, step). The same limits as the options form.
NUMBERS: dict[str, tuple[float, float, float]] = {
    CONF_NOMINAL_KWH: (0.1, 100, 0.01),
    CONF_RESERVE_KWH: (0, 50, 0.01),
    CONF_WARRANTY_YEARS: (1, 30, 0.5),
    CONF_CYCLE_LIFE: (100, 20000, 100),
    CONF_CYCLE_EOL: (1, 100, 1),
    CONF_INITIAL_CYCLES: (0, 20000, 0.1),
    CONF_RED_PCT: (1, 100, 1),
    CONF_TOLERANCE_PCT: (0, 25, 0.5),
}
CELL_SENSORS = (CONF_CELL_MAX_ENTITY, CONF_CELL_MIN_ENTITY, CONF_TEMP_MAX_ENTITY, CONF_TEMP_MIN_ENTITY)
BOOLS = (CONF_NOTIFY, CONF_SIDEBAR)
CHOICES = {
    # B2500 V1 cannot be measured: only offered when adding, with a message
    CONF_MODEL: [m for m in MODELS if m != "b2500_v1"],
    CONF_POWER_SIGN: SIGN_MODES,
    CONF_SOC_SENSITIVITY: SENSITIVITIES,
    CONF_CELL_SENSITIVITY: SENSITIVITIES,
}
SETTINGS = (*NUMBERS, CONF_PURCHASE_DATE, *CHOICES, *BOOLS, *CELL_SENSORS)

_TEXTS: dict[str, dict[str, Any]] = {}


@callback
def nu_bewaren(hass: HomeAssistant, entry_id: str) -> None:
    """What the window with the tiles still gathers for this battery goes in first (see ``indeling_ws``)."""
    from . import indeling_ws

    indeling_ws.nu_bewaren(hass, entry_id)


def _load_texts() -> None:
    """Labels and help of the fields, from the translations of the options
    form: one place for the texts, in all three languages."""
    for lang in ("nl", "de", "en"):
        path = Path(__file__).parent / "translations" / f"{lang}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        step = data["options"]["step"]["settings"]
        _TEXTS[lang] = {
            "label": step.get("data", {}),
            "help": step.get("data_description", {}),
            "errors": data["options"].get("error", {}),
            "restored": data["options"].get("abort", {}).get("restored", ""),
            "restore": data["options"]["step"].get("restore", {}).get("description", ""),
            "modes": data["selector"].get("restore_mode", {}).get("options", {}),
            "choices": {
                CONF_POWER_SIGN: data["selector"]["power_sign"]["options"],
                # Short names for the chips: "Venus E v3", not "Venus E v3 (5,12 kWh)"
                CONF_MODEL: {k: v.split(" (")[0].split(":")[0] for k, v in data["selector"]["model"]["options"].items()},
                "sensitivity": data["selector"]["sensitivity"]["options"],
            },
        }


def _texts(lang: str) -> dict[str, Any]:
    return _TEXTS.get(lang) or _TEXTS.get("en", {})


def _texts_for(entry, lang: str) -> dict[str, Any]:
    """The texts of the window. A battery of another brand has no "report to Marstek": its red line is the one of its manufacturer (3.0.1)."""
    texts = _texts(lang)
    if not entry.data.get(CONF_PROFILE):
        return texts
    label, help_ = dict(texts["label"]), dict(texts["help"])
    label[CONF_RED_PCT] = label.get("red_pct_brand", label.get(CONF_RED_PCT))
    help_[CONF_RED_PCT] = help_.get("red_pct_brand", help_.get(CONF_RED_PCT))
    return {**texts, "label": label, "help": help_}


def _entry(hass: HomeAssistant, entry_id: str):
    entry = hass.config_entries.async_get_entry(entry_id)
    if entry is None or entry.domain != DOMAIN:
        return None
    return entry


def _sensor(hass: HomeAssistant, entity_id: str | None) -> dict[str, Any] | None:
    """A sensor as the window shows it: name, value of now and entity id."""
    if not entity_id:
        return None
    st = hass.states.get(entity_id)
    if st is None:
        return {"id": entity_id, "name": entity_id, "value": None, "missing": True}
    unit = st.attributes.get("unit_of_measurement") or ""
    value = None if st.state in ("unknown", "unavailable") else f"{st.state} {unit}".strip()
    return {"id": entity_id, "name": st.attributes.get("friendly_name") or entity_id, "value": value}


def _current(entry) -> dict[str, Any]:
    merged = {**entry.data, **entry.options}
    out: dict[str, Any] = {}
    for key in SETTINGS:
        value = merged.get(key, DEFAULTS.get(key))
        if key in NUMBERS and value is not None:
            value = float(value)
        if key in BOOLS:
            value = bool(value)
        out[key] = value if value is not None else ("" if key in CELL_SENSORS or key == CONF_PURCHASE_DATE else None)
    out[CONF_RED_PCT] = red_pct_of(entry)  # the window shows the line the monitor really uses (another brand: the end percentage of the manufacturer)
    return out


def _temperature(entry) -> dict[str, Any] | None:
    """The temperature with where it comes from, only when connected to the EMS (3.1.0)."""
    monitor = getattr(entry, "runtime_data", None)
    return monitor.temperature_now() if monitor is not None else None


def _temperature_period(entry) -> dict[str, Any] | None:
    """The temperature now and over the last 24 hours, with or without the EMS (3.1.0)."""
    monitor = getattr(entry, "runtime_data", None)
    return monitor.temperature_period() if monitor is not None else None


def _admin(connection) -> bool:
    return bool(connection.user and connection.user.is_admin)


@websocket_api.websocket_command(
    {vol.Required("type"): f"{DOMAIN}/settings", vol.Required("entry_id"): str, vol.Optional("lang"): str}
)
@websocket_api.require_admin
@callback
def ws_get(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    entry = _entry(hass, msg["entry_id"])
    if entry is None:
        connection.send_error(msg["id"], "not_found", "Unknown battery")
        return
    soc, power = entry.data[CONF_SOC_ENTITY], entry.data[CONF_POWER_ENTITY]
    others = {
        e.data.get(CONF_SOC_ENTITY)
        for e in hass.config_entries.async_entries(DOMAIN)
        if e.entry_id != entry.entry_id
    }
    found = [
        {"name": c.name, "soc": _sensor(hass, c.soc_entity), "power": _sensor(hass, c.power_entity)}
        for c in find_candidates(hass, exclude_soc=others)
        if (c.soc_entity, c.power_entity) != (soc, power)
    ]
    values = _current(entry)
    connection.send_result(
        msg["id"],
        {
            "battery": entry.data.get(CONF_BATTERY_ID),
            "name": entry.data.get(CONF_NAME) or entry.title,
            "running": getattr(entry, "runtime_data", None) is not None,
            "sensors": {"soc": _sensor(hass, soc), "power": _sensor(hass, power)},
            "found": found,
            "values": values,
            "cells": {key: _sensor(hass, values.get(key)) for key in CELL_SENSORS},
            "numbers": {k: list(v) for k, v in NUMBERS.items()},
            "choices": {k: list(v) for k, v in CHOICES.items()},
            **({"temperature": now} if (now := _temperature(entry)) else {}),
            **({"temp_period": period} if (period := _temperature_period(entry)) else {}),
            "ignored": _ignored_list(hass),
            "share": _share_info(hass, entry),
            "texts": _texts_for(entry, msg.get("lang") or (hass.config.language or "en")[:2]),
        },
    )


def validate(current: dict[str, Any], changes: dict[str, Any]) -> tuple[dict[str, Any], dict[str, str]]:
    """The new settings and the errors per field, as the options form checks."""
    values = {**current}
    errors: dict[str, str] = {}
    for key, raw in changes.items():
        if key not in SETTINGS:
            errors[key] = "unknown"
            continue
        if key in NUMBERS:
            low, high, _step = NUMBERS[key]
            try:
                number = float(str(raw).replace(",", "."))
            except ValueError:
                errors[key] = "not_a_number"
                continue
            if not low <= number <= high:
                errors[key] = "out_of_range"
                continue
            values[key] = number
        elif key in BOOLS:
            values[key] = bool(raw)
        elif key in CHOICES:
            if key == CONF_MODEL and raw is None:
                values[key] = None
                continue
            if raw not in CHOICES[key]:
                errors[key] = "unknown"
                continue
            values[key] = raw
        elif key == CONF_PURCHASE_DATE:
            from datetime import date

            try:
                date.fromisoformat(str(raw))
            except ValueError:
                errors[key] = "not_a_date"
                continue
            values[key] = str(raw)
        else:  # optional sensors
            values[key] = str(raw or "")
    if CONF_RESERVE_KWH not in errors and values[CONF_RESERVE_KWH] >= values[CONF_NOMINAL_KWH]:
        errors[CONF_RESERVE_KWH] = "reserve_too_large"
    has_max, has_min = bool(values[CONF_CELL_MAX_ENTITY]), bool(values[CONF_CELL_MIN_ENTITY])
    if has_max != has_min:
        errors[CONF_CELL_MAX_ENTITY if not has_max else CONF_CELL_MIN_ENTITY] = "cells_both"
    elif has_max and values[CONF_CELL_MAX_ENTITY] == values[CONF_CELL_MIN_ENTITY]:
        errors[CONF_CELL_MIN_ENTITY] = "same_entity"
    return values, errors


@websocket_api.websocket_command(
    {vol.Required("type"): f"{DOMAIN}/settings/save", vol.Required("entry_id"): str, vol.Required("values"): dict}
)
@websocket_api.require_admin
@callback
def ws_save(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    entry = _entry(hass, msg["entry_id"])
    if entry is None:
        connection.send_error(msg["id"], "not_found", "Unknown battery")
        return
    nu_bewaren(hass, entry.entry_id)
    current = _current(entry)
    values, errors = validate(current, msg["values"])
    if errors:
        connection.send_result(msg["id"], {"errors": errors})
        return
    # Keep what the window does not show (counter, declined extras)
    kept = {k: v for k, v in entry.options.items() if k in HIDDEN_OPTIONS}
    # A changed start value is the user's own, no longer the counter's
    if float(values[CONF_INITIAL_CYCLES]) != float(current.get(CONF_INITIAL_CYCLES) or 0):
        kept[CONF_CYCLE_COUNTER] = ""
    if values.get(CONF_MODEL) is None:
        values.pop(CONF_MODEL, None)  # never store an empty model
        current.pop(CONF_MODEL, None)
    # Another brand that follows the end percentage of its manufacturer keeps following it, unless the user moved the red line
    if values[CONF_RED_PCT] == current[CONF_RED_PCT] and red_pct_of(entry) != float(entry_setting(entry, CONF_RED_PCT)):
        values[CONF_RED_PCT] = current[CONF_RED_PCT] = float(DEFAULTS[CONF_RED_PCT])
    if values != current:
        # Saving reloads the battery (update listener), as the form does
        hass.config_entries.async_update_entry(entry, options={**kept, **values})
    connection.send_result(msg["id"], {"errors": {}})


@websocket_api.websocket_command(
    {
        vol.Required("type"): f"{DOMAIN}/sensors/save",
        vol.Required("entry_id"): str,
        vol.Required("soc"): str,
        vol.Required("power"): str,
        vol.Optional("restart", default=False): bool,
        vol.Optional("accept_ac", default=False): bool,
    }
)
@websocket_api.require_admin
@websocket_api.async_response
async def ws_sensors(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Another SOC / power pair, or start the measuring over. The
    measurements stay with the battery unless the user starts over."""
    entry = _entry(hass, msg["entry_id"])
    if entry is None:
        connection.send_error(msg["id"], "not_found", "Unknown battery")
        return
    nu_bewaren(hass, entry.entry_id)
    soc, power, restart = msg["soc"], msg["power"], msg["restart"]
    if soc == power:
        connection.send_result(msg["id"], {"error": "same_entity"})
        return
    if hass.states.get(soc) is None or hass.states.get(power) is None:
        connection.send_result(msg["id"], {"error": "not_found"})
        return
    changed = (soc, power) != (entry.data[CONF_SOC_ENTITY], entry.data[CONF_POWER_ENTITY])
    if changed and power != entry.data[CONF_POWER_ENTITY] and not msg["accept_ac"] and looks_like_ac(hass, power):
        connection.send_result(msg["id"], {"error": "looks_like_ac"})
        return
    monitor = getattr(entry, "runtime_data", None)
    if monitor is not None and (changed or restart):
        await monitor.async_sensors_changed(restart=restart)
    if changed:
        hass.config_entries.async_update_entry(
            entry, data={**entry.data, CONF_SOC_ENTITY: soc, CONF_POWER_ENTITY: power}
        )
    connection.send_result(msg["id"], {"error": None, "changed": changed, "restarted": restart})


@websocket_api.websocket_command(
    {
        vol.Required("type"): f"{DOMAIN}/restore",
        vol.Required("entry_id"): str,
        vol.Required("file_id"): str,
        vol.Required("mode"): vol.In(RESTORE_MODES),
    }
)
@websocket_api.require_admin
@websocket_api.async_response
async def ws_restore(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Restore a back-up from the window (0.5.5): the file is uploaded first
    (file_upload, as the form does), then read and merged or replaced.
    A full back-up of the current data is always written first."""
    from homeassistant.components.file_upload import process_uploaded_file

    from .export import ExportError

    entry = _entry(hass, msg["entry_id"])
    monitor = getattr(entry, "runtime_data", None) if entry else None
    if monitor is None:
        connection.send_error(msg["id"], "not_found", "Unknown battery")
        return

    def _read() -> str:
        with process_uploaded_file(hass, msg["file_id"]) as path:
            return path.read_text(encoding="utf-8")

    try:
        text = await hass.async_add_executor_job(_read)
        done = await monitor.async_restore(text, msg["mode"])
    except ExportError:
        connection.send_result(msg["id"], {"error": "restore_invalid"})
        return
    except (OSError, UnicodeDecodeError, ValueError):
        connection.send_result(msg["id"], {"error": "restore_unreadable"})
        return
    except (AttributeError, TypeError, KeyError):
        connection.send_result(msg["id"], {"error": "restore_invalid"})
        return
    connection.send_result(msg["id"], {"error": None, "records": done["records"], "full": done["full"]})


def _share_info(hass: HomeAssistant, entry) -> dict[str, Any]:
    """What the button "Share profile" would hand over (3.0.0): only for a battery whose numbers the user filled in. Brand, model, the integration,
    the ends of the sensor names and the numbers; never an entity id, a name or an address. The window shows it first and the user sends it himself."""
    from . import profiles as P
    from .profiles_update import get_catalog

    data = {**entry.data, **entry.options}
    profile_id, variant_id = data.get(CONF_PROFILE), data.get(CONF_PROFILE_VARIANT)
    entered = list(data.get(CONF_PROFILE_ENTERED) or [])
    own_model = data.get(CONF_MODEL) == "other" and not profile_id  # a model that is not in the list at all
    if not (profile_id and entered) and not own_model:
        return {"available": False}
    brand = model = ""
    found = get_catalog(hass).variant(profile_id, variant_id) if profile_id else None
    if found:
        brand, model = get_catalog(hass).brand_name(found[0]["brand"]), f"{found[0]['model']} {found[1]['name']}".strip()
    ent_reg = er.async_get(hass)
    dev_reg = dr.async_get(hass)

    def tail(entity_id: str | None) -> str:
        if not entity_id:
            return ""
        reg = ent_reg.async_get(entity_id)
        dev = dev_reg.async_get(reg.device_id) if reg and reg.device_id else None
        return P.sensor_tail(entity_id, (dev.name_by_user or dev.name) if dev else None)

    soc = data.get(CONF_SOC_ENTITY)
    reg = ent_reg.async_get(soc) if soc else None
    sensors = {"soc": tail(soc)}
    if data.get(CONF_POWER_CHARGE_ENTITY):
        sensors.update({"power_charge": tail(data[CONF_POWER_CHARGE_ENTITY]), "power_discharge": tail(data.get(CONF_POWER_DISCHARGE_ENTITY))})
    else:
        sensors["power"] = tail(data.get(CONF_POWER_ENTITY))
    specs = {k: data.get(k) for k in (CONF_NOMINAL_KWH, CONF_RESERVE_KWH, CONF_WARRANTY_YEARS, CONF_CYCLE_LIFE, CONF_CYCLE_EOL) if data.get(k) is not None}
    return {"available": True, "brand": brand, "model": model, "integration": (reg.platform if reg else "") or "", "sensors": sensors, "specs": specs, "entered": entered}


def _ignored_list(hass: HomeAssistant) -> list[dict[str, str]]:
    """The ignored charge sensors with a name to read: the name of the state, else the entity id."""
    out = []
    for entity_id in sorted(ignored_ids(hass)):
        state = hass.states.get(entity_id)
        name = (state.attributes.get("friendly_name") if state else None) or entity_id
        out.append({"soc_entity": entity_id, "name": name})
    return out


def _new_batteries(hass: HomeAssistant, entries: list) -> list:
    """What the dot of "Add battery" counts: the scan of the add form without copies. A template charge sensor repeats
    other sensors, and a pair that shares the power sensor or the device of a measured battery is that battery again.
    The add form itself still shows all of them."""
    registry = er.async_get(hass)

    def device(entity_id: str) -> str | None:
        entry = registry.async_get(entity_id)
        return entry.device_id if entry else None

    # entity_sources also knows the template sensors without a unique id (those are not in the registry)
    templates = {e for e, info in entity_sources(hass).items() if info.get("domain") == "template"}
    soc = {e.data.get(CONF_SOC_ENTITY) for e in entries}
    left_out = ignored_ids(hass)  # "Ignore" (3.0.0): not counted, not listed
    measured = (soc | {e.data.get(CONF_POWER_ENTITY) for e in entries}) - {None, ""}
    devices = {device(entity_id) for entity_id in measured} - {None}
    found = [
        c
        for c in find_candidates(hass, exclude_soc=soc | templates | left_out | not_measurable_sensors(hass))
        if c.power_entity not in measured and device(c.soc_entity) not in devices
    ]
    # Other brands (3.0.0): by the battery profiles, never Marstek (that stays on the route above). Only what can be measured on the battery side.
    seen = {c.soc_entity for c in found} | soc | templates | left_out
    found += [
        c
        for c in find_profile_candidates(hass, exclude_soc=seen)
        if c.dc is not False and c.power_entity not in measured and device(c.soc_entity) not in devices
    ]
    # Connected to the EMS (3.1.0): what another app knows goes first, and the own search does not repeat it
    shared = find_shared(hass, entries, get_catalog(hass))
    return [c for c in shared.offered if c.soc_entity not in left_out] + [c for c in found if not shared.covers(c.soc_entity)]


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/discover"})
@websocket_api.require_admin
@callback
def ws_discover(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """The batteries that are found and not measured yet, for the button "Add battery"."""
    entries = hass.config_entries.async_entries(DOMAIN)
    found = []
    if len(entries) < MAX_BATTERIES:  # else the form refuses another one
        found = _new_batteries(hass, entries)
    connection.send_result(
        msg["id"],
        {"batteries": [{"name": c.name, "soc_entity": c.soc_entity, "power_entity": c.power_entity} for c in found]},
    )


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/report_info"})
@websocket_api.require_admin
@callback
def ws_report_info(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """When the report of the app was last opened, for the window Report (3.1.0). Not stored: nothing after a restart."""
    connection.send_result(msg["id"], {"made": hass.data.get(REPORT_MADE_KEY)})


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/ignore", vol.Required("soc_entity"): str, vol.Optional("undo", default=False): bool})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_ignore(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Ignore a found battery (the charge sensor), or put it back with ``undo``. Only what was found or ignored is accepted."""
    item = hass.data.get(IGNORED_KEY)
    if item is None:
        connection.send_error(msg["id"], "not_ready", "Not ready")
        return
    soc = msg["soc_entity"]
    if msg["undo"]:
        await item.async_remove(soc)
    elif soc.startswith("sensor.") and soc not in {e.data.get(CONF_SOC_ENTITY) for e in hass.config_entries.async_entries(DOMAIN)}:
        await item.async_add(soc)
    else:
        connection.send_error(msg["id"], "invalid", "Not a sensor that can be ignored")
        return
    connection.send_result(msg["id"], {"ignored": _ignored_list(hass)})


async def async_register(hass: HomeAssistant) -> None:
    if not _TEXTS:
        await hass.async_add_executor_job(_load_texts)
    websocket_api.async_register_command(hass, ws_get)
    websocket_api.async_register_command(hass, ws_save)
    websocket_api.async_register_command(hass, ws_sensors)
    websocket_api.async_register_command(hass, ws_restore)
    websocket_api.async_register_command(hass, ws_discover)
    websocket_api.async_register_command(hass, ws_report_info)
    websocket_api.async_register_command(hass, ws_ignore)
