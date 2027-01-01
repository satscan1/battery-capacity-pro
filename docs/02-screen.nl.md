# 02 · Het scherm

*[Terug naar de README](../README.nl.md) · English: [02-screen.md](02-screen.md) · Deutsch: [02-screen.de.md](02-screen.de.md)*

Op deze pagina zie je hoe de kaarten eruitzien bij 1 tot 9 batterijen, wat elk onderdeel van de batterijkaart betekent en hoe je de kaarten neerzet.

> Alle afbeeldingen op deze pagina gebruiken **demogegevens**: zes verzonnen batterijen met verschillende leeftijden en toestanden. Ze laten zien hoe de kaarten eruitzien, niet hoe een echte batterij veroudert.

## Het hoofdscherm

<p align="center"><img src="images/overview-numbered-nl.webp" width="95%" alt="Het hoofdscherm"></p>

1. **Aansluiten op EMS**: de koppeling met je andere SatScan-apps, aan of uit. Tik op de stip voor uitleg.
2. **Knoppen**: Rapport, Uitleg, Instellingen, Batterij toevoegen, Iets melden en Discord.
3. **Celtemperatuur**: staat er alleen als dit experiment aan is.
4. **Je batterijen**: de stip toont de stand, het teken achter de naam of de meting werkt.
5. **Trend**: stijgend, gelijk of dalend over de getoonde maanden.
6. **Nu**: hoeveel er van de bruikbare capaciteit over is, volgens de laatste meting.
7. **Maanden**: van nieuw naar oud. Het grote getal is gemeten, het kleine is de specificatie voor die maand.
8. **Specificatie**: wat de fabrikant nu verwacht, bij jouw aantal cycli.
9. **Kleuren en tekens**: wat groen, oranje en rood betekenen, en de tekens achter een naam.

## Indeling

De batterijkaart is gemaakt voor **een derde van de breedte**: drie batterijen naast elkaar.

| Aantal batterijen | Indeling |
|---|---|
| 1 of 2 | De batterijen, met het overzicht rechts ernaast (één rij van drie) |
| 3 | Overzicht twee derde breed, daaronder 3 batterijen |
| 4 | Overzicht twee derde breed, daaronder 2 × 2 |
| 5 | Overzicht twee derde breed, daaronder 3 + 2 |
| 6 | Overzicht twee derde breed, daaronder 3 + 3 |
| 7 tot 9 | Overzicht twee derde breed, daaronder rijen van drie (3 + 3 + 1 / 3 + 3 + 2 / 3 + 3 + 3) |

Naast het overzicht is vanaf 3 batterijen een derde vrij voor een eigen kaart. Zet je daar niets neer, dan schuift Home Assistant de eerste batterij omhoog naast het overzicht; wil je de batterijen op een nieuwe rij, zet er dan een kaart neer (het dashboard met één klik en de kant-en-klare dashboards gebruiken een tekstkaart "Vrije plek").

