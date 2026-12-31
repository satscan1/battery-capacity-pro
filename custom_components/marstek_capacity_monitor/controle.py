"""Check my installation: the one source for the window, for what is shared with EMS, for the status in the report and for "Report something". Pure: no Home Assistant.

``delen`` says what is wrong or right, in codes. ``voor_scherm`` gives it to the window, with the sensors by their id: the screen fills in their name and what they give now. ``voor_ems`` gives it to another app,
in three languages, without the name of a sensor, a phone or a battery (only the short name, MT1)."""
from __future__ import annotations

from typing import Any

try:  # package import (Home Assistant) or flat import (offline tests)
    from . import indeling as IND
except ImportError:  # pragma: no cover
    import indeling as IND  # type: ignore[no-redef]

T, LANGS = IND.T, IND.LANGS
FIJN = ("gezond", "overgeslagen")  # a shared value with this health is fine
STANDEN = ("measuring", "collecting", "no_recent_data", "sensor_missing")

# ---- what the monitor of one battery says, as codes: the status in the report, "Report something" and the open messages read it from here
def oordeel(loopt: bool, stand: str | None, status: str | None, niveaus: dict[str, str | None]) -> list[str]:
    """In this order: ``loopt_niet`` (alone), ``sensor_weg`` or ``oude_waarden``, the status when it asks for something, and ``soc:…`` / ``cells:…`` with their level."""
    if not loopt:
        return ["loopt_niet"]
    uit = {"sensor_missing": ["sensor_weg"], "no_recent_data": ["oude_waarden"]}.get(stand or "", [])
    if status in ("critical", "attention", "check_model", "check_power"):
        uit = [*uit, status]
    return uit + [f"{k}:{niveaus[k]}" for k in ("soc", "cells") if niveaus.get(k) not in (None, "ok")]


