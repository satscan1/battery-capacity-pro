# Battery Capacity Pro

[![Release](https://img.shields.io/github/v/release/satscan1/battery-capacity-pro)](https://github.com/satscan1/battery-capacity-pro/releases/latest) [![Marketplace Default](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration) [![Stars](https://img.shields.io/github/stars/satscan1/battery-capacity-pro?style=flat)](https://github.com/satscan1/battery-capacity-pro/stargazers) [![Ko-fi](https://img.shields.io/badge/Ko--fi-satscan-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/satscan)

*[English](README.md) · [Deutsch](README.de.md)*

Volg in Home Assistant of je thuisbatterij zijn capaciteit houdt, gemeten aan de **batterijkant (DC)**, niet aan het stopcontact. Voor meerdere merken, tot **9 batterijen**.

> **Hoe goed blijft mijn batterij, vergeleken met wat de fabrikant opgeeft?**

✨ **[Wat maakt Battery Capacity Pro zo bijzonder?](docs/why-battery-capacity-pro.nl.md)** Lees de zes kenmerken →

![Battery Capacity Pro](https://raw.githubusercontent.com/satscan1/battery-capacity-pro/main/docs/images/infographic-en.png)

## In het kort

- **Twee sensoren die je al hebt:** de lading en het DC-vermogen van je batterij. De app vindt ze zelf.
- **Gemeten bij een volledige ontlading** (van 95 % of hoger naar 15 % of lager). Stilstand telt niet mee.
- **Vergeleken met je eigen fabrikant:** groen is volgens de opgave, oranje eronder, en rood betekent: melden bij de fabrikant.
- **Merken:** Marstek, Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron, Fox ESS en Hoymiles, als je batterij het DC-vermogen doorgeeft. Staat jouw model er niet bij? Kies "Ander merk". [Ondersteunde batterijen](docs/05-supported-batteries.nl.md).
- **Snel klaar:** kies je model en de installatiedatum; de fabrieksgegevens worden ingevuld.
- **Laadniveaumeter en celbalans:** je krijgt pas een melding als een afwijking terugkomt, met wat je kunt doen.
- **Instellingen in vier tegels**, met een zoekveld en **Controleer mijn installatie**.
- **Uitleg in de app:** de knop Uitleg, en een (i) waar je hem nodig hebt.
- **Meldingen:** kies welke telefoons een bericht krijgen en welk type meldingen.
- **Rapport:** één voor de hele app, en één per batterij, ook voor de fabrikant.
- **Iets melden:** een bug, een wens of een nieuw apparaat. Je leest eerst wat er meegaat en verstuurt het zelf.
- **Samen met Batterijplan Pro en EV-Control Pro** (standaard uit): met "Aansluiten op EMS" delen de apps hun gegevens. [Zo werkt het](docs/01-installation.nl.md#ems-koppeling).
- **In je eigen Home Assistant:** je metingen blijven bij jou thuis.

## Installeren in 3 stappen

1. Ga naar **Instellingen → Marketplace**, zoek op **Battery Capacity Pro**, kies **Downloaden** en herstart Home Assistant. (Niet gevonden? Kies **Add from link** en vul `satscan1/battery-capacity-pro` in.)
2. **Instellingen → Apparaten en diensten → Voeg integratie toe → Battery Capacity Pro**.
3. Kies de gevonden batterij, kies het model en vul de installatiedatum in. Klaar.

Herstart daarna Home Assistant en ga naar **Instellingen → Dashboards → Voeg dashboard toe → Battery Capacity Pro** (Home Assistant 2026.5 en nieuwer; oudere versies: zie de handleiding). Het dashboard zet je batterijen (1 tot 9) vanzelf goed neer. De kaarten zitten in de integratie zelf; button-card is niet meer nodig. Volledige uitleg: [docs/01-installation.nl.md](docs/01-installation.nl.md).

## Documentatie

| Document | Inhoud |
|---|---|
| [01 – Installatie](docs/01-installation.nl.md) | Wat je nodig hebt, Marketplace, batterij toevoegen, kaarten |
| [02 – Instellingen](docs/02-configuration.nl.md) | Instellingen, sensoren, metingen wissen |
| [03 – Hoe het werkt](docs/03-how-it-works.nl.md) | Drie capaciteiten, meten, omrekening naar 100 %, specificatie en kleuren |
| [04 – Problemen oplossen](docs/04-troubleshooting.nl.md) | Veelvoorkomende meldingen en wat te doen |
| [05 – Ondersteunde batterijen](docs/05-supported-batteries.nl.md) | Modellen, ontlaaddiepte per model, **bronnen voor de specificaties van de fabrikant** |
| [06 – Dashboard en galerij](docs/06-dashboard-gallery.nl.md) | Indeling bij 1 tot 9 batterijen, de kaart genummerd uitgelegd, galerij met en zonder grafiek |
| [07 – Hoe Battery Capacity Pro meet](docs/07-measuring-method.nl.md) | Waarom alleen volledige ontladingen tellen, en waarom meten terwijl de batterij tussendoor laadt niet betrouwbaar is |

Wijzigingen per versie: [CHANGELOG](CHANGELOG.md) (Engels).

## Schermafbeeldingen

> De schermafbeeldingen gebruiken **demogegevens**: echte modellen van verschillende merken met verzonnen metingen. Ze laten zien hoe de schermen eruitzien, niet hoe deze modellen in werkelijkheid verouderen.

**1. Alle batterijen in één overzicht**

![Het dashboard: de knoppenrij en het overzicht](docs/images/01-overzicht-nl.png)

**2. De batterijkaart: hoeveel past er nog in?**

![Batterijkaart](docs/images/03-kaart-marstek-nl.png)

Met **Grafiek** zie je de capaciteit per maand, naast de specificatie:

![De grafiek: de capaciteit per maand naast de specificatie](screenshots/card/nl/2-grafiek.png)

**3. Klopt de laadniveaumeter nog? Zijn de cellen in balans?**

![Laadniveaumeter](screenshots/card/nl/3-soc.png)

![Cellen](screenshots/card/nl/4-cellen.png)

**4. Instellingen in vier tegels**

![Instellingen](docs/images/04-instellingen-nl.png)

**5. Controleer mijn installatie**

![Controleer mijn installatie](docs/images/05-controle-nl.png)

**6. Rapport en Iets melden**

![Rapport](docs/images/07-rapport-nl.png)

![Iets melden](docs/images/06-melden-nl.png)

**7. Celtemperatuur (experiment)**

![Celtemperatuur](docs/images/08-celtemperatuur-nl.png)

**8. Batterij toevoegen in drie stappen**

Stap 1: zoeken vindt je batterij

![Stap 1: zoeken vindt je batterij](screenshots/01-scan.png)

Stap 2: de sensoren controleren

![Stap 2: de sensoren controleren](screenshots/02-sensors.png)

Stap 3: het model en de installatiedatum kiezen

![Stap 3: het model en de installatiedatum kiezen](screenshots/03-model.png)

Deze drie schermen zijn in het Engels gemaakt; staat jouw Home Assistant in het Nederlands, dan zie je ze in het Nederlands.

Meer voorbeelden, van 1 tot 6 batterijen: [galerij](docs/06-dashboard-gallery.nl.md).

## Vragen en problemen

Maak een melding aan op [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues), of vraag het op [Discord](https://discord.gg/eASY4eu7rF).

## Steun dit project

Vind je dit een handige app? Geef hem een ⭐ op GitHub, dan vinden anderen hem ook.

Wil je iets extra's doen? Steun me via [Ko-fi](https://ko-fi.com/satscan).

## Licentie

[GPL-3.0](LICENSE)
