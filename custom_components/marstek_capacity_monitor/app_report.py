"""The report of the whole app (3.1.0): one page with every battery, in the layout of the suite.

No Home Assistant dependency: the integration collects the batteries, this module makes the page. Nothing is stored, and the page holds no data that can be
restored: a back-up is made per battery (``export``). The page holds names and sensor names, so it is only for an administrator.

On top the status of the whole app, then one block per battery; with more than one battery every block can be folded out. Tables run newest first, with the trend
right after the label."""

from __future__ import annotations

from html import escape
import json
import re
from typing import Any

try:  # package import (Home Assistant) or flat import (offline tests)
    from . import export as X
except ImportError:  # pragma: no cover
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
        "title": "Battery Capacity Pro-rapport", "status": "Status", "fine": "Alles werkt.", "none": "Er is nog geen batterij toegevoegd.", "to": "Naar", "trend": "trend",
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
        "title": "Battery Capacity Pro report", "status": "Status", "fine": "Everything works.", "none": "No battery has been added yet.", "to": "To", "trend": "trend",
        "trend_soc": "trend deviation", "all": "Show all ({n})", "less": "Show less", "measured": "measured", "about": "About this report",
        "about_text": "This report was made the moment you opened it; nothing is stored. It holds the names of your batteries and sensors: read it before you share it. "
                      "It is not a back-up: you make that per battery, with the button Report on the card of the battery.",
        "down": "Battery Capacity Pro is not running for this battery.", "missing": "A sensor is not available: {x}.", "stale": "No new values are coming in.",
        "critical": "The capacity is below the red line.", "attention": "The capacity is below the specification.", "check_model": "Check whether the model is right.",
        "check_power": "Check the power sensor.", "soc": "Charge level meter", "cells": "Cell calibration", "ems": "A shared value (EMS) is not fine: {x}.",
        "ems_state": {"geblokkeerd": "blocked", "gefaald": "error"}, "ems_key": {"capaciteit": "capacity", "cycli": "cycles"}, "no_cells": "No cell sensors have been chosen.",
        "state": {"measuring": "measuring", "collecting": "collecting data", "no_recent_data": "no recent data", "sensor_missing": "sensor not available"},
        "phase": {"full_discharge_running": "a full discharge is running", "ready": "ready for a full discharge", "waiting_full_charge": "waiting for a full charge"},
    },
    "de": {
        "sec_temps": "Zelltemperatur pro Tag", "chip_temps": "Temperatur", "th_temps": ["Tag", "Niedrigste", "Höchste"], "no_temps": "Es wurde noch keine Temperatur festgehalten.",
        "title": "Battery Capacity Pro-Bericht", "status": "Status", "fine": "Alles funktioniert.", "none": "Es wurde noch keine Batterie hinzugefügt.", "to": "Zu", "trend": "Trend",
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


def trend(value: float | None, older: float | None, up_is_good: bool, least: float) -> str:
    """A period against the one before it: ▲ more, ▼ less, = about the same (less than ``least``), • nothing before it. Green = better, orange = worse."""
    if value is None or older is None:
        return '<span class="mut">•</span>'
    d = value - older
    if abs(d) < least:
        return '<span class="mut">=</span>'
    return f'<span class="{"ok" if (d > 0) is up_is_good else "wr"}">{"▲" if d > 0 else "▼"}</span>'


def _trends(values: list[float | None], up_is_good: bool, least: float) -> list[str]:
    """The trend of every row of a table that runs newest first."""
    return [trend(v, values[i + 1] if i + 1 < len(values) else None, up_is_good, least) for i, v in enumerate(values)]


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
    state = (s.get("monitor") or {}).get("state")
    if state == "sensor_missing":
        out.append(("bad", t["missing"].format(x=", ".join(item.get("missing") or []) or "–")))
    elif state == "no_recent_data":
        out.append(("wr", t["stale"]))
    status = s.get("status")
    if status in ("critical", "attention", "check_model", "check_power"):
        out.append(("bad" if status == "critical" else "wr", t[status]))
    for part in ("soc", "cells"):
        level = (s.get(part) or {}).get("level")
        if level in ("letop", "advies"):
            out.append(("wr", f'{t[part]}: {L["level"][level]}.'))
    for key, bad in (item.get("ems") or {}).items():
        out.append(("wr", t["ems"].format(x=f'{t["ems_key"].get(key, key)} ({t["ems_state"].get(bad, bad)})')))
    return out


def _parts(export: dict[str, Any], lang: str, temp_days: list[dict[str, Any]] | None = None) -> dict[str, str]:
    """The parts of one battery, as HTML. ``temp_days``: the lowest and highest temperature per calendar day, newest first (klus 9)."""
    t, L = T[lang], X._L[lang]
    K = L["k"]
    n = lambda x, d=1: X._num(x, d, lang)  # noqa: E731
    bat, s, data = export.get("battery") or {}, export.get("summary") or {}, export.get("data") or {}
    full = X._full_discharges(data)
    none = f'<p class="mut">{L["none"]}</p>'
    temp = lambda x: "–" if x.get("temp_c") is None else n(x.get("temp_c"), 0) + " °C"  # noqa: E731
    head = lambda words, word: [words[0], word, *words[1:]]  # noqa: E731
    out = {"summary": X._kv(X._summary_rows(export, L, lang, full))}

    months = sorted(s.get("trend") or [], key=lambda m: str(m.get("month")), reverse=True)
    arrows = _trends([m.get("pct") for m in months], True, 0.5)
    why = lambda m: ", ".join(L["why"].get(w, w) for w in str(m.get("why") or "").replace("both", "no_calibration,cold").split(",") if w)  # noqa: E731
    out["months"] = _table(head(L["th_months"], t["trend"]), [
        [escape(str(m.get("month", ""))), arrows[i], f'<b class="{X._cls(m.get("status"))}">{n(m.get("pct"))}</b>', n(m.get("expected_pct")), n(m.get("diff_pct")),
         str(m.get("n", "")), temp(m), L["rel"]["yes"] if m.get("reliable", True) else f'{L["rel"]["no"]} <span class="mut">({escape(why(m))})</span>']
        for i, m in enumerate(months)], t) if months else none

    caps = [X._capacity(r, bat) for r in full]
    pcts = [c / float(bat.get("usable_kwh") or 1) * 100 if c else None for c in caps]
    counted = iter(_trends([p for p, r in zip(pcts, full) if not X.stood_too_long(r, p)], True, 0.5))  # one that does not count is no step in the trend
    arrows = [trend(None, None, True, 0.5) if X.stood_too_long(r, p) else next(counted) for p, r in zip(pcts, full)]
    out["meas"] = _table(head(L["th_meas"], t["trend"]), [
        [X._date(r.get("ts"), lang, True), arrows[i], f'{n(r.get("soc_start"), 0)} → {n(r.get("soc_end"), 0)} %', f'{n(X.worked({"e_dc_kwh": 0, **r})[0], 3)} kWh', f"{n(caps[i], 2)} kWh",
         n(pcts[i]), temp(r), X._counts(r, pcts[i], L)]
        for i, r in enumerate(full)], t) if full else none

    level = lambda word, part: f'<p>{word}: <b>{escape(str(L["level"].get(part.get("level", "ok"), part.get("level"))))}</b></p>'  # noqa: E731
    soc = s.get("soc") or {}
    rows = sorted(soc.get("trend") or [], key=lambda m: str(m.get("month")), reverse=True)
    arrows = _trends([m.get("dev") for m in rows], False, 1.0)
    out["soc"] = level(K["soc_level"], soc) + _table(head(L["th_soc"], t["trend_soc"]), [
        [escape(str(m.get("month", ""))), arrows[i], str(m.get("full_days", "")), n(m.get("dev"), 0) + " %", n(m.get("b99"), 0) + " %" if m.get("b99") else "–",
         n(m.get("jump"), 0) + " %" if m.get("jump") else "–", f'{m.get("no_full_days")} d' if m.get("no_full_days") else "–"]
        for i, m in enumerate(rows)], t) if rows else none

    cells = s.get("cells") or {}
    rows = sorted(cells.get("trend") or [], key=lambda m: str(m.get("month")), reverse=True)
    arrows = _trends([m.get("spread_mv") for m in rows], False, 1.0)
    out["cells"] = level(K["cell_level"], cells) + _table(head(L["th_cells"], t["trend"]), [
        [escape(str(m.get("month", ""))), arrows[i], n(m.get("spread_mv"), 0) + " mV", str(m.get("n", ""))] for i, m in enumerate(rows)], t) if rows else (
        none if bat.get("has_cells") else f'<p class="mut">{t["no_cells"]}</p>')

    if bat.get("has_temps"):  # the temperature of the last 14 days, per calendar day (3.1.0)
        out["temps"] = _table(t["th_temps"], [[escape(str(d["day"])), n(d.get("low"), 1) + " °C", n(d.get("high"), 1) + " °C"] for d in (temp_days or [])[:14]], t) if temp_days else f'<p class="mut">{t["no_temps"]}</p>'

    out["settings"] = X._kv(X._settings_rows(export, L, lang))
    mon = s.get("monitor") or {}
    word = lambda words, code: escape(str(words.get(code, code or "–")))  # noqa: E731
    out["runtime"] = X._kv([(K["monitor"], word(t["state"], mon.get("state"))), (K["phase"], word(t["phase"], mon.get("phase"))), (K["invalid"], X._invalid_text(data))])
    return out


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
