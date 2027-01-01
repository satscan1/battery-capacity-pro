# 01 · Installation

*[Zurück zur README](../README.de.md) · English: [01-installation.md](01-installation.md) · Nederlands: [01-installation.nl.md](01-installation.nl.md)*

## Was du brauchst

Pro Batterie zwei Sensoren, die du so gut wie sicher schon hast:

* die **Ladung** (SOC, %);
* die **DC-Leistung der Batterie** (W oder kW), gemessen auf der Batterieseite, nicht auf der AC- bzw. Netzseite.

Du musst **keine Sensoren anlegen**. Beim Hinzufügen einer Batterie durchsucht die Integration Home Assistant und schlägt pro Batterie die passenden Sensoren vor.

Welche Modelle und Anbindungen funktionieren: siehe [Unterstützte Batterien](09-supported-batteries.de.md).

**Plus oder Minus musst du nicht einstellen.** Manche Integrationen zeigen Laden als positiven Wert, andere als negativen. Beim ersten vollständigen Laden oder Entladen erkennt die App das selbst und dreht das Vorzeichen bei Bedarf um. Du bekommst dann eine Meldung. Du kannst das Vorzeichen auch fest einstellen.

## Integration installieren

**Über den Marketplace**

[**Battery Capacity Pro im Marketplace öffnen**](https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration)

Dieser Link öffnet Battery Capacity Pro direkt im Marketplace in deinem eigenen Home Assistant. Oder ohne Link:

1. Gehe zu **Einstellungen → Marketplace** und suche nach **Battery Capacity Pro**.
2. Wähle **Herunterladen** und starte Home Assistant neu.

Im Marketplace nicht gefunden? Wähle **Add from link** und gib `satscan1/battery-capacity-pro` ein. Mach dann mit Schritt 2 weiter.

**Von Hand**

Kopiere `custom_components/marstek_capacity_monitor` nach `/config/custom_components/` und starte neu.

**Batterie hinzufügen**

Gehe zu **Einstellungen → Geräte & Dienste → Integration hinzufügen → Battery Capacity Pro**.

Steht die Knopfreihe schon auf deinem Dashboard, kann ein Administrator auch den Knopf **Batterie hinzufügen** nutzen. Home Assistant fragt zuerst, ob du die Integration einrichten willst; danach folgen dieselben Schritte.

Ein oranger Punkt auf diesem Knopf bedeutet, dass Battery Capacity Pro eine Batterie findet, die noch nicht gemessen wird. Der Knopf öffnet dann **Einstellungen → Batterien**, mit der gefundenen Batterie ganz oben. Prüfe, ob es keine Kopie der Sensoren einer Batterie ist, die du schon misst.

- **Hinzufügen** öffnet das Formular, um die Batterie hinzuzufügen.
- **Ignorieren** ist für eine Batterie, die du nicht messen willst. Sie zählt dann nicht mehr für den Punkt und steht nicht mehr in der Liste. Das Formular von Home Assistant zeigt sie weiterhin an. Zurückholen kannst du sie unter **Einstellungen → Batterien → Mehr → Batterien hinzufügen oder entfernen**, mit dem Knopf **Zurückholen**.

Für den Punkt zählen Kopien nicht: eine Ladung aus einem Template-Sensor und Sensoren am Gerät (oder mit dem Leistungssensor) einer Batterie, die du schon misst. Im Formular zum Hinzufügen stehen sie trotzdem.

