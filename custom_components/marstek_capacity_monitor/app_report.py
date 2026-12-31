"""The report of the whole app (3.1.0): one page with every battery, in the layout of the suite.

No Home Assistant dependency: the integration collects the batteries, this module makes the page. Nothing is stored, and the page holds no data that can be
restored: a back-up is made per battery (``export``). The page holds names and sensor names, so it is only for an administrator.

On top the status of the whole app, then one block per battery; with more than one battery every block can be folded out. Tables run newest first, with the trend
right after the label."""

from __future__ import annotations

from html import escape, unescape
import json
import re
from typing import Any

try:  # package import (Home Assistant) or flat import (offline tests)
    from . import controle as CT
    from . import export as X
except ImportError:  # pragma: no cover
    import controle as CT  # type: ignore[no-redef]
    import export as X  # type: ignore[no-redef]

SHORT = 10  # a longer table shows its newest rows first; a button opens the rest (in the downloaded page too)
PARTS = ("summary", "months", "meas", "soc", "cells", "temps", "settings", "runtime")
SIGN = {"bad": "⛔ ", "wr": "⚠ "}

CSS = (
    X._CSS
    + ".chips a.wr{border-color:var(--wr);color:var(--wr)}.chips a.bad{border-color:var(--bad);color:var(--bad)}"
    ".stl{list-style:none;margin:0;padding:0}.stl li{margin:6px 0}.stl a.go{margin-left:8px;color:var(--lk)}"
    ".bat{margin-top:14px;border:1px solid var(--ln);border-radius:12px;padding:0 14px 14px}.bat>summary{cursor:pointer;font-weight:600;font-size:16px;padding:12px 0 0}"
    ".bat>summary .r{font-weight:400;font-size:14px}h3{font-size:15px;margin:20px 0 8px}"
    ".collapsed .x{display:none}button.more{margin-top:10px;padding:6px 12px}"
    "@media print{button,.chips{display:none}.collapsed .x{display:table-row}}"
)

