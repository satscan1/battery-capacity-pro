"""The words of the open messages that are shared with EMS: title, cause, consequence and steps, in Dutch, English and German. Pure: no Home Assistant.

``TEKST`` holds the title, consequence and steps of each message, ``OORZAAK`` the causes. The sentences are as far as possible the ones of the messages of this app under Repairs (``translations``) and of its advice (``advice``). A battery is called by its short name (MT1); the name of a sensor is never in it."""
from __future__ import annotations

from typing import Any

try:  # package import (Home Assistant) or flat import (offline tests)
    from .indeling import LANGS, T
except ImportError:  # pragma: no cover
    from indeling import LANGS, T  # type: ignore[no-redef]

SENSOR = T("Kies zo nodig een andere sensor met het tandwiel ⚙ op de kaart van deze batterij, bij Sensoren: lading en vermogen.",
           "If needed, choose another sensor with the gear ⚙ on the card of this battery, at Sensors: charge and power.",
           "Wähle bei Bedarf einen anderen Sensor über das Zahnrad ⚙ auf der Karte dieser Batterie, bei Sensoren: Ladung und Leistung.")
NIET_GEMETEN = T("Zolang er geen waarden binnenkomen, wordt er niets gemeten.", "As long as no values come in, nothing is measured.", "Solange keine Werte ankommen, wird nichts gemessen.")
B2500_NIET = T("Zonder accuspanning en accustroom kan de app het accuvermogen niet uitrekenen, dus wordt er niets gemeten.", "Without the battery voltage and current the app cannot calculate the battery power, so nothing is measured.",
               "Ohne Akkuspannung und Akkustrom kann die App die Akkuleistung nicht berechnen, es wird also nichts gemessen.")
ROOD = T("Gemeten capaciteit: {pct} % van nieuw. De laatste {count} volledige ontladingen zaten allemaal op of onder de rode grens van {red} %, dus dit is geen losse rare meting.",
         "Measured capacity: {pct} % of new. The last {count} full discharges were all at or below the red limit of {red} %, so this is not one odd measurement.",
         "Gemessene Kapazität: {pct} % vom Neuwert. Die letzten {count} vollständigen Entladungen lagen alle auf oder unter der roten Grenze von {red} %, also keine einzelne seltsame Messung.")

