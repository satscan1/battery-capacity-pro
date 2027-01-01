# 03 · So funktioniert es

*[Zurück zur README](../README.de.md) · English: [03-how-it-works.md](03-how-it-works.md) · Nederlands: [03-how-it-works.nl.md](03-how-it-works.nl.md)*

## Drei Kapazitäten, streng getrennt

| | Bedeutung | Venus E 5,12 kWh |
|---|---|---|
| **Nennkapazität** | Was laut Hersteller insgesamt in den Zellen steckt | 5,12 kWh |
| **Nutzbare Kapazität** | Nennkapazität × Entladetiefe (DoD). Das sind **100 % vom Neuzustand**. | 90 % DoD → 4,61 kWh |
| **Gemessene Kapazität** | Was bei einer **vollständigen Entladung** wirklich aus den Zellen kam, umgerechnet auf den nutzbaren Bereich | z. B. 4,46 kWh = 97 % |

## Wie gemessen wird

1. **Ereignis**: jede Änderung der Ladung oder der DC-Leistung.
2. **Kontext**: Battery Capacity Pro summiert die DC-Leistung zu Energie (wie ein Riemann-Helfer, höchstens 1 Minute pro Schritt) und erkennt Lade- und Entladedurchgänge. Ein Durchgang endet erst, wenn die Ladung vom erreichten Extrem 3 Punkte zurückläuft. Nur Durchgänge von mindestens 20 Punkten werden festgehalten.
3. **Ergebnis**: ein Datensatz pro Durchgang, gespeichert in Home Assistant selbst (`.storage`). Du brauchst keine InfluxDB.

Nur **vollständige Entladungen** zählen für die Kapazität: Sie beginnen bei 95 % oder höher und enden bei 15 % oder niedriger. Die Berechnung:

```
gemessene kWh = DC-Energie aus den Zellen ÷ Rückgang der Ladung × nutzbarer Bereich
```

### Umrechnung auf 100 % vom Neuzustand

Die Ladung (SOC) der Batterie läuft von 0 bis 100 % der **Nennkapazität**. Nutzbar ist nur der Teil innerhalb der Entladetiefe: Bei 90 % sind das 90 SOC-Punkte. Battery Capacity Pro misst, wie viele kWh pro SOC-Punkt aus den Zellen kommen, und rechnet das auf den ganzen nutzbaren Bereich um. Dieses Ergebnis ist das, was die Batterie jetzt liefert. Es wird mit der nutzbaren Kapazität einer neuen Batterie verglichen (= 100 %).

Beispiel (Nennkapazität 5,12 kWh, Reserve 0,61 kWh, also 88 % nutzbar = 4,51 kWh):

| Schritt | Wert |
|---|---|
| Gemessene vollständige Entladung | 100 % → 11 % = 89 SOC-Punkte, 4,42 kWh DC |
| Pro SOC-Punkt | 4,42 ÷ 89 = 0,0497 kWh |
| Umgerechnet auf den nutzbaren Bereich | 0,0497 × 88 = 4,37 kWh |
| Noch verfügbar | 4,37 ÷ 4,51 = **97 %** |

