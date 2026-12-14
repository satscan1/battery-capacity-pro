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

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.event import async_call_later, async_track_time_interval
from homeassistant.helpers.storage import Store

from . import profiles as P
from .const import DOMAIN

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

        async_track_time_interval(self.hass, tick, timedelta(seconds=EVERY_S))
        async_call_later(self.hass, FIRST_S, tick)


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
