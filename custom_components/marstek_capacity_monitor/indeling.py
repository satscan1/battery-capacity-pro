"""The layout of the settings: four tiles by subject, each with three layers. Only data and putting it together; no screen, no measuring.

STAMP: own copy of ``indeling.py`` of Batterijplan Pro (branch stable, commit 96b85ec9, file last changed in 8b91acfb), taken over on 24-12-2026. Taken over: the shape (``T``, ``TEGELS``, ``LAGEN``, ``r``, ``REGELS``,
``KORT``, ``in_taal``, ``maak``) and, word for word, the names of the rows both apps have (``GEDEELD``). Own: the rows of this app and their texts. The two files do not know each other; nothing is shared at run time.

What is here: which row is in which tile and layer, its name, its explanation and the words to find it by. What is NOT here: limits, choices and values; those come from ``settings_ws.py`` and ``indeling_ws.py``.
``per``: the row is there for every battery. ``velden``: the stored settings of the row (``app:`` = a setting for the whole app, ``knop:`` = a button). ``nrs``: the numbers of the check table (only for the test).
"""
from __future__ import annotations

from typing import Any

ELEMENT = "marstek-capacity-indeling"
LANGS = ("nl", "en", "de")


class T(tuple):
    """A text in the three languages of the screen: (Dutch, English, German)."""

    def __new__(cls, nl: str, en: str, de: str) -> "T":
        return super().__new__(cls, (nl, en, de))


TEGELS: list[dict[str, Any]] = [
    {"id": "batterijen", "naam": T("Batterijen", "Batteries", "Batterien"),
     "sub": T("Sensoren, installatiedatum, model, garantie", "Sensors, installation date, model, warranty", "Sensoren, Datum der Inbetriebnahme, Modell, Garantie")},
    {"id": "meldingen", "naam": T("Meldingen", "Notifications", "Benachrichtigungen"),
     "sub": T("Telefoons, type meldingen", "Phones, types of notifications", "Telefone, Benachrichtigungstypen")},
    {"id": "systeem", "naam": T("Systeem", "System", "System"),
     "sub": T("EMS, back-up, zijbalk", "EMS, back-up, side bar", "EMS, Sicherung, Seitenleiste")},
    {"id": "experimenten", "exp": True, "naam": T("Experimenten", "Experiments", "Experimente"),
     "sub": T("Nieuwe functies om te proberen. Standaard uit.", "New features to try. Off by default.", "Neue Funktionen zum Ausprobieren. Standardmäßig aus."),
     "intro": T("Nieuwe functies om te proberen. Ze werken, maar kunnen nog veranderen. Bevalt er een niet, zet hem dan gewoon weer uit.", "New features to try. They work, but can still change. If you do not like one, just switch it off again.",
                "Neue Funktionen zum Ausprobieren. Sie funktionieren, können sich aber noch ändern. Gefällt dir eine nicht, schalte sie einfach wieder aus.")},
]

LAGEN: dict[str, T] = {
    "zicht": T("Meteen zichtbaar", "Visible right away", "Sofort sichtbar"),
    "meer": T("Meer", "More", "Mehr"),
    "zelf": T("Doet Battery Capacity Pro zelf", "Battery Capacity Pro does this itself", "Macht Battery Capacity Pro selbst"),
}
Z, M, P = "zicht", "meer", "zelf"


def r(id_: str, tegel: str, laag: str, naam: T, nrs: list[str], velden: list[str], **kw: Any) -> dict[str, Any]:
    return {"id": id_, "tegel": tegel, "laag": laag, "naam": naam, "nrs": nrs, "velden": velden, **kw}


