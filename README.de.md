<p align="center"><img src="docs/images/logo.png" width="200" alt="Battery Capacity Pro"></p>

<p align="center"><a href="https://github.com/satscan1/battery-capacity-pro/releases/latest"><img src="https://img.shields.io/github/v/release/satscan1/battery-capacity-pro" alt="Release"></a> <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration"><img src="https://img.shields.io/badge/Marketplace-Default-41BDF5.svg" alt="Marketplace Default"></a> <a href="https://github.com/satscan1/battery-capacity-pro/stargazers"><img src="https://img.shields.io/github/stars/satscan1/battery-capacity-pro?style=flat" alt="Stars"></a> <a href="https://ko-fi.com/satscan"><img src="https://img.shields.io/badge/Ko--fi-satscan-FF5E5B?logo=kofi&logoColor=white" alt="Ko-fi"></a></p>

# Battery Capacity Pro

*Wie gut bleibt meine Batterie, verglichen mit dem, was der Hersteller angibt?*

*English: [README.md](README.md) · Nederlands: [README.nl.md](README.nl.md)*

*Version 3.3.0*

Verfolge in Home Assistant, ob deine Hausbatterie ihre Kapazität hält, gemessen auf der **Batterieseite (DC)**, nicht an der Steckdose. Für mehrere Marken, bis zu **9 Batterien**.

✨ **[Was macht Battery Capacity Pro so besonders?](docs/why-battery-capacity-pro.de.md)** Lies die sechs Merkmale →

<p align="center"><img src="docs/images/infographic-de.webp" width="95%" alt="Battery Capacity Pro"></p>

## Was Battery Capacity Pro tut

