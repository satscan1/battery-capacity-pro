# 06 – Dashboard: Aufteilung, Karte und Galerie

*[English](06-dashboard-gallery.md) · [Nederlands](06-dashboard-gallery.nl.md)*

Auf dieser Seite siehst du, wie die Karten bei 1 bis 9 Batterien aussehen, was jeder Teil der Batteriekarte bedeutet und wie du die Karten anordnest.

> Alle Bilder auf dieser Seite verwenden **Demodaten**: sechs erfundene Batterien mit unterschiedlichem Alter und Zustand. Sie zeigen, wie die Karten aussehen, nicht wie eine echte Batterie altert. Die Karten erscheinen auf Deutsch, wenn Home Assistant auf Deutsch eingestellt ist.

## Aufteilung

Die Batteriekarte ist für **ein Drittel der Breite** gemacht: drei Batterien nebeneinander.

| Anzahl Batterien | Aufteilung |
|---|---|
| 1 oder 2 | Die Batterien, rechts daneben die Übersicht (eine Reihe mit drei Karten) |
| 3 | Übersicht zwei Drittel breit, darunter 3 Batterien |
| 4 | Übersicht zwei Drittel breit, darunter 2 × 2 |
| 5 | Übersicht zwei Drittel breit, darunter 3 + 2 |
| 6 | Übersicht zwei Drittel breit, darunter 3 + 3 |
| 7 bis 9 | Übersicht zwei Drittel breit, darunter Reihen zu drei (3 + 3 + 1 / 3 + 3 + 2 / 3 + 3 + 3) |

Ab 3 Batterien ist neben der Übersicht ein Drittel frei für eine eigene Karte. Lässt du den Platz leer, schiebt Home Assistant die erste Batterie nach oben neben die Übersicht; sollen die Batterien in einer neuen Reihe beginnen, setze dort eine Karte hin (das Dashboard mit einem Klick und die fertigen Dashboards verwenden eine Textkarte „Freier Platz“).

