# Battery Capacity Pro

[![Release](https://img.shields.io/github/v/release/satscan1/battery-capacity-pro)](https://github.com/satscan1/battery-capacity-pro/releases/latest) [![Marketplace Default](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration) [![Stars](https://img.shields.io/github/stars/satscan1/battery-capacity-pro?style=flat)](https://github.com/satscan1/battery-capacity-pro/stargazers) [![Ko-fi](https://img.shields.io/badge/Ko--fi-satscan-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/satscan)

*[English](README.md) · [Deutsch](README.de.md)* 

Volg in Home Assistant of je Marstek-thuisbatterij zijn capaciteit houdt, gemeten aan de **DC-kant** (de batterij zelf, niet het stopcontact). Tot **9 batterijen**.

> **Houdt mijn batterij zijn capaciteit vast, vergeleken met wat de fabrikant specificeert?**

✨ **[Wat maakt Battery Capacity Pro zo bijzonder?](docs/why-battery-capacity-pro.nl.md)** Lees de zes kenmerken →

![Battery Capacity Pro](https://raw.githubusercontent.com/satscan1/battery-capacity-pro/main/docs/images/infographic-en.png)

## In het kort

- **Twee sensoren die je al hebt:** lading en DC-vermogen van de batterij. De integratie vindt ze zelf.
- **Gemeten bij een volle ontlading** (≥ 95 % → ≤ 15 %) en vergeleken met de bruikbare capaciteit van een nieuwe batterij.
- **Specificatie van de fabrikant** als maatstaf: 80 % na 6.000 cycli. Groen volgens specificatie, oranje eronder, rood bij 75 % of lager: melden via de Marstek-app.
- **Elke koppeling die lading en DC-vermogen levert:** ESPHome, Modbus (RS485 of LAN) of een andere integratie. Venus E v1, v2, v3, 4.0, Max, Pro, Venus A, Venus C, Venus D. **B2500 V2 (test)** via de MQTT-integratie van de B2500, met *Enable Extra Battery Data* aan.
- **Plug & play:** kies je model en installatiedatum; de fabrieksgegevens worden voor je ingevuld. De cycli van vóór Battery Capacity Pro komen uit de teller van de batterij als die er is (AC-kant, een schatting). Later gevonden sensoren staan klaar onder Reparaties.
- **Laat zien of het werkt:** een status per batterij, en "verzamelt data" tot de eerste volledige ontlading.
- **Optioneel: celbalans:** het verschil tussen de hoogste en laagste cel na een volle lading.
- **Laadniveaumeter en celbalans:** Battery Capacity Pro ziet wanneer de laadniveaumeter gaat afwijken of de cellen uit balans raken, en geeft alleen bij een patroon een melding met wat je kunt doen. Eén klik en het is weg.
- **Celtemperatuur als context (experimenteel)** en de knoppen **Grafiek · Laadniveaumeter · Cellen · Rapport** op de batterijkaart.
- **Instellingen op het dashboard:** vier tegels, een zoekveld en **Controleer mijn installatie**, dat laat zien of alles goed staat. Een wijziging geldt meteen, met **Ongedaan maken** voor als je je vergist. [Zo werkt het](docs/02-configuration.nl.md).
- **Iets melden:** een fout, een wens of een nieuw apparaat, met gegevens die je eerst zelf kunt lezen. De app verstuurt nooit zelf iets. [Zo werkt het](docs/06-dashboard-gallery.nl.md#iets-melden).
- **Licht en lokaal:** alles in Home Assistant, geen InfluxDB of cloud.
- **Knoppenrij** (nieuw in 2.0): Rapport, Uitleg, Instellingen, Iets melden en **Batterij toevoegen**, met een oranje stip als er een batterij gevonden is die nog niet gemeten wordt.
- **Andere merken** (nieuw in 3.0): Battery Capacity Pro kent batterijmodellen uit een lijst met batterijprofielen (ingebouwd, en af en toe bijgewerkt uit de profielen-repo). Bij Batterij toevoegen is er een keuze "Ander merk". Marstek werkt precies als voorheen. De eerste andere modellen zijn de Zendure SolarFlow 2400 AC en de Anker SOLIX Solarbank Max AC. De app meet alleen aan de batterijkant (DC). Een batterij die alleen aan de AC-kant te meten is, staat daarom niet in de lijst.
- **EMS-koppeling** (nieuw in 2.0, optioneel, **standaard uit**): deelt de gemeten capaciteit en de cycli van elke batterij met andere SatScan-apps. Geen andere SatScan-apps? Laat hem uit. De stip bij de schakelaar in de knoppenrij geeft de status: groen als alles in orde is en EV-Control Pro of Batterijplan Pro gevonden is; oranje als een waarde geblokkeerd is of ontbreekt, als een waarde een fout geeft of als er geen andere SatScan-app is gevonden; rood als er door fouten niets wordt gedeeld; grijs als hij uit staat. Houd de muis erboven, of tik op de stip, voor de uitleg. [Zo werkt het](docs/01-installation.nl.md#ems-koppeling).
- **Eén rapport voor de hele app en een koppeling met Batterijplan Pro** (nieuw in 3.1): de knop Rapport in de knoppenrij geeft een beheerder één rapport met de status van de hele app en een blok per batterij. Met de EMS-koppeling aan leest Battery Capacity Pro het batterijprofiel en de celtemperatuur die Batterijplan Pro deelt. Alleen batterijen die aan de batterijkant (DC) te meten zijn worden aangeboden; het experiment met AC-meting is weg.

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

> De schermafbeeldingen gebruiken **demogegevens**: echte modellen van verschillende merken (Marstek, Zendure, Anker SOLIX, Sessy, Huawei, Sungrow en Sigenergy) met verzonnen metingen. Ze laten zien hoe de schermen eruitzien, niet hoe deze modellen in werkelijkheid verouderen.

**Het dashboard: de knoppenrij en het overzicht van alle batterijen**

![Het dashboard: de knoppenrij en het overzicht van alle batterijen](docs/images/01-overzicht-nl.png)

**1. Batterij toevoegen: de scan vindt de sensoren die je al hebt**

![Scan](screenshots/01-scan.png)

**2. Voorgestelde sensoren controleren (celspanning en celtemperatuur zijn optioneel)**

![Sensoren](screenshots/02-sensors.png)

**3. Kies het model en de installatiedatum: de fabrieksgegevens worden voor je ingevuld**

![Model](screenshots/03-model.png)

**4. Alles later aanpassen: met de knop Instellingen op het dashboard, of onder Configureren in Home Assistant: fabrieksgegevens en garantie…**

![Fabrieksgegevens](screenshots/03-factory-data.png)

**…en verderop plus/min van de vermogensensor, meldingen, het menu-item in de zijbalk en de gevoeligheid voor de laadniveaumeter en de celbalans**

![Instellingen](screenshots/04-settings.png)

**5. Eén apparaat per batterij**

![Integratie](screenshots/05-integration.png)

![Apparaat](screenshots/06-device.png)

**6. De batterijkaart. Meer voorbeelden, van 1 tot 9 batterijen: [galerij](docs/06-dashboard-gallery.nl.md)**

![Batterijkaart](docs/images/03-kaart-marstek-nl.png)

Na een klik op **Grafiek**: de capaciteit per maand, afgezet tegen de specificatie

![Grafiek](screenshots/card/nl/2-grafiek.png)

Na een klik op **Laadniveaumeter**: klopt de laadniveaumeter nog?

![Laadniveaumeter](screenshots/card/nl/3-soc.png)

Na een klik op **Cellen**: zijn de cellen nog in balans?

![Cellen](screenshots/card/nl/4-cellen.png)

**7. Standaardkaarten (niets extra's nodig)**

![Standaardkaarten](screenshots/09-standard-cards.png)

De installatieschermen van Home Assistant zijn in het Engels gemaakt; in een Nederlandstalige HA staan dezelfde schermen in het Nederlands.

## Vragen en problemen

Maak een melding aan op [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues), of vraag het op [Discord](https://discord.gg/eASY4eu7rF).

## Steun dit project

Vind je dit een handige app? Geef hem een ⭐ op GitHub, dan vinden anderen hem ook.

Wil je iets extra's doen? Steun me via [Ko-fi](https://ko-fi.com/satscan).

## Licentie

[GPL-3.0](LICENSE)