# ---- the window
NAAM: dict[str, T] = {
    "lading": T("Lading", "Charge", "Ladung"), "vermogen": T("Vermogen", "Power", "Leistung"), "meting": T("Meting", "Measuring", "Messung"), "model": T("Model", "Model", "Modell"),
    "cel": T("Celspanning", "Cell voltage", "Zellspannung"), "telefoons": T("Telefoons", "Phones", "Telefone"), "ems": next(r["naam"] for r in IND.REGELS if r["id"] == "y_ems"),
}
# open reports of Home Assistant (under Repairs): kind -> (the part it is about, the settings row where it is solved, its id for another app; the matching message in ``ems.meldingen`` starts with the same id)
MELDING: dict[str, tuple[str, str, str]] = {
    "check_model": ("model", "b_model", "klopt_model"), "check_model_other": ("model", "b_model", "klopt_model"), "check_power": ("vermogen", "b_sensoren", "meting_klopt_niet"),
    "implausible_power": ("vermogen", "b_sensoren", "onmogelijk_vermogen"), "b2500_no_data": ("vermogen", "b_sensoren", "geen_gegevens"), "extras_found": ("cel", "b_cellen", "extra_sensoren"),
}
# the words in the window, per code. {n0} and {w0}: the name of the first sensor of the part and what it gives now; {w1}: what the second one gives. The screen fills these in.
TEKST: dict[str, T] = {
    "lading:geeft": T("{n0}: {w0}", "{n0}: {w0}", "{n0}: {w0}"),
    "lading:niets": T("De lading geeft geen waarde.", "The charge gives no value.", "Die Ladung liefert keinen Wert."),
    "vermogen:geeft": T("{n0}: {w0}", "{n0}: {w0}", "{n0}: {w0}"),
    "vermogen:niets": T("Het vermogen geeft geen waarde.", "The power gives no value.", "Die Leistung liefert keinen Wert."),
    "meting:herlaadt": T("Meting wordt opnieuw geladen.", "Measuring is being loaded again.", "Messung wird neu geladen."),
    "meting:measuring": T("Het meten werkt.", "Measuring works.", "Das Messen läuft."),
    "meting:collecting": T("Het meten werkt. Er is nog geen volledige ontlading geweest.", "Measuring works. There has been no full discharge yet.", "Das Messen läuft. Es gab noch keine vollständige Entladung."),
    "meting:no_recent_data": T("Er kwamen geen nieuwe waarden in het laatste uur.", "No new values came in during the last hour.", "In der letzten Stunde kamen keine neuen Werte."),
    "meting:sensor_missing": T("Het meten wacht op een sensor.", "Measuring waits for a sensor.", "Das Messen wartet auf einen Sensor."),
    "model:geen": T("Er is nog geen model gekozen.", "No model has been chosen yet.", "Es ist noch kein Modell gewählt."),
    "cel:geeft": T("{w0} tot {w1}", "{w0} to {w1}", "{w0} bis {w1}"),
    "cel:niets": T("{w0} tot {w1}", "{w0} to {w1}", "{w0} bis {w1}"),
    "cel:geen": T("geen sensor", "no sensor", "kein Sensor"),
    "check_model": T("Klopt het model?", "Is the model right?", "Stimmt das Modell?"),
    "check_model_other": T("Klopt het model?", "Is the model right?", "Stimmt das Modell?"),
    "check_power": T("Vermogensensor nakijken", "Check the power sensor", "Leistungssensor prüfen"),
    "implausible_power": T("De vermogensensor geeft onmogelijke waarden", "The power sensor gives impossible values", "Der Leistungssensor liefert unmögliche Werte"),
    "b2500_no_data": T("De B2500 geeft geen spanning of stroom", "The B2500 gives no voltage or current", "Die B2500 liefert keine Spannung oder keinen Strom"),
    "extras_found": T("Extra sensoren gevonden", "Extra sensors found", "Zusätzliche Sensoren gefunden"),
    "telefoons:geen": T("geen toestel gekozen", "no device chosen", "kein Gerät gewählt"),
    "ems:uit": T("Uit: Battery Capacity Pro werkt los van andere apps, zonder extra sensoren en zonder iets van andere apps te lezen.",
                 "Off: Battery Capacity Pro works on its own, without extra sensors and without reading anything from other apps.",
                 "Aus: Battery Capacity Pro arbeitet für sich, ohne zusätzliche Sensoren und ohne etwas aus anderen Apps zu lesen."),
    "ems:mist": T("Een gedeelde waarde ontbreekt.", "A shared value is missing.", "Ein geteilter Wert fehlt."),
    "ems:alleen": T("Aangesloten, geen andere SatScan-app gevonden.", "Connected, no other SatScan app found.", "Verbunden, keine andere SatScan-App gefunden."),
}
# what another app gets instead of the words above, so that no name of a sensor or a phone is shared
DELEN: dict[str, T] = {
    "lading:geeft": T("De lading geeft waarden.", "The charge gives values.", "Die Ladung liefert Werte."),
    "vermogen:geeft": T("Het vermogen geeft waarden.", "The power gives values.", "Die Leistung liefert Werte."),
    "cel:geeft": T("De celspanning geeft waarden.", "The cell voltage gives values.", "Die Zellspannung liefert Werte."),
    "cel:niets": T("De celspanning geeft geen waarde.", "The cell voltage gives no value.", "Die Zellspannung liefert keinen Wert."),
    "cel:geen": T("Er is geen sensor voor de celspanning gekozen.", "No sensor for the cell voltage has been chosen.", "Es ist kein Sensor für die Zellspannung gewählt."),
    "check_power": T("De vermogensensor moet worden nagekeken.", "The power sensor has to be checked.", "Der Leistungssensor muss geprüft werden."),
    "implausible_power": T("De vermogensensor geeft onmogelijke waarden.", "The power sensor gives impossible values.", "Der Leistungssensor liefert unmögliche Werte."),
    "b2500_no_data": T("De B2500 geeft geen spanning of stroom.", "The B2500 gives no voltage or current.", "Der B2500 liefert keine Spannung oder keinen Strom."),
    "extras_found": T("Er zijn extra sensoren gevonden.", "Extra sensors have been found.", "Es wurden zusätzliche Sensoren gefunden."),
    "telefoons:geen": T("Er is geen telefoon gekozen voor meldingen.", "No phone has been chosen for notifications.", "Es ist kein Telefon für Benachrichtigungen gewählt."),
    "telefoons:een": T("Er is 1 telefoon gekozen voor meldingen.", "1 phone has been chosen for notifications.", "Es ist 1 Telefon für Benachrichtigungen gewählt."),
    "telefoons:meer": T("Er zijn {n} telefoons gekozen voor meldingen.", "{n} phones have been chosen for notifications.", "Es sind {n} Telefone für Benachrichtigungen gewählt."),
    "ems:apps": T("Aangesloten. Gevonden: {apps}.", "Connected. Found: {apps}.", "Verbunden. Gefunden: {apps}."),
}
OPLOSSEN = T("Oplossen in Instellingen, bij de tegel {tegel}.", "Fix it in Settings, under the {tegel} tile.", "Beheben in den Einstellungen unter der Kachel {tegel}.")


