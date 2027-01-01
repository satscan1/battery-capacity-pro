# 06 · Veelgestelde vragen

*[Terug naar de README](../README.nl.md) · English: [06-faq.md](06-faq.md) · Deutsch: [06-faq.de.md](06-faq.de.md)*

Gaat er iets mis of blijft er iets leeg? Kijk dan in [05 · Problemen oplossen](05-troubleshooting.nl.md).

## 1. Heb ik extra apparatuur nodig?

Nee. Je hebt twee sensoren in Home Assistant nodig die je vrijwel zeker al hebt: de lading (%) en het DC-vermogen van je batterij. De app vindt ze zelf.

## 2. Werkt het met mijn batterij?

Ja, als je batterij het DC-vermogen doorgeeft aan Home Assistant. De bekende modellen staan in [09 · Ondersteunde batterijen](09-supported-batteries.nl.md). Staat de jouwe er niet bij? Kies **Ander merk** of **Ander model** en vul de fabrieksgegevens zelf in. Een batterij die alleen het AC-vermogen doorgeeft, is niet te meten.

## 3. Stuurt de app mijn batterij?

Nee. Battery Capacity Pro kijkt en adviseert alleen.

## 4. Wanneer zie ik de eerste meting?

Na de eerste volledige ontlading: van 95 % of hoger naar 15 % of lager, in één keer. Stond er al een in de geschiedenis van Home Assistant (meestal de laatste 10 dagen)? Dan is de eerste meting er meteen.

## 5. Waarom zie ik meer dan 100 %?

Dat kan kloppen. Nieuwe cellen leveren vaak iets meer dan op het typeplaatje staat. De waarde blijft grijs met "voorlopig" tot vijf metingen achter elkaar hem bevestigen. Zie [07 · Hoe Battery Capacity Pro meet](07-measuring-method.nl.md#waarom-een-batterij-boven-100--kan-uitkomen).

## 6. Waarom geeft de app van mijn batterij een ander getal?

Omdat die aan een andere kant kan meten. De Marstek-app meet bijvoorbeeld aan de AC-kant, met de verliezen van de omvormer en het laden erbij. Battery Capacity Pro meet aan de batterijkant (DC): wat er echt uit de batterij komt.

## 7. Heb ik de andere SatScan-apps nodig?

Nee. Battery Capacity Pro werkt ook los. Met **Aansluiten op EMS** deelt hij zijn resultaten met Batterijplan Pro, EV-Control Pro en EMS Command Pro. Die schakelaar staat standaard uit.

## 8. Gaan mijn gegevens naar buiten?

Nee. Alles draait binnen je eigen Home Assistant. Een rapport of melding verlaat je huis alleen als je het zelf verstuurt.

Verder: [07 · Hoe Battery Capacity Pro meet](07-measuring-method.nl.md)
