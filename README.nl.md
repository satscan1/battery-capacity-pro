<p align="center"><img src="docs/images/logo.png" width="200" alt="Battery Capacity Pro"></p>

<p align="center"><a href="https://github.com/satscan1/battery-capacity-pro/releases/latest"><img src="https://img.shields.io/github/v/release/satscan1/battery-capacity-pro" alt="Release"></a> <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration"><img src="https://img.shields.io/badge/Marketplace-Default-41BDF5.svg" alt="Marketplace Default"></a> <a href="https://github.com/satscan1/battery-capacity-pro/stargazers"><img src="https://img.shields.io/github/stars/satscan1/battery-capacity-pro?style=flat" alt="Stars"></a> <a href="https://ko-fi.com/satscan"><img src="https://img.shields.io/badge/Ko--fi-satscan-FF5E5B?logo=kofi&logoColor=white" alt="Ko-fi"></a></p>

# Battery Capacity Pro

*Hoe goed blijft mijn batterij, vergeleken met wat de fabrikant opgeeft?*

*English: [README.md](README.md) · Deutsch: [README.de.md](README.de.md)*

*Versie 3.3.0*

Volg in Home Assistant of je thuisbatterij zijn capaciteit houdt, gemeten aan de **batterijkant (DC)**, niet aan het stopcontact. Voor meerdere merken, tot **9 batterijen**.

✨ **[Wat maakt Battery Capacity Pro zo bijzonder?](docs/why-battery-capacity-pro.nl.md)** Lees de zes kenmerken →

<p align="center"><img src="docs/images/infographic-nl.webp" width="95%" alt="Battery Capacity Pro"></p>

## Wat Battery Capacity Pro doet