Het [dashboard met één klik](01-installation.nl.md#snelste-manier-dashboard-met-één-klik) gebruikt deze indeling vanzelf. Het dashboard **BattCap Pro** in de zijbalk heeft een eigen indeling: het overzicht staat daar over de volle breedte, met de batterijen eronder en zonder vrije plek. Voor button-card staan er [kant-en-klare dashboards](01-installation.nl.md#kant-en-klaar-dashboard-met-button-card) klaar, één per aantal batterijen.

Zelf indelen? Gebruik hiervoor de standaardindeling van Home Assistant met **secties** ("Sections"). Een voorbeeld staat in [`dashboard/button-card/layout-sections.yaml`](../dashboard/button-card/layout-sections.yaml). Je geeft elke kaart een breedte met `grid_options`: in een sectie van drie kolommen is `columns: 12` een derde en `columns: 24` twee derde. Bij 4 batterijen gebruik je `columns: 18` per batterij.

## De knoppenrij (vanaf 2.0.0)

![De knoppenrij en het overzicht](screenshots/nl/01-overview.webp)

Het dashboard met één klik en het dashboard in de zijbalk tonen bovenaan een knoppenrij. In een eigen dashboard: **Kaart toevoegen** → zoek **Marstek** → *Battery Capacity Pro (button row)*. De kant-en-klare button-card-dashboards hebben die niet. De schermafbeeldingen in de galerij tonen het dashboard in de zijbalk.

| In de rij | Wat het doet |
|---|---|
| **Aansluiten op EMS** | De schakelaar van de [EMS-koppeling](01-installation.nl.md#ems-koppeling), met de stand en de [statusstip](01-installation.nl.md#de-statusstip). Standaard uit. |
| **Rapport** | Eén [rapport van de hele app](#rapport). |
| **Uitleg** | Een eigen pagina met uitleg in gewone taal: hoe de meting werkt, wat de kleuren betekenen en wat je doet als er iets opvalt. Bovenaan kies je een andere taal, met **Terug** ga je weer naar het dashboard. In een eigen dashboard staat deze knop er alleen als Battery Capacity Pro ook in de zijbalk staat: daar is de pagina. |
| **Instellingen** | Het venster [Instellingen](08-configuration.nl.md#het-venster-instellingen), met het zoekveld, **Controleer mijn installatie** en vier tegels. |
| **Batterij toevoegen** | Alleen voor een beheerder. Opent het scherm om een batterij toe te voegen. Een oranje stip: er is een batterij gevonden die nog niet gemeten wordt. De knop opent dan de tegel **Batterijen**, met die batterij bovenaan. |
| **Iets melden** | Een fout, een wens of een nieuw apparaat [melden](#iets-melden). |
| **Discord** | Een link naar Discord, voor vragen en gesprek. |
| **Celtemperatuur** | Alleen als dit experiment aanstaat. Per batterij de temperatuur van nu, en de laagste en hoogste van de afgelopen 24 uur. Zie [Hoe het werkt](03-how-it-works.nl.md#celtemperatuur-experimenteel). |
| **Nieuwe versie — tik om te verversen** | Alleen als de pagina nog een oudere kaart gebruikt. |
| Datum en code | Welke kaart de pagina gebruikt. |

**Rapport**, **Instellingen** en **Celtemperatuur** verschijnen zodra er een batterij is.

Achter de titel van het overzicht, een batterijkaart, de grafiek en de vensters staat een blauwe **(i)**. Tik erop en je leest wat je ziet. De kant-en-klare button-card-dashboards hebben de knoppenrij en de (i) niet.

### Rapport

De knop **Rapport** in de knoppenrij opent een venster. **Rapport openen** maakt één rapport van de hele app in een nieuw tabblad. Het wordt gemaakt op het moment dat je het opent; er wordt niets bewaard. Alleen een beheerder kan het openen. Er staan namen en sensornamen in: lees het na voordat je het deelt.

![Het venster Rapport](screenshots/nl/08-report.webp)

*De knop Rapport: één rapport van de hele app.*

Het rapport van één batterij, om te delen of voor de fabrikant, vind je op de [kaart van die batterij](#de-batterijkaart).

### Iets melden

![Het venster Iets melden](screenshots/nl/09-report-something.webp)

*Iets melden: kies wat je wilt melden en hoe je het deelt.*

1. Kies **Bug**, **Wens** of **Nieuw apparaat** en schrijf op wat je wilt melden.
2. Bij **Wanneer?** kies je **Nu** of **Datum en tijd**.
3. **Gegevens voor de maker meesturen** voegt versies toe, het model en de gemeten capaciteit van je batterijen, wat er niet klopt, en of het EMS aanstaat. Er staan geen namen of adressen in. Met **Lees alles wat meegaat** lees je het eerst na.
4. Kies hoe je het deelt: **Openen op GitHub**, **Kopieer voor Discord** of **Opslaan als bestand**.

Battery Capacity Pro verstuurt nooit zelf iets. Op GitHub druk je zelf op versturen; daar heb je een gratis account voor nodig, en iedereen kan je melding lezen.

## De batterijkaart

![Batterijkaart](screenshots/nl/02-battery-card.webp)

![Batterijkaart met nummers](screenshots/nl/14-card-numbered.webp)

1. **Status**: *Goed*, *Onder specificatie*, *Melden bij de fabrikant* of *Verzamelt data*. De kleur volgt de laatste meting.
2. **Werkt de meting?** Groen: de meting werkt en zoveel volledige ontladingen zijn gemeten. Blauw: nog data aan het verzamelen. Oranje of rood: geen nieuwe gegevens of een sensor ontbreekt. Tijdens het verzamelen of een volledige ontlading staat de volgende stap eronder; anders zie je die bij aanwijzen.
3. **Grafiek · Laadniveaumeter · Cellen · Rapport**: *Grafiek* toont de grafiek op de plek van de capaciteiten (nog eens drukken = terug); de kaart blijft even hoog. De andere knoppen openen een venster midden op het scherm; **Terug**, ✕ of klikken ernaast sluit het. Een ⚠ (let op) of 🔧 (advies) op *Laadniveaumeter* of *Cellen* betekent: kijk even. *Cellen* staat er alleen als de celspanningen zijn ingevuld.
4. **Instellingen** (tandwiel): opent de tegel **Batterijen** bij deze batterij. Zie [Instellingen](08-configuration.nl.md).
5. **Drie capaciteiten**: *Opgegeven* (op het typeplaatje), *Bruikbaar* (opgegeven min de reserve die de batterij zelf vasthoudt) en *Gemeten* (wat er nu echt uitkomt, en hoeveel procent van bruikbaar dat is).
6. **Balk**: de gemeten capaciteit, met een streepje voor de specificatie van de fabrikant en een rood streepje bij 75 %.
7. **Marge**: hoeveel je boven (+) of onder (−) de specificatie zit, met het aantal cycli en de leeftijd. Wijs aan voor de specificatie in kWh en waar de cycli van vóór het meten vandaan komen.
8. **Laatste volle lading en laatste volle ontlading** en de versie van de kaart. Is een volledige ontlading (≥ 95 % → ≤ 15 %) na de laatst meegetelde niet meegeteld, dan zegt een oranje regel dat, met de reden: Home Assistant is herstart, geen vermogenswaarde ontvangen, of meting onderbroken (vanaf 2.0.0).

**De grafiek** toont de meest recente 3 jaar. Elke stip is een maand: hoeveel van de bruikbare capaciteit er toen nog was. ● gemeten, geijkt · ○ minder betrouwbaar (in de 14 dagen ervoor niet helemaal vol, of cellen kouder dan 5 °C) · grijze stippellijn: verwacht volgens specificatie · rode stippellijn: melden bij Marstek (75 %). Wijs een stip aan voor het getal, de specificatie en de celtemperatuur in die maand.

**Laadniveaumeter en Cellen** beantwoorden *Klopt mijn laadniveaumeter nog?* (per maand *Dagen tot 100 % geladen* en *Laadniveaumeter klopte*) en *Zijn mijn cellen nog in balans?* (celverschil per maand). Bij let op of advies staat in het venster wat je kunt doen en een knop **Wegklikken**. Een beheerder heeft er ook de knop **Instellen ›**, die naar de instelling gaat die erbij hoort. Zie [Hoe het werkt](03-how-it-works.nl.md#laadniveaumeter-vanaf-05).

Heb je sensoren voor de hoogste en laagste celspanning gekoppeld, dan staat het **celverschil na volle lading** in het venster **Cellen**.

**Rapport** opent het venster *Rapport en back-up*: een **Volledige back-up** (alleen voor een beheerder), **Anoniem om te delen**, of een rapport voor de fabrikant, met de naam van het merk (bijvoorbeeld *Voor Marstek*).

## Het overzicht

Het overzicht zet alle batterijen (tot 9) onder elkaar:

- **Batterij**: met ✓ (meting werkt), ⏳ (verzamelt data) of ⚠ (controleer de koppeling). Vanaf 0.5 ook ⚠ (let op) of 🔧 (advies) voor de laadniveaumeter of de celkalibratie; wijs hem aan om te zien welke, en open de kaart van die batterij.
- **Trend**: ▲ stijgend, ▬ gelijk, ▼ dalend over de getoonde maanden.
- **Nu**: de laatste meting.
- **Maanden**, van nieuw naar oud: groot getal = gemeten, klein getal = specificatie voor die maand.
- **Specificatie**: wat de fabrikant nu verwacht.

Groen: binnen 5 punten van de specificatie. Oranje: daaronder. Rood: 75 % of lager, melden via de Marstek-app.

## Galerij

De zes demobatterijen laten elk een andere situatie zien:

| Batterij | Situatie |
|---|---|
| Demo 1 | 4 jaar oud, goed; staat buiten, dus open stippen in de winter; laadniveaumeter 2× flink ernaast: ⚠ let op bij Laadniveaumeter |
| Demo 2 | 1,6 jaar oud, goed, met celverschil: 🔧 celkalibratie aanbevolen |
| Demo 3 | Net geïnstalleerd: verzamelt data voor de eerste meting |
| Demo 4 | 6,5 jaar oud, onder specificatie (oranje) |
| Demo 5 | 9 jaar oud, net onder 75 %: melden bij Marstek (rood), cellen in balans |
| Demo 6 | 2,8 jaar oud, goed, maar al even geen nieuwe gegevens (⚠) |

### 1 batterij

![1 batterij](../screenshots/gallery/1-battery.png)
![1 batterij met grafiek](../screenshots/gallery/1-battery-chart.png)

### 2 batterijen

![2 batterijen](../screenshots/gallery/2-batteries.png)
![2 batterijen met grafieken](../screenshots/gallery/2-batteries-chart.png)

### 3 batterijen

![3 batterijen](../screenshots/gallery/3-batteries.png)
![3 batterijen met grafieken](../screenshots/gallery/3-batteries-chart.png)

### 4 batterijen

![4 batterijen](../screenshots/gallery/4-batteries.png)
![4 batterijen met grafieken](../screenshots/gallery/4-batteries-chart.png)

### 5 batterijen

![5 batterijen](../screenshots/gallery/5-batteries.png)
![5 batterijen met grafieken](../screenshots/gallery/5-batteries-chart.png)

### 6 batterijen

![6 batterijen](../screenshots/gallery/6-batteries.png)
![6 batterijen met grafieken](../screenshots/gallery/6-batteries-chart.png)

## Zelf een demo bekijken

De kaarten kennen nepgegevens via de optie `demo` (bij button-card: de variabele `demo`). De galerij hierboven is daarmee gemaakt. Die gegevens staan alleen in de dashboardinstellingen: er worden geen sensoren aangemaakt en er komt niets in je geschiedenis. Voor normaal gebruik heb je dit niet nodig.

Verder: [03 · Hoe het werkt](03-how-it-works.nl.md)