REGELS: list[dict[str, Any]] = [
    # ---- Batterijen
    r("b_sensoren", "batterijen", Z, T("Sensoren: lading en vermogen", "Sensors: charge and power", "Sensoren: Ladung und Leistung"), ["S1", "S2", "S3", "S4"], ["soc_entity", "power_entity"], per=True,
      info=T("De app meet aan de batterijkant (DC). Een sensor aan de netkant (AC) meet te weinig of te veel, omdat de omvormer zelf ook stroom gebruikt.",
             "The app measures on the battery side (DC). A sensor on the grid side (AC) measures too little or too much, because the inverter uses power itself.",
             "Die App misst auf der Batterieseite (DC). Ein Sensor auf der Netzseite (AC) misst zu wenig oder zu viel, weil der Wechselrichter selbst auch Strom verbraucht."),
      zoek=T("soc laadniveau dc sensor wisselen", "soc charge level dc sensor swap", "soc Ladestand dc Sensor wechseln")),
    r("b_datum", "batterijen", Z, T("Installatiedatum", "Installation date", "Datum der Inbetriebnahme"), ["S12"], ["purchase_date"], per=True,
      hint=T("Leeftijd en garantie tellen vanaf deze dag.", "Age and warranty count from this day.", "Alter und Garantie zählen ab diesem Tag."), zoek=T("leeftijd aankoop", "age purchase", "Alter Kauf")),
    r("b_rood", "batterijen", M, T("Rode grens en marge", "Red limit and margin", "Rote Grenze und Spielraum"), ["S17", "S18"], ["red_pct", "tolerance_pct"], per=True,
      info=T("Op of onder de rode grens is het tijd om het bij de fabrikant te melden. Voorbeeld: grens 75 %, dan wordt 74 % rood. De marge bepaalt hoe ver je onder de specificatie mag zitten voordat het oranje wordt.",
             "At or below the red limit it is time to report it to the manufacturer. Example: limit 75 %, then 74 % turns red. The margin sets how far below the specification you can be before it turns orange.",
             "An oder unter der roten Grenze ist es Zeit, es dem Hersteller zu melden. Beispiel: Grenze 75 %, dann wird 74 % rot. Der Spielraum legt fest, wie weit du unter der Angabe liegen darfst, bevor es orange wird."),
      zoek=T("melden fabrikant kleur", "report manufacturer colour", "melden Hersteller Farbe")),
    r("b_gevoelig", "batterijen", M, T("Gevoeligheid", "Sensitivity", "Empfindlichkeit"), ["S8", "S21"], ["soc_sensitivity", "cell_sensitivity"], per=True,
      info=T("Laadniveaumeter: een afwijking telt mee vanaf 5 % (Normaal), 8 % (Ruim) of 3 % (Extra). Celbalans: vanaf 2 keer (Normaal), 3 keer (Ruim) of 1,5 keer (Extra) het normale verschil van jouw batterij.",
             "Charge level meter: a deviation counts from 5 % (Normal), 8 % (Relaxed) or 3 % (Strict). Cell balance: from 2 times (Normal), 3 times (Relaxed) or 1.5 times (Strict) the normal difference of your battery.",
             "Ladestandsanzeige: Eine Abweichung zählt ab 5 % (Normal), 8 % (Großzügig) oder 3 % (Streng). Zellbalance: ab dem 2-Fachen (Normal), 3-Fachen (Großzügig) oder 1,5-Fachen (Streng) des normalen Unterschieds deiner Batterie."),
      zoek=T("soc-drift celkalibratie", "soc drift cell calibration", "SOC-Drift Zellkalibrierung")),
    r("b_beheer", "batterijen", M, T("Batterijen toevoegen of weghalen", "Add or take away batteries", "Batterien hinzufügen oder entfernen"), ["V4", "S25"], ["knop:toevoegen", "knop:weghalen", "knop:negeren", "knop:terugzetten_genegeerd"],
      hint=T("Weghalen gaat in Home Assistant. De metingen blijven bewaard.", "Taking away is done in Home Assistant. The measurements are kept.", "Entfernen geht in Home Assistant. Die Messungen bleiben erhalten."),
      zoek=T("gevonden genegeerd negeren", "found ignored ignore", "gefunden ignoriert ignorieren")),
    r("b_model", "batterijen", P, T("Model en versie", "Model and version", "Modell und Version"), ["S9", "S26"], ["model", "knop:profiel_delen"], per=True,
      info=T("Het model bepaalt de capaciteit, de reserve en de garantie die de app voorstelt. Herkent de app je batterij niet, kies hem dan zelf.",
             "The model sets the capacity, the reserve and the warranty the app proposes. If the app does not recognise your battery, choose it yourself.",
             "Das Modell bestimmt die Kapazität, die Reserve und die Garantie, die die App vorschlägt. Erkennt die App deine Batterie nicht, wähle sie selbst."), zoek=T("profiel merk", "profile brand", "Profil Marke")),
    r("b_cap", "batterijen", P, T("Capaciteit", "Capacity", "Kapazität"), ["S10"], ["nominal_kwh"], per=True,
      info=T("Hoeveel er volgens de fabrikant in de batterij past, in kWh. Dit is niet de gemeten capaciteit.", "How much fits in the battery according to the manufacturer, in kWh. This is not the measured capacity.",
             "Wie viel laut Hersteller in die Batterie passt, in kWh. Das ist nicht die gemessene Kapazität."), zoek=T("opgegeven fabrikant kwh", "rated manufacturer kwh", "Nennkapazität Hersteller kWh")),
    r("b_reserve", "batterijen", P, T("Interne reserve", "Internal reserve", "Interne Reserve"), ["S11"], ["reserve_kwh"], per=True,
      info=T("Het deel dat de batterij nooit afgeeft. Voorbeeld: 5,12 kWh met 0,51 kWh reserve geeft 4,61 kWh bruikbaar.",
             "The part the battery never gives. Example: 5.12 kWh with 0.51 kWh reserve gives 4.61 kWh usable.",
             "Der Teil, den die Batterie nie abgibt. Beispiel: 5,12 kWh mit 0,51 kWh Reserve ergeben 4,61 kWh nutzbar."),
      zoek=T("ontlaaddiepte", "depth of discharge", "Entladetiefe")),
    r("b_garantie", "batterijen", P, T("Garantie, in cycli en jaren", "Warranty, in cycles and years", "Garantie, in Zyklen und Jahren"), ["S13", "S14", "S15"], ["cycle_life", "warranty_years", "cycle_eol_pct"], per=True,
      info=T("Hoelang de fabrikant garantie geeft. Eén cyclus is één keer helemaal vol en weer leeg. De voorwaarden van de fabrikant gaan altijd voor.",
             "How long the manufacturer gives warranty. One cycle is once completely full and empty again. The terms of the manufacturer always come first.",
             "Wie lange der Hersteller Garantie gibt. Ein Zyklus ist einmal ganz voll und wieder leer. Die Bedingungen des Herstellers gehen immer vor.")),
    r("b_vooraf", "batterijen", P, T("Cycli van vóór het meten", "Cycles from before measuring", "Zyklen von vor dem Messen"), ["S16"], ["initial_cycles"], per=True,
      info=T("Hoe vaak de batterij al vol en leeg ging voordat deze app begon. Heeft de batterij een teller, dan haalt de app het daaruit; dat is een schatting. Anders vul je het zelf in.",
             "How often the battery went full and empty before this app started. If the battery has a counter, the app takes it from there; that is an estimate. Otherwise you fill it in yourself.",
             "Wie oft die Batterie schon voll und leer war, bevor diese App begann. Hat die Batterie einen Zähler, nimmt die App es daraus; das ist eine Schätzung. Sonst trägst du es selbst ein."),
      auto=T("uit de teller van de batterij", "from the counter of the battery", "aus dem Zähler der Batterie"), zoek=T("beginwaarde teller", "start value counter", "Startwert Zähler")),
    r("b_teken", "batterijen", P, T("Plus of min van het vermogen", "Plus or minus of the power", "Plus oder Minus der Leistung"), ["S5"], ["power_sign"], per=True,
      info=T("Bij de ene batterij is laden plus, bij de andere min. De app ziet dat zelf bij de eerste duidelijke keer laden of ontladen.",
             "With one battery charging is plus, with another it is minus. The app sees that itself the first time it clearly charges or discharges.",
             "Bei der einen Batterie ist Laden Plus, bei der anderen Minus. Die App erkennt das selbst beim ersten deutlichen Laden oder Entladen."),
      zoek=T("teken richting", "sign direction", "Vorzeichen Richtung")),
    r("b_cellen", "batterijen", P, T("Celspanning", "Cell voltage", "Zellspannung"), ["S6", "S7"], ["cell_max_entity", "cell_min_entity"], per=True,
      info=T("De hoogste en laagste cel, voor het venster Cellen. Geeft je batterij die niet door, dan werkt de rest gewoon.",
             "The highest and lowest cell, for the window Cells. If your battery does not report them, the rest just works.",
             "Die höchste und niedrigste Zelle, für das Fenster Zellen. Meldet deine Batterie sie nicht, funktioniert der Rest trotzdem."),
      auto=T("gevonden op hetzelfde apparaat", "found on the same device", "auf demselben Gerät gefunden"), zoek=T("cellen balans", "cells balance", "Zellen Balance")),
    # ---- Meldingen
    r("n_tel", "meldingen", Z, T("Welke telefoons", "Which phones", "Welche Telefone"), [], ["app:telefoons", "knop:testmelding"],
      info=T("De app vindt zelf elke telefoon met de Home Assistant-app. Kies je er geen, dan krijg je geen berichten op je telefoon.",
             "The app finds every phone with the Home Assistant app itself. If you choose none, you get no messages on your phone.",
             "Die App findet selbst jedes Telefon mit der Home-Assistant-App. Wählst du keines, bekommst du keine Nachrichten auf dein Telefon."), zoek=T("toestellen testmelding", "devices test notification", "Geräte Testbenachrichtigung")),
    r("n_soort", "meldingen", M, T("Per type melding aan of uit", "On or off per type of notification", "Pro Benachrichtigungstyp an oder aus"), ["N1", "N2", "N3"], ["app:soorten"],
      hint=T("Uit = geen bericht op je telefoon. In Home Assistant zie je het altijd.", "Off = no message on your phone. In Home Assistant you always see it.", "Aus = keine Nachricht auf deinem Telefon. In Home Assistant siehst du es immer."),
      zoek=T("soort waarschuwing seintjes", "kind of warning", "Art der Warnung Hinweise")),
    r("n_bat", "meldingen", M, T("Per batterij aan of uit", "On or off per battery", "Pro Batterie an oder aus"), ["S19"], ["notify"], per=True, zoek=T("seintjes", "notifications", "Hinweise")),
    # ---- Systeem
    r("y_ems", "systeem", Z, T("Aansluiten op EMS", "Connect to the EMS", "Mit dem EMS verbinden"), ["K3"], ["knop:ems"], elders=True,
      hint=T("Staat ook in de knoppenbalk.", "Also in the button bar.", "Steht auch in der Schaltflächenleiste."),
      # the words of Batterijplan Pro, without what is only true there
      info=T("Gebruik je nog een SatScan-app, dan kunnen die app en Battery Capacity Pro gegevens delen. Dat heet het EMS. Voorbeeld: Battery Capacity Pro meet hoeveel stroom er echt in je batterij past, en Batterijplan Pro rekent dan met dat getal.\n\nStandaard staat dit uit en werkt Battery Capacity Pro helemaal zelfstandig. Vindt Battery Capacity Pro zo'n app, dan vraagt Battery Capacity Pro één keer of het mag aansluiten. Er worden alleen gegevens gedeeld.",
             "If you use another SatScan app, that app and Battery Capacity Pro can share data. That is called the EMS. Example: Battery Capacity Pro measures how much energy really fits in your battery, and Batterijplan Pro then calculates with that number.\n\nBy default this is off and Battery Capacity Pro works entirely on its own. If Battery Capacity Pro finds such an app, Battery Capacity Pro asks once whether it may connect. Only data is shared.",
             "Nutzt du noch eine SatScan-App, können diese App und Battery Capacity Pro Daten teilen. Das heißt EMS. Beispiel: Battery Capacity Pro misst, wie viel Strom wirklich in deine Batterie passt, und Batterijplan Pro rechnet dann mit dieser Zahl.\n\nStandardmäßig ist dies aus und Battery Capacity Pro arbeitet ganz selbstständig. Findet Battery Capacity Pro so eine App, fragt Battery Capacity Pro einmal, ob es sich verbinden darf. Es werden nur Daten geteilt."),
      zoek=T("koppelen andere apps", "link other apps", "koppeln andere Apps")),
    r("y_backup", "systeem", Z, T("Back-up maken en terugzetten", "Make and restore a back-up", "Sicherung erstellen und wiederherstellen"), ["S22", "S23"], ["knop:backup", "knop:terugzetten"], per=True,
      info=T("Hier zie je wanneer je voor het laatst een back-up maakte.\n\nBack-up maken bewaart al je instellingen en metingen van Battery Capacity Pro in Home Assistant, met de datum erbij.",
             "Here you see when you last made a back-up.\n\nMake a back-up saves all your Battery Capacity Pro settings and measurements in Home Assistant, with the date.",
             "Hier siehst du, wann du zuletzt eine Sicherung gemacht hast.\n\nSicherung erstellen speichert alle deine Einstellungen und Messungen von Battery Capacity Pro in Home Assistant, mit dem Datum."),
      zoek=T("bewaren herstellen", "save restore", "speichern wiederherstellen")),
    r("y_zijbalk", "systeem", M, T("Tonen in de zijbalk", "Show in the side bar", "In der Seitenleiste zeigen"), ["S20"], ["app:zijbalk"],
      hint=T("BattCap Pro in het menu van Home Assistant.", "BattCap Pro in the menu of Home Assistant.", "BattCap Pro im Menü von Home Assistant."), zoek=T("menu", "menu", "Menü")),
    r("y_std", "systeem", M, T("Afstelling terug naar standaard", "Tuning back to standard", "Feineinstellung zurück zum Standard"), [], ["knop:standaard"],
      info=T("Doet Battery Capacity Pro vreemd nadat je iets hebt veranderd? Hiermee gaat de afstelling terug naar hoe Battery Capacity Pro geleverd wordt.",
             "Is Battery Capacity Pro acting strangely after you changed something? This puts the tuning back to how Battery Capacity Pro is delivered.",
             "Verhält sich Battery Capacity Pro seltsam, nachdem du etwas geändert hast? Hiermit geht die Feineinstellung auf den Lieferzustand zurück."),
      hint=T("Zet gevoeligheid, rode grens en marge terug. Je metingen, sensoren en model blijven staan.", "Puts sensitivity, red limit and margin back. Your measurements, sensors and model stay.",
             "Setzt Empfindlichkeit, rote Grenze und Spielraum zurück. Deine Messungen, Sensoren und dein Modell bleiben erhalten.")),
    r("y_kleur", "systeem", M, T("Volg de kleuren van Home Assistant", "Follow the colours of Home Assistant", "Den Farben von Home Assistant folgen"), [], ["app:volg_ha_kleuren"],
      info=T("Gebruik je een donker thema, dan is Battery Capacity Pro donkerblauw. Zet dit aan als je liever de kleuren van je eigen thema ziet. Bij een licht thema maakt het niets uit.",
             "With a dark theme, Battery Capacity Pro is dark blue. Switch this on if you prefer the colours of your own theme. With a light theme it makes no difference.",
             "Mit einem dunklen Theme ist Battery Capacity Pro dunkelblau. Schalte dies ein, wenn du lieber die Farben deines eigenen Themes siehst. Bei einem hellen Theme macht es keinen Unterschied."),
      zoek=T("donker blauw thema kleur achtergrond", "dark blue theme color background", "dunkel blau Theme Farbe Hintergrund")),
    r("y_opnieuw", "systeem", M, T("Opnieuw beginnen met meten", "Start measuring again", "Neu mit dem Messen beginnen"), ["S24"], ["knop:wissen"], per=True, rood=True,
      hint=T("De app maakt eerst zelf een back-up.", "The app makes a back-up itself first.", "Die App erstellt zuerst selbst eine Sicherung."), zoek=T("metingen wissen", "clear measurements", "Messungen löschen")),
    # ---- Experimenten
    # its explanation stands in the card (MI.tempuitleg in indeling_scherm.js): the window Cell temperature shows the same one, also to somebody who may not read this layout
    r("x_temp", "experimenten", Z, T("Celtemperatuur", "Cell temperature", "Zelltemperatur"), ["E2", "E3"], ["app:celtemperatuur", "temp_max_entity", "temp_min_entity"], exp=True,
      hint=T("Laat zien hoe warm de cellen zijn, nu en in de afgelopen 24 uur.", "Shows how warm the cells are, now and in the past 24 hours.", "Zeigt, wie warm die Zellen sind, jetzt und in den letzten 24 Stunden."),
      zoek=T("warm koud", "warm cold", "warm kalt")),
    r("x_zwak", "experimenten", Z, T("Zwakke cel herkennen", "Recognise a weak cell", "Schwache Zelle erkennen"), ["E4"], [], exp=True, dicht=True),
]

