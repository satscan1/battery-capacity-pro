"""What the whole app shares with EMS: its open messages, its check of the installation and its report. The definitions and the rules, without Home Assistant; ``ems_app`` reads and keeps them.

Rules for every value here: unknown is empty (``None``), never 0 and never made up; every time has its zone; no name of a sensor, a phone or a battery; only with "Connect to EMS" on, and never of the demo battery."""
from __future__ import annotations

from typing import Any

try:  # package import (Home Assistant) or flat import (offline tests)
    from . import ems_koppeling as EK
    from . import ems_meldtekst as MT
except ImportError:  # pragma: no cover
    import ems_koppeling as EK  # type: ignore[no-redef]
    import ems_meldtekst as MT  # type: ignore[no-redef]

_N = ("ems_naam", "eenheid")
DEFS: dict[str, dict[str, Any]] = {
    "meldingen": {"ems_naam": "ems.meldingen.battery_capacity_pro", "uit": (*_N, "meldingen"),
                  "tekst": "Hoeveel meldingen van Battery Capacity Pro nu open staan (0 = niets), met per melding wat er is en wat de gebruiker kan doen. Beantwoordt: moet de gebruiker iets doen?"},
    "controle": {"ems_naam": "ems.controle.battery_capacity_pro", "uit": (*_N, "onderdelen"),
                 "tekst": "Hoeveel onderdelen van 'Controleer mijn installatie' oranje of rood zijn, met in 'onderdelen' elk onderdeel. Beantwoordt: klopt de installatie?"},
    "rapport": {"ems_naam": "ems.rapport.battery_capacity_pro", "uit": (*_N, "versie", "delen"), "cadans": EK.CADANS_MEE,
                "tekst": "De cijfers van het rapport van Battery Capacity Pro, per batterij in delen met kolommen en rijen. De waarde is het tijdstip waarop ze gemaakt zijn. Beantwoordt: wat staat er in het rapport?"},
}
KEYS = tuple(DEFS)
LIJSTEN = frozenset({"meldingen", "onderdelen", "delen"})  # only needed live: they stay out of the database
WACHT_S = EK.GRACE_S  # a sensor that gives nothing is a message after this long, so a restart says nothing


def unique_id(key: str, health: bool = False) -> str:
    return EK.health_key(key) if health else EK.sensor_key(key)


def entity_id(key: str, health: bool = False) -> str:
    return f"sensor.{EK.EIGENAAR}_{unique_id(key, health)}"


def all_unique_ids() -> tuple[str, ...]:
    return tuple(unique_id(k, h) for k in KEYS for h in (False, True))


class AppEenheid(EK.Eenheid):
    """One shared value of the whole app; the same behaviour as the ones of a battery, without a battery in it."""

    def __init__(self, key: str) -> None:
        super().__init__("capaciteit", "")
        self.key, self.identiteit = key, {}
        self.eenheid, self.tekst, self.cadans, self.domein = EK.GEEN, DEFS[key]["tekst"], DEFS[key].get("cadans", EK.CADANS), key

    @property
    def ems_naam(self) -> str:
        return DEFS[self.key]["ems_naam"]


# ---- the open messages
# SOORT: id of a message (without the battery) -> its kind for another app. VAN_REPARATIE: kind of a report under Repairs -> the message it becomes; the other messages come from the measuring itself.
SOORT = {"rood": "storing", "geen_gegevens": "storing", "onmogelijk_vermogen": "let_op", "meting_klopt_niet": "let_op", "klopt_model": "let_op", "laadniveaumeter": "let_op", "celbalans": "let_op", "extra_sensoren": "tip"}
VAN_REPARATIE = {"implausible_power": "onmogelijk_vermogen", "check_power": "meting_klopt_niet", "check_model": "klopt_model", "check_model_other": "klopt_model", "extras_found": "extra_sensoren"}
VOLGORDE = tuple(SOORT)


def van_batterij(f: dict[str, Any]) -> list[dict[str, Any]]:
    """The open messages of one battery. ``f``: ``bid``; ``rood`` {sinds, woorden, tekst} when confirmed; ``weg`` (what gives nothing: lading, vermogen, beide, oud), ``weg_sinds`` and ``weg_s`` (how long);
    ``b2500`` (its sensors are the voltage and the current of a B2500); ``soc`` / ``cells`` {level, sinds, woorden}; ``reparaties`` [{soort, sinds, woorden}]: the open reports that nobody ignored; ``genegeerd``: ids that were dismissed."""
    bid, uit = str(f["bid"]), []

    def zet(soort: str, tekst: str, sinds: Any, woorden: Any = None, oorzaak: str | None = None) -> None:
        if soort not in f["genegeerd"]:
            uit.append({"id": f"{soort}_{bid}", "soort": SOORT[soort], "sinds": sinds, **MT.melding(tekst, bid, woorden, oorzaak)})

    if r := f.get("rood"):
        zet("rood", r["tekst"], r["sinds"], r["woorden"])
    if f.get("weg") and f["weg_s"] >= WACHT_S:
        b2500 = f.get("b2500") and f["weg"] in ("vermogen", "beide")
        zet("geen_gegevens", "geen_gegevens_b2500" if b2500 else "geen_gegevens", f["weg_sinds"], None, f["weg"])
    for x in f["reparaties"]:
        if x["soort"] in VAN_REPARATIE:
            zet(VAN_REPARATIE[x["soort"]], x["soort"], x["sinds"], x["woorden"])
    for k, soort in (("soc", "laadniveaumeter"), ("cells", "celbalans")):
        if (h := f.get(k)) and h["level"] in ("letop", "advies"):
            zet(soort, f'{k}_{h["level"]}', h["sinds"], h["woorden"])
    return uit


def op_volgorde(meldingen: list[dict[str, Any]], open_: str | None) -> list[dict[str, Any]]:
    """What does not work first, then what needs attention, then a tip; within a kind the oldest first. With the fields every message has: ``oplosbaar`` is False (nothing can be solved from another app), ``open`` the page with the cards."""
    rang = {"storing": 0, "let_op": 1, "tip": 2}
    return [{**m, "oplosbaar": False, "open": open_} for m in sorted(meldingen, key=lambda m: (rang[m["soort"]], str(m["sinds"] or ""), m["id"]))]


# ---- since when a part of the check has its colour: only when the app itself saw it change
def sinds(oud: list[dict[str, Any]], nieuw: list[tuple[str, str]], nu: str) -> dict[str, str]:
    """``oud``: the parts as they were shared last (with ``sinds``); ``nieuw``: (id, colour). A part that was not there before began at a time nobody saw: empty."""
    was = {str(x.get("id")): x for x in oud if isinstance(x, dict)}
    return {i: s for i, kleur in nieuw if i in was and (s := was[i].get("sinds") if was[i].get("kleur") == kleur else nu)}
