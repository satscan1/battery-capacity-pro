# 01 · Installatie

*[Terug naar de README](../README.nl.md) · English: [01-installation.md](01-installation.md) · Deutsch: [01-installation.de.md](01-installation.de.md)*

## Wat heb je nodig?

Per batterij twee sensoren die je vrijwel zeker al hebt:

* de **lading** (SOC, %);
* het **DC-vermogen van de batterij** (W of kW), dus de batterijkant en niet de AC-/netkant.

Je hoeft **geen nieuwe sensoren** te maken. Bij het toevoegen zoekt de integratie zelf welke sensoren er in Home Assistant zijn en doet per batterij een voorstel.

Welke modellen en koppelingen werken: zie [Ondersteunde batterijen](09-supported-batteries.nl.md).

**Plus of min hoef je niet in te stellen.** De ene integratie toont laden als plus, de andere als min. Bij de eerste volle laad- of ontlaadbeurt herkent de app het zelf en draait het teken zo nodig om. Je krijgt daar een melding van. Je kunt het teken ook vast instellen.

## Integratie installeren

**Via de Marketplace**

[**Open Battery Capacity Pro in de Marketplace**](https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration)

Deze link opent Battery Capacity Pro meteen in de Marketplace in je eigen Home Assistant. Of zonder link:

1. Ga naar **Instellingen → Marketplace** en zoek op **Battery Capacity Pro**.
2. Kies **Downloaden** en herstart Home Assistant.

Niet gevonden in de Marketplace? Kies **Add from link** en vul `satscan1/battery-capacity-pro` in. Ga daarna verder met stap 2.

**Handmatig**

Kopieer `custom_components/marstek_capacity_monitor` naar `/config/custom_components/` en herstart.

**Per batterij toevoegen**

Ga naar **Instellingen → Apparaten en diensten → Voeg integratie toe → Battery Capacity Pro**.

Staat de knoppenrij al op je dashboard, dan kan het als beheerder ook met de knop **Batterij toevoegen**. Home Assistant vraagt eerst of je de integratie wilt instellen; daarna volgen dezelfde stappen.

Een oranje stip op die knop betekent dat Battery Capacity Pro een batterij vindt die nog niet gemeten wordt. De knop opent dan **Instellingen → Batterijen**, met de gevonden batterij bovenaan. Controleer of het geen kopie is van sensoren van een batterij die je al meet.

- **Toevoegen** opent het scherm om de batterij toe te voegen.
- **Negeren** is voor een batterij die je niet wilt meten. Hij telt dan niet meer voor de stip en staat niet meer in de lijst. Het toevoegscherm van Home Assistant toont hem nog wel. Terugzetten kan bij **Instellingen → Batterijen → Meer → Batterijen toevoegen of weghalen**, met de knop **Terugzetten**.

Voor de stip tellen kopieën niet mee: een lading uit een template-sensor, en sensoren op het apparaat (of met de vermogensensor) van een batterij die je al meet. In het toevoegscherm staan ze wel.