# Rows whose name both apps have: word for word the name of Batterijplan Pro (own id: id there)
GEDEELD = {"b_beheer": "b_beheer", "b_model": "b_model", "b_cap": "b_cap", "b_garantie": "b_garantie", "n_tel": "n_tel", "n_soort": "n_soort", "y_ems": "y_ems", "y_backup": "y_backup", "y_std": "y_std", "y_kleur": "y_kleur"}

# Short names of the fields inside a row (the row has a name already) and of the kinds of messages
KORT: dict[str, T] = {
    "soc_entity": T("Lading", "Charge", "Ladung"), "power_entity": T("Vermogen, aan de batterijkant", "Power, on the battery side", "Leistung, auf der Batterieseite"),
    "red_pct": T("Rood vanaf", "Red from", "Rot ab"), "tolerance_pct": T("Groen tot zoveel onder de specificatie", "Green up to this much below the specification", "Grün bis so viel unter der Angabe"),
    "soc_sensitivity": T("Laadniveaumeter", "Charge level meter", "Ladestandsanzeige"), "cell_sensitivity": T("Celbalans", "Cell balance", "Zellbalance"),
    "cycle_life": T("Cycli", "Cycles", "Zyklen"), "warranty_years": T("Jaren", "Years", "Jahre"), "cycle_eol_pct": T("Capaciteit na die cycli", "Capacity after those cycles", "Kapazität nach diesen Zyklen"),
    "cell_max_entity": T("Hoogste cel", "Highest cell", "Höchste Zelle"), "cell_min_entity": T("Laagste cel", "Lowest cell", "Niedrigste Zelle"),
    "temp_max_entity": T("Hoogste", "Highest", "Höchste"), "temp_min_entity": T("Laagste", "Lowest", "Niedrigste"),
    "soort:soc": T("Laadniveaumeter klopt niet", "Charge level meter is off", "Ladestandsanzeige stimmt nicht"), "soort:cells": T("Cellen uit balans", "Cells out of balance", "Zellen nicht im Gleichgewicht"),
    "soort:critical": T("Capaciteit onder de rode grens", "Capacity below the red limit", "Kapazität unter der roten Grenze"),
}

