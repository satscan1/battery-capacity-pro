# 04 · Wartung und Aktualisieren

*[Zurück zur README](../README.de.md) · English: [04-maintenance.md](04-maintenance.md) · Nederlands: [04-maintenance.nl.md](04-maintenance.nl.md)*

## Was du ab und zu tust

Nichts Besonderes. Lass die Batterie ab und zu in einem Zug von voll nach leer laufen: Nur eine vollständige Entladung (von 95 % oder höher auf 15 % oder niedriger) ergibt eine neue Messung. Braucht etwas deine Aufmerksamkeit, siehst du es auf der Karte der Batterie und unter **Einstellungen → Reparaturen**. Möchtest du selbst nachsehen? Öffne **Einstellungen → Meine Installation prüfen**.

## Aktualisieren

1. Aktualisiere Battery Capacity Pro im Marketplace.
2. Starte Home Assistant neu.
3. Lade die Seite einmal neu (Strg+F5). In der Home-Assistant-App: Schließe die App ganz und öffne sie wieder.

Deine Einstellungen, Sensoren und Messungen bleiben. Was sich geändert hat, steht im [CHANGELOG](../CHANGELOG.md) (Englisch).

## Eine Batterie hinzufügen oder entfernen

- **Hinzufügen:** der Knopf **Batterie hinzufügen** oder **Einstellungen → Geräte & Dienste → Integration hinzufügen → Battery Capacity Pro**. Siehe [01 · Installation](01-installation.de.md).
- **Entfernen:** **Einstellungen → Batterien → Mehr → Batterien hinzufügen oder entfernen**. Die Messungen bleiben erhalten.

## Ein anderer Sensor oder ein anderes Modell

Heißt ein Sensor jetzt anders, oder nutzt du eine andere Anbindung? Wähle den neuen Sensor unter **Einstellungen → Batterien → Sensoren: Ladung und Leistung**. Mit **Ja, übernehmen** bleiben deine Messungen. Siehe [08 · Einstellungen und Sensoren](08-configuration.de.md#einen-anderen-sensor-wählen).

## Sicherung

Erstelle pro Batterie eine Sicherung unter **Einstellungen → System → Sicherung erstellen und wiederherstellen**. Du bekommst eine Datei mit allen Messungen; eine Kopie bleibt auch in Home Assistant. Wiederherstellen geht an derselben Stelle. Siehe [08 · Einstellungen und Sensoren](08-configuration.de.md#sicherung-erstellen-und-wiederherstellen).

## Die App entfernen

1. Erstelle von jeder Batterie eine Sicherung, wenn du die Messungen behalten willst.
2. Entferne die Batterien unter **Einstellungen → Geräte & Dienste → Battery Capacity Pro**.
3. Entferne Battery Capacity Pro im Marketplace und starte Home Assistant neu.

Die Messungen bleiben im Ordner `.storage` von Home Assistant.

Weiter: [05 · Probleme lösen](05-troubleshooting.de.md)