Der nutzbare Bereich ist je nach Modell verschieden; siehe [Unterstützte Batterien](09-supported-batteries.de.md#entladetiefe-pro-modell).

Der angezeigte Wert ist der **Median der letzten 3** vollständigen Entladungen des vergangenen Jahres.

Teilentladungen zählen bewusst nicht: Ein Prozent im unteren Bereich liefert mehr kWh als eines im oberen. Ein Neustart von Home Assistant von höchstens 10 Minuten wird überbrückt: Die Energie in diesen Minuten wird aus der Leistung kurz davor und kurz danach geschätzt (meist weniger als 0,5 % Unterschied). Ist der Leistungssensor kurz nicht verfügbar (zum Beispiel bei einer wackligen Modbus-Verbindung), wird das genauso überbrückt, bis zu 5 Minuten. Dauert der Neustart oder der Ausfall länger, zählt dieser Durchgang nicht.

### Stillstand zählt nicht mit

*Ab 3.2.0.* Steht die Batterie still, meldet der Leistungssensor oft trotzdem ein paar Watt. Über Tage summiert sich das zu Energie, die nie genutzt wurde, und die Batterie sieht besser aus, als sie ist. Deshalb:

* Bei **25 W oder weniger** steht die Batterie still. Was der Sensor dann meldet, zählt nicht: nicht für die Messung und nicht für die Zyklen. Ab 26 W zählt alles wie gewohnt.
* Sinkt die Ladung, während die Batterie stillsteht, werden auch diese Punkte abgezogen. Das beginnt nach 10 Minuten, weil die Ladestandsanzeige oft etwas nachläuft.
* **Ältere Messungen**, die länger als 24 Stunden dauerten und über 110 % lagen, zählen nicht mehr: Darin steckte zu viel Stillstand. Alle anderen älteren Messungen zählen wie bisher. Die Messungen, die wegfallen, bleiben erhalten und stehen im Bericht mit dem Hinweis, dass die Batterie zu lange stillstand. Bevor das zum ersten Mal passiert, erstellt die App selbst eine Sicherung. Deine Zyklen bleiben, wie sie sind.

## Herstellerangabe und Farben

Die Linie, mit der die Messung verglichen wird, ist die **Herstellerangabe pro Zyklus**: 80 % Kapazität nach 6.000 Vollzyklen, also 0,0033 Punkte pro Zyklus. Vollzyklen = entladene DC-kWh ÷ nutzbare Kapazität, dazu eventuell die Zyklen von vor dem Messen. Hat die Batterie einen Zähler *Gesamtentladung*, kommen diese aus dem Zähler: Er misst auf der AC-Seite und ist deshalb eine Schätzung, ungenauer als das, was Battery Capacity Pro selbst auf der DC-Seite misst. Zeige auf der Karte auf die Zeile mit den Zyklen, um zu sehen, woher die Zahl kommt. Die „Herstellerangabe“ auf der Karte ist diese Linie bei der jetzigen Zahl der Zyklen (z. B. 98,8 % bei 369 Zyklen).

Das ist eine **Angabe, keine Garantie**. Marstek gibt keine Kapazitätsgarantie in Jahren; deshalb gibt es keine Zeitlinie.

| Farbe | Bedeutung |
|---|---|
| 🟢 Grün | Entspricht der Herstellerangabe oder liegt höchstens 5 Punkte darunter |
| 🟠 Orange | Unter der Herstellerangabe, aber über 75 % |
| 🔴 Rot | **75 % oder weniger**: Melde es dem Hersteller (bei Marstek **über die Marstek-App**). Ab 1.0.0: nach 5 vollständigen Entladungen hintereinander auf oder unter 75 % eine Meldung unter Einstellungen → Reparaturen und auf dem Telefon, mit dem Tipp, den Bericht für den Hersteller beizulegen (ab 3.1.0 mit dem Namen der Marke und ihrem Garantietext) |

Der Abstand zeigt, wie viele kWh die Batterie über oder unter der Herstellerangabe liegt. Alle Grenzen kannst du anpassen.

Die Messungen **helfen bei einer Meldung**, sie sind kein Beweis: Sie zeigen, wie sich die Kapazität über Monate entwickelt.

Die Quellen für diese Zahlen stehen unter [Unterstützte Batterien](09-supported-batteries.de.md#quellen-der-herstellerangaben).

## Status der Messung

Neben dem Status der Kapazität hat jede Batterie einen **Status Messung**. Er sagt dir, ob das Messen selbst funktioniert:

| Status | Bedeutung |
|---|---|
| Misst | Die Sensoren liefern Daten, und mindestens eine vollständige Entladung wurde gemessen |
| Sammelt Daten | Die Sensoren liefern Daten; wartet auf die erste vollständige Entladung |
| Keine aktuellen Daten | Die Batterie hat geladen oder entladen (mehr als 50 W), aber Ladung und Leistung haben eine Stunde lang keinen neuen Wert gemeldet; prüfe die Verbindung der Batterie. Eine Batterie, die stillsteht (leer oder voll, um 0 W), meldet oft stundenlang dieselben Werte; das zählt nicht |
| Sensor nicht verfügbar | Der Sensor für Ladung oder Leistung ist nicht verfügbar |

Die Karte zeigt den nächsten Schritt auf dem Weg zu einer Messung: auf 95 % oder mehr laden, danach auf 15 % oder weniger entladen. Eine unterbrochene Entladung (Lücke in den Daten) zählt nicht; die Karte sagt das dann.

## Zellbalance

Optional, wenn deine Anbindung die höchste und niedrigste Zellspannung liefert.

* **Ereignis:** das Ende einer Vollladung (Ladung ≥ 95 %).
* **Kontext:** Die Batterie ruht 5 Minuten (Leistung innerhalb von ±50 W), damit Last die Spannungen nicht verfälscht. LFP-Zellen unterscheiden sich in der Mitte des Bereichs kaum; Unterschiede zeigen sich erst, wenn die Batterie fast voll ist.
* **Ergebnis:** die Differenz zwischen der höchsten und der niedrigsten Zelle, in mV. Eine Messung pro Vollladung; für die nächste muss die Batterie zuerst unter 90 % fallen. Die Karte zeigt den Median pro Monat, zuerst die Trendspalte, neu → alt.

Marstek veröffentlicht keinen Normalwert für die Zellspannungsdifferenz. Ab 0.5 vergleicht Battery Capacity Pro deshalb mit dem, was für **deine** Batterie normal ist (die ersten 3 Monate): ein ⚠ beim Doppelten davon. Siehe Zellkalibrierung weiter unten.

## Ladestandsanzeige (ab 0.5)

**Was ist das?** Die Batterie weiß nicht genau, wie voll sie ist; die Ladung (SOC) ist eine Schätzung, die sie durch das Zählen des Stroms führt. Kleine Fehler summieren sich. Nur wenn die Batterie ganz voll ist (das Laden hört von selbst auf), stellt sie den Zähler wieder richtig. Passiert das lange nicht, liegt die Ladestandsanzeige immer weiter daneben. Du merkst es an Sprüngen (z. B. von 57 % auf 91 % in einer Minute), an „99 %“, während noch viel hineingeht, oder an einer Batterie, die beim Entladen lange auf 100 % stehen bleibt.

**Warum ist das wichtig?** Mit einer falschen Ladestandsanzeige hört die Batterie zu früh oder zu spät auf, und eine Kapazitätsmessung wird unsicherer. Deshalb bekommt eine Messung im Diagramm einen **offenen Punkt**, wenn die Batterie in den 14 Tagen davor nicht ganz voll war (oder wenn die Zellen kälter als 5 °C waren).

**Wie misst Battery Capacity Pro das?**
* **Ereignis:** Die Ladung ändert sich.
* **Kontext:** die gezählte DC-Leistung. Läuft die Ladung mehr als 3 % schneller, als die Energie erklärt, ist das eine Korrektur. Lücken in den Daten, ein Neustart, kurz 0 % und Sprünge, die gleichzeitig bei einer anderen Batterie auftreten (dann liegt es an der Verbindung), zählen nicht.
* **Ergebnis:** Ein **Vorfall** ist eine Abweichung von 5 % oder mehr, oder 14 Tage nicht ganz voll (während Home Assistant lief). Ein Vorfall zählt nur, wenn die Batterie in den 14 Tagen davor an weniger als 7 Tagen ganz voll war; eine Batterie, die fast jeden Tag voll ist, korrigiert sich schon selbst.

**Die Stufen** (Zeitraum 45 Tage):

| Vorfälle in 45 Tagen | Was du siehst | Was du tust |
|---|---|---|
| 1 | nichts, nur festgehalten | – |
| 2 | ⚠ **Achtung** | Entlade die Batterie **einmal** bis zur Entladegrenze und lade sie danach in einem Zug voll, bis das Laden wirklich aufhört |
| 3 | 🔧 **Die Ladestandsanzeige stimmt nicht** | Mach das **zweimal** |

Battery Capacity Pro sieht selbst, wann du das getan hast (eine Entladung auf 20 % oder weniger, danach ganz voll); die Meldung verschwindet dann. Nach 45 Tagen ohne neuen Vorfall verschwindet sie auch von selbst.

## Zellkalibrierung (ab 0.5)

**Was ist das?** Die Zellen einer Batterie laufen langsam auseinander: Die eine Zelle ist früher voll als die andere. Die Batterie gleicht sie wieder an (Balancieren), aber nur, wenn sie eine Weile **voll und in Ruhe** ist. Ist sie nie lange voll, wächst die Zellspannungsdifferenz, und es passt weniger in die Batterie.

**Wie misst Battery Capacity Pro das?** Mit der höchsten und niedrigsten Zellspannung (optional, siehe Zellbalance weiter oben). Was normal ist, ist bei jeder Batterie anders; die App nimmt deshalb die Mitte der **ersten 3 Monate** als normal. Ein **Vorfall** ist eine Zellspannungsdifferenz von **2× normal** oder mehr.

| Wann | Was du siehst | Was du tust |
|---|---|---|
| 2 Vorfälle hintereinander | ⚠ **Achtung** | Lade die Batterie voll und lass sie etwa **4 Stunden** voll stehen (hat dein Modell einen UPS-Modus: schalte ihn in der Marstek-App für 4 Stunden ein und danach zurück in deinen eigenen Modus) |
| 3 Vorfälle in 45 Tagen | 🔧 **Zellkalibrierung empfohlen** | Lade voll und schalte den **UPS-Modus für 8 Stunden** ein (kein UPS-Modus: lass sie 8 Stunden im Lademodus), danach zurück in deinen eigenen Modus. Kalibrieren dauert lange. Bleibt die Differenz danach hoch, melde es über die Marstek-App |

Battery Capacity Pro sieht selbst, wie lange die Batterie voll und in Ruhe war (4 Stunden bei Achtung, 8 Stunden bei Empfehlung); die Meldung verschwindet dann.

## Meldungen und Ausblenden (ab 0.5)

* **Wo:** auf der Karte (Knöpfe **Ladestandsanzeige** und **Zellen** mit ⚠ oder 🔧), als Nachricht auf deinem Telefon (Home-Assistant-App) und unter **Einstellungen → Reparaturen**.
* **Ausblenden:** Ein Klick genügt: **Ausblenden** auf der Karte, in der Nachricht auf deinem Telefon oder **Ignorieren** unter Reparaturen. Das gilt überall. Die Meldung kommt erst bei einer neuen Reihe von Vorfällen zurück.
* **Ausschalten:** Unter **Einstellungen → Benachrichtigungen** wählst du, welche Telefone eine Nachricht bekommen. Unter **Mehr** schaltest du Nachrichten pro Typ oder pro Batterie aus (standardmäßig an). Die Karte zeigt den Stand weiterhin.
* **Empfindlichkeit:** pro Batterie unter **Einstellungen → Batterien → Mehr → Empfindlichkeit**, getrennt für die Ladestandsanzeige und die Zellbalance: *Aus* (nur auf der Karte, nie Achtung oder Empfehlung), *Großzügig* (8 %, Zellen 3× normal), *Normal* (5 %, 2×, Standard) oder *Streng* (3 %, 1,5×).
* **Weitere Sensoren gefunden:** Zellspannungen oder ein Zähler *Gesamtentladung*, die noch nicht genutzt werden, stehen auch unter Reparaturen; dort fügst du sie mit einem Klick hinzu. Siehe [Einstellungen und Sensoren](08-configuration.de.md#weitere-sensoren-gefunden).
* Für Automationen: die Sensoren `sensor.marstek_<id>_soc_health` und `sensor.marstek_<id>_cell_health` (ok / letop / advies), das Ereignis `marstek_capacity_monitor_advice` und der Dienst `marstek_capacity_monitor.dismiss_advice`.

## Zelltemperatur (experimentell)

![Das Fenster Zelltemperatur](screenshots/de/10-cell-temperature.webp)

*Zelltemperatur: pro Batterie jetzt sowie die niedrigste und höchste der letzten 24 Stunden.*

Optional, standardmäßig aus. Schalte sie unter **Einstellungen → Experimente → Zelltemperatur** ein; dort wählst du auch die Sensoren. Mit einem Sensor für die höchste oder niedrigste Zelltemperatur speichert Battery Capacity Pro bei jeder vollständigen Entladung die mittlere Zelltemperatur zu dieser Messung. Die Karte zeigt sie pro Monat unter der Kapazität und im Diagramm.

Eine kalte Batterie gibt weniger ab. Eine niedrige Messung im Winter muss also kein Verschleiß sein. Die Temperatur ist nur Kontext; sie ändert weder die gemessene Kapazität noch die Farben. Hinter dem **(i)** im Fenster liest du, warum die Temperatur nützlich ist und warum das ein Experiment ist.

Hierher gehören nur **Zell**temperaturen. Manche Anbindungen melden MOSFET-Temperaturen (von den Schalttransistoren) als „Zelltemperatur“; die Suche schlägt nie Sensoren mit *mos*, *internal* oder *board* im Namen vor. Bei der Venus E v1/v2 sind höchste und niedrigste Zelltemperatur meist gleich. Das liegt an einer Einschränkung der Firmware, nicht an der Messung selbst.

Deshalb hält Battery Capacity Pro die genutzte Temperatur auch über einen Zeitraum fest (ab 3.1.0). Der Knopf **Zelltemperatur** in der Knopfreihe öffnet ein Fenster mit *Jetzt*, *Niedrigste 24 Stunden* und *Höchste 24 Stunden* pro Batterie und der Herkunft der Temperatur (*über EMS* oder *eigene Messung*); bei weniger als einem halben Tag an Daten steht dort *noch nicht genug Daten*. Das funktioniert mit dem EMS und mit deinem eigenen Sensor, und der Zeitraum von 24 Stunden wird gespeichert, ein Neustart leert ihn also nicht. Der Bericht der App (Knopf **Bericht** in der Knopfreihe) hat pro Batterie eine Tabelle mit der Zelltemperatur pro Tag: die niedrigste und höchste pro Kalendertag, neueste zuerst, die letzten 14 Tage. Batterien, bei denen sich die höchste und niedrigste Zelle wirklich unterscheiden, behalten beide Sensoren und die Regeln dafür wie bisher.

## Diagramm

Unter dem Status stehen die Knöpfe **Diagramm · Ladestandsanzeige · Zellen · Bericht** und rechts ein Zahnrad für die Einstellungen. *Diagramm* erscheint an der Stelle der Kapazitäten (noch einmal drücken = zurück), die Karte bleibt also gleich hoch; *Ladestandsanzeige*, *Zellen* und *Bericht* öffnen sich als Fenster in der Mitte des Bildschirms. Das Diagramm (alt → neu, von links nach rechts) zeigt die jüngsten 3 Jahre und sonst nur:

* **●** gemessen, kalibriert
* **○** weniger zuverlässig: in den 14 Tagen vor der Messung nicht ganz voll, oder Zellen kälter als 5 °C
* **graue gestrichelte Linie**: erwartet laut Herstellerangabe
* **rote gestrichelte Linie**: dem Hersteller melden (75 % bei Marstek; bei einer anderen Marke der Endprozentwert dieses Herstellers)

Zeige auf einen Punkt für den Wert, die Zelltemperatur und warum er weniger zuverlässig ist. Das Fenster **Ladestandsanzeige** zeigt pro Monat *Tage auf 100 % geladen* und *Ladestandsanzeige stimmte* (✓ oder ⚠ mit der Abweichung); **Zellen** zeigt *Zellen im Gleichgewicht* (Zellspannungsdifferenz in mV, ⚠ ab der Grenze, die zur Empfindlichkeit gehört). Die Einzelheiten zu jedem ⚠-Monat stehen unter der Tabelle. Ein Tag mit 100 % Ladung kalibriert die Ladestandsanzeige; das ist keine Kapazitätsmessung. Eine Messung zählt erst nach einer vollständigen Entladung, siehe die Zahl der gemessenen vollständigen Entladungen im Bericht. Die Karte mit Nummern erklärt: [02 · Der Bildschirm](02-screen.de.md#die-batteriekarte).

Weiter: [04 · Wartung und Aktualisieren](04-maintenance.de.md)
