"""Battery profiles (3.0.0; no Home Assistant imports).

A profile describes a battery model: how to recognise it, which sensor is which, factory capacity and reserve, warranty. The files are
plain JSON in the format of ``satscan-battery-profiles`` (schema_version 2). A copy is built in (``profile_data/``); a newer set is fetched
now and then (``profiles_update.py``). Everything is checked against the schema first: a file that does not fit is left out.

Marstek stays on the old route (``discovery.py`` and the list of models in ``const.py``): the brands in ``LEGACY_BRANDS`` are never
proposed from here, so the batteries found and the numbers used for Marstek are exactly what they were before.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

SCHEMA_VERSION = 2
# ``meetbaar`` of a connection or variant. True: the battery side (DC) can be measured. False: it can not (only the AC side, or certainly nothing);
# such a battery is in the database for the other apps and is not shown here. None: not known, the add form asks.
SIDES = {"dc": True, "alleen_ac": False, "geen": False, "onbekend": None}
LEGACY_BRANDS = frozenset({"marstek"})
DATA_DIR = Path(__file__).parent / "profile_data"
PATH_OK = re.compile(r"^(?:profiles/[a-z0-9_]+/[a-z0-9_]+|brands/[a-z0-9_]+)\.json$")
MAX_FILES = 200


# ---------------------------------------------------------------- the check against the schema (the part of JSON Schema that the schemas use)
def _types(value: Any) -> set[str]:
    if value is None:
        return {"null"}
    if isinstance(value, bool):
        return {"boolean"}
    if isinstance(value, int):
        return {"integer", "number"}
    if isinstance(value, float):
        return {"number"}
    if isinstance(value, str):
        return {"string"}
    if isinstance(value, list):
        return {"array"}
    if isinstance(value, dict):
        return {"object"}
    return set()


def check(value: Any, schema: dict[str, Any], root: dict[str, Any], path: str = "$") -> list[str]:
    """The problems of ``value`` against ``schema`` (empty = it fits)."""
    if "$ref" in schema:
        node: Any = root
        for part in schema["$ref"][2:].split("/"):
            node = node[part]
        return check(value, node, root, path)
    bad: list[str] = []
    if "const" in schema and value != schema["const"]:
        bad.append(f"{path}: must be {schema['const']!r}")
    if "enum" in schema and value not in schema["enum"]:
        bad.append(f"{path}: {value!r} is not allowed")
    if "type" in schema:
        want = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not _types(value) & set(want):
            return bad + [f"{path}: wrong type"]
    if isinstance(value, str):
        if "pattern" in schema and not re.search(schema["pattern"], value):
            bad.append(f"{path}: {value!r} has the wrong form")
        if len(value) < schema.get("minLength", 0):
            bad.append(f"{path}: too short")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            bad.append(f"{path}: too low")
        if "maximum" in schema and value > schema["maximum"]:
            bad.append(f"{path}: too high")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            bad.append(f"{path}: too few items")
        if "items" in schema:
            for i, item in enumerate(value):
                bad += check(item, schema["items"], root, f"{path}[{i}]")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        bad += [f"{path}: missing {key}" for key in schema.get("required", []) if key not in value]
        for key, item in value.items():
            if key in props:
                bad += check(item, props[key], root, f"{path}.{key}")
            elif schema.get("additionalProperties") is False:
                bad.append(f"{path}: unknown field {key}")
    if "oneOf" in schema:
        fits = [s for s in schema["oneOf"] if not check(value, s, root, path)]
        if len(fits) != 1:
            bad.append(f"{path}: must fit exactly one of the forms")
    return bad


# ---------------------------------------------------------------- the set
@dataclass
class Catalog:
    set_version: int = 0
    brands: dict[str, dict[str, Any]] = field(default_factory=dict)
    profiles: dict[str, dict[str, Any]] = field(default_factory=dict)
    changelog: list[dict[str, Any]] = field(default_factory=list)  # the entries of changelog.json (a change of a frozen value is told there)
    problems: list[str] = field(default_factory=list)

    # ---- what is in it
    def brand_name(self, brand: str) -> str:
        return (self.brands.get(brand) or {}).get("name") or brand

    def models(self, skip: frozenset[str] = LEGACY_BRANDS) -> list[tuple[dict[str, Any], dict[str, Any]]]:
        """(profile, variant) of every model that can be added here (the battery side can be measured, or it is not known) and is not on the old route,
        by brand, model and the order of the variants."""
        out = []
        for p in sorted(self.profiles.values(), key=lambda p: (self.brand_name(p["brand"]).lower(), p["model"].lower())):
            if p["brand"] in skip:
                continue
            out += [(p, v) for v in measurable_variants(p)]
        return out

    @staticmethod
    def can_be_measured(profile: dict[str, Any]) -> bool:
        """The battery side of at least one version can be measured, or that is not known."""
        return bool(measurable_variants(profile))

    def variant(self, profile_id: str, variant_id: str | None) -> tuple[dict[str, Any], dict[str, Any]] | None:
        p = self.profiles.get(profile_id)
        if p is None:
            return None
        for v in p["variants"]:
            if v["id"] == variant_id:
                return p, v
        return None

    def label(self, profile: dict[str, Any], variant: dict[str, Any]) -> str:
        parts = [self.brand_name(profile["brand"]), profile["model"]]
        if variant["name"] and variant["name"] != profile["model"]:
            parts.append(variant["name"])
        return " ".join(parts)

    def warranty_text(self, profile_id: str, variant_id: str | None) -> dict[str, str] | None:
        """The warranty text of the model if it has its own, otherwise the one of the brand (``{"en", "nl", "de"}``)."""
        found = self.variant(profile_id, variant_id)
        if found is None:
            return None
        p, v = found
        own = (v.get("warranty") or {}).get("text")
        text = own or ((self.brands.get(p["brand"]) or {}).get("warranty") or {}).get("text")
        return dict(text) if text else None

    def with_names(self) -> dict[str, Any]:
        return {"set_version": self.set_version, "brands": sorted(self.brands), "profiles": sorted(self.profiles)}


def effective_dc(profile: dict[str, Any], variant: dict[str, Any] | None, connection_id: str | None = None) -> bool | None:
    """True: the battery side (DC) can be measured. False: it can not. None: not known. A variant can say it itself."""
    if variant is not None and "meetbaar" in variant:
        return SIDES[variant["meetbaar"]]
    conns = [c for c in profile["connections"] if connection_id is None or c["id"] == connection_id]
    values = {SIDES[c["meetbaar"]] for c in conns}
    return values.pop() if len(values) == 1 else None


def measurable_variants(profile: dict[str, Any], connection_id: str | None = None) -> list[dict[str, Any]]:
    """The variants whose battery side (DC) can be measured, or of which that is not known."""
    return [v for v in profile["variants"] if effective_dc(profile, v, connection_id) is not False]


def _found_dc(profile: dict[str, Any], variant: dict[str, Any] | None, connection_id: str) -> bool | None:
    """``effective_dc`` of a battery that was found. The version is not known: what all versions say, or None when they differ."""
    values = {effective_dc(profile, v, connection_id) for v in ([variant] if variant else profile["variants"])}
    return values.pop() if len(values) == 1 else None


def preset(variant: dict[str, Any], packs: int = 1) -> dict[str, float]:
    """The factory data of a variant for the settings of a battery; what the profile does not know is left out."""
    from .const import CONF_CYCLE_EOL, CONF_CYCLE_LIFE, CONF_NOMINAL_KWH, CONF_RESERVE_KWH, CONF_WARRANTY_YEARS

    cap, war = variant["capacity"], variant["warranty"]
    times = max(1, int(packs)) if cap.get("per_pack") else 1
    out: dict[str, float] = {}
    for key, value in ((CONF_NOMINAL_KWH, cap["nominal_kwh"]), (CONF_RESERVE_KWH, cap["reserve_kwh"])):
        if value is not None:
            out[key] = round(value * times, 3)
    for key, value in ((CONF_CYCLE_LIFE, war["cycles"]), (CONF_CYCLE_EOL, war["eol_pct"]), (CONF_WARRANTY_YEARS, war["years"])):
        if value is not None:
            out[key] = float(value)
    return out


def warranty_limit(variant: dict[str, Any]) -> float | None:
    """The percentage the warranty terms really promise: only one that was confirmed by a source of the manufacturer (``frozen``). The percentage of an
    unconfirmed profile (a Marstek has one: the terms of Marstek name none) is only used for the expected line, never as a warranty limit."""
    value = variant["warranty"]["eol_pct"]
    return float(value) if value is not None and "eol_pct" in variant.get("frozen", {}) else None


def uses_pair(profile: dict[str, Any]) -> bool:
    """True when the model has a sensor for charging and one for discharging, not one with a sign."""
    return any("power_dc_charge" in c["roles"] and "power_dc" not in c["roles"] for c in profile["connections"])


def unknown_keys(variant: dict[str, Any]) -> list[str]:
    """The settings the profile does not know (capacity, reserve, warranty years, cycles, percentage after the cycles): the user fills them in."""
    from .const import CONF_CYCLE_EOL, CONF_CYCLE_LIFE, CONF_NOMINAL_KWH, CONF_RESERVE_KWH, CONF_WARRANTY_YEARS

    have = preset(variant)
    return [k for k in (CONF_NOMINAL_KWH, CONF_RESERVE_KWH, CONF_WARRANTY_YEARS, CONF_CYCLE_LIFE, CONF_CYCLE_EOL) if k not in have]


def known_numbers(variant: dict[str, Any]) -> bool:
    return variant["capacity"]["nominal_kwh"] is not None and variant["capacity"]["reserve_kwh"] is not None


# ---------------------------------------------------------------- frozen values (3.0.0)
# A value confirmed by a source of the manufacturer (data sheet, warranty terms, manual) is frozen: ``frozen`` of the variant names the field, the
# source and the date. A frozen value is the truth. Reports of users cannot change it. Only a newer source of the manufacturer can, and the change
# is told in the changelog of the set (``changes``: profile, variant, field, source).
FROZEN_FIELDS = {"nominal_kwh": ("capacity", "nominal_kwh"), "reserve_kwh": ("capacity", "reserve_kwh"), "years": ("warranty", "years"),
                 "cycles": ("warranty", "cycles"), "eol_pct": ("warranty", "eol_pct")}


def _value(variant: dict[str, Any], field_name: str) -> Any:
    block, key = FROZEN_FIELDS[field_name]
    return variant[block][key]


def check_frozen(profile: dict[str, Any]) -> list[str]:
    """A frozen field needs a value."""
    bad = []
    for v in profile["variants"]:
        for name in v.get("frozen", {}):
            if _value(v, name) is None:
                bad.append(f"{profile['id']}/{v['id']}: {name} is frozen but has no value")
    return bad


def check_change(old: "Catalog", new: "Catalog") -> list[str]:
    """What a new set may not do to the frozen values of the set that is in use: remove or unfreeze them, change them without a newer source and date
    and a line in its changelog, or take back the date."""
    bad: list[str] = []
    told = {(c.get("profile"), c.get("variant"), c.get("field")): c.get("source") for e in new.changelog if e.get("set_version") == new.set_version for c in e.get("changes", [])}
    for pid, op in old.profiles.items():
        np_ = new.profiles.get(pid)
        for ov in op["variants"]:
            if not ov.get("frozen"):
                continue
            nv = next((v for v in (np_["variants"] if np_ else []) if v["id"] == ov["id"]), None)
            if nv is None:
                bad.append(f"{pid}/{ov['id']}: a variant with frozen values is gone")
                continue
            for name, was in ov["frozen"].items():
                now = nv.get("frozen", {}).get(name)
                if now is None:
                    bad.append(f"{pid}/{ov['id']}: {name} is no longer frozen")
                elif now["date"] < was["date"]:
                    bad.append(f"{pid}/{ov['id']}: the date of {name} went back")
                elif _value(nv, name) != _value(ov, name):
                    if not now["date"] > was["date"] or now["source"] == was["source"]:
                        bad.append(f"{pid}/{ov['id']}: {name} changed without a newer source")
                    elif told.get((pid, ov["id"], name)) != now["source"]:
                        bad.append(f"{pid}/{ov['id']}: the change of {name} is not in the changelog with its source")
    return bad


# ---------------------------------------------------------------- reading a set
def build(texts: dict[str, str], schemas: dict[str, dict[str, Any]]) -> Catalog:
    """A catalog from the texts of the files (path -> text). Files that are not JSON or do not fit the schema are left out, with a note."""
    cat = Catalog()
    try:
        index = json.loads(texts["index.json"])
    except (KeyError, ValueError):
        cat.problems.append("index.json: not usable")
        return cat
    if not isinstance(index, dict) or index.get("schema_version") != SCHEMA_VERSION or not isinstance(index.get("set_version"), int):
        cat.problems.append("index.json: not a set of this version")
        return cat
    cat.set_version = index["set_version"]
    for path, kind in [(f"brands/{b}.json", "brand") for b in index.get("brands", []) if isinstance(b, str)] + [
        (p.get("file"), "profile") for p in index.get("profiles", []) if isinstance(p, dict)
    ]:
        if not isinstance(path, str) or not PATH_OK.match(path) or path not in texts:
            cat.problems.append(f"{path}: not in the set")
            continue
        try:
            data = json.loads(texts[path])
        except ValueError:
            cat.problems.append(f"{path}: not JSON")
            continue
        schema = schemas[kind]
        problems = check(data, schema, schema)
        if problems:
            cat.problems.append(f"{path}: {problems[0]}")
        elif kind == "brand":
            cat.brands[data["id"]] = data
        elif check_frozen(data):
            cat.problems.append(f"{path}: {check_frozen(data)[0]}")
        else:
            cat.profiles[data["id"]] = data
    try:
        log = json.loads(texts.get("changelog.json", "{}"))
        cat.changelog = [e for e in log.get("entries", []) if isinstance(e, dict)]
    except (ValueError, AttributeError):
        cat.changelog = []
    return cat


def wanted_paths(index: Any) -> list[str] | None:
    """The files an index asks for, or None when the index is not usable (or asks for something it should not)."""
    if not isinstance(index, dict) or index.get("schema_version") != SCHEMA_VERSION or not isinstance(index.get("set_version"), int):
        return None
    paths = [f"brands/{b}.json" for b in index.get("brands", []) if isinstance(b, str)] + [
        p.get("file") for p in index.get("profiles", []) if isinstance(p, dict)
    ]
    if len(paths) > MAX_FILES or not all(isinstance(p, str) and PATH_OK.match(p) for p in paths):
        return None
    return paths


def load_schemas(base: Path = DATA_DIR) -> dict[str, dict[str, Any]]:
    return {
        "profile": json.loads((base / "schema" / "profile.schema.json").read_text(encoding="utf-8")),
        "brand": json.loads((base / "schema" / "brand.schema.json").read_text(encoding="utf-8")),
    }


def read_dir(base: Path = DATA_DIR) -> Catalog:
    """The built-in copy (or any folder with the layout of the repository)."""
    texts = {}
    for f in base.rglob("*.json"):
        texts[f.relative_to(base).as_posix()] = f.read_text(encoding="utf-8")
    return build(texts, load_schemas(base))


# ---------------------------------------------------------------- finding batteries by profile
@dataclass(frozen=True)
class ProfileCandidate:
    name: str
    soc_entity: str
    power_entity: str
    profile_id: str
    variant: str | None
    connection: str
    dc: bool | None  # of the power sensor that was found: True = battery side, None = not known (False = AC side: never offered)
    power_discharge: str = ""  # a battery with two power sensors (charging, discharging; both positive): the second one (``power_entity`` is the first)


def _tail_match(text: str, key: str) -> bool:
    return text == key or text.endswith("_" + key)


def _role_hit(role: dict[str, Any], entity: dict[str, Any]) -> str | None:
    """The part of the object id in front of the key ("" when the key is the whole id), or None when the entity is not this role."""
    if entity["entity_id"].split(".")[0] != role["domain"]:
        return None
    object_id = entity["entity_id"].split(".", 1)[1]
    if "pattern" in role:
        return "" if re.search(role["pattern"], object_id) else None
    ways = role.get("match") or "object_id_end"
    keys = [role["key"]] if isinstance(role["key"], str) else role["key"]  # one key, or alternatives (the first that fits)
    for way in ([ways] if isinstance(ways, str) else ways):
        text = (entity.get("unique_id") or "") if way == "unique_id_end" else object_id
        for key in keys:
            if _tail_match(text, key):
                return text[: len(text) - len(key)].rstrip("_")
    return None


def _same_group(a: dict[str, Any], b: dict[str, Any], hit_a: str, hit_b: str) -> bool:
    if a.get("device_id") or b.get("device_id"):
        return a.get("device_id") == b.get("device_id")
    return hit_a == hit_b  # no device: the same words in front of the key


def find(catalog: Catalog, entities: list[dict[str, Any]], exclude_soc: set[str] | frozenset[str] = frozenset(),
         skip: frozenset[str] = LEGACY_BRANDS) -> list[ProfileCandidate]:
    """The batteries of the models in the catalog (without the old route) that are in ``entities``.

    ``entities``: dicts with ``entity_id``, ``platform``, ``unique_id``, ``device_id`` and ``device_text`` (name, model and maker of the device).
    A battery needs its charge sensor and a power sensor of the battery side (DC) of the same device. A battery that can only be measured on the
    AC side, or not at all, is left out (3.1.0)."""
    found: list[ProfileCandidate] = []
    used_power: set[str] = set()
    for p in sorted(catalog.profiles.values(), key=lambda p: p["id"]):
        if p["brand"] in skip:
            continue
        for conn in p["connections"]:
            roles = conn["roles"]
            plats = conn["integrations"]
            only = conn.get("device_match")  # only the devices whose text fits (a battery that has an aggregate device next to its own devices)
            pool = [e for e in entities if (not plats or e.get("platform") in plats)
                    and (not only or re.search(only, re.sub(r"\s+", "_", (e.get("device_text") or "").lower())))]
            socs = [(e, h) for e in pool if e["entity_id"] not in exclude_soc and (h := _role_hit(roles["soc"], e)) is not None]
            for soc, hit in sorted(socs, key=lambda x: x[0]["entity_id"]):
                if "power_dc_charge" in roles and "power_dc_discharge" in roles and "power_dc" not in roles:
                    # two power sensors, one for charging and one for discharging (3.0.0): both are needed
                    pair = []
                    for name in ("power_dc_charge", "power_dc_discharge"):
                        pair.append(next((e for e in pool if (h := _role_hit(roles[name], e)) is not None and e["entity_id"] != soc["entity_id"]
                                          and e["entity_id"] not in used_power and _same_group(soc, e, hit, h)), None))
                    if pair[0] is None or pair[1] is None:
                        continue
                    text = re.sub(r"\s+", "_", (soc.get("device_text") or "").lower())
                    variant = next((v for v in p["variants"] if v.get("match") and re.search(v["match"], text)), None)
                    dc = _found_dc(p, variant, conn["id"])
                    if dc is False:
                        continue
                    used_power.update(e["entity_id"] for e in pair)
                    name = soc.get("device_name") or (catalog.label(p, variant) if variant else f"{catalog.brand_name(p['brand'])} {p['model']}")
                    found.append(ProfileCandidate(name, soc["entity_id"], pair[0]["entity_id"], p["id"], variant["id"] if variant else None, conn["id"],
                                                  dc, pair[1]["entity_id"]))
                    continue
                if "power_dc" not in roles:
                    continue
                power = next((e for e in pool if (h := _role_hit(roles["power_dc"], e)) is not None and e["entity_id"] != soc["entity_id"]
                              and e["entity_id"] not in used_power and _same_group(soc, e, hit, h)), None)
                if power is None:
                    continue
                text = re.sub(r"\s+", "_", (soc.get("device_text") or "").lower())
                variant = next((v for v in p["variants"] if v.get("match") and re.search(v["match"], text)), None)
                dc = _found_dc(p, variant, conn["id"])
                if dc is False:
                    continue
                used_power.add(power["entity_id"])
                name = soc.get("device_name") or (catalog.label(p, variant) if variant else f"{catalog.brand_name(p['brand'])} {p['model']}")
                found.append(ProfileCandidate(name, soc["entity_id"], power["entity_id"], p["id"], variant["id"] if variant else None, conn["id"], dc))
    return found


def not_measurable(catalog: Catalog, entities: list[dict[str, Any]], skip: frozenset[str] = LEGACY_BRANDS) -> set[str]:
    """The sensors of batteries that the catalog knows and whose battery side (DC) can not be measured: the search by name must not offer them either.

    Only a profile that names its integration counts. The sensors of that integration on the same device go along; a device that also fits a
    profile that can be measured (or of which that is not known) is left alone."""
    no: set[tuple[str, str]] = set()
    yes: set[tuple[str, str]] = set()
    for p in catalog.profiles.values():
        if p["brand"] in skip:
            continue
        for conn in p["connections"]:
            for e in entities:
                if e.get("platform") not in conn["integrations"] or _role_hit(conn["roles"]["soc"], e) is None:
                    continue
                text = re.sub(r"\s+", "_", (e.get("device_text") or "").lower())
                if conn.get("device_match") and not re.search(conn["device_match"], text):
                    continue
                variant = next((v for v in p["variants"] if v.get("match") and re.search(v["match"], text)), None)
                (no if _found_dc(p, variant, conn["id"]) is False else yes).add((e["platform"], e.get("device_id") or e["entity_id"]))
    return {e["entity_id"] for e in entities if (e.get("platform"), e.get("device_id") or e["entity_id"]) in no - yes}


# ---------------------------------------------------------------- a battery with a charging and a discharging power sensor
_POWER_UNIT = {"W": 1.0, "kW": 1000.0, "mW": 0.001}


def watts(value: Any, unit: str | None) -> float | None:
    """A power value in W (W, kW or mW); None when it is not a number."""
    try:
        return float(value) * _POWER_UNIT.get(unit or "", 1.0)
    except (TypeError, ValueError):
        return None


def net_power(charge_w: float | None, discharge_w: float | None) -> float | None:
    """The net DC power of a battery with two power sensors, both positive: plus is charging. None when one of them is missing."""
    if charge_w is None or discharge_w is None:
        return None
    return round(charge_w - discharge_w, 1)


# ---------------------------------------------------------------- sharing a profile (3.0.0)
def sensor_tail(entity_id: str, device_name: str | None) -> str:
    """The end of an entity id without the name of the device in front of it (letters, digits and underscores only). The user sees it and can change it."""
    oid = entity_id.split(".", 1)[-1].lower()
    slug = re.sub(r"[^a-z0-9]+", "_", (device_name or "").lower()).strip("_")
    if slug and oid.startswith(slug + "_") and len(oid) > len(slug) + 1:
        oid = oid[len(slug) + 1:]
    return re.sub(r"[^a-z0-9_]", "", oid)[:60]
