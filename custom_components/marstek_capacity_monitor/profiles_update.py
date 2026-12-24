"""The battery profiles in Home Assistant (3.0.0, klus 3): the built-in set, a cache of a newer set, the daily fetch, and the search.

The built-in copy (``profile_data/``) always works, also without internet. Five minutes after the start and then every 24 hours the index of
``satscan-battery-profiles`` is fetched; only when its ``set_version`` is higher, the files of the set are fetched too. A set is used only when
every file of it fits the schema: otherwise nothing changes. A new set is used at once for batteries that are added later. Batteries that are
already measured never change by themselves: their numbers were copied into their settings when they were added. Nothing of the user is sent."""
from __future__ import annotations

import json
import logging
from datetime import timedelta
from typing import Any, Awaitable, Callable

from homeassistant.const import EVENT_HOMEASSISTANT_STOP
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.event import async_call_later, async_track_time_interval
from homeassistant.helpers.storage import Store

from . import profiles as P
from .const import CONF_PROFILE_VARIANT, DOMAIN, MODEL_OTHER

_LOGGER = logging.getLogger(__name__)

KEY = f"{DOMAIN}_profiles"
BASE_URL = "https://raw.githubusercontent.com/satscan1/satscan-battery-profiles/main/"
FIRST_S = 300
EVERY_S = 86400
TIMEOUT_S = 20
MAX_BYTES = 300_000
SKIP_PLATFORMS = (DOMAIN, "mobile_app")


class ProfileBook:
    def __init__(self, hass: HomeAssistant) -> None:
        self.hass = hass
        self.catalog = P.Catalog()
        self.last = "never"  # never | same | updated | failed
        self._store: Store = Store(hass, 1, f"{DOMAIN}.profiles")
        self._schemas: dict[str, Any] = {}
        self._clocks: list[Any] = []

    async def async_load(self) -> None:
        self._schemas = await self.hass.async_add_executor_job(P.load_schemas)
        bundled = await self.hass.async_add_executor_job(P.read_dir)
        self.catalog = bundled
        cached = await self._store.async_load()
        files = cached.get("files") if isinstance(cached, dict) else None
        if isinstance(files, dict):
            cat = P.build({str(k): str(v) for k, v in files.items()}, self._schemas)
            if not cat.problems and cat.set_version > bundled.set_version and not P.check_change(bundled, cat):
                self.catalog = cat

    async def async_refresh(self, get_text: Callable[[str], Awaitable[str]] | None = None) -> str:
        """Fetch the index and, when the set is newer, the set. Returns ``same``, ``updated`` or ``failed``; never raises."""
        get = get_text or self._get
        try:
            index_text = await get("index.json")
            index = json.loads(index_text)
            paths = P.wanted_paths(index)
            if paths is None:
                return self._done("failed")
            if index["set_version"] <= self.catalog.set_version:
                return self._done("same")
            texts = {"index.json": index_text}
            for path in paths:
                texts[path] = await get(path)
            cat = P.build(texts, self._schemas)
            if cat.problems or cat.set_version != index["set_version"]:
                _LOGGER.debug("Battery profiles: the new set is not used: %s", cat.problems[:1])
                return self._done("failed")
            if P.check_change(self.catalog, cat):  # it changes a frozen value without a newer source of the manufacturer
                _LOGGER.debug("Battery profiles: the new set is not used: %s", P.check_change(self.catalog, cat)[:1])
                return self._done("failed")
            await self._store.async_save({"files": texts})
            self.catalog = cat
            return self._done("updated")
        except Exception as err:  # noqa: BLE001 - offline, a bad answer, anything: the set that works stays
            _LOGGER.debug("Battery profiles: not updated (%s)", type(err).__name__)
            return self._done("failed")

    def _done(self, result: str) -> str:
        self.last = result
        return result

    async def _get(self, path: str) -> str:
        from aiohttp import ClientTimeout
        from homeassistant.helpers.aiohttp_client import async_get_clientsession

        async with async_get_clientsession(self.hass).get(BASE_URL + path, timeout=ClientTimeout(total=TIMEOUT_S)) as response:
            if response.status != 200:
                raise ValueError(response.status)
            data = await response.content.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("too large")
        return data.decode("utf-8")

    def start(self) -> None:
        async def tick(_now: Any = None) -> None:
            await self.async_refresh()

        self._clocks = [async_track_time_interval(self.hass, tick, timedelta(seconds=EVERY_S)), async_call_later(self.hass, FIRST_S, tick)]
        self.hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STOP, self.stop)

    @callback
    def stop(self, _event: Any = None) -> None:
        """Home Assistant stops: no clock of ours keeps running."""
        while self._clocks:
            self._clocks.pop()()


async def async_setup_profiles(hass: HomeAssistant) -> ProfileBook:
    book = hass.data.get(KEY)
    if book is None:  # (the add form may have loaded them already)
        book = ProfileBook(hass)
        await book.async_load()
        hass.data[KEY] = book
    book.start()
    return book


async def async_ensure_catalog(hass: HomeAssistant) -> None:
    """Make sure the profiles are loaded: the add form can open before the integration is set up (the very first battery)."""
    if KEY not in hass.data:
        book = ProfileBook(hass)
        await book.async_load()
        hass.data.setdefault(KEY, book)