def delen(bats: list[dict[str, Any]], meldingen: list[dict[str, str]], app: dict[str, Any]) -> list[dict[str, Any]]:
    """Every part of the check, in the order of the window: ``{onderdeel, bat, kleur, code, regel, sensoren}``, and ``vast`` for words that are not ours (a model, a phone, an app).

    ``bats``: per battery ``id``, ``entry_id``, ``loopt``, ``stand``, ``model`` (its name as text or per language), ``sensoren`` {setting: entity id} and ``geeft`` {setting: gives a value now}.
    ``meldingen``: the open reports of Home Assistant that nobody ignored, ``{soort, id}``. ``app``: ``telefoons`` (the names of the chosen ones), ``ems`` (connected), ``ems_mist`` and ``apps``."""
    uit: list[dict[str, Any]] = []

    def zet(onderdeel: str, bat: str | None, kleur: str, code: str, regel: str = "", **bij: Any) -> None:
        uit.append({"onderdeel": onderdeel, "bat": bat, "kleur": kleur, "code": code, "regel": regel, **bij})

    for b in bats:
        s, geeft, wie = b["sensoren"], b["geeft"], b["id"]
        for k, n in (("soc_entity", "lading"), ("power_entity", "vermogen")):
            goed = bool(s.get(k) and geeft.get(k))
            zet(n, wie, "groen" if goed else "rood", f"{n}:{'geeft' if goed else 'niets'}", "" if goed else "b_sensoren", **({"sensoren": [s[k]]} if goed else {}))
        if not b["loopt"]:
            zet("meting", wie, "grijs", "meting:herlaadt")
        elif all(s.get(k) and geeft.get(k) for k in ("soc_entity", "power_entity")):  # with a sensor that gives nothing, the lines above say it already
            stand = b["stand"] if b["stand"] in STANDEN else "collecting"
            stil = bool({"sensor_weg", "oude_waarden"} & {*oordeel(True, stand, None, {})})
            zet("meting", wie, "oranje" if stil else "groen", f"meting:{stand}", "b_sensoren" if stil else "")
        zet("model", wie, "groen" if b["model"] else "grijs", "model:naam" if b["model"] else "model:geen", "" if b["model"] else "b_model", **({"vast": b["model"]} if b["model"] else {}))
        cel = [s.get("cell_min_entity"), s.get("cell_max_entity")]
        goed = all(cel) and bool(geeft.get("cell_min_entity") and geeft.get("cell_max_entity"))
        zet("cel", wie, "groen" if goed else "oranje" if all(cel) else "grijs", "cel:geeft" if goed else "cel:niets" if all(cel) else "cel:geen", "" if goed else "b_cellen", **({"sensoren": cel} if all(cel) else {}))
        for m in meldingen:
            if m["soort"] in MELDING and b["entry_id"] in m["id"]:
                zet(m["soort"], wie, "grijs" if m["soort"] == "extras_found" else "oranje", m["soort"], MELDING[m["soort"]][1])
    tel, apps = list(app["telefoons"]), list(app["apps"])
    zet("telefoons", None, "groen" if tel else "grijs", "telefoons:gekozen" if tel else "telefoons:geen", "" if tel else "n_tel", **({"vast": ", ".join(tel), "aantal": len(tel)} if tel else {}))
    mist = app["ems"] and app["ems_mist"]
    zet("ems", None, "grijs" if not app["ems"] else "oranje" if mist else "groen", "ems:uit" if not app["ems"] else "ems:mist" if mist else "ems:apps" if apps else "ems:alleen",
        "y_ems" if mist or not app["ems"] else "", **({"vast": ", ".join(apps)} if apps else {}))
    return uit


