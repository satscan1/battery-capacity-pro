# Änderungen (Deutsch)

Diese Datei enthält nur, was in 3.2.0 neu ist. Die vollständige Liste steht im englischen `CHANGELOG.md`.

## 3.2.0 — 2026-12-25

Nach dem Aktualisieren: Home Assistant neu starten und die Seite einmal neu laden (Strg+F5).

- **Stillstand zählt nicht mehr mit.** Bei 25 W oder weniger gilt die Batterie als stillstehend. Diese Energie zählt nicht mehr mit, und der Ladestand, der in dieser Zeit verloren geht, auch nicht. Vorher konnte eine Batterie, die tagelang stillstand, viel zu viel Kapazität anzeigen. Neue Messungen können also niedriger ausfallen als bisher.
- **Alte Messungen, die zu hoch waren.** Eine Messung von vor dieser Version zählt nicht mehr, wenn sie länger als 24 Stunden dauerte und über 110 % lag. Sie bleibt gespeichert und steht mit dem Grund im Bericht.
- **Sicherung vorab.** Vor dem ersten Start mit dieser Version erstellt die App selbst eine Sicherung jeder Batterie.
- **Einstellungen in vier Kacheln.** Batterien, Benachrichtigungen, System und Experimente, mit einem Suchfeld. Deine eigenen Einstellungen bleiben.
- **Meine Installation prüfen.** Zeigt für jeden Teil, was in Ordnung ist und wo du etwas behebst.
- **Knopf Anleitung.** Eine Seite in der App über die Messung, die Farben und häufige Situationen.
- **Ein (i) mit Erklärung** bei der Übersicht, jeder Batteriekarte, den Fenstern und den Einstellungen.
- **Anderes Modell wählen.** Die App zeigt die alte und neue Kapazität, Reserve und Garantie und fragt, ob du sie übernimmst.
- **Benachrichtigungen.** Wähle, welche Telefone eine Nachricht bekommen und welche Benachrichtigungstypen, und sende eine Testnachricht. Alles ist standardmäßig an.
- **Etwas melden.** Ein Fehler, ein Wunsch oder ein neues Gerät, mit anonymen Daten. Du liest sie zuerst und sendest es selbst.
- **Neue Bildschirme.** Ein eigenes Dunkelblau bei einem dunklen Theme. Lieber deine eigenen Farben? Schalte „Den Farben von Home Assistant folgen“ ein.
- **Anderer Name.** „SOC-Drift“ heißt jetzt „Ladestandsanzeige“.
- **Zelltemperatur ist ein Experiment mit eigenem Schalter.** Aus bei einer neuen Installation; hast du sie schon benutzt, bleibt sie an.
- **Farbe eines Monats über 100 %.** Stand der Wert einmal fest, bleibt dieser Monat grün, auch wenn sich der aktuelle Wert ändert.
- **Batteriekarten nebeneinander** sind immer gleich hoch.
- **Handy und Tablet.** Zurück und das Kreuz bleiben in jedem Fenster sichtbar.
- **Andere Marken.** Texte nennen bei jeder Marke den Hersteller deiner eigenen Batterie.
- Die Domäne, die Sensornamen und die gespeicherten Messungen sind unverändert.