Das [Dashboard mit einem Klick](01-installation.de.md#am-schnellsten-dashboard-mit-einem-klick) verwendet diese Aufteilung von selbst. Das Dashboard **BattCap Pro** in der Seitenleiste hat eine eigene Aufteilung: Dort steht die Übersicht über die volle Breite, mit den Batterien darunter und ohne freien Platz. Für button-card gibt es [fertige Dashboards](01-installation.de.md#fertiges-dashboard-mit-button-card), eines für jede Batterieanzahl.

Selbst anordnen? Verwende den Ansichtstyp **Abschnitte** (Sections) von Home Assistant. Ein Beispiel steht in [`dashboard/button-card/layout-sections.yaml`](../dashboard/button-card/layout-sections.yaml). Jede Karte bekommt ihre Breite über `grid_options`: in einem Abschnitt mit drei Spalten ist `columns: 12` ein Drittel und `columns: 24` zwei Drittel. Bei 4 Batterien nimm `columns: 18` pro Batterie.

## Die Knopfreihe (ab 2.0.0)

![Die Knopfreihe und die Übersicht](images/01-overzicht-de.png)

Das Dashboard mit einem Klick und das Dashboard in der Seitenleiste zeigen oben eine Knopfreihe. Im eigenen Dashboard: **Karte hinzufügen** → nach **Marstek** suchen → *Battery Capacity Pro (button row)*. Die fertigen button-card-Dashboards haben sie nicht. Die Screenshots in der Galerie zeigen das Dashboard in der Seitenleiste.

| In der Reihe | Was es macht |
|---|---|
| **Mit EMS verbinden** | Der Schalter der [EMS-Anbindung](01-installation.de.md#ems-anbindung) mit seinem Stand und dem [Statuspunkt](01-installation.de.md#der-statuspunkt). Standardmäßig aus. |
| **Bericht** | Ein [Bericht der ganzen App](#bericht). |
| **Anleitung** | Eine eigene Seite mit Erklärungen in einfachen Worten: wie das Messen funktioniert, was die Farben bedeuten und was du tust, wenn etwas auffällt. Oben wählst du eine andere Sprache, mit **Zurück** kommst du wieder zum Dashboard. Im eigenen Dashboard gibt es diesen Knopf nur, wenn Battery Capacity Pro auch in der Seitenleiste steht: Dort ist die Seite. |
| **Einstellungen** | Das Fenster [Einstellungen](#einstellungen) mit dem Suchfeld, **Meine Installation prüfen** und vier Kacheln. |
| **Batterie hinzufügen** | Nur für Administratoren. Öffnet das Formular zum Hinzufügen. Ein oranger Punkt: Es wurde eine Batterie gefunden, die noch nicht gemessen wird. Der Knopf öffnet dann die Kachel **Batterien**, mit dieser Batterie ganz oben. |
| **Etwas melden** | Einen Fehler, einen Wunsch oder ein neues Gerät [melden](#etwas-melden). |
| **Discord** | Ein Link zu Discord, für Fragen und Austausch. |
| **Zelltemperatur** | Nur wenn dieses Experiment an ist. Pro Batterie die Temperatur von jetzt und die niedrigste und höchste der letzten 24 Stunden. |
| **Neue Version — zum Aktualisieren tippen** | Nur wenn die Seite noch eine ältere Karte nutzt. |
| Datum und Code | Welche Karte die Seite nutzt. |

**Bericht**, **Einstellungen** und **Zelltemperatur** erscheinen, sobald es eine Batterie gibt.

![Das Fenster Zelltemperatur](images/08-celtemperatuur-de.png)

*Zelltemperatur: pro Batterie jetzt sowie die niedrigste und höchste der letzten 24 Stunden.*

Hinter dem Titel der Übersicht, einer Batteriekarte, des Diagramms und der Fenster steht ein blaues **(i)**. Tippe darauf und du liest, was du siehst. Die fertigen button-card-Dashboards haben die Knopfreihe und das (i) nicht.

### Einstellungen

![Das Fenster Einstellungen](images/04-instellingen-de.png)

*Das Fenster Einstellungen: oben die Prüfung und das Suchfeld, darunter vier Kacheln.*

Nur ein Administrator kann etwas ändern. Von oben nach unten:

* **Meine Installation prüfen**: prüft Ladung, Leistung, Messung, Modell und Zellspannung jeder Batterie, dazu die Telefone und die EMS-Anbindung. Grün ist gut, Orange braucht Aufmerksamkeit und Rot musst du lösen; ein Knopf bringt dich an die richtige Stelle. Schauen ändert nichts.

  ![Meine Installation prüfen](images/05-controle-de.png)

  *Meine Installation prüfen: pro Batterie siehst du, was gut ist und was Aufmerksamkeit braucht.*

* Ein **Suchfeld**: Tippe ein Wort, zum Beispiel *Garantie*, *Modell* oder *Telefon*, und gehe direkt zur Einstellung.
* Vier Kacheln: **Batterien**, **Benachrichtigungen**, **System** und **Experimente**. Zuerst siehst du, was du am häufigsten brauchst. Darunter öffnest du **Mehr** und **Macht Battery Capacity Pro selbst**: was die App schon für dich ausfüllt.

Eine Änderung gilt sofort; du musst nichts speichern. Unten steht, was du geändert hast, mit dem Knopf **Rückgängig machen**. Diese Leiste bleibt 10 Sekunden stehen. Ein Knopf, der viel auf einmal ändert oder etwas löscht, fragt zuerst, ob du sicher bist. Alle Einstellungen: [Configuration](02-configuration.md) (Englisch).

### Bericht

Der Knopf **Bericht** in der Knopfreihe öffnet ein Fenster. **Bericht öffnen** erstellt einen Bericht der ganzen App in einem neuen Tab. Er wird beim Öffnen erstellt; es wird nichts gespeichert. Nur ein Administrator kann ihn öffnen. Er enthält Namen und Sensornamen: lies ihn, bevor du ihn teilst.

![Das Fenster Bericht](images/07-rapport-de.png)

*Der Knopf Bericht: ein Bericht der ganzen App.*

Den Bericht einer einzelnen Batterie, zum Teilen oder für den Hersteller, findest du auf der [Karte dieser Batterie](#die-batteriekarte).

### Etwas melden

![Das Fenster Etwas melden](images/06-melden-de.png)

*Etwas melden: Wähle, was du melden willst und wie du es teilst.*

1. Wähle **Fehler**, **Wunsch** oder **Neues Gerät** und schreibe auf, was du melden willst.
2. Bei **Wann?** wählst du **Jetzt** oder **Datum und Uhrzeit**.
3. **Angaben für den Entwickler mitschicken** fügt Versionen, Modell und gemessene Kapazität deiner Batterien hinzu, was nicht stimmt, und ob das EMS an ist. Es stehen keine Namen oder Adressen darin. Mit **Alles lesen, was mitgeht** liest du es vorher.
4. Wähle, wie du es teilst: **Auf GitHub öffnen**, **Für Discord kopieren** oder **Als Datei speichern**.

Battery Capacity Pro sendet nie selbst etwas. Auf GitHub sendest du selbst ab; dafür brauchst du ein kostenloses Konto, und jeder kann deine Meldung lesen.

## Die Batteriekarte

![Batteriekarte](images/03-kaart-marstek-de.png)

![Batteriekarte mit Nummern](../screenshots/gallery/de/card-numbered-de.png)

1. **Status**: *Gut*, *Unter Herstellerangabe*, *Beim Hersteller melden* oder *Sammelt Daten*. Die Farbe folgt der letzten Messung.
2. **Läuft die Messung?** Grün: Die Messung läuft, mit der Zahl der gemessenen vollständigen Entladungen. Blau: sammelt noch Daten. Orange oder rot: keine neuen Daten oder ein Sensor fehlt. Beim Sammeln oder während einer vollständigen Entladung steht der nächste Schritt darunter; sonst siehst du ihn beim Zeigen auf die Zeile.
3. **Diagramm · Ladestandsanzeige · Zellen · Bericht**: *Diagramm* zeigt das Diagramm an der Stelle der Kapazitäten (noch einmal drücken = zurück); die Karte bleibt gleich hoch. Die anderen Knöpfe öffnen ein Fenster in der Mitte des Bildschirms; **Zurück**, ✕ oder ein Klick daneben schließt es. Ein ⚠ (Achtung) oder 🔧 (Empfehlung) auf *Ladestandsanzeige* oder *Zellen* heißt: kurz hineinschauen. *Zellen* erscheint nur, wenn die Zellspannungen eingetragen sind.
4. **Einstellungen** (Zahnrad): öffnet die Kachel **Batterien** bei dieser Batterie. Siehe [Einstellungen](#einstellungen).
5. **Drei Kapazitäten**: *Nennwert* (auf dem Typenschild), *Nutzbar* (Nennwert abzüglich der Reserve, die die Batterie selbst behält) und *Gemessen* (was jetzt wirklich herauskommt, und wie viel Prozent der nutzbaren Kapazität das sind).
6. **Balken**: die gemessene Kapazität, mit einem Strich für die Herstellerangabe und einem roten Strich bei 75 %.
7. **Abstand**: wie weit du über (+) oder unter (−) der Herstellerangabe liegst, mit Zyklen und Alter. Zeige darauf für die Herstellerangabe in kWh und woher die Zyklen von vor dem Messen kommen.
8. **Letzte vollständige Ladung und letzte vollständige Entladung** und die Version der Karte. Wurde eine vollständige Entladung (≥ 95 % → ≤ 15 %) nach der zuletzt gezählten nicht gezählt, sagt das eine orange Zeile mit dem Grund: Home Assistant wurde neu gestartet, kein Leistungswert empfangen oder Messung unterbrochen (ab 2.0.0).

**Das Diagramm** zeigt die jüngsten 3 Jahre. Jeder Punkt ist ein Monat: wie viel der nutzbaren Kapazität damals noch vorhanden war. ● gemessen, kalibriert · ○ weniger zuverlässig (in den 14 Tagen davor nicht ganz voll, oder Zellen kälter als 5 °C) · graue gestrichelte Linie: erwartet laut Herstellerangabe · rote gestrichelte Linie: an Marstek melden (75 %). Zeige auf einen Punkt für Wert, Herstellerangabe und Zelltemperatur in diesem Monat.

**Ladestandsanzeige und Zellen** beantworten *Stimmt meine Ladestandsanzeige noch?* (pro Monat *Tage auf 100 % geladen* und *Ladestandsanzeige stimmte*) und *Sind meine Zellen noch im Gleichgewicht?* (Zellspannungsdifferenz pro Monat). Bei Achtung oder Empfehlung steht im Fenster, was zu tun ist, und eine Schaltfläche **Ausblenden**. Ein Administrator hat dort auch den Knopf **Einstellen ›**, der zur passenden Einstellung führt.

Hast du Sensoren für die höchste und niedrigste Zellspannung verknüpft, steht die **Zellspannungsdifferenz nach Vollladung** im Fenster **Zellen**.

**Bericht** öffnet das Fenster *Bericht und Backup*: ein **Vollständiges Backup** (nur für Administratoren), **Anonym zum Teilen** oder ein Bericht für den Hersteller, mit dem Namen der Marke (zum Beispiel *Für Marstek*).

## Die Übersicht

Die Übersicht zeigt alle Batterien (bis 9) untereinander:

- **Batterie**: mit ✓ (Messung läuft), ⏳ (sammelt Daten) oder ⚠ (Verbindung prüfen). Ab 0.5 auch ⚠ (Achtung) oder 🔧 (Empfehlung) für die Ladestandsanzeige oder die Zellkalibrierung; zeige darauf, um zu sehen, welche, und öffne die Karte dieser Batterie.
- **Trend**: ▲ steigend, ▬ stabil, ▼ fallend über die gezeigten Monate.
- **Jetzt**: die letzte Messung.
- **Monate**, von neu nach alt: große Zahl = gemessen, kleine Zahl = Herstellerangabe für diesen Monat.
- **Herstellerangabe**: was der Hersteller jetzt erwartet.

Grün: höchstens 5 Punkte unter der Herstellerangabe. Orange: darunter. Rot: 75 % oder weniger, über die Marstek-App melden.

## Galerie

Jede der sechs Demobatterien zeigt eine andere Situation:

| Batterie | Situation |
|---|---|
| Demo 1 | 4 Jahre alt, gut; steht draußen, daher offene Punkte im Winter; Ladestandsanzeige 2× deutlich daneben: ⚠ Achtung bei Ladestandsanzeige |
| Demo 2 | 1,6 Jahre alt, gut, mit Zellspannungsdifferenz: 🔧 Zellkalibrierung empfohlen |
| Demo 3 | Gerade in Betrieb genommen: sammelt Daten für die erste Messung |
| Demo 4 | 6,5 Jahre alt, unter Herstellerangabe (orange) |
| Demo 5 | 9 Jahre alt, knapp unter 75 %: an Marstek melden (rot), Zellen im Gleichgewicht |
| Demo 6 | 2,8 Jahre alt, gut, aber seit einer Weile keine neuen Daten (⚠) |

### 1 Batterie

![1 Batterie](../screenshots/gallery/de/1-batterie.png)
![1 Batterie mit Diagramm](../screenshots/gallery/de/1-batterie-diagramm.png)

### 2 Batterien

![2 Batterien](../screenshots/gallery/de/2-batterien.png)
![2 Batterien mit Diagrammen](../screenshots/gallery/de/2-batterien-diagramm.png)

### 3 Batterien

![3 Batterien](../screenshots/gallery/de/3-batterien.png)
![3 Batterien mit Diagrammen](../screenshots/gallery/de/3-batterien-diagramm.png)

### 4 Batterien

![4 Batterien](../screenshots/gallery/de/4-batterien.png)
![4 Batterien mit Diagrammen](../screenshots/gallery/de/4-batterien-diagramm.png)

### 5 Batterien

![5 Batterien](../screenshots/gallery/de/5-batterien.png)
![5 Batterien mit Diagrammen](../screenshots/gallery/de/5-batterien-diagramm.png)

### 6 Batterien

![6 Batterien](../screenshots/gallery/de/6-batterien.png)
![6 Batterien mit Diagrammen](../screenshots/gallery/de/6-batterien-diagramm.png)

## Demo selbst ausprobieren

Die Karten akzeptieren über die Option `demo` erfundene Daten (bei button-card: die Variable `demo`); die Galerie oben wurde damit erstellt. Diese Daten stehen nur in der Dashboard-Konfiguration: Es werden keine Sensoren angelegt und nichts landet in deinem Verlauf. Für die normale Nutzung brauchst du das nicht.
