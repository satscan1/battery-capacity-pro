# Battery Capacity Pro

[![Release](https://img.shields.io/github/v/release/satscan1/battery-capacity-pro)](https://github.com/satscan1/battery-capacity-pro/releases/latest) [![Marketplace Default](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration) [![Stars](https://img.shields.io/github/stars/satscan1/battery-capacity-pro?style=flat)](https://github.com/satscan1/battery-capacity-pro/stargazers) [![Ko-fi](https://img.shields.io/badge/Ko--fi-satscan-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/satscan)

*[English](README.md) · [Nederlands](README.nl.md)* 

Behalte in Home Assistant im Blick, ob dein Marstek-Heimspeicher seine Kapazität hält, gemessen auf der **DC-Seite** (an der Batterie selbst, nicht an der Steckdose). Bis zu **9 Batterien**.

> **Hält meine Batterie ihre Kapazität, verglichen mit der Herstellerangabe?**

✨ **[Was macht Battery Capacity Pro so besonders?](docs/why-battery-capacity-pro.de.md)** Lies die sechs Merkmale →

![Battery Capacity Pro](https://raw.githubusercontent.com/satscan1/battery-capacity-pro/main/docs/images/infographic-en.png)

## Kurz gesagt 

- **Zwei Sensoren, die du schon hast:** Ladung und DC-Leistung der Batterie. Die Integration findet sie selbst. 
- **Gemessen bei einer vollständigen Entladung** (≥ 95 % → ≤ 15 %) und verglichen mit der nutzbaren Kapazität im Neuzustand.
- **Herstellerangabe** als Maßstab: 80 % nach 6000 Zyklen. Grün im Rahmen der Herstellerangabe, orange darunter, rot bei 75 % oder weniger: über die Marstek-App melden.
- **Jede Anbindung, die Ladung und DC-Leistung liefert:** ESPHome, Modbus (RS485 oder LAN) oder eine andere Integration. Venus E v1, v2, v3, 4.0, Max, Pro, Venus A, Venus C, Venus D. **B2500 V2 (Test)** über die MQTT-Integration des B2500, mit eingeschaltetem *Enable Extra Battery Data*.
- **Plug & Play:** Modell und Datum der Inbetriebnahme wählen; die Herstellerdaten werden für dich ausgefüllt. Die Zyklen vor Battery Capacity Pro kommen aus dem Zähler der Batterie, wenn es einen gibt (AC-Seite, eine Schätzung). Später gefundene Sensoren stehen unter Reparaturen bereit.
- **Eigene Karten und ein Dashboard mit einem Klick:** kein button-card nötig.
- **Zeigt, ob es funktioniert:** ein Status pro Batterie und „sammelt Daten“ bis zur ersten vollständigen Entladung. Gab es in den letzten Tagen schon eine, gibt es sofort eine erste Messung.
- **Optional:** Zellspannungsdifferenz nach Vollladung und Zelltemperatur als Kontext (experimentell).
- **Ladestandsanzeige und Zellbalance:** Battery Capacity Pro erkennt, wenn die Ladestandsanzeige abweicht oder die Zellen aus dem Gleichgewicht geraten, und gibt nur bei einem Muster einen Hinweis mit dem, was zu tun ist. Ein Klick blendet ihn aus.
- Schaltflächen **Diagramm · Ladestandsanzeige · Zellen · Bericht** auf der Batteriekarte.
- **Einstellungen auf dem Dashboard:** vier Kacheln, ein Suchfeld und **Meine Installation prüfen**, das zeigt, ob alles richtig eingestellt ist. Eine Änderung gilt sofort, mit **Rückgängig machen**, falls du dich vertust. [So funktioniert es](docs/06-dashboard-gallery.de.md#einstellungen).
- **Etwas melden:** ein Fehler, ein Wunsch oder ein neues Gerät, mit Angaben, die du zuerst selbst lesen kannst. Die App sendet nie selbst etwas. [So funktioniert es](docs/06-dashboard-gallery.de.md#etwas-melden).
- **Schlank und lokal:** alles in Home Assistant, ohne InfluxDB und ohne Cloud.
- **Knopfreihe** (neu in 2.0): Bericht, Anleitung, Einstellungen, Etwas melden und **Batterie hinzufügen**, mit einem orangen Punkt, wenn eine Batterie gefunden wurde, die noch nicht gemessen wird.
- **Andere Marken** (neu in 3.0): Battery Capacity Pro kennt Batteriemodelle aus einer Liste von Batterieprofilen (eingebaut und ab und zu aus dem Profile-Repository aktualisiert). Bei Batterie hinzufügen gibt es die Auswahl „Andere Marke“. Marstek funktioniert genau wie vorher. Die ersten anderen Modelle sind der Zendure SolarFlow 2400 AC und die Anker SOLIX Solarbank Max AC. Die App misst nur auf der Batterieseite (DC). Eine Batterie, die nur auf der AC-Seite messbar ist, steht deshalb nicht in der Liste.
- **EMS-Anbindung** (neu in 2.0, optional, **standardmäßig aus**): teilt die gemessene Kapazität und die Zyklen jeder Batterie mit anderen SatScan-Apps. Keine anderen SatScan-Apps? Lass sie aus. Der Punkt am Schalter in der Knopfreihe zeigt den Status: grün, wenn alles in Ordnung ist und EV-Control Pro oder Batterijplan Pro gefunden wurde; orange, wenn ein Wert blockiert ist oder fehlt, wenn ein Wert einen Fehler meldet oder wenn keine andere SatScan-App gefunden wurde; rot, wenn wegen Fehlern nichts geteilt wird; grau, wenn er aus ist. Halte die Maus darüber oder tippe auf den Punkt, um die Erklärung zu sehen. [So funktioniert sie](docs/01-installation.de.md#ems-anbindung).
- **Ein Bericht für die ganze App und eine Verbindung mit Batterijplan Pro** (neu in 3.1): Der Knopf Bericht in der Knopfreihe liefert einem Administrator einen Bericht mit dem Status der ganzen App und einem Block pro Batterie. Bei eingeschalteter EMS-Verbindung liest Battery Capacity Pro das Batterieprofil und die Zelltemperatur, die Batterijplan Pro teilt. Nur Batterien, die auf der Batterieseite (DC) messbar sind, werden angeboten; das Experiment mit AC-Messung ist entfallen.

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

Die Screenshots verwenden **Demodaten**: echte Modelle mehrerer Marken (Marstek, Zendure, Anker SOLIX, Sessy, Huawei, Sungrow und Sigenergy) mit erfundenen Messungen. Sie zeigen, wie die Bildschirme aussehen, nicht wie diese Modelle tatsächlich altern. Mehr Beispiele, von 1 bis 6 Batterien: [Galerie](docs/06-dashboard-gallery.de.md).

**Das Dashboard: die Knopfreihe und die Übersicht aller Batterien**

![Das Dashboard: die Knopfreihe und die Übersicht aller Batterien](docs/images/01-overzicht-de.png)

**1. Batterie hinzufügen: der Scan findet die Sensoren, die du schon hast**

![Scan](screenshots/de/01-scan.png)

**2. Vorgeschlagene Sensoren prüfen (Zellspannung und Zelltemperatur sind optional)**

![Sensoren](screenshots/de/02-sensors.png)

**3. Modell und Datum der Inbetriebnahme wählen: die Herstellerdaten werden für dich ausgefüllt**

![Modell](screenshots/de/03-model.png)

**4. Alles später ändern: mit dem Knopf Einstellungen auf dem Dashboard oder unter Konfigurieren in Home Assistant: Herstellerdaten und Garantie…**

![Herstellerdaten](screenshots/de/03-factory-data.png)

**…und weiter unten das Vorzeichen des Leistungssensors, Hinweise, der Menüeintrag in der Seitenleiste und die Empfindlichkeit für die Ladestandsanzeige und die Zellbalance**

![Einstellungen](screenshots/de/04-settings.png)

**5. Ein Gerät pro Batterie**

![Integration](screenshots/de/05-integration.png)

![Gerät](screenshots/de/06-device.png)

**6. Die Batteriekarte**

![Batteriekarte](docs/images/03-kaart-marstek-de.png)

Nach einem Klick auf **Diagramm**: die Kapazität pro Monat, verglichen mit der Herstellerangabe

![Diagramm](screenshots/card/de/2-diagramm.png)

Nach einem Klick auf **Ladestandsanzeige**: stimmt die Ladestandsanzeige noch?

![Ladestandsanzeige](screenshots/card/de/3-soc.png)

Nach einem Klick auf **Zellen**: sind die Zellen noch im Gleichgewicht?

![Zellen](screenshots/card/de/4-zellen.png)

## Fragen und Probleme

Erstelle ein Issue auf [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues) oder frage auf [Discord](https://discord.gg/eASY4eu7rF).

## Projekt unterstützen

Findest du die App nützlich? Gib ihr einen ⭐ auf GitHub, damit andere es auch finden.

Möchtest du noch etwas mehr tun? Unterstütze mich über [Ko-fi](https://ko-fi.com/satscan).

## Lizenz

[GPL-3.0](LICENSE)