1. Wähle eine gefundene Batterie oder wähle die Sensoren selbst („✎ Sensoren selbst wählen“).
2. Prüfe den kurzen Code (`mt1` … `mt9`), den Namen und die beiden Sensoren. Optional: höchste und niedrigste Zellspannung für die [Zellbalance](03-how-it-works.de.md#zellbalance). Sie werden ausgefüllt, wenn die Suche sie findet.
3. Wähle das Modell und gib das Datum der Inbetriebnahme ein. Bei einem bekannten Modell (Venus E v1/v2, v3, 4.0, Max oder Pro, Venus C oder Venus D) werden die Herstellerdaten für dich ausgefüllt (Venus D und Venus E Pro: auch die Anzahl der Packs). Bei einem anderen Modell gibst du die Herstellerdaten selbst ein.
   Eine **Venus C** kann sich mit demselben Code melden wie eine Venus E v1/v2. Wähle dann selbst **Venus C**, auch wenn Venus E v1 / v2 schon ausgewählt ist.

**Andere Marke (ab 3.0.0).** Im ersten Schritt des Formulars zum Hinzufügen zeigt **＋ Andere Marke** die Modelle, die Battery Capacity Pro aus seinen Batterieprofilen kennt (Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron mit Pylontech und Fox ESS; Marstek hat wie immer eine eigene Liste). Eine Batterie dieser Marken, die Home Assistant schon zeigt, wird im selben Schritt angeboten, mit Marke und Modell daneben. Danach wählst du die Version, das Installationsdatum (und die Anzahl der Pakete, wenn das Modell welche hat) und die Sensoren. Manche Batterien haben einen Sensor für die Ladeleistung und einen für die Entladeleistung: du wählst beide, und die App berechnet daraus die Nettoleistung. Die Zahlen stammen aus den Datenblättern der Hersteller. Was ein Profil nicht kennt, zum Beispiel die Reserve oder die Kapazität nach den Zyklen, trägst du selbst ein; Battery Capacity Pro setzt keinen Wert einer anderen Batterie ein. Die Liste steht unter [Andere Marken](09-supported-batteries.de.md#andere-marken-ab-300). **Nur die Batterieseite.** Die App misst nur auf der Batterieseite (DC). Eine Batterie, die nur auf der AC-Seite messbar ist, steht deshalb nicht in der Liste und zählt nicht für den orangen Punkt. Weiß das Profil nicht, welche Seite der Leistungssensor misst, fragt das Formular danach; die Batterie wird nur hinzugefügt, wenn du DC wählst.

Alle Herstellerdaten kannst du später unter **Einstellungen → Batterien → Macht Battery Capacity Pro selbst** ändern.

Beim Hinzufügen schaut die Integration im Verlauf von Home Assistant (meist die letzten 10 Tage) nach, ob es schon eine vollständige Entladung gab. Wenn ja, gibt es sofort eine erste Messung. Sonst zeigt die Batterie **sammelt Daten** bis zur ersten vollständigen Entladung (≥ 95 % → ≤ 15 %). Die Statuszeile auf der Karte zeigt dir den nächsten Schritt.

## Karten hinzufügen

Ab Version 0.4.0 bringt die Integration ihre eigenen Karten mit. Du musst nichts zusätzlich installieren: kein button-card und keine Vorlagen. Füge zuerst mindestens eine Batterie hinzu. Starte danach Home Assistant neu und lade die Seite im Browser neu (Strg+F5, auf dem Mac Cmd+Shift+R); das gilt auch nach jedem Update.

### Von selbst in der Seitenleiste (ab 0.5.1)

Nach dem Hinzufügen der ersten Batterie und einem Neustart steht **BattCap Pro** von selbst in der Seitenleiste, mit allen deinen Batterien (1 bis 9): oben die Knopfreihe, dann die Übersicht über die volle Breite und darunter die Batterien. Du musst nichts einstellen. Dieses Dashboard änderst du nicht; für eine eigene Aufteilung erstellst du selbst ein Dashboard wie unten beschrieben.

- **Ausschalten:** **Einstellungen → System → Mehr → In der Seitenleiste zeigen**. Das gilt für den ganzen Menüeintrag, mit allen deinen Batterien.
- **Ausgeblendet oder an der falschen Stelle?** Halte **Home Assistant** oben in der Seitenleiste gedrückt (oder gehe in dein Profil → Seitenleiste anpassen). Dort blendest du Einträge wieder ein, aus oder verschiebst sie. Das gilt pro Gerät: auf dem Handy stellst du es separat ein.
- Hast du schon ein eigenes Dashboard unter `/marstek-capacity`, lässt Battery Capacity Pro es in Ruhe.

### Am schnellsten: Dashboard mit einem Klick

1. Gehe zu **Einstellungen → Dashboards → Dashboard hinzufügen**.
2. Wähle unten bei **Community-Dashboards** die Option **Battery Capacity Pro**.
3. Gib ihm einen Namen (zum Beispiel *BattCap Pro*) und klicke auf **Erstellen**.

Das Dashboard ordnet deine Batterien von selbst so an wie in der [Galerie](02-screen.de.md#aufteilung), für 1 bis 9 Batterien. Fügst du später eine Batterie hinzu, erscheint sie ebenfalls von selbst.

Diese Auswahl gibt es ab Home Assistant 2026.5. Mit einer älteren Version: Lege ein **Neues Dashboard von Grund auf** an, öffne es, klicke auf den **Stift**, dann auf die **drei Punkte → Raw-Konfigurationseditor**, ersetze alles durch diese zwei Zeilen und speichere:

```yaml
strategy:
  type: custom:marstek-capacity
```

### Einzelne Karten in deinem eigenen Dashboard

Öffne dein Dashboard, klicke auf den **Stift** und dann auf **Karte hinzufügen**. Suche nach **Marstek**:

- **Battery Capacity Pro (battery)**: eine Batterie, mit Diagramm. Ohne weitere Einstellungen zeigt sie deine erste Batterie.
- **Battery Capacity Pro (overview)**: alle Batterien pro Monat.
- **Battery Capacity Pro (button row)** (ab 2.0.0): siehe [Die Knopfreihe](02-screen.de.md#die-knopfreihe-ab-200).

Die Karten erkennen deine Batterien, ihre Namen und die Sprache von Home Assistant selbst. Möchtest du etwas ändern, geht das im Code-Editor der Karte:

```yaml
type: custom:marstek-capacity-card
battery: mt2        # Code der Batterie (siehe Sensornamen, z. B. sensor.marstek_mt2_capacity_pct)
name: Garage        # anderer Name auf der Karte
months: 6           # Anzahl der Monate im Trend
lang: de            # de, en oder nl; Standard ist die Sprache von Home Assistant
```

Bei der Übersicht kannst du wählen, welche Batterien sie zeigt: `batteries: [mt1, mt2]`.

Wie du die Karten anordnest und was alles auf der Karte bedeutet: [02 · Der Bildschirm](02-screen.de.md).

### Mit button-card (wie vor 0.4.0)

Nutzt du schon die button-card-Karten, funktionieren sie weiter. Umsteigen musst du nicht, du kannst aber: die neuen Karten sehen genauso aus. Die button-card-Vorlagen kennen ab 0.4.0 auch `lang: de`; füge dafür die neue Datei [`marstek_capacity_templates.yaml`](../dashboard/button-card/marstek_capacity_templates.yaml) erneut ein.

Diese Karten brauchen [button-card](https://github.com/custom-cards/button-card). Installiere es zuerst: im Marketplace nach **button-card** suchen → **Herunterladen**, danach die Seite im Browser neu laden (Strg+F5).

#### Fertiges Dashboard mit button-card

In [`dashboard/ready-made/de/`](../dashboard/ready-made/de/) liegt für jede Anzahl Batterien ein komplettes Dashboard: `1-batterie.yaml` bis `9-batterien.yaml`. Alles ist enthalten, in der [Aufteilung](02-screen.de.md#aufteilung) der Galerie.

1. Gehe zu **Einstellungen → Dashboards → Dashboard hinzufügen → Neues Dashboard von Grund auf**. Gib ihm einen Namen, zum Beispiel *BattCap Pro*, und öffne es.
2. Klicke oben rechts auf den **Stift**, dann auf die **drei Punkte → Raw-Konfigurationseditor**.
3. Öffne die Datei für deine Anzahl Batterien auf GitHub, kopiere alles (Schaltfläche *Copy raw file*) und ersetze damit den gesamten Inhalt des Editors (Strg+A, dann Strg+V).
4. Hast du beim Hinzufügen die vorgeschlagenen Codes `mt1`, `mt2`, … behalten? Dann musst du nichts ändern. Sonst ersetze sie durch deine eigenen Codes; du findest sie in den Sensornamen, z. B. `sensor.marstek_mt1_capacity_pct`. Die Namen auf den Karten änderst du bei `name:`.
5. Klicke auf **Speichern** und schließe den Editor.

#### In einem bestehenden Dashboard

1. **Vorlagen (einmal pro Dashboard):** Öffne das Dashboard, klicke auf den **Stift**, dann auf die **drei Punkte → Raw-Konfigurationseditor**. Kopiere alles aus [`marstek_capacity_templates.yaml`](../dashboard/button-card/marstek_capacity_templates.yaml) und füge es ganz oben ein, über der Zeile `views:`. Steht dort schon eine Zeile `button_card_templates:` (von anderen Karten)? Dann füge nur den Teil darunter ein, direkt unter deinen vorhandenen Vorlagen. Speichern und den Editor schließen.
2. **Karten:** Noch im Bearbeitungsmodus **Karte hinzufügen** → ganz unten **Manuell**. [`examples.yaml`](../dashboard/button-card/examples.yaml) enthält zwei Beispiele, getrennt durch eine Zeile `---`: zuerst die Übersicht aller Batterien, danach die Karte für eine Batterie. Füge jeweils ein Beispiel ein, nicht die ganze Datei. Ersetze überall `mt1` durch deinen eigenen Code und speichere. Der Text folgt der Sprache von Home Assistant; für eine feste Sprache füge `lang: de`, `lang: en` oder `lang: nl` unter `variables` hinzu. Wiederhole das pro Batterie und für die Übersicht.

Wie du die Karten anordnest und was alles auf der Karte bedeutet: [02 · Der Bildschirm](02-screen.de.md).

#### Nur Standardkarten von Home Assistant

In [`dashboard/standard/`](../dashboard/standard/) liegen eine Entitätenkarte und ein Statistikdiagramm („Noch verfügbar“ im Vergleich zur Herstellerangabe, pro Monat), die mit den Standardkarten von Home Assistant funktionieren. Hinzufügen wie in Schritt 2 von *In einem bestehenden Dashboard*.

## EMS-Anbindung

*Ab 2.0.0.* Nutzt du weitere SatScan-Apps in Home Assistant, kann Battery Capacity Pro seine Ergebnisse mit diesen Apps teilen. **Der Schalter ist standardmäßig aus.** Nutzt du keine anderen SatScan-Apps, lass ihn einfach aus: Die App misst und arbeitet dann genau wie ohne die Anbindung.

### Was sie macht

Ist die Anbindung an, teilt Battery Capacity Pro für jede Batterie:

* die **Kapazität** (kWh): die gemessene Kapazität, wenn die letzte Messung höchstens 7 Tage alt ist. Sonst teilt er die nutzbare Kapazität aus deinen Einstellungen und gibt an, dass es die Einstellung ist;
* die Zahl der **Zyklen** seit dem Kauf.

Dafür kommen pro Batterie zwei Sensoren hinzu, jeder mit einem Zustandssensor: `sensor.marstek_mt1_ems_capaciteit` und `sensor.marstek_mt1_ems_cycli` (Zustand: derselbe Name mit `_health`). Die Kapazität wird aktualisiert, wenn sich etwas ändert, die Zyklen nach einer neuen Messung, und beide mindestens alle 12 Stunden. Die Demobatterie wird nie geteilt. Nichts verlässt dein Home Assistant.

Von der ganzen App teilt sie auch drei Dinge, damit eine andere SatScan-App sie zeigen kann:

* die **Meldungen**, die jetzt offen sind, mit dem, was du tun kannst;
* das Ergebnis von **Meine Installation prüfen**;
* die Zahlen des **Berichts**, ohne deine Einstellungen.

Der Kurzname einer Batterie, zum Beispiel MT1, wird in allen dreien mitgeteilt. Die Namen deiner Sensoren und Telefone nicht. Die Sensoren heißen `sensor.marstek_capacity_monitor_ems_meldingen`, `_ems_controle` und `_ems_rapport`, jeder mit einem `_health`. Bei der Kapazität teilt sie auch den Prozentsatz von neu, ob die Batterie noch in der Garantie ist, und die letzten zehn Messungen.

Jeder geteilte Wert sagt auch, zu welcher Batterie er gehört: das Gerät in Home Assistant (`apparaat_id`) und das Batterieprofil (`profiel`). Andere Apps erkennen die Batterie am Gerät, die Kurznamen müssen also nicht gleich sein.

*Ab 3.1.0* liest Battery Capacity Pro auch, wenn Batterijplan Pro es teilt (die Verbindung mit Batterijplan Pro läuft über das EMS):

* das **Batterieprofil**: Eine Batterie, die die andere App kennt und die du hier noch nicht misst, steht bei **Batterie hinzufügen** mit dem Zusatz „über EMS“. Die Sensoren und die Werksdaten sind dann schon ausgefüllt. Was du selbst eingibst, hat immer Vorrang;
* die **Zelltemperatur** (Experiment): nur wenn die andere App denselben Sensor liest wie Battery Capacity Pro. Im Fenster **Zelltemperatur** steht, ob sie „über EMS“ oder aus „eigene Messung“ kommt, und es steht dabei, wenn es die Temperatur der Batterie und nicht der Zellen ist. Bei der Venus E v1/v2 sind höchste und niedrigste Zelltemperatur meist gleich. Das liegt an einer Einschränkung der Firmware, nicht an der Messung selbst.

Ist die andere App weg oder der Wert nicht aktuell, sucht und misst Battery Capacity Pro selbst, wie ohne die Anbindung.

Ist die Anbindung an, prüft Battery Capacity Pro, ob eine andere SatScan-App installiert ist (EV-Control Pro oder Batterijplan Pro).

### Ein- und ausschalten

* mit dem Schalter **Mit EMS verbinden** in der [Knopfreihe](02-screen.de.md#die-knopfreihe-ab-200), oder
* unter **Einstellungen → System → Mit dem EMS verbinden**, oder
* unter **Einstellungen → Geräte & Dienste → Battery Capacity Pro → Konfigurieren → EMS-Anbindung**.

Die Wahl gilt für alle Batterien. Findet Battery Capacity Pro eine andere SatScan-App, während die Anbindung aus ist, fragt es einmal unter **Einstellungen → Reparaturen**: *Soll ich mich mit dem EMS verbinden?* Das Kästchen ist angehakt; nimm den Haken weg und sende ab, um mit Nein zu antworten. Die Frage kommt dann nicht wieder. Schaltest du die Anbindung mit dem Schalter aus, fragt die App zuerst, ob du sicher bist. Danach verschwinden die zusätzlichen Sensoren wieder.

### Der Statuspunkt

Der Schalter **Mit EMS verbinden** in der Knopfreihe hat einen farbigen Punkt. Halte die Maus über den Schalter oder den Punkt, dann liest du, was die Farbe bedeutet, was geteilt wird, welche Apps gefunden wurden und bei Orange oder Rot, welcher Wert das Problem macht. Oder tippe auf den Punkt: Es öffnet sich ein Fenster mit derselben Erklärung, und der Schalter wird nicht betätigt. Ab 3.1.0 steht dort auch pro Batterie, was von anderen Apps gelesen wird (Batterieprofil und Zelltemperatur) und ob der Wert genutzt wird. Ein fehlender Wert ist kein Fehler und ändert die Farbe nicht.

| Farbe | Bedeutung |
|---|---|
| Grau | Die Anbindung ist aus. Es wird nichts geteilt. |
| Grün | Die Anbindung ist an, alle geteilten Werte sind in Ordnung und mindestens eine andere SatScan-App wurde gefunden (EV-Control Pro oder Batterijplan Pro). |
| Orange | Die Anbindung ist an, aber ein geteilter Wert ist blockiert, fehlt oder meldet einen Fehler, oder es wurde keine andere SatScan-App gefunden. |
| Rot | Die Anbindung ist an, aber wegen Fehlern wird nichts geteilt, oder es gibt keine Batterie zum Teilen. |

Eine neu installierte App wird innerhalb von zehn Minuten erkannt. Direkt nach einem Neustart kann der Punkt etwa anderthalb Minuten orange sein.

## Ein Batterieprofil teilen (ab 3.0.0)

Wir bauen gemeinsam eine gemeinsame Datenbank von Marken und Modellen auf, damit andere Nutzer ihre Batterie sofort mit den richtigen Daten messen können. Teilen ist freiwillig.

Wenn du beim Hinzufügen einer Batterie Zahlen selbst eintragen musstest (zum Beispiel die Reserve oder die Garantie), findest du unter **Einstellungen → Batterien → Macht Battery Capacity Pro selbst** ganz unten den Knopf **Profil teilen**. Er zeigt, was geteilt würde: nur Marke, Modell, die Integration, die Endstücke der Sensornamen und die Zahlen, die du eingetragen hast. Es geht nichts Persönliches mit: keine Namen, Entitäts-IDs oder Adressen. Der Knopf **Formular öffnen** öffnet das Formular des Profile-Repositorys in einem neuen Tab, mit allem schon ausgefüllt; du kannst dort noch alles ändern und sendest selbst ab. Nichts wird automatisch gesendet.

Eine Zahl, die der Hersteller in einem Datenblatt oder in den Garantiebedingungen bestätigt, ist im Profil eingefroren: Meldungen von Nutzern können sie nicht ändern, nur eine neuere Quelle des Herstellers.

Weiter: [02 · Der Bildschirm](02-screen.de.md)
