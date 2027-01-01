# 08 · Einstellungen und Sensoren

*[Zurück zur README](../README.de.md) · English: [08-configuration.md](08-configuration.md) · Nederlands: [08-configuration.nl.md](08-configuration.nl.md)*

Alle Werte stellst du beim Hinzufügen einer Batterie ein. Später änderst du sie im Fenster **Einstellungen**. Öffne es mit dem Knopf **Einstellungen** in der [Knopfreihe](02-screen.de.md#die-knopfreihe-ab-200) oder mit dem Zahnrad ⚙ auf der Karte einer Batterie: Dann öffnet sich die Kachel **Batterien** gleich bei dieser Batterie. In den Fenstern **Ladestandsanzeige**, **Zellen**, **Zelltemperatur** und **Mit EMS verbinden** bringt dich der Knopf **Einstellen ›** zur passenden Einstellung.

Nur ein Administrator von Home Assistant kann etwas ändern.

## Das Fenster Einstellungen

![Das Fenster Einstellungen](screenshots/de/06-settings.webp)

*Das Fenster Einstellungen: oben die Prüfung und das Suchfeld, darunter vier Kacheln.*

Von oben nach unten:

* **[Meine Installation prüfen](#meine-installation-prüfen)**: prüft in einem Durchgang, ob alles richtig eingestellt ist.
* Ein **Suchfeld**: Tippe ein Wort, zum Beispiel *Garantie*, *Modell* oder *Telefon*, und gehe direkt zur Einstellung.
* Vier Kacheln: **Batterien**, **Benachrichtigungen**, **System** und **Experimente**.

In einer Kachel steht zuerst, was du am häufigsten brauchst. Der Rest steht darunter in Ebenen, die du aufklappst:

* **Mehr**: was du nur ab und zu brauchst.
* **Macht Battery Capacity Pro selbst**: was die App schon für dich ausfüllt. Du kannst es ändern; mit **Wieder automatisch** übernimmt die App es wieder.

Hinter einem **(i)** steht eine Erklärung.

**Eine Änderung gilt sofort**; du musst nichts speichern. Unten steht, was du geändert hast, mit dem Knopf **Rückgängig machen**. Diese Leiste bleibt 10 Sekunden stehen. Ein Knopf, der viel auf einmal ändert oder etwas löscht, fragt zuerst, ob du sicher bist.

### Batterien

| Einstellung | Wo | Standard | Bedeutung |
|---|---|---|---|
| Sensoren: Ladung und Leistung | sofort sichtbar | beim Hinzufügen gefunden | Die zwei Sensoren, mit denen die App misst. Siehe [Einen anderen Sensor wählen](#einen-anderen-sensor-wählen) |
| Datum der Inbetriebnahme | sofort sichtbar | – | Alter und Garantie zählen ab diesem Tag |
| Rote Grenze und Spielraum | Mehr | 75 % und 5 Punkte | Auf oder unter der roten Grenze ist es Zeit, es dem Hersteller zu melden. Der Spielraum (0 bis 25 Punkte) bestimmt, wie weit du unter der Herstellerangabe liegen darfst, bevor es orange wird |
| Empfindlichkeit | Mehr | Normal | Getrennt für die **Ladestandsanzeige** und die **Zellbalance**: Aus (nur auf der Karte), Großzügig (8 %, Zellen 3× normal), Normal (5 %, 2×) oder Streng (3 %, 1,5×). Siehe [So funktioniert es](03-how-it-works.de.md#meldungen-und-ausblenden-ab-05) |
| Batterien hinzufügen oder entfernen | Mehr | – | Hinzufügen, entfernen und eine ignorierte Batterie zurückholen. Entfernen geschieht in Home Assistant; die Messungen bleiben erhalten |
| Modell und Version | Macht Battery Capacity Pro selbst | – | Bestimmt die Kapazität, die Reserve und die Garantie, die die App vorschlägt; siehe [Unterstützte Batterien](09-supported-batteries.de.md#herstellerdaten-pro-modell). Eine Venus C kann sich als Venus E v1/v2 melden: Wähle dann selbst Venus C |
| Kapazität | Macht Battery Capacity Pro selbst | 5,12 kWh | Wie viel laut Hersteller in die Batterie passt. Das ist nicht die gemessene Kapazität |
| Interne Reserve | Macht Battery Capacity Pro selbst | 0,51 kWh | Der Teil, den die Batterie nie abgibt: Kapazität × (100 % − Entladetiefe). 0,51 = 90 %, 0,61 = 88 % |
| Garantie, in Zyklen und Jahren | Macht Battery Capacity Pro selbst | 6.000 Zyklen, 10 Jahre, 80 % | Herstellerangabe. Die Zyklen und die Kapazität nach diesen Zyklen bilden zusammen die Linie der Herstellerangabe; die Jahre stehen nur zur Information auf der Karte |
| Zyklen von vor dem Messen | Macht Battery Capacity Pro selbst | 0 | Für eine Batterie, die schon in Gebrauch war: gesamte entladene kWh ÷ nutzbare Kapazität. Hat die Batterie einen Zähler *Gesamtentladung* (Modbus, ESPHome), füllt Battery Capacity Pro das selbst aus. Dieser Zähler misst auf der AC-Seite: eine Schätzung, ungenauer als die Zyklen, die die App selbst auf der DC-Seite zählt. Siehe [Weitere Sensoren gefunden](#weitere-sensoren-gefunden) |
| Plus oder Minus der Leistung | Macht Battery Capacity Pro selbst | automatisch | Nur ändern, wenn die Erkennung falsch liegt |
| Zellspannung | Macht Battery Capacity Pro selbst | am selben Gerät gefunden | Die höchste und die niedrigste Zelle, für die Zellbalance. Fülle beide aus oder keine. Nur Zell**spannungen**: Manche Anbindungen melden MOSFET-Temperaturen als „Zelltemperatur“ |

**Ein anderes Modell wählen.** Die App zeigt, was sich dann ändert. Mit **Ja, übernehmen** übernimmst du auch die Daten dieses Modells, und die Prozentwerte werden neu berechnet; die gemessenen kWh bleiben gleich. Mit **Nur das Modell** ändert sich nur das Modell.

#### Einen anderen Sensor wählen

Tippe bei **Sensoren: Ladung und Leistung** auf den Sensor, der jetzt dort steht. Du bekommst eine Liste der passenden Sensoren mit ihrem jetzigen Wert. Ist der richtige nicht dabei, suche in allen Sensoren. Danach fragt die App:

* **Ja, übernehmen**: Deine Messungen bleiben, und das Messen geht mit dem neuen Sensor weiter.
* **Neu beginnen**: wenn der Sensor zu einer anderen Batterie gehört. Die App erstellt dann zuerst selbst eine Sicherung.

### Benachrichtigungen

| Einstellung | Wo | Standard | Bedeutung |
|---|---|---|---|
| Welche Telefone | sofort sichtbar | alle Telefone mit der Home-Assistant-App | Wählst du keines, bekommst du keine Nachrichten auf dein Telefon. Mit **Testnachricht senden** probierst du es aus |
| Pro Benachrichtigungstyp an oder aus | Mehr | an | *Ladestandsanzeige stimmt nicht*, *Zellen nicht im Gleichgewicht* und *Kapazität unter der roten Grenze*. Aus = keine Nachricht auf dein Telefon; in Home Assistant siehst du es immer |
| Pro Batterie an oder aus | Mehr | an | Benachrichtigungen für diese Batterie. Siehe [So funktioniert es](03-how-it-works.de.md#meldungen-und-ausblenden-ab-05) |

### System

| Einstellung | Wo | Standard | Bedeutung |
|---|---|---|---|
| Mit dem EMS verbinden | sofort sichtbar | aus | Teilt Daten mit deinen anderen SatScan-Apps, für alle Batterien zugleich. Steht auch in der Knopfreihe. Siehe [EMS-Anbindung](01-installation.de.md#ems-anbindung) |
| Sicherung erstellen und wiederherstellen | sofort sichtbar | – | Pro Batterie. Siehe [Sicherung](#sicherung-erstellen-und-wiederherstellen) |
| In der Seitenleiste zeigen | Mehr | an | **BattCap Pro** im Menü von Home Assistant, mit allen deinen Batterien. Siehe [Installation](01-installation.de.md#von-selbst-in-der-seitenleiste-ab-051) |
| Feineinstellung zurück zum Standard | Mehr | – | Setzt Empfindlichkeit, rote Grenze und Spielraum zurück. Deine Messungen, Sensoren und dein Modell bleiben |
| Den Farben von Home Assistant folgen | Mehr | aus | Bei einem dunklen Design ist Battery Capacity Pro dunkelblau. An = die Farben deines eigenen Designs. Bei einem hellen Design macht es keinen Unterschied |
| Neu mit dem Messen beginnen | Mehr | – | Siehe [Messungen löschen](#messungen-löschen) |

### Experimente

**Zelltemperatur** (standardmäßig aus) zeigt, wie warm die Zellen sind, jetzt und in den letzten 24 Stunden. Schaltest du sie ein, wählst du hier auch die Sensoren für die höchste und niedrigste Zelltemperatur, und in der Knopfreihe erscheint ein Knopf **Zelltemperatur**. Nur Zelltemperaturen, nie MOS- oder Platinentemperaturen. Siehe [So funktioniert es](03-how-it-works.de.md#zelltemperatur-experimentell).

## Meine Installation prüfen

![Meine Installation prüfen](screenshots/de/07-check.webp)

*Meine Installation prüfen: pro Batterie siehst du, was gut ist und was Aufmerksamkeit braucht.*

Oben in den **Einstellungen**. Battery Capacity Pro prüft bei jeder Batterie die Ladung, die Leistung, die Messung, das Modell und die Zellspannung, danach die Telefone und **Mit dem EMS verbinden**.

* **Grün** ist gut, **Orange** braucht Aufmerksamkeit und **Rot** musst du lösen. Grau zählt nicht, zum Beispiel weil etwas ausgeschaltet ist.
* Bei einem Problem steht ein Knopf, der dich an die richtige Stelle bringt. Kommst du nicht weiter, öffnet **Das melden** das Fenster [Etwas melden](02-screen.de.md#etwas-melden).
* Unten steht eine Tabelle mit allen Quellen: welcher Sensor welche Messung liefert, mit Wert, Herkunft und Qualität.

Schauen ändert nichts.

## Der Bildschirm von Home Assistant

**Einstellungen → Geräte & Dienste → Battery Capacity Pro → Konfigurieren** geht auch, mit vier Möglichkeiten: **Einstellungen**, **Sensoren wechseln (Ladung und Leistung)**, **Backup wiederherstellen** und **EMS-Anbindung**.

## Sensoren

| Entität | Was |
|---|---|
| `sensor.marstek_mt1_measured_capacity` | Gemessene Kapazität (kWh). Attribute: `trend` (pro Monat, neu → alt), `trend_2w` (nur im ersten halben Jahr: pro 2 Wochen ab `first_measurement`, das Diagramm auf der Karte nutzt es) und `history` (letzte 10 vollständige Entladungen), beide mit `temp_c`, wenn Sensoren für die Zelltemperatur eingestellt sind |
| `sensor.marstek_mt1_capacity_pct` | Noch verfügbar: gemessene Kapazität in % vom Neuzustand |
| `sensor.marstek_mt1_expected_capacity` | Herstellerangabe (%) bei der jetzigen Zahl der Zyklen. Attribute: `cycles`, `initial_cycles` (Zyklen von vor dem Messen), `cycle_counter` (der Zähler, aus dem sie kommen, leer = selbst eingegeben) |
| `sensor.marstek_mt1_margin` | Abstand zur Herstellerangabe (kWh) |
| `sensor.marstek_mt1_cycles` | Zahl der Vollzyklen |
| `sensor.marstek_mt1_warranty_status` | Status der verfügbaren Kapazität: `good` / `attention` / `critical` / `no_measurement` |
| `sensor.marstek_mt1_monitor_status` | Ob das Messen selbst funktioniert: `measuring` (misst) / `collecting` (sammelt Daten) / `no_recent_data` (keine aktuellen Daten) / `sensor_missing` (Sensor nicht verfügbar). Attribute: `phase` (nächster Schritt zu einer Messung), `soc`, `full_discharges`, `power_sign` |
| `sensor.marstek_mt1_cell_spread` | Nur mit Zellsensoren: Differenz zwischen höchster und niedrigster Zelle nach der letzten Vollladung (mV). Attribute: `trend` (Median pro Monat, neu → alt) und `history` |
| `sensor.marstek_mt1_soc_health` | Ladestandsanzeige: `ok` / `letop` (Achtung) / `advies` (Empfehlung). Attribute: `count` (Vorfälle in 45 Tagen), `since`, `last_size` (%), `last_calibration` (zuletzt ganz voll), `dismissed` (ausgeblendet), `notify`, `trend` (pro Monat: `full_days`, `dev`, `b99`, `jump`, `hang`, `no_full_days`) |
| `sensor.marstek_mt1_cell_health` | Nur mit Zellsensoren: Zellkalibrierung `ok` / `letop` / `advies`. Attribute: `count`, `since`, `base_mv` (normal, erste 3 Monate), `limit_mv` (2× normal), `last_mv`, `dismissed`, `notify`, `trend` (pro Monat: `spread_mv`, `n`, `rest_h`, `temp_c`) |
| `sensor.marstek_mt1_last_full_charge` · `_last_full_discharge` | Datum und Uhrzeit der letzten vollständigen Ladung (≤ 15 % → ≥ 95 %) und der letzten vollständigen Entladung (≥ 95 % → ≤ 15 %) |
| `sensor.marstek_mt1_nominal_capacity` · `_usable_capacity` · `_red_threshold` · `_warranty_end` · `_dc_discharged` | Diagnose. `_dc_discharged` zeigt auch, welche Sensoren genutzt werden und wie das Vorzeichen erkannt wurde |
| `sensor.marstek_mt1_ems_capaciteit` · `_ems_cycli` (+ `_health`) | Nur wenn die [EMS-Anbindung](01-installation.de.md#ems-anbindung) an ist: die geteilte Kapazität (kWh) und die Zyklen |
| `sensor.marstek_capacity_monitor_ems_meldingen` · `_ems_controle` · `_ems_rapport` (+ `_health`) | Nur wenn die [EMS-Anbindung](01-installation.de.md#ems-anbindung) an ist: die offenen Meldungen, das Ergebnis von Meine Installation prüfen und die Zahlen des Berichts |

Nach jedem festgehaltenen Durchgang sendet die Integration das Ereignis `marstek_capacity_monitor_session`. Damit kannst du die Datensätze selbst weiterleiten, zum Beispiel an InfluxDB.

Ändert sich die Stufe der Ladestandsanzeige oder der Zellkalibrierung, sendet sie `marstek_capacity_monitor_advice` (`entry_id`, `name`, `battery`, `kind` = `soc` oder `cells`, `level`, `count`, `size`). Praktisch für eine eigene Meldung, zum Beispiel auf einem Lautsprecher.

Die Schreiblast bleibt gering:

* Die Listen `trend` und `history` gehen nicht in die Recorder-Datenbank;
* die Sensoren ändern sich nur nach einer Messung oder einmal pro Stunde.

## Weitere Sensoren gefunden

Hat das Gerät einer Batterie Sensoren, die Battery Capacity Pro noch nicht nutzt, meldet es das unter **Einstellungen → Reparaturen** (*MT1: weitere Sensoren gefunden*). Das passiert nach dem Start, also auch nach einem Update:

* **Höchste und niedrigste Zellspannung**, wenn sie noch nicht ausgefüllt sind. Damit verfolgt Battery Capacity Pro die Zellbalance.
* **Zähler Gesamtentladung**, wenn *Zyklen von vor dem Messen* noch 0 ist. Battery Capacity Pro rechnet: (Zähler − was es selbst schon gezählt hat) ÷ nutzbare Kapazität. Dieser Zähler misst auf der AC-Seite, das ist also eine Schätzung, ungenauer als die Zyklen, die die App selbst auf der DC-Seite zählt. Ein Wert, den du selbst eingegeben hast, wird nie überschrieben.

Öffne die Meldung, hake an, was du hinzufügen willst, und sende ab. Hakst du etwas nicht an, fragt die App nicht mehr danach; später hinzufügen geht immer unter **Einstellungen → Batterien → Macht Battery Capacity Pro selbst**. Bei einer neuen Batterie passiert das gleich beim Hinzufügen.

## Eine Meldung ausblenden

Die Aktion `marstek_capacity_monitor.dismiss_advice` mit `battery` (z. B. `mt1`) und `kind` (`soc` oder `cells`) macht dasselbe wie **Ausblenden** auf der Karte: Die Meldung verschwindet überall und kommt erst bei einer neuen Reihe zurück.

## Sicherung erstellen und wiederherstellen

Unter **Einstellungen → System → Sicherung erstellen und wiederherstellen**, pro Batterie. Dort steht, wann die letzte Sicherung erstellt wurde.

* **Sicherung erstellen**: alle Messungen der Batterie in einer Datei (.html). Sie wird auf das Gerät heruntergeladen, auf dem du das Fenster nutzt, und auch in Home Assistant aufbewahrt, im Ordner `marstek_capacity_monitor/backup`.
* **Sicherung zurücksetzen**: Wähle die Datei und dann **Zusammenführen** (ergänzt fehlende Messungen) oder **Ersetzen** (stellt alles so wieder her, wie es damals war). Die App erstellt zuerst selbst eine Sicherung von dem, was jetzt da ist.

Die Datei wird zuerst geprüft. Die wiederhergestellten Daten werden erst gespeichert, wenn Battery Capacity Pro damit rechnen kann; eine beschädigte Datei wird abgelehnt, und deine Daten bleiben, wie sie waren (ab 2.0.0).

Ein **Bericht** ist etwas anderes: zum Lesen und Teilen. Der Knopf **Bericht** auf der Karte einer Batterie liefert einen Bericht, der anonym oder für den Hersteller dieser Batterie ist; ein Administrator findet dort auch das vollständige Backup. Der Knopf **Bericht** in der Knopfreihe (ab 3.1.0) gibt einem Administrator einen Bericht der ganzen App; das ist keine Sicherung.

## Messungen löschen

Unter **Einstellungen → System → Mehr → Neu mit dem Messen beginnen**, mit dem Knopf **Messungen löschen** (fragt noch einmal nach). Oder die Aktion `marstek_capacity_monitor.reset_measurements` mit der Batterie als Ziel. Nur ein Administrator kann das. Ab 2.0.0 wird zuerst ein vollständiges Backup geschrieben (Ordner `marstek_capacity_monitor/backup`, Dateiname mit `before-reset`), auch wenn du mit anderen Sensoren neu beginnst. Gelingt das Backup nicht, wird nichts gelöscht. Die Messungen zurückholen: **Sicherung zurücksetzen** → **Ersetzen**.

Entfernst du eine Batterie aus der Integration, bleiben ihre Messungen in `.storage/`. Sie können bei einer Meldung an Marstek helfen.

Weiter: [09 · Unterstützte Batterien](09-supported-batteries.de.md)
