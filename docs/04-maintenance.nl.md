# 04 · Onderhoud en bijwerken

*[Terug naar de README](../README.nl.md) · English: [04-maintenance.md](04-maintenance.md) · Deutsch: [04-maintenance.de.md](04-maintenance.de.md)*

## Wat je af en toe doet

Niets bijzonders. Laat de batterij af en toe in één keer van vol naar leeg gaan: alleen een volledige ontlading (van 95 % of hoger naar 15 % of lager) geeft een nieuwe meting. Vraagt iets je aandacht, dan zie je dat op de kaart van de batterij en onder **Instellingen → Reparaties**. Wil je zelf kijken? Open **Instellingen → Controleer mijn installatie**.

## Bijwerken

1. Werk Battery Capacity Pro bij in de Marketplace.
2. Herstart Home Assistant.
3. Ververs de pagina één keer (Ctrl+F5). In de Home Assistant-app: sluit de app helemaal en open hem opnieuw.

Je instellingen, sensoren en metingen blijven staan. Wat er is veranderd, staat in de [CHANGELOG](../CHANGELOG.md) (Engels).

## Een batterij erbij of eraf

- **Erbij:** de knop **Batterij toevoegen**, of **Instellingen → Apparaten en diensten → Voeg integratie toe → Battery Capacity Pro**. Zie [01 · Installatie](01-installation.nl.md).
- **Eraf:** **Instellingen → Batterijen → Meer → Batterijen toevoegen of weghalen**. De metingen blijven bewaard.

## Een andere sensor of een ander model

Heet een sensor anders, of gebruik je een andere koppeling? Kies de nieuwe sensor bij **Instellingen → Batterijen → Sensoren: lading en vermogen**. Met **Ja, neem over** blijven je metingen staan. Zie [08 · Instellingen en sensoren](08-configuration.nl.md#andere-sensor-kiezen).

## Back-up

Maak per batterij een back-up bij **Instellingen → Systeem → Back-up maken en terugzetten**. Je krijgt één bestand met alle metingen; een kopie blijft ook in Home Assistant staan. Terugzetten doe je op dezelfde plek. Zie [08 · Instellingen en sensoren](08-configuration.nl.md#back-up-maken-en-terugzetten).

## De app verwijderen

1. Maak van elke batterij een back-up als je de metingen wilt bewaren.
2. Verwijder de batterijen bij **Instellingen → Apparaten en diensten → Battery Capacity Pro**.
3. Verwijder Battery Capacity Pro in de Marketplace en herstart Home Assistant.

De metingen blijven staan in de map `.storage` van Home Assistant.

Verder: [05 · Problemen oplossen](05-troubleshooting.nl.md)
