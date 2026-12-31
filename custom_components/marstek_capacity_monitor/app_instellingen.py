"""The settings for the whole app: which phones, which kinds of messages, the colours of Home Assistant, and the experiment Cell temperature.

One list for the installation, in a file of its own next to the one of the EMS. Nothing of the measurements or the settings of a battery is touched, and a change never starts the measuring again. An older version of the app
does not know the file and leaves it alone. The side bar is not here: that is the setting every battery already has."""
from __future__ import annotations

import asyncio
import logging
import re
from typing import Any

from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.storage import Store

from .const import CONF_TEMP_MAX_ENTITY, CONF_TEMP_MIN_ENTITY, DOMAIN, KIND_CELLS, KIND_SOC

_LOGGER = logging.getLogger(__name__)
KEY = f"{DOMAIN}_app"
SOORTEN = (KIND_SOC, KIND_CELLS, "critical")
BEWAAR_S = 1
CALL_TIMEOUT_S = 30
_DIENST = re.compile(r"^mobile_app_[a-z0-9_]{1,80}$")

TEST = {
    "nl": "Dit is een testmelding van Battery Capacity Pro. Als je dit leest, komen de meldingen aan.",
    "en": "This is a test message from Battery Capacity Pro. If you read this, the messages arrive.",
    "de": "Das ist eine Testnachricht von Battery Capacity Pro. Wenn du das liest, kommen die Meldungen an.",
}