# What "Tuning back to standard" puts back
AFSTELLING = ("soc_sensitivity", "cell_sensitivity", "red_pct", "tolerance_pct")

EENHEID: dict[str, T] = {
    "nominal_kwh": T("kWh", "kWh", "kWh"), "reserve_kwh": T("kWh", "kWh", "kWh"), "warranty_years": T("jaar", "years", "Jahre"), "cycle_life": T("cycli", "cycles", "Zyklen"), "initial_cycles": T("cycli", "cycles", "Zyklen"),
    "cycle_eol_pct": T("%", "%", "%"), "red_pct": T("%", "%", "%"), "tolerance_pct": T("punten", "points", "Punkte"),
}


def taal_van(lang: str | None) -> str:
    """The language of the screen; anything else than Dutch and German is English, as in the rest of the app."""
    kort = (lang or "en")[:2].lower()
    return kort if kort in LANGS else "en"


def in_taal(o: Any, lang: str) -> Any:
    """``o`` with every text (``T``) in one language."""
    if isinstance(o, T):
        return o[LANGS.index(lang)]
    if isinstance(o, dict):
        return {k: in_taal(v, lang) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [in_taal(v, lang) for v in o]
    return o


def maak(lang: str | None = "nl") -> dict[str, Any]:
    """The layout for the screen, in one language. What only the test uses does not go along."""
    lang = taal_van(lang)
    regels = [{k: v for k, v in x.items() if k != "nrs"} for x in in_taal(REGELS, lang)]
    return {"taal": lang, "tegels": in_taal(TEGELS, lang), "regels": regels, "laagnaam": in_taal(LAGEN, lang), "kort": in_taal(KORT, lang), "eenheid": in_taal(EENHEID, lang), "afstelling": list(AFSTELLING)}