def _taal(x: Any, i: int) -> str:
    return x[LANGS[i]] if isinstance(x, dict) else str(x)


def voor_scherm(rijen: list[dict[str, Any]], lang: str) -> dict[str, Any]:
    """For the window (only an administrator gets it): the words in one language, the sensors by their id."""
    i = LANGS.index(IND.taal_van(lang))
    return {"namen": {**{k: v[i] for k, v in NAAM.items()}, **{k: NAAM[v[0]][i] for k, v in MELDING.items()}},
            "rijen": [{"onderdeel": r["onderdeel"], "bat": r["bat"], "kleur": r["kleur"], "tekst": TEKST[r["code"]][i] if r["code"] in TEKST else _taal(r["vast"], i), "regel": r["regel"], "sensoren": r.get("sensoren") or []}
                      for r in rijen]}


def _ems_tekst(r: dict[str, Any], i: int) -> str:
    code = r["code"]
    if code == "telefoons:gekozen":
        return DELEN["telefoons:een" if r["aantal"] == 1 else "telefoons:meer"][i].format(n=r["aantal"])
    if code == "ems:apps":
        return DELEN[code][i].format(apps=r["vast"])
    return (DELEN.get(code) or TEKST[code])[i] if code in DELEN or code in TEKST else _taal(r["vast"], i)


def ems_id(r: dict[str, Any]) -> str:
    """The id of a part for another app, the same as long as the part exists: ``lading_mt1``, ``telefoons``."""
    soort = MELDING[r["onderdeel"]][2] if r["onderdeel"] in MELDING else r["onderdeel"]
    return f"{soort}_{r['bat']}" if r["bat"] else soort


def oplossen(regel: str) -> dict[str, str] | None:
    """Where it is solved, with the tile of the settings; None when there is nothing to solve."""
    tegel = next((r["tegel"] for r in IND.REGELS if r["id"] == regel), None)
    naam = next((t["naam"] for t in IND.TEGELS if t["id"] == tegel), None)
    return {lg: OPLOSSEN[i].format(tegel=naam[i]) for i, lg in enumerate(LANGS)} if naam else None


def voor_ems(rijen: list[dict[str, Any]], sinds: dict[str, str]) -> tuple[int, list[dict[str, Any]]]:
    """(how many parts are orange or red, the parts in three languages). ``sinds``: id -> the time the app itself saw this colour begin; not known is empty."""
    uit = []
    for r in rijen:
        mis, naam = r["kleur"] in ("oranje", "rood"), NAAM[MELDING[r["onderdeel"]][0] if r["onderdeel"] in MELDING else r["onderdeel"]]
        uit.append({"id": ems_id(r), "naam": {lg: naam[i] + (f" · {str(r['bat']).upper()}" if r["bat"] else "") for i, lg in enumerate(LANGS)}, "kleur": r["kleur"],
                    "tekst": {lg: _ems_tekst(r, i) for i, lg in enumerate(LANGS)}, "oplossen": oplossen(r["regel"]) if mis else None, "sinds": sinds.get(ems_id(r))})
    return sum(1 for x in uit if x["kleur"] in ("oranje", "rood")), uit
