# 09 · Unterstützte Batterien

*[Zurück zur README](../README.de.md) · English: [09-supported-batteries.md](09-supported-batteries.md) · Nederlands: [09-supported-batteries.nl.md](09-supported-batteries.nl.md)*

| Marstek | Meist verbunden über | Ladung | DC-Leistung |
|---|---|---|---|
| Venus E v1 / v2, Venus C | RS485, über ESPHome (LilyGo, M5Stack) oder eine RS485-Netzwerkbrücke (Elfin EW11) mit einer Modbus-Integration | Register 32104 | Register 32102 |
| Venus E v3, Venus A, Venus D | Eingebauter LAN-Anschluss mit Modbus TCP | Register 34002 | Register 30001 |
| B2500 V2 | die MQTT-Integration des B2500 (lokales MQTT), *Enable Extra Battery Data* an | *Host Battery SoC* | *Host Battery Voltage* × *Host Battery Current* |

**Modbus ist nicht nötig.** Jede Anbindung funktioniert, solange sie die Ladung und die **DC**-Leistung der Batterie als Sensoren in Home Assistant liefert: ESPHome, Modbus (RS485 oder LAN) oder eine andere Integration. Die Tabelle nennt die Modelle und Modbus-Wege; nur die Register unterscheiden sich, die Daten sind dieselben.

**MQTT (Venus E v1/v2):** Die Suche achtet auf *Battery State of Charge* und *Battery Power*. Sendet deine Batterie *Battery Power* nicht, kann die App so nicht mit ihr messen; nutze dann eine andere Anbindung. Für die Zellbalance schaltest du in der MQTT-Integration *Cell Data* ein und aktivierst in Home Assistant die Entitäten *Max Cell Voltage* und *Min Cell Voltage* (sie sind standardmäßig aus).

**Marstek B2500 V2 (ab 1.1.0):** Scheint eine Messung nicht zu stimmen, sag es uns über **Etwas melden**. Der B2500 hat keinen Sensor für die Akkuleistung, deshalb berechnet Battery Capacity Pro die DC-Leistung aus *Host Battery Voltage* × *Host Battery Current* (die MQTT-Integration des B2500). Diese beiden Sensoren gibt es nur, wenn in der MQTT-Integration des B2500 **Enable Extra Battery Data** eingeschaltet ist (Option des Add-ons, Docker: `POLL_EXTRA_BATTERY_DATA=true`); standardmäßig ist es aus. Das bleibt eine echte DC-Messung an der Batterie selbst. Werte, die aus Solareingang minus Ausgang oder aus Tageszählern abgeleitet sind, werden bewusst nicht genutzt: Das ist keine DC-Messung der Batterie. Der B2500 V1 meldet keine Spannung und keinen Strom und lässt sich nicht messen.

**Zelltemperaturen:** Manche Anbindungen (auch MQTT bei der v1/v2) melden MOSFET-Temperaturen als „Zelltemperatur“. Battery Capacity Pro nutzt nur echte Zelltemperaturen (optional, als Kontext zu jeder Messung), nie MOS-Temperaturen; die Suche überspringt Sensoren mit MOS, board oder internal im Namen. Für die Zellbalance nutzt es die höchste und niedrigste Zell**spannung**.