- **Zwei Sensoren, die du schon hast:** die Ladung und die DC-Leistung deiner Batterie. Die App findet sie selbst.
- **Gemessen bei einer vollen Entladung** (von 95 % oder höher bis 15 % oder niedriger). Stillstand zählt nicht mit.
- **Verglichen mit deinem eigenen Hersteller:** Grün entspricht der Angabe, Orange liegt darunter, und Rot heißt: dem Hersteller melden.
- **Marken:** Marstek, Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron, Fox ESS und Hoymiles, wenn deine Batterie die DC-Leistung meldet. Dein Modell ist nicht dabei? Wähle „Andere Marke“. [Unterstützte Batterien](docs/09-supported-batteries.de.md).
- **Schnell fertig:** Wähle dein Modell und das Datum der Inbetriebnahme; die Herstellerdaten werden ausgefüllt.
- **Ladestandsanzeige und Zellbalance:** Du bekommst erst eine Nachricht, wenn eine Abweichung wiederkommt, mit dem, was du tun kannst.
- **Einstellungen in vier Kacheln**, mit einem Suchfeld und **Meine Installation prüfen**.
- **Erklärung in der App:** der Knopf Anleitung und ein (i), wo du es brauchst.
- **Benachrichtigungen:** Wähle, welche Telefone eine Nachricht bekommen und welche Benachrichtigungstypen.
- **Bericht:** einer für die ganze App und einer pro Batterie, auch für den Hersteller.
- **Etwas melden:** ein Fehler, ein Wunsch oder ein neues Gerät. Du liest zuerst, was mitgeht, und sendest es selbst.
- **Zusammen mit Batterijplan Pro und EV-Control Pro** (standardmäßig aus): Mit „Mit EMS verbinden“ teilen die Apps ihre Daten. [So funktioniert es](docs/01-installation.de.md#ems-anbindung).
- **In deinem eigenen Home Assistant:** Deine Messungen bleiben bei dir zu Hause.

## Was du siehst

<p align="center"><img src="docs/images/overview-numbered-de.webp" width="95%" alt="Der Hauptbildschirm"></p>

Die Bilder zeigen echte Modelle mit erfundenen Messungen, nicht wie diese Modelle wirklich altern.

1. **Mit EMS verbinden**: die Verbindung mit deinen anderen SatScan-Apps, an oder aus. Tippe auf den Punkt für eine Erklärung.
2. **Knöpfe**: Bericht, Anleitung, Einstellungen, Batterie hinzufügen, Etwas melden und Discord.
3. **Zelltemperatur**: nur da, wenn dieses Experiment an ist.
4. **Deine Batterien**: Der Punkt zeigt den Stand, das Zeichen hinter dem Namen, ob die Messung läuft.
5. **Trend**: steigend, stabil oder fallend über die gezeigten Monate.
6. **Jetzt**: wie viel von der nutzbaren Kapazität übrig ist, nach der letzten Messung.
7. **Monate**: von neu nach alt. Die große Zahl ist gemessen, die kleine ist die Herstellerangabe für diesen Monat.
8. **Herstellerangabe**: was der Hersteller jetzt erwartet, bei deiner Zahl der Zyklen.
9. **Farben und Zeichen**: was Grün, Orange und Rot bedeuten, und die Zeichen hinter einem Namen.

Die Erklärung zu jedem Teil steht in [02 · Der Bildschirm](docs/02-screen.de.md).

**Weitere Bildschirme**

Die Batteriekarte, das Diagramm, die Ladestandsanzeige, die Zellen, die Einstellungen, Meine Installation prüfen, der Bericht, Etwas melden und die Zelltemperatur.

<p align="center"><img src="docs/screenshots/de/02-battery-card.webp" width="48%" alt="Batteriekarte"> <img src="docs/screenshots/de/03-chart.webp" width="48%" alt="Das Diagramm: die Kapazität pro Monat neben der Herstellerangabe"> <img src="docs/screenshots/de/04-charge-level-meter.webp" width="48%" alt="Ladestandsanzeige"> <img src="docs/screenshots/de/05-cells.webp" width="48%" alt="Zellen"> <img src="docs/screenshots/de/06-settings.webp" width="48%" alt="Einstellungen"> <img src="docs/screenshots/de/07-check.webp" width="48%" alt="Meine Installation prüfen"> <img src="docs/screenshots/de/08-report.webp" width="48%" alt="Bericht"> <img src="docs/screenshots/de/09-report-something.webp" width="48%" alt="Etwas melden"> <img src="docs/screenshots/de/10-cell-temperature.webp" width="48%" alt="Zelltemperatur"></p>

**Eine Batterie hinzufügen in drei Schritten**

<p align="center"><img src="docs/screenshots/de/11-add-scan.webp" width="32%" alt="Schritt 1: Die Suche findet deine Batterie"> <img src="docs/screenshots/de/12-add-sensors.webp" width="32%" alt="Schritt 2: die Sensoren prüfen"> <img src="docs/screenshots/de/13-add-model.webp" width="32%" alt="Schritt 3: Modell und Datum der Inbetriebnahme wählen"></p>

Mehr Beispiele, von 1 bis 6 Batterien: [Galerie](docs/02-screen.de.md#galerie).

## Neu in 3.3.0

- **Mehr zu teilen mit EMS Command Pro**, der App, die deine SatScan-Apps in einer Übersicht zeigt: der genaue Prozentwert vom Neuzustand, die Garantie, die letzten zehn vollständigen Entladungen, die offenen Meldungen, das Ergebnis von Meine Installation prüfen und die Zahlen des Berichts. Nur mit **Mit EMS verbinden** an.
- **Nur teilen, wenn es etwas Neues gibt**, und sonst einmal alle 12 Stunden.
- **Welchen Bericht brauche ich?** Der Knopf Anleitung erklärt es jetzt.

Alle Änderungen stehen im [CHANGELOG](CHANGELOG.md) und in den [Release Notes von 3.3.0](docs/release-notes-3.3.0.md) (Englisch).

## Was du brauchst

| | |
|---|---|
| Home Assistant | 2025.3 oder neuer. Das Dashboard mit einem Klick braucht 2026.5 |
| Deine Batterie | Zwei Sensoren in Home Assistant: die Ladung (%) und die DC-Leistung. Modelle: [09 · Unterstützte Batterien](docs/09-supported-batteries.de.md) |
| Für die Zellbalance (optional) | Die höchste und niedrigste Zellspannung |

Sonst nichts: kein zusätzliches Messgerät und keine eigene Datenbank.

## Installation

1. Gehe zu **Einstellungen → Marketplace**, suche nach **Battery Capacity Pro**, wähle **Herunterladen** und starte Home Assistant neu. (Nicht gefunden? Wähle **Add from link** und gib `satscan1/battery-capacity-pro` ein.)
2. **Einstellungen → Geräte & Dienste → Integration hinzufügen → Battery Capacity Pro**.
3. Die gefundene Batterie wählen, das Modell auswählen und das Datum der Inbetriebnahme eingeben. Fertig.

Starte Home Assistant danach neu und gehe zu **Einstellungen → Dashboards → Dashboard hinzufügen → Battery Capacity Pro** (Home Assistant 2026.5 und neuer; ältere Versionen: siehe Anleitung). Das Dashboard ordnet deine Batterien (1 bis 9) von selbst an. Die Karten gehören zur Integration; button-card ist nicht mehr nötig. Ausführliche Anleitung: [docs/01-installation.de.md](docs/01-installation.de.md).

## Dokumentation

| Teil | Worum es geht |
|---|---|
| [Was macht Battery Capacity Pro so besonders?](docs/why-battery-capacity-pro.de.md) | Die sechs Merkmale |
| [01 · Installation](docs/01-installation.de.md) | Was du brauchst, Installation, Batterie hinzufügen, Karten, EMS-Anbindung |
| [02 · Der Bildschirm](docs/02-screen.de.md) | Was jeder Teil zeigt, Aufteilung für 1 bis 9 Batterien, Galerie |
| [03 · So funktioniert es](docs/03-how-it-works.de.md) | Drei Kapazitäten, das Messen, Herstellerangabe und Farben, Zellbalance |
| [04 · Wartung und Aktualisieren](docs/04-maintenance.de.md) | Aktualisieren, Sicherung, eine Batterie hinzufügen oder entfernen |
| [05 · Probleme lösen](docs/05-troubleshooting.de.md) | Häufige Meldungen und was du tust |
| [06 · Häufige Fragen](docs/06-faq.de.md) | Acht kurze Antworten |
| [07 · Wie Battery Capacity Pro misst](docs/07-measuring-method.de.md) | Warum nur vollständige Entladungen zählen |
| [08 · Einstellungen und Sensoren](docs/08-configuration.de.md) | Alle Einstellungen, die Sensoren, Sicherung, Messungen löschen |
| [09 · Unterstützte Batterien](docs/09-supported-batteries.de.md) | Modelle, Entladetiefe, **Quellen der Herstellerangaben** |

## Fragen und Probleme

Erstelle ein Issue auf [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues) oder frage auf [Discord](https://discord.gg/eASY4eu7rF).

## Unterstütze dieses Projekt

Findest du die App nützlich? Gib ihr einen ⭐ auf GitHub, damit andere es auch finden.

Möchtest du noch etwas mehr tun? Unterstütze mich über [Ko-fi](https://ko-fi.com/satscan).

## Lizenz

Code: [GPL-3.0](LICENSE). Logo und Bilder: siehe [LICENSE-ICONS.md](LICENSE-ICONS.md).
