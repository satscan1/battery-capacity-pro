# 06 · Häufige Fragen

*[Zurück zur README](../README.de.md) · English: [06-faq.md](06-faq.md) · Nederlands: [06-faq.nl.md](06-faq.nl.md)*

Geht etwas schief oder bleibt etwas leer? Dann sieh in [05 · Probleme lösen](05-troubleshooting.de.md) nach.

## 1. Brauche ich zusätzliche Geräte?

Nein. Du brauchst zwei Sensoren in Home Assistant, die du so gut wie sicher schon hast: die Ladung (%) und die DC-Leistung deiner Batterie. Die App findet sie selbst.

## 2. Funktioniert es mit meiner Batterie?

Ja, wenn deine Batterie ihre DC-Leistung an Home Assistant meldet. Die bekannten Modelle stehen in [09 · Unterstützte Batterien](09-supported-batteries.de.md). Deine ist nicht dabei? Wähle **Andere Marke** oder **Anderes Modell** und gib die Herstellerdaten selbst ein. Eine Batterie, die nur ihre AC-Leistung meldet, lässt sich nicht messen.

## 3. Steuert die App meine Batterie?

Nein. Battery Capacity Pro schaut nur zu und gibt Rat.

## 4. Wann sehe ich die erste Messung?

Nach der ersten vollständigen Entladung: von 95 % oder höher auf 15 % oder niedriger, in einem Zug. Gab es schon eine im Verlauf von Home Assistant (meist die letzten 10 Tage)? Dann ist die erste Messung sofort da.

## 5. Warum sehe ich mehr als 100 %?

Das kann stimmen. Neue Zellen liefern oft etwas mehr, als auf dem Typenschild steht. Der Wert bleibt grau mit „vorläufig“, bis fünf Messungen hintereinander ihn bestätigen. Siehe [07 · Wie Battery Capacity Pro misst](07-measuring-method.de.md#warum-eine-batterie-über-100--liegen-kann).

## 6. Warum zeigt die App meiner Batterie eine andere Zahl?

Weil sie auf einer anderen Seite messen kann. Die Marstek-App misst zum Beispiel auf der AC-Seite, einschließlich der Verluste von Wechselrichter und Laden. Battery Capacity Pro misst auf der Batterieseite (DC): was wirklich aus der Batterie kommt.

## 7. Brauche ich die anderen SatScan-Apps?

Nein. Battery Capacity Pro funktioniert auch allein. Mit **Mit EMS verbinden** teilt es seine Ergebnisse mit Batterijplan Pro, EV-Control Pro und EMS Command Pro. Dieser Schalter ist standardmäßig aus.

## 8. Verlassen meine Daten mein Zuhause?

Nein. Alles läuft in deinem eigenen Home Assistant. Ein Bericht oder eine Meldung verlässt dein Zuhause nur, wenn du sie selbst sendest.

Weiter: [07 · Wie Battery Capacity Pro misst](07-measuring-method.de.md)