- **Twee sensoren die je al hebt:** de lading en het DC-vermogen van je batterij. De app vindt ze zelf.
- **Gemeten bij een volledige ontlading** (van 95 % of hoger naar 15 % of lager). Stilstand telt niet mee.
- **Vergeleken met je eigen fabrikant:** groen is volgens de opgave, oranje eronder, en rood betekent: melden bij de fabrikant.
- **Merken:** Marstek, Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron, Fox ESS en Hoymiles, als je batterij het DC-vermogen doorgeeft. Staat jouw model er niet bij? Kies "Ander merk". [Ondersteunde batterijen](docs/09-supported-batteries.nl.md).
- **Snel klaar:** kies je model en de installatiedatum; de fabrieksgegevens worden ingevuld.
- **Laadniveaumeter en celbalans:** je krijgt pas een melding als een afwijking terugkomt, met wat je kunt doen.
- **Instellingen in vier tegels**, met een zoekveld en **Controleer mijn installatie**.
- **Uitleg in de app:** de knop Uitleg, en een (i) waar je hem nodig hebt.
- **Meldingen:** kies welke telefoons een bericht krijgen en welk type meldingen.
- **Rapport:** één voor de hele app, en één per batterij, ook voor de fabrikant.
- **Iets melden:** een bug, een wens of een nieuw apparaat. Je leest eerst wat er meegaat en verstuurt het zelf.
- **Samen met Batterijplan Pro en EV-Control Pro** (standaard uit): met "Aansluiten op EMS" delen de apps hun gegevens. [Zo werkt het](docs/01-installation.nl.md#ems-koppeling).
- **In je eigen Home Assistant:** je metingen blijven bij jou thuis.

## Wat je ziet

<p align="center"><img src="docs/images/overview-numbered-nl.webp" width="95%" alt="Het hoofdscherm"></p>

De plaatjes tonen echte modellen met verzonnen metingen, niet hoe deze modellen echt verouderen.

1. **Aansluiten op EMS**: de koppeling met je andere SatScan-apps, aan of uit. Tik op de stip voor uitleg.
2. **Knoppen**: Rapport, Uitleg, Instellingen, Batterij toevoegen, Iets melden en Discord.
3. **Celtemperatuur**: staat er alleen als dit experiment aan is.
4. **Je batterijen**: de stip toont de stand, het teken achter de naam of de meting werkt.
5. **Trend**: stijgend, gelijk of dalend over de getoonde maanden.
6. **Nu**: hoeveel er van de bruikbare capaciteit over is, volgens de laatste meting.
7. **Maanden**: van nieuw naar oud. Het grote getal is gemeten, het kleine is de specificatie voor die maand.
8. **Specificatie**: wat de fabrikant nu verwacht, bij jouw aantal cycli.
9. **Kleuren en tekens**: wat groen, oranje en rood betekenen, en de tekens achter een naam.

De uitleg per onderdeel staat in [02 · Het scherm](docs/02-screen.nl.md).

**Andere schermen**

De batterijkaart, de grafiek, de laadniveaumeter, de cellen, de instellingen, Controleer mijn installatie, het rapport, Iets melden en de celtemperatuur.

<p align="center"><img src="docs/screenshots/nl/02-battery-card.webp" width="48%" alt="Batterijkaart"> <img src="docs/screenshots/nl/03-chart.webp" width="48%" alt="De grafiek: de capaciteit per maand naast de specificatie"> <img src="docs/screenshots/nl/04-charge-level-meter.webp" width="48%" alt="Laadniveaumeter"> <img src="docs/screenshots/nl/05-cells.webp" width="48%" alt="Cellen"> <img src="docs/screenshots/nl/06-settings.webp" width="48%" alt="Instellingen"> <img src="docs/screenshots/nl/07-check.webp" width="48%" alt="Controleer mijn installatie"> <img src="docs/screenshots/nl/08-report.webp" width="48%" alt="Rapport"> <img src="docs/screenshots/nl/09-report-something.webp" width="48%" alt="Iets melden"> <img src="docs/screenshots/nl/10-cell-temperature.webp" width="48%" alt="Celtemperatuur"></p>

**Een batterij toevoegen in drie stappen**

<p align="center"><img src="docs/screenshots/nl/11-add-scan.webp" width="32%" alt="Stap 1: zoeken vindt je batterij"> <img src="docs/screenshots/nl/12-add-sensors.webp" width="32%" alt="Stap 2: de sensoren controleren"> <img src="docs/screenshots/nl/13-add-model.webp" width="32%" alt="Stap 3: het model en de installatiedatum kiezen"></p>

Deze drie schermen zijn in het Engels gemaakt; staat jouw Home Assistant in het Nederlands, dan zie je ze in het Nederlands.

Meer voorbeelden, van 1 tot 6 batterijen: [galerij](docs/02-screen.nl.md#galerij).

## Nieuw in 3.3.0

- **Meer te delen met EMS Command Pro**, de app die je SatScan-apps in één overzicht toont: het precieze percentage van nieuw, de garantie, de laatste tien volledige ontladingen, de open meldingen, de uitslag van Controleer mijn installatie en de cijfers van het rapport. Alleen met **Aansluiten op EMS** aan.
- **Alleen delen als er nieuws is**, en anders één keer per 12 uur.
- **Welk rapport heb ik nodig?** De knop Uitleg legt het nu uit.

Alle wijzigingen staan in de [CHANGELOG](CHANGELOG.md) en de [release notes van 3.3.0](docs/release-notes-3.3.0.md) (Engels).

## Wat je nodig hebt

| | |
|---|---|
| Home Assistant | 2025.3 of nieuwer. Het dashboard met één klik vraagt 2026.5 |
| Je batterij | Twee sensoren in Home Assistant: de lading (%) en het DC-vermogen. Modellen: [09 · Ondersteunde batterijen](docs/09-supported-batteries.nl.md) |
| Voor de celbalans (optioneel) | De hoogste en laagste celspanning |

Verder niets: geen extra meter en geen eigen database.

## Installeren

1. Ga naar **Instellingen → Marketplace**, zoek op **Battery Capacity Pro**, kies **Downloaden** en herstart Home Assistant. (Niet gevonden? Kies **Add from link** en vul `satscan1/battery-capacity-pro` in.)
2. **Instellingen → Apparaten en diensten → Voeg integratie toe → Battery Capacity Pro**.
3. Kies de gevonden batterij, kies het model en vul de installatiedatum in. Klaar.

Herstart daarna Home Assistant en ga naar **Instellingen → Dashboards → Voeg dashboard toe → Battery Capacity Pro** (Home Assistant 2026.5 en nieuwer; oudere versies: zie de handleiding). Het dashboard zet je batterijen (1 tot 9) vanzelf goed neer. De kaarten zitten in de integratie zelf; button-card is niet meer nodig. Volledige uitleg: [docs/01-installation.nl.md](docs/01-installation.nl.md).

## Documentatie

| Deel | Waarover |
|---|---|
| [Wat maakt Battery Capacity Pro zo bijzonder?](docs/why-battery-capacity-pro.nl.md) | De zes kenmerken |
| [01 · Installatie](docs/01-installation.nl.md) | Wat je nodig hebt, installeren, batterij toevoegen, kaarten, EMS-koppeling |
| [02 · Het scherm](docs/02-screen.nl.md) | Wat elk onderdeel laat zien, indeling bij 1 tot 9 batterijen, galerij |
| [03 · Hoe het werkt](docs/03-how-it-works.nl.md) | Drie capaciteiten, het meten, specificatie en kleuren, celbalans |
| [04 · Onderhoud en bijwerken](docs/04-maintenance.nl.md) | Bijwerken, back-up, een batterij erbij of eraf |
| [05 · Problemen oplossen](docs/05-troubleshooting.nl.md) | Veelvoorkomende meldingen en wat je doet |
| [06 · Veelgestelde vragen](docs/06-faq.nl.md) | Acht korte antwoorden |
| [07 · Hoe Battery Capacity Pro meet](docs/07-measuring-method.nl.md) | Waarom alleen volledige ontladingen tellen |
| [08 · Instellingen en sensoren](docs/08-configuration.nl.md) | Alle instellingen, de sensoren, back-up, metingen wissen |
| [09 · Ondersteunde batterijen](docs/09-supported-batteries.nl.md) | Modellen, ontlaaddiepte, **bronnen voor de specificaties van de fabrikant** |

## Vragen en problemen

Maak een melding aan op [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues), of vraag het op [Discord](https://discord.gg/eASY4eu7rF).

## Steun dit project

Vind je dit een handige app? Geef hem een ⭐ op GitHub, dan vinden anderen hem ook.

Wil je iets extra's doen? Steun me via [Ko-fi](https://ko-fi.com/satscan).

## Licentie

Code: [GPL-3.0](LICENSE). Logo en plaatjes: zie [LICENSE-ICONS.md](LICENSE-ICONS.md).
