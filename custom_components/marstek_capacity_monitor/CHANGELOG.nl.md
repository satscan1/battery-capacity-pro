# Wijzigingen (Nederlands)

Dit bestand bevat alleen wat nieuw is in 3.2.0. De volledige lijst staat in het Engelse `CHANGELOG.md`.

## 3.2.0 — 2026-12-25

Na het bijwerken: herstart Home Assistant en ververs de pagina één keer (Ctrl+F5).

- **Stilstand telt niet meer mee.** Bij 25 W of minder geldt de batterij als stilstaand. Die energie telt niet meer mee, en het laadniveau dat in die tijd verloren gaat ook niet. Eerder kon een batterij die dagen stilstond veel te veel capaciteit laten zien. Nieuwe metingen kunnen dus lager uitkomen dan voorheen.
- **Oude metingen die te hoog waren.** Een meting van vóór deze versie telt niet meer mee als hij langer dan 24 uur duurde én boven 110 % uitkwam. Hij blijft bewaard en staat met de reden in het rapport.
- **Back-up vooraf.** Vóór de eerste start met deze versie maakt de app zelf een back-up van elke batterij.
- **Instellingen in vier tegels.** Batterijen, Meldingen, Systeem en Experimenten, met een zoekveld. Je eigen instellingen blijven staan.
- **Controleer mijn installatie.** Laat per onderdeel zien wat in orde is en waar je iets oplost.
- **Knop Uitleg.** Een pagina in de app over de meting, de kleuren en veelvoorkomende situaties.
- **Een (i) met uitleg** bij het overzicht, elke batterijkaart, de vensters en de instellingen.
- **Ander model kiezen.** De app toont de oude en nieuwe capaciteit, reserve en garantie, en vraagt of je ze overneemt.
- **Meldingen.** Kies welke telefoons een bericht krijgen en welk type meldingen, en stuur een testbericht. Alles staat standaard aan.
- **Iets melden.** Een bug, een wens of een nieuw apparaat, met anonieme gegevens. Je leest ze eerst en verstuurt het zelf.
- **Nieuwe schermen.** Een eigen donkerblauw bij een donker thema. Liever je eigen kleuren? Zet dan "Volg de kleuren van Home Assistant" aan.
- **Andere naam.** "SOC-drift" heet nu "Laadniveaumeter".
- **Celtemperatuur is een experiment met een eigen schakelaar.** Uit bij een nieuwe installatie; gebruikte je het al, dan blijft het aan.
- **Kleur van een maand boven 100 %.** Stond de waarde eenmaal vast, dan blijft die maand groen, ook als de waarde van nu verandert.
- **Batterijkaarten naast elkaar** zijn altijd even hoog.
- **Mobiel en tablet.** Terug en het kruisje blijven in elk venster in beeld.
- **Andere merken.** Teksten noemen bij elk merk de fabrikant van je eigen batterij.
- Het domein, de sensornamen en de opgeslagen metingen zijn niet veranderd.