class AppInstellingen:
    def __init__(self, hass: HomeAssistant) -> None:
        self.hass = hass
        self.telefoons: list[str] | None = None  # None = nobody chose yet: every phone, also one that is added later
        self.soorten: dict[str, bool] = dict.fromkeys(SOORTEN, True)
        self.volg_ha_kleuren = False
        self.celtemperatuur = False
        self._store: Store = Store(hass, 1, f"{DOMAIN}.app")
        self._luisteraars: list[Any] = []

    def _data(self) -> dict[str, Any]:
        return {"telefoons": self.telefoons, "soorten": dict(self.soorten), "volg_ha_kleuren": self.volg_ha_kleuren, "celtemperatuur": self.celtemperatuur}

    async def async_load(self) -> None:
        data = await self._store.async_load()
        if not isinstance(data, dict):
            # The first start with this version: Cell temperature is on where its sensors are in use already, and off for a new installation
            self.celtemperatuur = self._gebruikt_temperatuur()
            self._store.async_delay_save(self._data, BEWAAR_S)
            return
        tel = data.get("telefoons")
        self.telefoons = [str(t) for t in tel if _DIENST.match(str(t))] if isinstance(tel, list) else None
        soorten = data.get("soorten") if isinstance(data.get("soorten"), dict) else {}
        self.soorten = {k: soorten.get(k) is not False for k in SOORTEN}
        self.volg_ha_kleuren, self.celtemperatuur = data.get("volg_ha_kleuren") is True, data.get("celtemperatuur") is True

    def _gebruikt_temperatuur(self) -> bool:
        if self.hass.data.get(f"{DOMAIN}_late"):  # loaded while Home Assistant already ran: the first battery is being added now
            return False
        return any({**e.data, **e.options}.get(k) for e in self.hass.config_entries.async_entries(DOMAIN) if e.data.get("battery_id") != "demo" for k in (CONF_TEMP_MAX_ENTITY, CONF_TEMP_MIN_ENTITY))

    @callback
    def zet(self, nieuw: dict[str, Any]) -> None:
        """Take over values that were checked (``fout``). Stored a moment later, so a row of taps is written once."""
        for k, v in nieuw.items():
            setattr(self, k, {**self.soorten, **v} if k == "soorten" else v)
        self._store.async_delay_save(self._data, BEWAAR_S)
        for cb in list(self._luisteraars):
            cb()

    def waarde(self, k: str) -> Any:
        v = getattr(self, k)
        return dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v

    def fout(self, k: str, v: Any) -> bool:
        """True when ``v`` cannot be the value of setting ``k``."""
        if k == "telefoons":
            mag = {*self.gevonden(), *(self.telefoons or [])}
            return v is not None and (not isinstance(v, list) or any(not isinstance(t, str) or not _DIENST.match(t) or t not in mag for t in v))
        if k == "soorten":
            return not isinstance(v, dict) or any(s not in SOORTEN or not isinstance(a, bool) for s, a in v.items())
        return k not in ("volg_ha_kleuren", "celtemperatuur") or not isinstance(v, bool)

    @callback
    def luister(self, cb: Any) -> Any:
        self._luisteraars.append(cb)
        return lambda: self._luisteraars.remove(cb) if cb in self._luisteraars else None

    def scherm(self) -> dict[str, bool]:
        """What every screen needs to draw itself; nothing private, so everybody may read it."""
        return {"volg_ha_kleuren": self.volg_ha_kleuren, "celtemperatuur": self.celtemperatuur}

    # ---- phones
    def gevonden(self) -> list[str]:
        """The phones Home Assistant can send a message to now (``mobile_app_<phone>``)."""
        return sorted(n for n in self.hass.services.async_services().get("notify", {}) if _DIENST.match(n))

    def mag(self, telefoons: list[str], soort: str) -> list[str]:
        """Which of these phones get a message of this kind."""
        if self.soorten.get(soort) is False:
            return []
        return telefoons if self.telefoons is None else [t for t in telefoons if t in self.telefoons]

    def lijst(self) -> list[dict[str, Any]]:
        """Every phone with its own name, chosen or not. A chosen phone that is not there now stays in the list."""
        from homeassistant.helpers import device_registry as dr

        namen, reg = {}, dr.async_get(self.hass)
        for d in reg.devices:  # the way Home Assistant asks for (``.values()`` stops in 2027.9); an older version gives the ids here
            dev = reg.async_get(d) if isinstance(d, str) else d
            if any(i[0] == "mobile_app" for i in dev.identifiers) and dev.name:
                namen["mobile_app_" + re.sub(r"[^a-z0-9]+", "_", str(dev.name).lower()).strip("_")] = str(dev.name_by_user or dev.name)
        er_nu = self.gevonden()
        return [{"dienst": d, "naam": namen.get(d) or d.removeprefix("mobile_app_").replace("_", " "), "gekozen": self.telefoons is None or d in self.telefoons, "gevonden": d in er_nu}
                for d in sorted({*er_nu, *(self.telefoons or [])})]

    async def async_test(self, lang: str) -> list[dict[str, Any]]:
        """The test message to the chosen phones, whatever kinds are on. Says per phone what happened."""
        from . import advice

        async def een(t: dict[str, Any]) -> dict[str, Any]:
            uit = {"dienst": t["dienst"], "naam": t["naam"], "ok": False, "reden": ""}
            if not t["gevonden"]:
                return {**uit, "reden": "niet_gevonden"}
            try:
                async with asyncio.timeout(CALL_TIMEOUT_S):
                    await self.hass.services.async_call("notify", t["dienst"], {"title": advice.TITLE, "message": TEST.get(lang, TEST["en"]), "data": {"tag": f"{DOMAIN}_test"}}, blocking=True)
            except TimeoutError:
                return {**uit, "reden": "time_out"}
            except Exception as err:  # noqa: BLE001 - a phone that is off must not stop the others
                _LOGGER.warning("Test message to %s not delivered: %s", t["dienst"], err)
                return {**uit, "reden": (str(err) or type(err).__name__)[:120]}
            return {**uit, "ok": True}

        return list(await asyncio.gather(*(een(t) for t in self.lijst() if t["gekozen"])))


async def async_setup_app(hass: HomeAssistant) -> AppInstellingen:
    app = AppInstellingen(hass)
    await app.async_load()
    hass.data[KEY] = app
    return app


def get_app(hass: HomeAssistant) -> AppInstellingen | None:
    return getattr(hass, "data", {}).get(KEY)


def phones_for(hass: HomeAssistant, telefoons: list[str], soort: str) -> list[str]:
    """The phones that get a new message of this kind: the chosen ones, and none when this kind is off."""
    app = get_app(hass)
    return app.mag(telefoons, soort) if app is not None else telefoons