def get_catalog(hass: HomeAssistant) -> P.Catalog:
    book = hass.data.get(KEY)
    return book.catalog if book else P.Catalog()


def entity_records(hass: HomeAssistant) -> list[dict[str, Any]]:
    """The sensors of Home Assistant in the form that ``profiles.find`` reads."""
    ent_reg, dev_reg = er.async_get(hass), dr.async_get(hass)
    out = []
    for state in hass.states.async_all("sensor"):
        entry = ent_reg.async_get(state.entity_id)
        if entry is None or entry.platform in SKIP_PLATFORMS:
            continue
        dev = dev_reg.async_get(entry.device_id) if entry.device_id else None
        text = " ".join(str(x) for x in ((dev.name_by_user, dev.name, dev.model, dev.manufacturer) if dev else ()) if x)
        out.append({"entity_id": state.entity_id, "platform": entry.platform, "unique_id": entry.unique_id or "", "device_id": entry.device_id,
                    "device_text": text, "device_name": (dev.name_by_user or dev.name) if dev else None})
    return out


def find_profile_candidates(hass: HomeAssistant, exclude_soc: set[str] | frozenset[str] = frozenset()) -> list[P.ProfileCandidate]:
    cat = get_catalog(hass)
    if not cat.models():
        return []
    return P.find(cat, entity_records(hass), exclude_soc)


def not_measurable_sensors(hass: HomeAssistant) -> set[str]:
    """The sensors of batteries that can not be measured on the battery side (3.1.0): not offered, also not by the search by name."""
    cat = get_catalog(hass)
    return P.not_measurable(cat, entity_records(hass)) if cat.profiles else set()


def brand_label(monitor: Any) -> str:
    """The name of the brand of a battery, from the battery profiles (3.1.0), for "For <brand>" on the card and in that report. Empty when the brand is not
    known: a battery that was added with "Other model" and its own numbers. A battery on the old route is a Marstek."""
    catalog = get_catalog(monitor.hass)
    if monitor.profile:
        brand = (catalog.profiles.get(monitor.profile[0]) or {}).get("brand") or monitor.brand_name
        return str((catalog.brands.get(brand) or {}).get("name") or "")
    return "" if monitor.model == MODEL_OTHER else str((catalog.brands.get("marstek") or {}).get("name") or "Marstek")


def other_maker(monitor: Any) -> str | None:
    """None for a Marstek, else the name of the brand; empty when it is not known."""
    brand = brand_label(monitor)
    return None if brand and (not monitor.profile or monitor.brand_name == "marstek") else brand


# What to do when the capacity stays below the red line, for the message on the phone. The app of Marstek only for a Marstek (3.1.0).
_CRITICAL_TODO = {
    "critical": {
        "nl": "Download het Marstek-rapport (knop Rapport op de kaart) en meld het via de Marstek-app.",
        "en": "Download the Marstek report (Report button on the card) and report it via the Marstek app.",
        "de": "Laden Sie den Marstek-Bericht herunter (Taste Bericht auf der Karte) und melden Sie es über die Marstek-App.",
    },
    "critical_brand": {
        "nl": "Download het rapport voor {brand} (knop Rapport op de kaart) en meld het bij {brand} of je verkoper. {warranty}",
        "en": "Download the report for {brand} (Report button on the card) and report it to {brand} or your seller. {warranty}",
        "de": "Lade den Bericht für {brand} herunter (Taste Bericht auf der Karte) und melde es {brand} oder deinem Verkäufer. {warranty}",
    },
    "critical_maker": {
        "nl": "Download het rapport voor de fabrikant (knop Rapport op de kaart) en meld het bij de fabrikant of je verkoper. Controleer je garantievoorwaarden.",
        "en": "Download the report for the manufacturer (Report button on the card) and report it to the manufacturer or your seller. Check your warranty terms.",
        "de": "Lade den Bericht für den Hersteller herunter (Taste Bericht auf der Karte) und melde es dem Hersteller oder deinem Verkäufer. Prüfe deine Garantiebedingungen.",
    },
}


def critical_notice(monitor: Any, lang: str) -> tuple[str, dict[str, str], str]:
    """The message "below the red line" of this battery: the key of its text under Repairs, the words of the brand for that text, and what to do for the
    message on the phone. The warranty text is the one of the model, otherwise the one of the brand. A brand that is not known gets the general text."""
    brand = brand_label(monitor)
    if other_maker(monitor) is None:
        return "critical", {}, _CRITICAL_TODO["critical"][lang]
    catalog = get_catalog(monitor.hass)
    text = None
    if brand:
        variant = monitor.entry.data.get(CONF_PROFILE_VARIANT)
        own = ((catalog.brands.get(monitor.brand_name) or {}).get("warranty") or {}).get("text")  # also when the set does not know this version any more
        text = catalog.warranty_text(monitor.profile[0], variant) or own
    if not text:
        return "critical_maker", {}, _CRITICAL_TODO["critical_maker"][lang]
    words = {"brand": brand, "warranty": text.get(lang) or text["en"]}
    return "critical_brand", words, _CRITICAL_TODO["critical_brand"][lang].format(**words)