1. Kies een gevonden batterij, of kies zelf de sensoren.
2. Controleer de korte code (`mt1` … `mt9`), de naam en de twee sensoren. Optioneel: de hoogste en laagste celspanning, voor de [celbalans](03-how-it-works.nl.md#celbalans). Die worden ingevuld als de scan ze vindt.
3. Kies het model en vul de installatiedatum in. Bij een bekend model (Venus E v1/v2, v3, 4.0, Max of Pro, Venus C of Venus D) worden de fabrieksgegevens voor je ingevuld (Venus D en Venus E Pro: ook het aantal pakketten). Bij een ander model vul je de fabrieksgegevens zelf in.
   Een **Venus C** kan zich melden met dezelfde code als een Venus E v1/v2. Kies dan zelf **Venus C**, ook als Venus E v1 / v2 al is aangevinkt.

**Ander merk (vanaf 3.0.0).** In de eerste stap van het toevoegscherm toont **＋ Ander merk** de modellen die Battery Capacity Pro uit zijn batterijprofielen kent (Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron met Pylontech en Fox ESS; Marstek heeft zoals altijd een eigen lijst). Een batterij van die merken die Home Assistant al toont, wordt in dezelfde stap aangeboden, met merk en model erbij. Daarna kies je de versie, de installatiedatum (en het aantal pakketten, als het model die heeft) en de sensoren. Sommige batterijen hebben één sensor voor het laadvermogen en één voor het ontlaadvermogen: je kiest allebei en de app berekent daaruit het nettovermogen. De getallen komen uit de datasheets van de fabrikanten. Wat een profiel niet weet, bijvoorbeeld de reserve of de capaciteit na de cycli, vul je zelf in; Battery Capacity Pro vult geen waarde van een andere batterij in. De lijst staat bij [Andere merken](09-supported-batteries.nl.md#andere-merken-vanaf-300). **Alleen de batterijkant.** De app meet alleen aan de batterijkant (DC). Een batterij die alleen aan de AC-kant te meten is, staat daarom niet in de lijst en telt niet mee voor de oranje stip. Weet het profiel niet welke kant de vermogensensor meet, dan vraagt het scherm het; de batterij wordt alleen toegevoegd als je DC kiest.

Alle fabrieksgegevens kun je later aanpassen bij **Instellingen → Batterijen → Doet Battery Capacity Pro zelf**.

Bij het toevoegen kijkt de app in de geschiedenis van Home Assistant (meestal de laatste 10 dagen) of er al een volledige ontlading was. Zo ja, dan staat er meteen een eerste meting. Anders toont de batterij **verzamelt data** tot de eerste volledige ontlading (≥ 95 % → ≤ 15 %). De statusregel op de kaart vertelt wat de volgende stap is.

## Kaarten toevoegen

Vanaf versie 0.4.0 heeft de integratie zijn eigen kaarten. Je hoeft niets extra's te installeren: geen button-card en geen sjablonen. Voeg eerst minstens één batterij toe. Herstart daarna Home Assistant en vernieuw de pagina in je browser (Ctrl+F5, op een Mac Cmd+Shift+R); dat geldt ook na elke update.

### Vanzelf in de zijbalk (vanaf 0.5.1)

Na het toevoegen van de eerste batterij en een herstart staat **BattCap Pro** vanzelf in de zijbalk, met al je batterijen erin (1 tot 9): bovenaan de knoppenrij, dan het overzicht over de volle breedte en daaronder de batterijen. Je hoeft niets in te stellen. Dit dashboard pas je niet aan; wil je een eigen indeling, maak dan zelf een dashboard zoals hieronder.

- **Uitzetten:** **Instellingen → Systeem → Meer → Tonen in de zijbalk**. Dat geldt voor het hele menu-item, met al je batterijen.
- **Verborgen of op de verkeerde plek?** Houd **Home Assistant** bovenaan de zijbalk ingedrukt (of ga naar je profiel → zijbalk aanpassen). Daar zet je items terug, verberg je ze of verschuif je ze. Dat geldt per apparaat: op je telefoon stel je het apart in.
- Heb je zelf al een dashboard op het adres `/marstek-capacity`, dan laat Battery Capacity Pro dat met rust.

### Snelste manier: dashboard met één klik

1. Ga naar **Instellingen → Dashboards → Voeg dashboard toe**.
2. Kies onderaan, bij **Community-dashboards**, **Battery Capacity Pro**.
3. Geef het een naam (bijvoorbeeld *BattCap Pro*) en klik op **Maak aan**.

Het dashboard zet je batterijen vanzelf in de [indeling](02-screen.nl.md#indeling) van de galerij, voor 1 tot 9 batterijen. Voeg je later een batterij toe, dan staat die er ook vanzelf bij.

Deze keuze zit in Home Assistant 2026.5 en nieuwer. Met een oudere versie: maak een **Leeg nieuw dashboard**, open het, klik op het **potlood**, dan op de **drie puntjes → Ruwe configuratie-editor**, vervang alles door deze twee regels en sla op:

```yaml
strategy:
  type: custom:marstek-capacity
```

### Losse kaarten in je eigen dashboard

Open je dashboard, klik op het **potlood** en dan op **Voeg kaart toe**. Zoek op **Marstek**:

- **Battery Capacity Pro (battery)**: één batterij, met de grafiek. Zonder instelling pakt hij je eerste batterij.
- **Battery Capacity Pro (overview)**: al je batterijen per maand.
- **Battery Capacity Pro (button row)** (vanaf 2.0.0): zie [De knoppenrij](02-screen.nl.md#de-knoppenrij-vanaf-200).

De kaarten vinden je batterijen, hun namen en de taal van Home Assistant zelf. Wil je iets anders, dan kan dat in de code-editor van de kaart:

```yaml
type: custom:marstek-capacity-card
battery: mt2        # de code van de batterij (zie de sensornamen, bijv. sensor.marstek_mt2_capacity_pct)
name: Garage        # andere naam op de kaart
months: 6           # aantal maanden in de trend
lang: nl            # nl, en of de; standaard de taal van Home Assistant
```

Bij het overzicht kun je kiezen welke batterijen erin staan: `batteries: [mt1, mt2]`.

Hoe je de kaarten naast elkaar zet en wat alles op de kaart betekent: [02 · Het scherm](02-screen.nl.md).

### Met button-card (zoals vóór 0.4.0)

Gebruik je de button-card-kaarten al, dan blijven die gewoon werken. Overstappen hoeft niet, maar het kan: de nieuwe kaarten zien er hetzelfde uit.

Deze kaarten gebruiken [button-card](https://github.com/custom-cards/button-card). Installeer die eerst: in de Marketplace zoeken op **button-card** → **Downloaden**, daarna de pagina in je browser vernieuwen (Ctrl+F5).

#### Kant-en-klaar dashboard met button-card

In [`dashboard/ready-made/nl/`](../dashboard/ready-made/nl/) staat per aantal batterijen een compleet dashboard: `1-batterij.yaml` tot en met `9-batterijen.yaml`. Alles staat er al in, in de [indeling](02-screen.nl.md#indeling) van de galerij.

1. Ga naar **Instellingen → Dashboards → Voeg dashboard toe → Leeg nieuw dashboard**. Geef het een naam, bijvoorbeeld *BattCap Pro*, en open het.
2. Klik rechtsboven op het **potlood**, dan op de **drie puntjes → Ruwe configuratie-editor**.
3. Open het bestand voor jouw aantal batterijen op GitHub, kopieer alles (knop *Copy raw file*) en plak het over wat er in de editor staat (Ctrl+A, dan Ctrl+V).
4. Heb je bij het toevoegen de voorgestelde codes `mt1`, `mt2`, … gehouden? Dan hoef je niets te veranderen. Anders vervang je ze door je eigen codes; die zie je terug in de sensornamen, bijvoorbeeld `sensor.marstek_mt1_capacity_pct`. De namen op de kaarten pas je aan bij `name:`.
5. Klik op **Bewaar** en sluit de editor.

#### In een bestaand dashboard

1. **Sjablonen (eenmalig per dashboard):** open het dashboard, klik op het **potlood**, dan op de **drie puntjes → Ruwe configuratie-editor**. Kopieer alles uit [`marstek_capacity_templates.yaml`](../dashboard/button-card/marstek_capacity_templates.yaml) en plak het helemaal bovenaan, boven de regel `views:`. Staat er al een regel `button_card_templates:` (van andere kaarten)? Plak dan alleen wat eronder staat, onder je bestaande sjablonen. Bewaar en sluit de editor.
2. **Kaarten:** nog steeds in bewerken: **Voeg kaart toe** → helemaal onderaan **Handmatig**. [`examples.yaml`](../dashboard/button-card/examples.yaml) bevat twee voorbeelden, gescheiden door een regel `---`: eerst het overzicht van al je batterijen, daarna de kaart voor één batterij. Plak telkens één voorbeeld, niet het hele bestand. Vervang overal `mt1` door je eigen code en sla op. De tekst volgt de taal van Home Assistant; een vaste taal kan met `lang: nl`, `lang: en` of `lang: de` onder `variables`. Herhaal dit per batterij en voor het overzicht.

Hoe je de kaarten naast elkaar zet en wat alles op de kaart betekent: [02 · Het scherm](02-screen.nl.md).

#### Alleen standaardkaarten van Home Assistant

In [`dashboard/standard/`](../dashboard/standard/) staan een entiteitenkaart en een statistiekgrafiek (nog beschikbaar tegenover specificatie per maand) die met de standaardkaarten van Home Assistant werken. Toevoegen gaat zoals bij stap 2 van *In een bestaand dashboard*.

## EMS-koppeling

*Vanaf 2.0.0.* Gebruik je meer SatScan-apps in Home Assistant, dan kan Battery Capacity Pro zijn resultaten met die apps delen. **De schakelaar staat standaard uit.** Gebruik je geen andere SatScan-apps, laat hem dan gewoon uit: de app meet en werkt dan precies zoals zonder de koppeling.

### Wat het doet

Staat de koppeling aan, dan deelt Battery Capacity Pro per batterij:

* de **capaciteit** (kWh): de gemeten capaciteit als de laatste meting hooguit 7 dagen oud is. Anders deelt hij de bruikbare capaciteit uit je instellingen, en zegt erbij dat het de instelling is;
* het aantal **cycli** sinds aanschaf.

Daarvoor komen er per batterij twee sensoren bij, elk met een gezondheidssensor: `sensor.marstek_mt1_ems_capaciteit` en `sensor.marstek_mt1_ems_cycli` (gezondheid: dezelfde naam met `_health`). De capaciteit wordt bijgewerkt als er iets verandert, de cycli bij een nieuwe meting, en allebei minstens elke 12 uur. De demobatterij wordt nooit gedeeld. Er gaat niets buiten je Home Assistant.

Van de hele app deelt hij ook drie dingen, zodat een andere SatScan-app ze kan laten zien:

* de **meldingen** die nu open staan, met wat je eraan kunt doen;
* de uitslag van **Controleer mijn installatie**;
* de cijfers van het **rapport**, zonder je instellingen.

De korte naam van een batterij, zoals MT1, gaat in alle drie mee. De namen van je sensoren en telefoons niet. De sensoren heten `sensor.marstek_capacity_monitor_ems_meldingen`, `_ems_controle` en `_ems_rapport`, elk met een `_health`. Bij de capaciteit deelt hij ook het percentage van nieuw, of de batterij nog binnen de garantie valt, en de laatste tien metingen.

Elke gedeelde waarde zegt ook bij welke batterij hij hoort: het apparaat in Home Assistant (`apparaat_id`) en het batterijprofiel (`profiel`). Andere apps herkennen de batterij aan het apparaat, dus de korte namen hoeven niet gelijk te zijn.

*Vanaf 3.1.0* leest Battery Capacity Pro ook, als Batterijplan Pro dit deelt (de koppeling met Batterijplan Pro loopt via het EMS):

* het **batterijprofiel**: een batterij die de andere app kent en die je hier nog niet meet, staat bij **Batterij toevoegen** met "via EMS" erachter. De sensoren en de fabrieksgegevens zijn dan al ingevuld. Wat je zelf invult, gaat altijd voor;
* de **celtemperatuur** (experiment): alleen als de andere app dezelfde sensor leest als Battery Capacity Pro. In het venster **Celtemperatuur** staat of die "via EMS" of uit een "eigen meting" komt, en het staat erbij als het de temperatuur van de batterij is en niet van de cellen.

Is de andere app weg of is de waarde niet actueel, dan zoekt en meet Battery Capacity Pro zelf, zoals zonder de koppeling.

Staat de koppeling aan, dan kijkt Battery Capacity Pro of er een andere SatScan-app is geïnstalleerd (EV-Control Pro of Batterijplan Pro).

### Aan- en uitzetten

* met de schakelaar **Aansluiten op EMS** in de [knoppenrij](02-screen.nl.md#de-knoppenrij-vanaf-200), of
* bij **Instellingen → Systeem → Aansluiten op EMS**, of
* onder **Instellingen → Apparaten en diensten → Battery Capacity Pro → Configureren → EMS-koppeling**.

De keuze geldt voor alle batterijen. Vindt Battery Capacity Pro een andere SatScan-app terwijl de koppeling uit staat, dan vraagt hij één keer onder **Instellingen → Reparaties**: *Zal ik aansluiten op het EMS?* Het vakje is aangevinkt; haal het vinkje weg en verzend om nee te antwoorden. De vraag komt dan niet meer terug. Zet je de koppeling uit met de schakelaar, dan vraagt de app eerst of je dat zeker weet. Daarna verdwijnen de extra sensoren weer.

### De statusstip

De schakelaar **Aansluiten op EMS** in de knoppenrij heeft een gekleurde stip. Houd de muis boven de schakelaar of de stip en je leest wat de kleur betekent, wat er gedeeld wordt, welke apps gevonden zijn en, bij oranje of rood, welke waarde het probleem geeft. Of tik op de stip: er opent een venster met dezelfde uitleg, en de schakelaar wordt niet bediend. Vanaf 3.1.0 staat er ook per batterij bij wat er van andere apps gelezen wordt (batterijprofiel en celtemperatuur) en of die waarde gebruikt wordt. Een waarde die er niet is, is geen fout en verandert de kleur niet.

| Kleur | Betekenis |
|---|---|
| Grijs | De koppeling staat uit. Er wordt niets gedeeld. |
| Groen | De koppeling staat aan, alle gedeelde waarden zijn in orde en er is minstens één andere SatScan-app gevonden (EV-Control Pro of Batterijplan Pro). |
| Oranje | De koppeling staat aan, maar een gedeelde waarde is geblokkeerd, ontbreekt of geeft een fout, of er is geen andere SatScan-app gevonden. |
| Rood | De koppeling staat aan, maar door fouten wordt er niets gedeeld, of er is geen batterij om te delen. |

Een nieuw geïnstalleerde app wordt binnen tien minuten gezien. Vlak na een herstart kan de stip ongeveer anderhalve minuut oranje zijn.

## Een batterijprofiel delen (vanaf 3.0.0)

We bouwen samen een gedeelde database van merken en modellen op, zodat andere gebruikers hun batterij direct met de juiste gegevens kunnen meten. Delen is vrijwillig.

Heb je bij het toevoegen van een batterij zelf getallen moeten invullen (bijvoorbeeld de reserve of de garantie), dan staat bij **Instellingen → Batterijen → Doet Battery Capacity Pro zelf** onderaan de knop **Profiel delen**. Dat toont wat er gedeeld zou worden: alleen merk, model, de integratie, de eindstukken van de sensornamen en de getallen die je invulde. Er gaat niets persoonlijks mee: geen namen, entiteit-id's of adressen. De knop **Formulier openen** opent het formulier van de profielen-repo in een nieuw tabblad met dit al ingevuld; je kunt daar alles nog aanpassen en je verstuurt het zelf. Er wordt niets automatisch verstuurd.

Een getal dat de fabrikant in een datasheet of in de garantievoorwaarden bevestigt, is in het profiel bevroren: meldingen van gebruikers kunnen het niet wijzigen, alleen een nieuwere bron van de fabrikant kan dat.

Verder: [02 · Het scherm](02-screen.nl.md)