T: dict[str, dict[str, Any]] = {
    "nl": {
        "sec_temps": "Celtemperatuur per dag", "chip_temps": "Temperatuur", "th_temps": ["Dag", "Laagste", "Hoogste"], "no_temps": "Er is nog geen temperatuur bijgehouden.",
        "total": "totaal", "title": "Battery Capacity Pro-rapport", "status": "Status", "fine": "Alles werkt.", "none": "Er is nog geen batterij toegevoegd.", "to": "Naar", "trend": "trend",
        "trend_soc": "trend afwijking", "all": "Toon alles ({n})", "less": "Toon minder", "measured": "gemeten", "about": "Over dit rapport",
        "about_text": "Dit rapport is gemaakt op het moment dat je het opende; er wordt niets bewaard. Het bevat de namen van je batterijen en sensoren: lees het na voordat je het deelt. "
                      "Het is geen back-up: die maak je per batterij, met de knop Rapport op de kaart van de batterij.",
        "down": "Battery Capacity Pro draait niet voor deze batterij.", "missing": "Een sensor is niet beschikbaar: {x}.", "stale": "Er komen geen nieuwe meetwaarden binnen.",
        "critical": "De capaciteit ligt onder de rode grens.", "attention": "De capaciteit ligt onder de specificatie.", "check_model": "Controleer of het model klopt.",
        "check_power": "Controleer de vermogensensor.", "soc": "Laadniveaumeter", "cells": "Celkalibratie", "ems": "Een gedeelde waarde (EMS) is niet in orde: {x}.",
        "ems_state": {"geblokkeerd": "geblokkeerd", "gefaald": "fout"}, "ems_key": {"capaciteit": "capaciteit", "cycli": "cycli"}, "no_cells": "Er zijn geen celsensoren gekozen.",
        "state": {"measuring": "meet", "collecting": "verzamelt gegevens", "no_recent_data": "geen recente gegevens", "sensor_missing": "sensor niet beschikbaar"},
        "phase": {"full_discharge_running": "volledige ontlading loopt", "ready": "klaar voor een volledige ontlading", "waiting_full_charge": "wacht op een volle lading"},
    },
    "en": {
        "sec_temps": "Cell temperature per day", "chip_temps": "Temperature", "th_temps": ["Day", "Lowest", "Highest"], "no_temps": "No temperature has been kept yet.",
        "total": "total", "title": "Battery Capacity Pro report", "status": "Status", "fine": "Everything works.", "none": "No battery has been added yet.", "to": "To", "trend": "trend",
        "trend_soc": "trend deviation", "all": "Show all ({n})", "less": "Show less", "measured": "measured", "about": "About this report",
        "about_text": "This report was made the moment you opened it; nothing is stored. It holds the names of your batteries and sensors: read it before you share it. "
                      "It is not a back-up: you make that per battery, with the button Report on the card of the battery.",
        "down": "Battery Capacity Pro is not running for this battery.", "missing": "A sensor is not available: {x}.", "stale": "No new values are coming in.",
        "critical": "The capacity is below the red limit.", "attention": "The capacity is below the specification.", "check_model": "Check whether the model is right.",
        "check_power": "Check the power sensor.", "soc": "Charge level meter", "cells": "Cell calibration", "ems": "A shared value (EMS) is not fine: {x}.",
        "ems_state": {"geblokkeerd": "blocked", "gefaald": "error"}, "ems_key": {"capaciteit": "capacity", "cycli": "cycles"}, "no_cells": "No cell sensors have been chosen.",
        "state": {"measuring": "measuring", "collecting": "collecting data", "no_recent_data": "no recent data", "sensor_missing": "sensor not available"},
        "phase": {"full_discharge_running": "a full discharge is running", "ready": "ready for a full discharge", "waiting_full_charge": "waiting for a full charge"},
    },
    "de": {
        "sec_temps": "Zelltemperatur pro Tag", "chip_temps": "Temperatur", "th_temps": ["Tag", "Niedrigste", "Höchste"], "no_temps": "Es wurde noch keine Temperatur festgehalten.",
        "total": "Gesamt", "title": "Battery Capacity Pro-Bericht", "status": "Status", "fine": "Alles funktioniert.", "none": "Es wurde noch keine Batterie hinzugefügt.", "to": "Zu", "trend": "Trend",
        "trend_soc": "Trend Abweichung", "all": "Alles zeigen ({n})", "less": "Weniger zeigen", "measured": "gemessen", "about": "Über diesen Bericht",
        "about_text": "Dieser Bericht wurde beim Öffnen erstellt; es wird nichts gespeichert. Er enthält die Namen deiner Batterien und Sensoren: lies ihn, bevor du ihn teilst. "
                      "Er ist kein Backup: das machst du pro Batterie, mit dem Knopf Bericht auf der Karte der Batterie.",
        "down": "Battery Capacity Pro läuft für diese Batterie nicht.", "missing": "Ein Sensor ist nicht verfügbar: {x}.", "stale": "Es kommen keine neuen Messwerte an.",
        "critical": "Die Kapazität liegt unter der roten Grenze.", "attention": "Die Kapazität liegt unter der Herstellerangabe.", "check_model": "Prüfe, ob das Modell stimmt.",
        "check_power": "Prüfe den Leistungssensor.", "soc": "Ladestandsanzeige", "cells": "Zellkalibrierung", "ems": "Ein geteilter Wert (EMS) ist nicht in Ordnung: {x}.",
        "ems_state": {"geblokkeerd": "blockiert", "gefaald": "Fehler"}, "ems_key": {"capaciteit": "Kapazität", "cycli": "Zyklen"}, "no_cells": "Es wurden keine Zellsensoren gewählt.",
        "state": {"measuring": "misst", "collecting": "sammelt Daten", "no_recent_data": "keine aktuellen Daten", "sensor_missing": "Sensor nicht verfügbar"},
        "phase": {"full_discharge_running": "eine volle Entladung läuft", "ready": "bereit für eine volle Entladung", "waiting_full_charge": "wartet auf eine volle Ladung"},
    },
}


def trend_code(value: float | None, older: float | None, least: float) -> str | None:
    """A period against the one before it: ``meer``, ``minder``, ``gelijk`` (less than ``least`` apart), None when there is nothing before it."""
    if value is None or older is None:
        return None
    return "gelijk" if abs(value - older) < least else "meer" if value > older else "minder"


def _trends(values: list[float | None], least: float) -> list[str | None]:
    """The trend of every row of a table that runs newest first."""
    return [trend_code(v, values[i + 1] if i + 1 < len(values) else None, least) for i, v in enumerate(values)]