Integrationen wie [marstek_venus_modbus](https://github.com/ViperRNMC/marstek_venus_modbus) und [Omnibattery](https://github.com/ffunes/Omnibattery) sowie die gängigen ESPHome-Konfigurationen liefern beide Sensoren.

**Nicht unterstützt:** Anbindungen, die nur die AC-Leistung liefern, wie die meisten Cloud-Anbindungen. AC-Werte enthalten Wandlungsverluste und ergeben eine falsche Kapazität. Wählst du doch einen Sensor, der nach AC aussieht, bekommst du eine Warnung.

## Herstellerdaten pro Modell

Beim Hinzufügen einer Batterie wählst du das Modell; diese Werte werden dann ausgefüllt. Später änderst du sie unter **Einstellungen → Batterien → Macht Battery Capacity Pro selbst**.

| Modell | Nennkapazität | Reserve (Entladetiefe) | Zyklen · Kapazität danach | Garantiezeit |
|---|---|---|---|---|
| Venus E v1 / v2 | 5,12 kWh | 0,51 kWh (90 %) | 6.000 · 80 % | 10 Jahre |
| Venus E v3 | 5,12 kWh | 0,51 kWh (90 %) | 6.000 · 80 % | 10 Jahre |
| Venus C | 2,56 kWh | 0,26 kWh (90 %) | 6.000 · 80 % ⁴ | 10 Jahre |
| Venus D | 2,56 kWh pro Pack (1–6 Packs) | 10 % der Nennkapazität (90 %) | 6.000 · 80 % ¹ | 10 Jahre ² |
| Venus E 4.0 | 5,024 kWh | 0,60 kWh (88 %) | 10.000 · 80 % ³ | 10 Jahre ² |
| Venus E Max | 10,048 kWh | 1,00 kWh (90 %) | 10.000 · 80 % ³ | 10 Jahre ² |
| Venus E Pro | 2,08 kWh pro Pack (1–6 Packs: Grundgerät plus 0–5 weitere) | 10 % der Nennkapazität (90 %) | 10.000 · 80 % ³ | 10 Jahre ² |
| Anderes Modell | selbst eingeben | selbst eingeben | selbst eingeben | selbst eingeben |

¹ Marstek nennt für die Venus D mehr als 10.000 Zyklen, aber keinen Kapazitätsprozentwert; Battery Capacity Pro nutzt die vorsichtigere Linie der Venus E.
² Für dieses Modell nicht genannt; prüfe deine eigenen Bedingungen.
³ Marstek nennt mehr als 10.000 Zyklen (25 °C), aber keinen Kapazitätsprozentwert; Battery Capacity Pro geht von 80 % nach 10.000 Zyklen aus. Die Linie ist flacher als bei den älteren Modellen.
⁴ Marstek nennt für die Venus C mehr als 6.000 Zyklen, aber keinen Kapazitätsprozentwert; Battery Capacity Pro nutzt dieselbe Linie wie bei der Venus E.

Die Venus C ist eine halbe Venus E (2,56 kWh) mit denselben Modbus-Registern wie die Venus E v1/v2. Sie kann auch denselben Modellcode melden (HMG). Wähle beim Hinzufügen also selbst *Venus C*, auch wenn *Venus E v1 / v2* schon ausgewählt ist. Wurde doch die Venus E gewählt, kommt die Messung auf etwa die Hälfte. Die Karte zeigt dann *Modell prüfen* statt Rot, und unter Reparaturen steht, wie du es änderst.

Die Venus E Mini steht nicht in der Liste: Sie verbindet sich nur über Bluetooth und WLAN, es gibt also keinen lokalen Sensor für die DC-Leistung. Hast du Ladung und DC-Leistung doch lokal, wähle *Anderes Modell*. Venus E v1 und v2 bleiben eine Auswahl: gleiche Firmware, gleiche Register und gleicher Modellcode.

Die Venus A hat noch keine voreingestellten Werte: Es wurde keine öffentliche Kapazitätsangabe gefunden. Wähle *Anderes Modell* und gib die Herstellerdaten selbst ein.

## Entladetiefe pro Modell

**Der Bereich ist nicht bei jedem Modell gleich.** Du stellst ihn pro Batterie über die interne Reserve ein (Nennkapazität × (100 % − Entladetiefe)):

| Modell | Entladetiefe | Reserve bei 5,12 kWh | Quelle |
|---|---|---|---|
| Venus E v1 / v2 | 90 % laut Datenblatt; in der Praxis hören manche Geräte bei 11–12 % auf, also 88 % | 0,51 kWh (oder 0,61 kWh bei 88 %) | Datenblatt Venus E / eigene Messung |
| Venus E v3 | 90 % | 0,51 kWh | Handbuch Venus E 3.0 |
| Venus C (2,56 kWh) | 90 % laut einem Händler; Marstek nennt es nicht; in der Praxis hört sie manchmal bei etwa 11 % auf | 0,26 kWh (oder 0,28 kWh, wenn sie bei etwa 11 % aufhört) | Produktseite eines Händlers (sun.store) / Nutzer |
| Venus D (2,56 kWh) | Nicht als Angabe genannt; Marstek rechnet auf der Produktseite mit 90 % | 0,26 kWh | Produktseite Venus D |
| Venus E 4.0 (5,024 kWh) | 88 % | 0,60 kWh | Broschüre Venus E 4.0 |
| Venus E Max (10,048 kWh) | 90 % | 1,00 kWh | Broschüre Venus E Max |
| Venus E Pro (2,08 kWh pro Pack) | 90 % | 0,21 kWh pro Pack | Broschüre Venus E Pro |

Tipp: Sieh bei einer vollständigen Entladung nach, bis zu welchem Prozentwert deine Batterie sinkt. Hört sie bei etwa 10 % auf, nimm 90 %; hört sie bei etwa 12 % auf, nimm 88 %. Eine Venus C, die bei etwa 11 % aufhört (etwa 0,28 kWh bleiben darin), bekommt eine Reserve von 0,28 kWh. Achte darauf, dass die Entladegrenze in der Marstek-App auf dem niedrigsten Wert steht; sonst misst du deine eigene Einstellung und nicht die Reserve der Batterie. Das ändert nur die **kWh** (nutzbar und gemessen), nicht den **noch verfügbaren Prozentwert**: Der folgt aus der Nennkapazität. Einen Wert über 100 % behebst du damit also nicht; siehe [Probleme lösen](05-troubleshooting.de.md).

## Quellen der Herstellerangaben

Geprüft am 20.10.2026 (neue Modelle am 22.10.2026). Wo sich Quellen widersprechen, nutzt Battery Capacity Pro den vorsichtigsten Wert; du kannst alles selbst ändern.

| Angabe | Wert | Quelle |
|---|---|---|
| Kapazitätserhalt nach Zyklen | 80 % nach mehr als 6.000 Zyklen | [Marstek – Venus E Gen 3.0 (Englisch)](https://marstekenergy.com/en-us/products/marstek-venus-e-gen-3) |
| Dasselbe, andere Sprachversion | 80 % nach mehr als 10.000 Zyklen (die App nutzt 6.000) | [Marstek – Venus E Gen 3.0 (Niederländisch)](https://marstekenergy.com/nl-nl/products/marstek-venus-e-gen-3) |
| Nennkapazität Venus E, Zyklen, Garantie | 5.120 Wh · mehr als 6.000 Zyklen · 10 Jahre Garantie | [Marstek – Venus C/E](https://marstekenergy.com/en-us/pages/marstek-venus-c-e) |
| Entladetiefe Venus E 3.0 | 90 % · 5.120 Wh · mehr als 6.000 Zyklen (25 °C) | [Marstek – Download Center, Benutzerhandbuch Venus E 3.0](https://marstekenergy.com/en-us/pages/download-center) |
| Entladetiefe Venus E (frühere Ausführung) | 90 % · 5.120 Wh · mehr als 6.000 Zyklen (25 °C) | Datenblatt Venus E „plug-in battery“, wie von Händlern verbreitet (kein öffentlicher Link bei Marstek) |
| Venus C | 2.560 Wh (51,2 V, LiFePO4 16S) · mehr als 6.000 Zyklen · 10 Jahre Garantie · RS485 | [Marstek – Venus C/E](https://marstekenergy.com/en-us/pages/marstek-venus-c-e), [Marstek.de – Venus C](https://marstek.de/en/products/venus-c) |
| Entladetiefe Venus C | 90 % | [sun.store – Venus C](https://sun.store/en/product/marstek-venus-c-47353) |
| Venus D | 2,56 kWh pro Einheit · mehr als 10.000 Zyklen · Rechenbeispiele mit 90 % Entladetiefe | [Marstek – Venus D](https://marstekenergy.com/en-us/products/marstek-venus-d-ac-version) |
| Venus E 4.0 | 5.024 Wh (314 Ah, 16 V) · 88 % Entladetiefe · mehr als 10.000 Zyklen (25 °C) | [Marstek – Broschüre Venus E 4.0 (PDF)](https://cdn.shopify.com/s/files/1/0746/1575/0952/files/MARSTEK_VENUS-4.0.pdf) |
| Venus E Max | 10.048 Wh (314 Ah, 32 V) · 90 % Entladetiefe · mehr als 10.000 Zyklen (25 °C) | [Marstek – Broschüre Venus E Max (PDF)](https://cdn.shopify.com/s/files/1/0746/1575/0952/files/VENUS_E_MAX.pdf) |
| Venus E Pro | 2.080 Wh pro Pack (41,6 V), Grundgerät plus bis zu 5 weitere Packs · 90 % Entladetiefe · mehr als 10.000 Zyklen (25 °C) · LAN mit Modbus | [Marstek – Broschüre Venus E Pro (PDF)](https://cdn.shopify.com/s/files/1/0746/1575/0952/files/VENUS_E_Pro_EU_EN.pdf), [Produktseite](https://marstekenergy.com/de-de/products/venus-e-pro) |
| Garantie | Material- und Herstellungsfehler; kein Kapazitätsprozentwert; normaler Verschleiß und Nutzung mit Hardware/Software von Dritten ausgeschlossen | [Marstek – Garantiebedingungen](https://marstekenergy.com/en-us/pages/warranty) |

Prüfe deine eigenen Bedingungen. Du änderst die Werte unter **Einstellungen → Batterien → Macht Battery Capacity Pro selbst** (oder über Einstellungen → Geräte & Dienste → Battery Capacity Pro → Konfigurieren).

## Andere Marken (ab 3.0.0)

Neben Marstek kennt Battery Capacity Pro diese Modelle aus seinen Batterieprofilen. **Batterie hinzufügen → Andere Marke** zeigt sie. Die Zahlen unten stammen aus den Datenblättern der Hersteller. Was ein Profil nicht weiß, gibst du beim Hinzufügen selbst ein; die App nimmt dafür nie die Werte einer anderen Batterie. Battery Capacity Pro misst nur auf der Batterieseite (DC): Eine Batterie, die sich nur auf der AC-Seite messen lässt, steht nicht in der Liste.

| Modell | Kapazität | Reserve | Zyklen | Garantie | Du gibst ein |
|---|---|---|---|---|---|
| Zendure SolarFlow 2400 AC mit AB3000X | 2,88 kWh pro AB3000X (60 Ah, 48 V) | unbekannt | 6.000 | 10 Jahre | die Reserve und die Kapazität nach den Zyklen |
| Anker SOLIX Solarbank Max AC | 7,0 kWh | 0 kWh (100 % Entladetiefe) | 10.000 | 10 Jahre | die Kapazität nach den Zyklen |

Die Datenbank kennt auch diese Modelle; sie werden genauso angeboten und beim Hinzufügen mit ihren eigenen Zahlen gefüllt: Sessy, Huawei LUNA2000, Sungrow SBR, Sigenergy SigenStor, Victron GX (Pylontech US5000), Fox ESS EP5 und Hoymiles MS-A2. AECC und HomeWizard stehen auch in der Datenbank, ebenso der Marstek B2500 V1, aber sie lassen sich nur auf der AC-Seite messen, deshalb bietet Battery Capacity Pro sie nicht an.

Beide liefern einen Sensor für die Ladeleistung und einen für die Entladeleistung (beide positiv). Battery Capacity Pro berechnet daraus die Nettoleistung (ein Sensor „Batterieleistung (DC, berechnet)“) und misst auf der DC-Seite, wie bei jeder Batterie.
