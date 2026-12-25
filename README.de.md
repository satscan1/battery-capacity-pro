# Battery Capacity Pro

[![Release](https://img.shields.io/github/v/release/satscan1/battery-capacity-pro)](https://github.com/satscan1/battery-capacity-pro/releases/latest) [![Marketplace Default](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration) [![Stars](https://img.shields.io/github/stars/satscan1/battery-capacity-pro?style=flat)](https://github.com/satscan1/battery-capacity-pro/stargazers) [![Ko-fi](https://img.shields.io/badge/Ko--fi-satscan-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/satscan)

*[English](README.md) · [Nederlands](README.nl.md)*

Verfolge in Home Assistant, ob deine Hausbatterie ihre Kapazität hält, gemessen auf der **Batterieseite (DC)**, nicht an der Steckdose. Für mehrere Marken, bis zu **9 Batterien**.

> **Wie gut bleibt meine Batterie, verglichen mit dem, was der Hersteller angibt?**

✨ **[Was macht Battery Capacity Pro so besonders?](docs/why-battery-capacity-pro.de.md)** Lies die sechs Merkmale →

![Battery Capacity Pro](https://raw.githubusercontent.com/satscan1/battery-capacity-pro/main/docs/images/infographic-en.png)

## Kurz gesagt

- **Zwei Sensoren, die du schon hast:** die Ladung und die DC-Leistung deiner Batterie. Die App findet sie selbst.
- **Gemessen bei einer vollen Entladung** (von 95 % oder höher bis 15 % oder niedriger). Stillstand zählt nicht mit.
- **Verglichen mit deinem eigenen Hersteller:** Grün entspricht der Angabe, Orange liegt darunter, und Rot heißt: dem Hersteller melden.
- **Marken:** Marstek, Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron, Fox ESS und Hoymiles, wenn deine Batterie die DC-Leistung meldet. Dein Modell ist nicht dabei? Wähle „Andere Marke“. [Unterstützte Batterien](docs/05-supported-batteries.md) (Englisch).
- **Schnell fertig:** Wähle dein Modell und das Datum der Inbetriebnahme; die Herstellerdaten werden ausgefüllt.
- **Ladestandsanzeige und Zellbalance:** Du bekommst erst eine Nachricht, wenn eine Abweichung wiederkommt, mit dem, was du tun kannst.
- **Einstellungen in vier Kacheln**, mit einem Suchfeld und **Meine Installation prüfen**.
- **Erklärung in der App:** der Knopf Anleitung und ein (i), wo du es brauchst.
- **Benachrichtigungen:** Wähle, welche Telefone eine Nachricht bekommen und welche Benachrichtigungstypen.
- **Bericht:** einer für die ganze App und einer pro Batterie, auch für den Hersteller.
- **Etwas melden:** ein Fehler, ein Wunsch oder ein neues Gerät. Du liest zuerst, was mitgeht, und sendest es selbst.
- **Zusammen mit Batterijplan Pro und EV-Control Pro** (standardmäßig aus): Mit „Mit EMS verbinden“ teilen die Apps ihre Daten. [So funktioniert es](docs/01-installation.de.md#ems-anbindung).
- **In deinem eigenen Home Assistant:** Deine Messungen bleiben bei dir zu Hause.

## Installation in 3 Schritten

1. Gehe zu **Einstellungen → Marketplace**, suche nach **Battery Capacity Pro**, wähle **Herunterladen** und starte Home Assistant neu. (Nicht gefunden? Wähle **Add from link** und gib `satscan1/battery-capacity-pro` ein.)
2. **Einstellungen → Geräte & Dienste → Integration hinzufügen → Battery Capacity Pro**.
3. Die gefundene Batterie wählen, das Modell auswählen und das Datum der Inbetriebnahme eingeben. Fertig.

Starte Home Assistant danach neu und gehe zu **Einstellungen → Dashboards → Dashboard hinzufügen → Battery Capacity Pro** (Home Assistant 2026.5 und neuer; ältere Versionen: siehe Anleitung). Das Dashboard ordnet deine Batterien (1 bis 9) von selbst an. Die Karten gehören zur Integration; button-card ist nicht mehr nötig. Ausführliche Anleitung: [docs/01-installation.de.md](docs/01-installation.de.md).

## Dokumentation

| Dokument | Inhalt |
|---|---|
| [01 – Installation](docs/01-installation.de.md) | Was du brauchst, Marketplace, Batterie hinzufügen, Karten |
| [06 – Dashboard und Galerie](docs/06-dashboard-gallery.de.md) | Aufteilung für 1 bis 9 Batterien, die Karte mit Nummern erklärt, Galerie |
| [02 – Configuration](docs/02-configuration.md) (Englisch) | Einstellungen, Sensoren, Messungen löschen |
| [03 – How it works](docs/03-how-it-works.md) (Englisch) | Drei Kapazitäten, Messung, Umrechnung auf 100 %, Herstellerangabe und Farben |
| [04 – Fehlerbehebung](docs/04-troubleshooting.de.md) | Häufige Meldungen und Fragen, und was zu tun ist |
| [05 – Supported batteries](docs/05-supported-batteries.md) (Englisch) | Modelle, Entladetiefe pro Modell, **Quellen der Herstellerangaben** |
| [07 – Wie Battery Capacity Pro misst](docs/07-measuring-method.de.md) | Warum nur vollständige Entladungen zählen, und warum Messen bei Zwischenladen nicht zuverlässig ist |

Änderungen pro Version: [CHANGELOG](CHANGELOG.md) (Englisch).

## Screenshots

> Die Screenshots verwenden **Demodaten**: echte Modelle mehrerer Marken mit erfundenen Messungen. Sie zeigen, wie die Bildschirme aussehen, nicht wie diese Modelle tatsächlich altern.

**1. Alle Batterien in einer Übersicht**

![Das Dashboard: die Knopfreihe und die Übersicht](docs/images/01-overzicht-de.png)

**2. Die Batteriekarte: Wie viel passt noch hinein?**

![Batteriekarte](docs/images/03-kaart-marstek-de.png)

Mit **Diagramm** siehst du die Kapazität pro Monat neben der Herstellerangabe:

![Das Diagramm: die Kapazität pro Monat neben der Herstellerangabe](screenshots/card/de/2-diagramm.png)

**3. Stimmt die Ladestandsanzeige noch? Sind die Zellen im Gleichgewicht?**

![Ladestandsanzeige](screenshots/card/de/3-soc.png)

![Zellen](screenshots/card/de/4-zellen.png)

**4. Einstellungen in vier Kacheln**

![Einstellungen](docs/images/04-instellingen-de.png)

**5. Meine Installation prüfen**

![Meine Installation prüfen](docs/images/05-controle-de.png)

**6. Bericht und Etwas melden**

![Bericht](docs/images/07-rapport-de.png)

![Etwas melden](docs/images/06-melden-de.png)

**7. Zelltemperatur (Experiment)**

![Zelltemperatur](docs/images/08-celtemperatuur-de.png)

**8. Batterie hinzufügen in drei Schritten**

Schritt 1: Die Suche findet deine Batterie

![Schritt 1: Die Suche findet deine Batterie](screenshots/de/01-scan.png)

Schritt 2: die Sensoren prüfen

![Schritt 2: die Sensoren prüfen](screenshots/de/02-sensors.png)

Schritt 3: Modell und Datum der Inbetriebnahme wählen

![Schritt 3: Modell und Datum der Inbetriebnahme wählen](screenshots/de/03-model.png)

Mehr Beispiele, von 1 bis 6 Batterien: [Galerie](docs/06-dashboard-gallery.de.md).

## Fragen und Probleme

Erstelle ein Issue auf [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues) oder frage auf [Discord](https://discord.gg/eASY4eu7rF).

## Projekt unterstützen

Findest du die App nützlich? Gib ihr einen ⭐ auf GitHub, damit andere es auch finden.

Möchtest du noch etwas mehr tun? Unterstütze mich über [Ko-fi](https://ko-fi.com/satscan).

## Lizenz

[GPL-3.0](LICENSE)