# kind: (titel, gevolg, stappen)
TEKST: dict[str, tuple[T, T, tuple[T, ...]]] = {
    "critical": (T("capaciteit onder de rode grens", "capacity below the red limit", "Kapazität unter der roten Grenze"), ROOD, (
        T("Open de kaart, druk op Rapport en download het Marstek-rapport (Engels, zonder namen of adres).", "Open the card, press Report and download the Marstek report (English, without names or addresses).",
          "Öffne die Karte, drücke Bericht und lade den Marstek-Bericht herunter (Englisch, ohne Namen oder Adresse)."),
        T("Meld het via de Marstek-app en stuur het rapport mee. Daarna is het aan Marstek om het verder te onderzoeken.", "Report it via the Marstek app and attach the report. From there it is up to Marstek to look into it.",
          "Melde es über die Marstek-App und hänge den Bericht an. Danach ist es an Marstek, es weiter zu untersuchen."))),
    "critical_brand": (T("capaciteit onder de rode grens", "capacity below the red limit", "Kapazität unter der roten Grenze"), ROOD, (
        T("Open de kaart, druk op Rapport en download het rapport voor {brand} (Engels, zonder namen of adres).", "Open the card, press Report and download the report for {brand} (English, without names or addresses).",
          "Öffne die Karte, drücke Bericht und lade den Bericht für {brand} herunter (Englisch, ohne Namen oder Adresse)."),
        T("Meld het bij {brand} of je verkoper en stuur het rapport mee.", "Report it to {brand} or your seller and attach the report.", "Melde es {brand} oder deinem Verkäufer und hänge den Bericht an."),
        T("{warranty}", "{warranty}", "{warranty}"))),
    "critical_maker": (T("capaciteit onder de rode grens", "capacity below the red limit", "Kapazität unter der roten Grenze"), ROOD, (
        T("Open de kaart, druk op Rapport en download het rapport voor de fabrikant (Engels, zonder namen of adres).", "Open the card, press Report and download the report for the manufacturer (English, without names or addresses).",
          "Öffne die Karte, drücke Bericht und lade den Bericht für den Hersteller herunter (Englisch, ohne Namen oder Adresse)."),
        T("Meld het bij de fabrikant of je verkoper en stuur het rapport mee. Controleer je garantievoorwaarden.", "Report it to the manufacturer or your seller and attach the report. Check your warranty terms.",
          "Melde es dem Hersteller oder deinem Verkäufer und hänge den Bericht an. Prüfe deine Garantiebedingungen."))),
    "geen_gegevens": (T("de batterij geeft geen gegevens", "the battery gives no data", "die Batterie liefert keine Daten"), NIET_GEMETEN, (
        T("Kijk of de batterij aan staat en of de integratie van de batterij in Home Assistant werkt.", "Check that the battery is on and that its integration in Home Assistant works.", "Prüfe, ob die Batterie an ist und ob ihre Integration in Home Assistant funktioniert."), SENSOR)),
    "geen_gegevens_b2500": (T("geen accuspanning of -stroom van de B2500", "no battery voltage or current from the B2500", "keine Akkuspannung oder kein Akkustrom vom B2500"), B2500_NIET, (
        T("Controleer in de MQTT-integratie van de B2500 of Enable Extra Battery Data aan staat (optie van de add-on, Docker: POLL_EXTRA_BATTERY_DATA=true), en herstart de MQTT-integratie van de B2500 na het aanzetten.",
          "In the MQTT integration of the B2500, check that Enable Extra Battery Data is on (add-on option, Docker: POLL_EXTRA_BATTERY_DATA=true), and restart the MQTT integration of the B2500 after turning it on.",
          "In der MQTT-Integration des B2500 prüfen, ob Enable Extra Battery Data eingeschaltet ist (Add-on-Option, Docker: POLL_EXTRA_BATTERY_DATA=true), und die MQTT-Integration des B2500 nach dem Einschalten neu starten."),
        T("Controleer onder Instellingen → Entiteiten of Host Battery Voltage en Host Battery Current van de B2500 ingeschakeld zijn en een getal tonen.",
          "Check under Settings → Entities that Host Battery Voltage and Host Battery Current of the B2500 are enabled and show a number.",
          "Unter Einstellungen → Entitäten prüfen, ob Host Battery Voltage und Host Battery Current des B2500 aktiviert sind und eine Zahl zeigen."),
        T("Nog steeds niets? Kijk in het logboek van de MQTT-integratie van de B2500 en naar de firmware van de B2500, en meld het in een issue op GitHub.",
          "Still nothing? Check the log of the MQTT integration of the B2500 and the firmware of the B2500, and report it in an issue on GitHub.",
          "Immer noch nichts? Das Protokoll von der MQTT-Integration des B2500 und die Firmware des B2500 prüfen und es in einem Issue auf GitHub melden."))),
    "implausible_power": (T("vermogensensor geeft onmogelijke waarden", "power sensor reports impossible values", "Leistungssensor liefert unmögliche Werte"),
        T("Zo snel laadt of ontlaadt geen thuisbatterij, dus Battery Capacity Pro telt deze waarden niet mee.", "No home battery charges or discharges that fast, so Battery Capacity Pro ignores these values.",
          "So schnell lädt oder entlädt kein Heimspeicher, deshalb ignoriert Battery Capacity Pro diese Werte."), (
        T("Controleer de eenheid van de vermogensensor. Meestal klopt die niet (kW terwijl de waarde in W is), of rekent een zelfgemaakte sensor met mA of mV in plaats van A en V.",
          "Check the unit of the power sensor. Usually it is wrong (kW while the value is in W), or a self-made sensor multiplies mA or mV instead of A and V.",
          "Prüfe die Einheit des Leistungssensors. Meist stimmt sie nicht (kW, obwohl der Wert in W ist), oder ein selbst gebauter Sensor rechnet mit mA oder mV statt A und V."), SENSOR,
        T("Is het aantal volle cycli al flink opgelopen? Begin dan opnieuw met tellen met de actie Metingen wissen voor deze batterij.", "Did the full cycles already jump up? Start counting again with the action Reset measurements for this battery.",
          "Sind die Vollzyklen schon stark gestiegen? Dann starte die Zählung neu mit der Aktion Messungen löschen für diese Batterie."))),
    "check_power": (T("meting kan niet kloppen, vermogensensor nakijken", "measurement cannot be right, check the power sensor", "Messung kann nicht stimmen, Leistungssensor prüfen"),
        T("De laatste volledige ontlading kwam uit op {pct} % van nieuw ({kwh} kWh). Meer dan {limit} % kan een batterij niet: er is dan meer energie geteld dan erin past. Zo'n meting telt daarom niet mee ({count} keer tot nu toe).",
          "The last full discharge came out at {pct} % of its rated capacity ({kwh} kWh). A battery cannot exceed {limit} %: more energy was counted than fits in it. Such a measurement therefore does not count ({count} so far).",
          "Die letzte vollständige Entladung ergab {pct} % von neu ({kwh} kWh). Mehr als {limit} % sind bei einer Batterie nicht möglich: Es wurde mehr Energie gezählt, als hineinpasst. Eine solche Messung zählt deshalb nicht mit (bisher {count})."), (
        T("Kijk in Geschiedenis of de vermogensensor tijdens een ontlading meebeweegt met de lading en terugvalt naar 0 W als de batterij stilstaat.",
          "Check in History whether the power sensor moves along with the charge during a discharge and falls back to 0 W when the battery is idle.",
          "Prüfe im Verlauf, ob der Leistungssensor während einer Entladung mit der Ladung mitgeht und auf 0 W zurückfällt, wenn die Batterie ruht."), SENSOR,
        T("Kies bij de vraag daarna Opnieuw beginnen, dan tellen de oude metingen niet meer mee.", "At the question after that, choose Start again, so the old measurements no longer count.",
          "Wähle bei der Frage danach Neu beginnen, dann zählen die alten Messungen nicht mehr."))),
    "check_model": (T("klopt het model?", "is the model right?", "stimmt das Modell?"),
        T("De gemeten capaciteit is {pct} % van nieuw: ongeveer de helft van de ingestelde {kwh} kWh. Meestal is dan het model verkeerd gekozen, niet de batterij versleten. Een Venus C heeft 2,56 kWh, de helft van een Venus E.",
          "The measured capacity is {pct} % of new: about half of the {kwh} kWh that is set. That usually means a wrong model, not a worn battery. A Venus C has 2.56 kWh, half a Venus E.",
          "Die gemessene Kapazität ist {pct} % vom Neuzustand: etwa die Hälfte der eingestellten {kwh} kWh. Meist ist dann das Modell falsch gewählt, nicht die Batterie verschlissen. Eine Venus C hat 2,56 kWh, halb so viel wie eine Venus E."), (
        T("Is het een Venus C? Kies met het tandwiel ⚙ op de kaart van deze batterij, onder Doet Battery Capacity Pro zelf, bij Model en versie de Venus C en neem de getallen over. De metingen worden dan opnieuw berekend.",
          "Is it a Venus C? With the gear ⚙ on the card of this battery, under Battery Capacity Pro does this itself, choose the Venus C at Model and version and take the numbers over. The measurements are then recalculated.",
          "Ist es eine Venus C? Wähle über das Zahnrad ⚙ auf der Karte dieser Batterie, unter Macht Battery Capacity Pro selbst, bei Modell und Version die Venus C und übernimm die Zahlen. Die Messungen werden dann neu berechnet."),
        T("Klopt het model wel? Meld het dan via de Marstek-app.", "Is the model right? Then report it via the Marstek app.", "Stimmt das Modell? Dann melde es über die Marstek-App."))),
    "check_model_other": (T("klopt het model?", "is the model right?", "stimmt das Modell?"),
        T("De gemeten capaciteit is {pct} % van nieuw: ongeveer de helft van de ingestelde {kwh} kWh. Meestal is dan het model of de capaciteit verkeerd ingesteld, niet de batterij versleten.",
          "The measured capacity is {pct} % of new: about half of the {kwh} kWh that is set. That usually means the model or the capacity is set wrong, not a worn battery.",
          "Die gemessene Kapazität ist {pct} % vom Neuzustand: etwa die Hälfte der eingestellten {kwh} kWh. Meist ist dann das Modell oder die Kapazität falsch eingestellt, nicht die Batterie verschlissen."), (
        T("Controleer het model en de capaciteit met het tandwiel ⚙ op de kaart van deze batterij, onder Doet Battery Capacity Pro zelf. Na een wijziging worden de metingen opnieuw berekend.",
          "Check the model and the capacity with the gear ⚙ on the card of this battery, under Battery Capacity Pro does this itself. After a change the measurements are recalculated.",
          "Prüfe das Modell und die Kapazität über das Zahnrad ⚙ auf der Karte dieser Batterie, unter Macht Battery Capacity Pro selbst. Nach einer Änderung werden die Messungen neu berechnet."),
        T("Klopt alles? Meld het dan bij de fabrikant of je verkoper.", "Is everything right? Then report it to the manufacturer or your seller.", "Stimmt alles? Dann melde es dem Hersteller oder deinem Verkäufer."))),
    "soc_letop": (T("let op, laadniveaumeter", "attention, charge level meter", "Achtung, Ladestandsanzeige"),
        T("De laadniveaumeter zat de laatste tijd 2× flink ernaast{last}.", "The charge level meter was clearly off twice recently{last}.", "Die Ladestandsanzeige lag zuletzt 2× deutlich daneben{last}."), (
        T("Ontlaad de batterij één keer tot de ontlaadgrens, om te voorkomen dat de laadniveaumeter verder afwijkt.", "Discharge the battery once down to the discharge limit, to keep the charge level meter from drifting further.",
          "Entlade die Batterie einmal bis zur Entladegrenze, damit die Ladestandsanzeige nicht weiter abweicht."),
        T("Laad de batterij daarna in één keer vol, tot het laden echt stopt.", "Then charge the battery to full in one go, until charging really stops.", "Lade die Batterie danach in einem Zug voll, bis das Laden wirklich stoppt."))),
    "soc_advies": (T("de laadniveaumeter klopt niet", "the charge level meter is off", "Die Ladestandsanzeige stimmt nicht"),
        T("De laadniveaumeter zat {count}× in 45 dagen flink ernaast{last}.", "The charge level meter was clearly off {count}× in 45 days{last}.", "Die Ladestandsanzeige lag {count}× in 45 Tagen deutlich daneben{last}."), (
        T("Ontlaad de batterij twee keer tot de ontlaadgrens.", "Discharge the battery twice down to the discharge limit.", "Entlade die Batterie zweimal bis zur Entladegrenze."),
        T("Laad de batterij elke keer in één keer vol, tot het laden echt stopt.", "Charge the battery to full in one go each time, until charging really stops.", "Lade die Batterie jedes Mal in einem Zug voll, bis das Laden wirklich stoppt."))),
    "cells_letop": (T("let op, celbalans", "attention, cell balance", "Achtung, Zellbalance"),
        T("Het celverschil na volle lading is 2× hoger dan normaal ({mv} mV, normaal {base} mV).", "The cell spread after a full charge is 2× higher than normal ({mv} mV, normally {base} mV).",
          "Die Zellspannungsdifferenz nach Vollladung ist 2× höher als normal ({mv} mV, normal {base} mV)."), (
        T("Laad de batterij vol en laat hem ongeveer 4 uur vol staan{ups4}.", "Charge the battery to full and keep it full for about 4 hours{ups4}.", "Lade die Batterie voll und lass sie etwa 4 Stunden voll stehen{ups4}."),)),
    "cells_advies": (T("celkalibratie aanbevolen", "cell calibration advised", "Zellkalibrierung empfohlen"),
        T("Het celverschil na volle lading was {count}× in 45 dagen 2× hoger dan normaal ({mv} mV, normaal {base} mV).", "The cell spread after a full charge was {count}× in 45 days 2× higher than normal ({mv} mV, normally {base} mV).",
          "Die Zellspannungsdifferenz nach Vollladung war {count}× in 45 Tagen 2× höher als normal ({mv} mV, normal {base} mV)."), (
        T("{how8}", "{how8}", "{how8}"), T("Blijft het celverschil daarna hoog, meld het dan {waar}.", "If the spread stays high after that, report it {waar}.", "Bleibt die Differenz danach hoch, melde es {waar}."))),
    "extras_found": (T("extra sensoren gevonden", "extra sensors found", "weitere Sensoren gefunden"),
        T("Er zijn sensoren van deze batterij gevonden die Battery Capacity Pro nog niet gebruikt.", "Sensors of this battery were found that Battery Capacity Pro does not use yet.", "Es wurden Sensoren dieser Batterie gefunden, die Battery Capacity Pro noch nicht nutzt."), (
        T("Open Instellingen → Reparaties in Home Assistant, kies deze melding en vink aan wat je wilt toevoegen.", "Open Settings → Repairs in Home Assistant, choose this message and tick what you want to add.",
          "Öffne Einstellungen → Reparaturen in Home Assistant, wähle diese Meldung und hake an, was du hinzufügen möchtest."),)),
}
# only what the app really knows: which value is missing, or that nothing came in for an hour
OORZAAK: dict[str, T] = {
    "lading": T("De lading geeft geen waarde.", "The charge gives no value.", "Die Ladung liefert keinen Wert."),
    "vermogen": T("Het vermogen geeft geen waarde.", "The power gives no value.", "Die Leistung liefert keinen Wert."),
    "beide": T("De lading en het vermogen geven geen waarde.", "The charge and the power give no value.", "Ladung und Leistung liefern keinen Wert."),
    "oud": T("Er kwamen geen nieuwe waarden in het laatste uur.", "No new values came in during the last hour.", "In der letzten Stunde kamen keine neuen Werte."),
}