def _arrow(code: str | None, up_is_good: bool) -> str:
    """▲ more, ▼ less, = about the same, • nothing before it. Green = better, orange = worse."""
    if code in (None, "gelijk"):
        return f'<span class="mut">{"•" if code is None else "="}</span>'
    return f'<span class="{"ok" if (code == "meer") is up_is_good else "wr"}">{"▲" if code == "meer" else "▼"}</span>'


def _table(head: list[str], rows: list[list[str]], t: dict[str, Any]) -> str:
    th = "".join(f"<th>{escape(h)}</th>" for h in head)
    body = "".join(('<tr class="x">' if i >= SHORT else "<tr>") + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for i, r in enumerate(rows))
    table = f"<table><tr>{th}</tr>{body}</table>"
    if len(rows) <= SHORT:
        return table
    show, less = escape(t["all"].format(n=len(rows))), escape(t["less"])
    return f'<div class="lst collapsed">{table}</div><button class="sec more" data-all="{show}" data-less="{less}">{show}</button>'


def problems(item: dict[str, Any], lang: str) -> list[tuple[str, str]]:
    """What is wrong with one battery: (``bad`` or ``wr``, a sentence). A battery without a measurement yet is not a problem."""
    t, L = T[lang], X._L[lang]
    export = item.get("export")
    if not export:
        return [("bad", t["down"])]
    s = export.get("summary") or {}
    out: list[tuple[str, str]] = []
    codes = CT.oordeel(True, (s.get("monitor") or {}).get("state"), s.get("status"), {part: (s.get(part) or {}).get("level") for part in ("soc", "cells")})
    for code in codes:  # the same source as "Check my installation" and "Report something"
        part, _, level = code.partition(":")
        if code == "sensor_weg":
            out.append(("bad", t["missing"].format(x=", ".join(item.get("missing") or []) or "–")))
        elif code == "oude_waarden":
            out.append(("wr", t["stale"]))
        elif not level:
            out.append(("bad" if code == "critical" else "wr", t[code]))
        elif level in ("letop", "advies"):
            out.append(("wr", f'{t[part]}: {L["level"][level]}.'))
    for key, bad in (item.get("ems") or {}).items():
        out.append(("wr", t["ems"].format(x=f'{t["ems_key"].get(key, key)} ({t["ems_state"].get(bad, bad)})')))
    return out


