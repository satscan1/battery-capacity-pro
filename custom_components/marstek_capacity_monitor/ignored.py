"""Batteries the owner does not want to hear about (3.0.0, button "Ignore" at "Add battery").

An ignored battery is a charge sensor that the scan of the button row finds but that is not measured. It no longer counts for the
blue dot and no longer shows in the list behind (i). The add form of Home Assistant is not changed. Settings can put it back.
One list for the installation; nothing of the measurements or the settings of a battery is touched."""
from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers.storage import Store

from .const import DOMAIN

KEY = f"{DOMAIN}_ignored"


class Ignored:
    def __init__(self, hass: HomeAssistant) -> None:
        self.hass = hass
        self.ids: list[str] = []
        self._store: Store = Store(hass, 1, f"{DOMAIN}.ignored")

    async def async_load(self) -> None:
        data = await self._store.async_load() or {}
        self.ids = [str(e) for e in data.get("soc_entities", []) if e]

    async def async_add(self, soc_entity: str) -> None:
        if soc_entity and soc_entity not in self.ids:
            self.ids.append(soc_entity)
            await self._store.async_save({"soc_entities": self.ids})

    async def async_remove(self, soc_entity: str) -> None:
        if soc_entity in self.ids:
            self.ids.remove(soc_entity)
            await self._store.async_save({"soc_entities": self.ids})


async def async_setup_ignored(hass: HomeAssistant) -> Ignored:
    ignored = Ignored(hass)
    await ignored.async_load()
    hass.data[KEY] = ignored
    return ignored


def ignored_ids(hass: HomeAssistant) -> set[str]:
    item: Any = hass.data.get(KEY)
    return set(item.ids) if item else set()