def getal(x: Any, d: int, lang: str) -> str:
    t = f"{float(x or 0):.{d}f}"
    return t if lang == "en" else t.replace(".", ",")


def advies_woorden(soort: str, res: dict[str, Any], model: str | None, maker: str | None) -> dict[str, dict[str, Any]]:
    """What goes into the sentences of the charge level meter and the cells: the words of ``advice`` itself, so for the model and the brand of this battery."""
    from . import advice  # noqa: PLC0415

    uit: dict[str, dict[str, Any]] = {}
    for lg in LANGS:
        size, w = res.get("last_size"), {"count": res.get("count") or 3}
        if soort.startswith("cells"):
            w |= {k: v[0].upper() + v[1:] if k == "how8" else v for k, v in advice.cell_words(model, lg, maker).items()}
            w |= {"mv": advice._num(size, lg), "base": advice._num(res.get("base_mv"), lg)}  # noqa: SLF001 - the same way of writing a number
        else:
            w["last"] = advice._SOC[lg]["last"].format(dev=advice._num(size, lg)) if size else ""  # noqa: SLF001
        uit[lg] = w
    return uit


def melding(soort: str, bid: str, woorden: dict[str, dict[str, Any]] | None = None, oorzaak: str | None = None) -> dict[str, Any]:
    """``titel``, ``oorzaak`` (only when it is known), ``gevolg`` and ``stappen``, each in three languages. ``woorden``: per language what is filled in."""
    titel, gevolg, stappen = TEKST[soort]
    vul = lambda t, i, lg: t[i].format(**(woorden or {}).get(lg, {}))  # noqa: E731
    per = list(enumerate(LANGS))
    return {"titel": {lg: f"{bid.upper()}: {titel[i]}" for i, lg in per}, **({"oorzaak": {lg: OORZAAK[oorzaak][i] for i, lg in per}} if oorzaak else {}),
            "gevolg": {lg: vul(gevolg, i, lg) for i, lg in per}, "stappen": {lg: [vul(t, i, lg) for t in stappen] for i, lg in per}}