def waarden(export: dict[str, Any], temp_days: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """The figures of one battery, without a language and without markup: the page and what is shared with EMS are both made of these. Every list runs newest first.
    ``temp_days``: the lowest and highest temperature per calendar day, newest first."""
    bat, s, data = export.get("battery") or {}, export.get("summary") or {}, export.get("data") or {}
    month = lambda m: str(m.get("month"))  # noqa: E731
    months = sorted(s.get("trend") or [], key=month, reverse=True)
    full = X.measurements(data, bat)
    steps = iter(_trends([m["pct"] or None for m in full if m["counts"]], 0.5))  # one that does not count is no step in the trend
    soc, cells = s.get("soc") or {}, s.get("cells") or {}
    soc_rows, cell_rows = (sorted(x.get("trend") or [], key=month, reverse=True) for x in (soc, cells))
    mon = s.get("monitor") or {}
    return {
        "summary": X.summary_values(export, [m["rec"] for m in full]),
        "months": [{"month": str(m.get("month", "")), "trend": tr, "why": [w for w in str(m.get("why") or "").replace("both", "no_calibration,cold").split(",") if w], "reliable": m.get("reliable", True),
                    **{k: m.get(k) for k in ("status", "pct", "expected_pct", "diff_pct", "temp_c")}, "n": m.get("n", "")}
                   for m, tr in zip(months, _trends([m.get("pct") for m in months], 0.5))],
        "meas": [{"ts": m["rec"].get("ts"), "trend": next(steps) if m["counts"] else None, "dc_kwh": X.worked({"e_dc_kwh": 0, **m["rec"]})[0], "kwh": m["kwh"], "pct": m["pct"] or None,
                  "counts": X.counts_code(m["rec"], m["pct"]), **{k: m["rec"].get(k) for k in ("soc_start", "soc_end", "temp_c")}} for m in full],
        "soc": {"level": soc.get("level", "ok"), "rows": [{**m, "trend": tr} for m, tr in zip(soc_rows, _trends([m.get("dev") for m in soc_rows], 1.0))]},
        "cells": {"level": cells.get("level", "ok"), "chosen": bool(bat.get("has_cells")), "rows": [{**m, "trend": tr} for m, tr in zip(cell_rows, _trends([m.get("spread_mv") for m in cell_rows], 1.0))]},
        "temps": [{k: d.get(k) for k in ("day", "low", "high")} for d in (temp_days or [])[:14]] if bat.get("has_temps") else None,
        "runtime": {"state": mon.get("state"), "phase": mon.get("phase"), "invalid": X.invalid_reasons(data)},
    }


def _parts(export: dict[str, Any], lang: str, temp_days: list[dict[str, Any]] | None = None) -> dict[str, str]:
    """The parts of one battery, as HTML."""
    t, L, w = T[lang], X._L[lang], waarden(export, temp_days)
    K = L["k"]
    n = lambda x, d=1: X._num(x, d, lang)  # noqa: E731
    none = f'<p class="mut">{L["none"]}</p>'
    temp = lambda x: "–" if x.get("temp_c") is None else n(x.get("temp_c"), 0) + " °C"  # noqa: E731
    head = lambda words, word: [words[0], word, *words[1:]]  # noqa: E731
    why = lambda m: ", ".join(L["why"].get(x, x) for x in m["why"])  # noqa: E731
    level = lambda word, code: f'<p>{word}: <b>{escape(str(L["level"].get(code, code)))}</b></p>'  # noqa: E731
    out = {"summary": X._kv(X._summary_rows(export, L, lang, w["summary"]))}
    out["months"] = _table(head(L["th_months"], t["trend"]), [
        [escape(m["month"]), _arrow(m["trend"], True), f'<b class="{X._cls(m["status"])}">{n(m["pct"])}</b>', n(m["expected_pct"]), n(m["diff_pct"]),
         str(m["n"]), temp(m), L["rel"]["yes"] if m["reliable"] else f'{L["rel"]["no"]} <span class="mut">({escape(why(m))})</span>']
        for m in w["months"]], t) if w["months"] else none
    out["meas"] = _table(head(L["th_meas"], t["trend"]), [
        [X._date(m["ts"], lang, True), _arrow(m["trend"], True), f'{n(m["soc_start"], 0)} → {n(m["soc_end"], 0)} %', f'{n(m["dc_kwh"], 3)} kWh', f'{n(m["kwh"], 2)} kWh', n(m["pct"]), temp(m), X.counts_text(m["counts"], L)]
        for m in w["meas"]], t) if w["meas"] else none
    out["soc"] = level(K["soc_level"], w["soc"]["level"]) + _table(head(L["th_soc"], t["trend_soc"]), [
        [escape(str(m.get("month", ""))), _arrow(m["trend"], False), str(m.get("full_days", "")), n(m.get("dev"), 0) + " %", n(m.get("b99"), 0) + " %" if m.get("b99") else "–",
         n(m.get("jump"), 0) + " %" if m.get("jump") else "–", f'{m.get("no_full_days")} d' if m.get("no_full_days") else "–"]
        for m in w["soc"]["rows"]], t) if w["soc"]["rows"] else none
    out["cells"] = level(K["cell_level"], w["cells"]["level"]) + _table(head(L["th_cells"], t["trend"]), [
        [escape(str(m.get("month", ""))), _arrow(m["trend"], False), n(m.get("spread_mv"), 0) + " mV", str(m.get("n", ""))] for m in w["cells"]["rows"]], t) if w["cells"]["rows"] else (
        none if w["cells"]["chosen"] else f'<p class="mut">{t["no_cells"]}</p>')
    if w["temps"] is not None:  # the temperature of the last 14 days, per calendar day (3.1.0)
        out["temps"] = _table(t["th_temps"], [[escape(str(d["day"])), n(d["low"], 1) + " °C", n(d["high"], 1) + " °C"] for d in w["temps"]], t) if w["temps"] else f'<p class="mut">{t["no_temps"]}</p>'
    out["settings"] = X._kv(X._settings_rows(export, L, lang))
    out["runtime"] = X._kv(_runtime_rows(w["runtime"], lang))
    return out


def _runtime_rows(r: dict[str, Any], lang: str) -> list[tuple[str, str]]:
    t, K = T[lang], X._L[lang]["k"]
    word = lambda words, code: escape(str(words.get(code, code or "–")))  # noqa: E731
    return [(K["monitor"], word(t["state"], r["state"])), (K["phase"], word(t["phase"], r["phase"])), (K["invalid"], X.invalid_text(r["invalid"]))]


# ---- shared with EMS: the report as parts, each with columns and rows
LANGS = ("nl", "en", "de")
ROWS_MAX = 10


def _drie(maak: Any) -> dict[str, str]:
    return {lg: maak(T[lg], X._L[lg]) for lg in LANGS}


def _plat(html: Any) -> str:
    """The text of a cell of the report, without the markup."""
    return unescape(re.sub(r"<[^>]+>", "", str(html))).strip()


def _kolom(kid: str, naam: Any, eenheid: str | None = None, decimalen: int | None = None) -> dict[str, Any]:
    return {"id": kid, "naam": _drie(naam) if callable(naam) else dict(zip(LANGS, naam)), "eenheid": eenheid, "decimalen": decimalen}


def _tabel(kolommen: list[dict[str, Any]], rijen: list[list[Any]], **som: list[Any]) -> dict[str, Any]:
    """The ten newest rows. ``som``: the columns that can be added up, with every figure there is, so also of the rows that are not in the ten; a column that cannot is empty in the total."""
    plek = [k["id"] for k in kolommen]
    totaal = [_drie(lambda t, _L: t["total"]), *[None] * (len(kolommen) - 1)] if rijen and som else None
    for kid, waarden_ in som.items() if totaal else ():
        totaal[plek.index(kid)] = _r(sum(x for x in waarden_ if isinstance(x, (int, float))), kolommen[plek.index(kid)]["decimalen"])
    return {"soort": "tabel", "kolommen": kolommen, "rijen": rijen[:ROWS_MAX], "totaal": totaal}


def _r(x: Any, d: int) -> float | None:
    return None if x is None or x == "" else round(float(x), d) if d else round(float(x))


def _deel_ems(export: dict[str, Any], temp_days: list[dict[str, Any]] | None, iso: Any) -> dict[str, dict[str, Any]]:
    w, th = waarden(export, temp_days), lambda soort, i: (lambda _t, L: L[soort][i])
    trend, regel = _kolom("trend", lambda t, _L: t["trend"]), [_kolom("naam", ("onderdeel", "item", "Punkt")), _kolom("waarde", ("waarde", "value", "Wert"))]
    regels = lambda per: {"soort": "regels", "kolommen": regel, "rijen": [[{lg: per[lg][i][0] for lg in LANGS}, {lg: _plat(per[lg][i][1]) for lg in LANGS}] for i in range(len(per["nl"]))], "totaal": None}  # noqa: E731
    rel = lambda goed, bij="": (lambda _t, L: L["rel"]["yes" if goed else "no"].split(" ", 1)[1] + (f" ({bij(L)})" if bij else ""))  # noqa: E731
    zonder_naam = {**export, "battery": {**(export.get("battery") or {}), "name": None}}  # the battery is called by its short name, MT1
    samen = {lg: X._summary_rows(zonder_naam, X._L[lg], lg, w["summary"])[1:-1] for lg in LANGS}  # not its name (that is in the title) and not when it was made (that is the value itself)
    uit = {
        "summary": regels({lg: samen[lg] + [(X._L[lg]["k"][k], X._L[lg]["level"].get(w[p]["level"], w[p]["level"])) for k, p in (("soc_level", "soc"), ("cell_level", "cells")) if w[p]["rows"]] for lg in LANGS}),
        "months": _tabel([_kolom("maand", th("th_months", 0)), trend, _kolom("gemeten", th("th_months", 1), "%", 1), _kolom("specificatie", th("th_months", 2), "%", 1), _kolom("verschil", th("th_months", 3), "%", 1),
                          _kolom("metingen", th("th_months", 4), None, 0), _kolom("temperatuur", th("th_months", 5), "°C", 0), _kolom("betrouwbaar", th("th_months", 6))],
                         [[m["month"], m["trend"], _r(m["pct"], 1), _r(m["expected_pct"], 1), _r(m["diff_pct"], 1), m["n"] if m["n"] != "" else None, _r(m["temp_c"], 0),
                           _drie(rel(m["reliable"], (lambda L, m=m: ", ".join(L["why"].get(x, x) for x in m["why"])) if m["why"] and not m["reliable"] else ""))] for m in w["months"]], metingen=[m["n"] for m in w["months"]]),
        "meas": _tabel([_kolom("datum", th("th_meas", 0)), trend, _kolom("van", ("van", "from", "von"), "%", 0), _kolom("tot", ("tot", "to", "bis"), "%", 0), _kolom("dc_energie", th("th_meas", 2), "kWh", 3),
                        _kolom("capaciteit", th("th_meas", 3), "kWh", 2), _kolom("van_nieuw", th("th_meas", 4), "%", 1), _kolom("temperatuur", th("th_meas", 5), "°C", 0), _kolom("betrouwbaar", th("th_meas", 6))],
                       [[iso(m["ts"]), m["trend"], _r(m["soc_start"], 0), _r(m["soc_end"], 0), _r(m["dc_kwh"], 3), _r(m["kwh"], 2), _r(m["pct"], 1), _r(m["temp_c"], 0),
                         _drie(lambda _t, L, m=m: re.sub(r"^\W+", "", _plat(X.counts_text(m["counts"], L))))] for m in w["meas"]], dc_energie=[m["dc_kwh"] for m in w["meas"]]),
        "soc": _tabel([_kolom("maand", th("th_soc", 0)), _kolom("trend", lambda t, _L: t["trend_soc"]), _kolom("dagen_vol", th("th_soc", 1), None, 0), _kolom("afwijking", th("th_soc", 2), "%", 0), _kolom("bijladen", th("th_soc", 3), "%", 0),
                       _kolom("sprong", th("th_soc", 4), "%", 0), _kolom("niet_vol", th("th_soc", 5), "d", 0)],
                      [[str(m.get("month", "")), m["trend"], m.get("full_days"), _r(m.get("dev"), 0), _r(m.get("b99") or None, 0), _r(m.get("jump") or None, 0), m.get("no_full_days") or None] for m in w["soc"]["rows"]], dagen_vol=[m.get("full_days") for m in w["soc"]["rows"]]),
        "cells": _tabel([_kolom("maand", th("th_cells", 0)), trend, _kolom("celverschil", th("th_cells", 1), "mV", 0), _kolom("metingen", th("th_cells", 2), None, 0)],
                        [[str(m.get("month", "")), m["trend"], _r(m.get("spread_mv"), 0), m.get("n")] for m in w["cells"]["rows"]], metingen=[m.get("n") for m in w["cells"]["rows"]]),
    }
    if w["temps"] is not None:
        kop = lambda i: (lambda t, _L: t["th_temps"][i])  # noqa: E731
        uit["temps"] = _tabel([_kolom("dag", kop(0)), _kolom("laagste", kop(1), "°C", 1), _kolom("hoogste", kop(2), "°C", 1)], [[str(d["day"]), _r(d["low"], 1), _r(d["high"], 1)] for d in w["temps"]])
    uit["runtime"] = regels({lg: _runtime_rows(w["runtime"], lg) for lg in LANGS})
    return uit


def voor_ems(batterijen: list[tuple[str, dict[str, Any], list[dict[str, Any]] | None]], iso: Any) -> list[dict[str, Any]]:
    """The report as another app gets it, per battery ``(id, export, temp_days)``: the same figures as the page, without the settings, the name of a battery or a sensor. ``iso``: epoch -> text with time zone."""
    return [{"id": f"{k}_{bid}", "titel": _drie(lambda t, L, k=k: f'{L["sec"].get(k) or t["sec_" + k]} · {bid.upper()}'), **inhoud}
            for bid, export, dagen in batterijen for k, inhoud in _deel_ems(export, dagen, iso).items()]


def _chip(target: str, label: str, level: str = "") -> str:
    return f'<a href="#{target}"{f" class={chr(34)}{level}{chr(34)}" if level else ""}>{SIGN.get(level, "")}{label}</a>'


def render(items: list[dict[str, Any]], meta: dict[str, Any]) -> str:
    """The page. ``items``: per battery ``name``, ``export`` (the full export; None = its monitor is not running), ``missing`` (sensors that are not there) and
    ``ems`` (shared value -> what is wrong with it). ``meta``: created, version, language, filename."""
    lang = str(meta.get("language") or "en")[:2]
    lang = lang if lang in T else "en"
    t, L = T[lang], X._L[lang]
    single = len(items) == 1
    chips, lines, blocks = [_chip("status", t["status"])], [], []
    for i, item in enumerate(items, 1):
        bid, name, export = f"b{i}", escape(str(item.get("name") or "–")), item.get("export")
        wrong = problems(item, lang)
        worst = "bad" if any(p[0] == "bad" for p in wrong) else "wr" if wrong else ""
        # with one battery there is no block to go to: to its first part
        target = f"{bid}-summary" if single and export else bid
        who = "" if single else f"<b>{name}</b>: "
        lines += [f'<li><span class="{lv}">{SIGN[lv]}</span>{who}{escape(text)} <a class="go" href="#{target}">{t["to"]}: {name} →</a></li>' for lv, text in wrong]
        parts = _parts(export, lang, item.get("temp_days")) if export else {}
        inner = "".join(f'<{"h2" if single else "h3"} id="{bid}-{k}">{L["sec"].get(k) or t["sec_" + k]}</{"h2" if single else "h3"}><div class="box">{parts[k]}</div>' for k in PARTS if k in parts)
        links = [_chip(f"{bid}-{k}", L["chips"].get(k) or t["chip_" + k]) for k in PARTS if k in parts]
        if not export:
            inner = f'<div class="box"><p class="bad">{t["down"]}</p></div>'
        if single:
            chips += links
            blocks.append(inner if export else f'<h2 id="{bid}">{name}</h2>{inner}')
            continue
        chips.append(_chip(bid, name, worst))
        s = (export or {}).get("summary") or {}
        right = f'<span class="{X._cls(s.get("status"))}">{X._status_text(export, L, lang)}</span> · {t["measured"]} {X._num(s.get("measured_pct"), 1, lang)} %' if export else (
            f'<span class="bad">{t["down"]}</span>')
        row = f'<div class="chips">{"".join(links)}</div>' if links else ""
        blocks.append(f'<details class="bat" id="{bid}"><summary>{SIGN.get(worst, "")}{name} <span class="r">· {right}</span></summary>{row}{inner}</details>')
    chips.append(_chip("about", L["chips"]["about"]))
    overview = f'<ul class="stl">{"".join(lines)}</ul>' if lines else f'<p class="ok"><b>{t["fine"]}</b></p>' if items else f'<p class="mut">{t["none"]}</p>'
    created = escape(str(meta.get("created") or ""))[:16].replace("T", " ")
    fname = re.sub(r"[^A-Za-z0-9._-]", "", str(meta.get("filename") or "battery-capacity-pro.html"))
    script = (
        "(function(){var k=document.getElementById('back');"
        "if(location.pathname.indexOf('/api/marstek_capacity_monitor/')!==0){k.remove();return;}"
        "k.addEventListener('click',function(){if(window.opener&&!window.opener.closed){window.close();}"
        "var r=document.referrer;location.href=(r&&r.indexOf(location.origin)===0)?r:'/';});})();"
        "Array.prototype.forEach.call(document.querySelectorAll('button.more'),function(b){b.addEventListener('click',function(){"
        "var c=b.previousElementSibling.classList.toggle('collapsed');b.textContent=c?b.getAttribute('data-all'):b.getAttribute('data-less');});});"
        # a link to a part of a folded battery opens it first
        "document.addEventListener('click',function(e){var a=e.target.closest?e.target.closest('a[href^=\"#\"]'):null;if(!a)return;"
        "var el=document.getElementById(a.getAttribute('href').slice(1)),d=el&&el.closest('details.bat');if(d)d.open=true;});"
        "document.getElementById('dl').addEventListener('click',function(){var b=new Blob(['<!doctype html>'"
        "+document.documentElement.outerHTML],{type:'text/html'});var a=document.createElement('a');"
        f"a.href=URL.createObjectURL(b);a.download={json.dumps(fname)};document.body.appendChild(a);a.click();a.remove();}});"
    )
    return (
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{t["title"]}</title><style>{CSS}</style></head><body><div class="wrap">'
        f'<div class="top"><div><h1>{t["title"]}</h1><div class="sub">Battery Capacity Pro · {L["made"]} {created} · v{escape(str(meta.get("version") or ""))}</div></div>'
        f'<div class="btns"><button id="back" class="sec">{L["back"]}</button><button id="dl">{L["download"]}</button></div></div><div class="chips">{"".join(chips)}</div>'
        f'<h2 id="status">{t["status"]}</h2><div class="box">{overview}</div>{"".join(blocks)}'
        f'<h2 id="about">{t["about"]}</h2><div class="box"><div class="note">{escape(t["about_text"])}</div></div></div><script>{script}</script></body></html>'
    )
