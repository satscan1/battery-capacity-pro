# 08 · Instellingen en sensoren

*[Terug naar de README](../README.nl.md) · English: [08-configuration.md](08-configuration.md) · Deutsch: [08-configuration.de.md](08-configuration.de.md)*

Alle waarden stel je in bij het toevoegen van een batterij. Later wijzigen doe je in het venster **Instellingen**. Dat open je met de knop **Instellingen** in de [knoppenrij](02-screen.nl.md#de-knoppenrij-vanaf-200), of met het tandwiel ⚙ op de kaart van een batterij: dan staat de tegel **Batterijen** meteen open bij die batterij. In de vensters **Laadniveaumeter**, **Cellen**, **Celtemperatuur** en **Aansluiten op EMS** brengt de knop **Instellen ›** je naar de instelling die erbij hoort.

Alleen een beheerder van Home Assistant kan iets wijzigen.

## Het venster Instellingen

![Het venster Instellingen](screenshots/nl/06-settings.webp)

*Het venster Instellingen: bovenaan de controle en het zoekveld, daaronder vier tegels.*

Van boven naar beneden:

* **[Controleer mijn installatie](#controleer-mijn-installatie)**: kijkt in één keer na of alles goed staat.
* Een **zoekveld**: typ een woord, bijvoorbeeld *garantie*, *model* of *telefoon*, en ga meteen naar de instelling.
* Vier tegels: **Batterijen**, **Meldingen**, **Systeem** en **Experimenten**.

In een tegel staat eerst wat je het vaakst nodig hebt. De rest staat eronder in lagen die je openklapt:

* **Meer**: wat je maar soms nodig hebt.
* **Doet Battery Capacity Pro zelf**: wat de app al voor je invult. Je kunt het aanpassen; met **Weer automatisch** neemt de app het weer over.

Achter een **(i)** staat uitleg.

**Een wijziging geldt meteen**; je hoeft niets op te slaan. Onderaan staat wat je hebt gewijzigd, met de knop **Ongedaan maken**. Die balk blijft 10 seconden staan. Een knop die veel tegelijk verandert of iets wist, vraagt eerst of je het zeker weet.

### Batterijen

| Instelling | Waar | Standaard | Betekenis |
|---|---|---|---|
| Sensoren: lading en vermogen | meteen zichtbaar | gevonden bij het toevoegen | De twee sensoren waarmee de app meet. Zie [Andere sensor kiezen](#andere-sensor-kiezen) |
| Installatiedatum | meteen zichtbaar | – | Leeftijd en garantie tellen vanaf deze dag |
| Rode grens en marge | Meer | 75 % en 5 punten | Op of onder de rode grens is het tijd om het bij de fabrikant te melden. De marge (0 tot 25 punten) bepaalt hoe ver je onder de specificatie mag zitten voordat het oranje wordt |
| Gevoeligheid | Meer | Normaal | Apart voor de **Laadniveaumeter** en de **Celbalans**: Uit (alleen op de kaart), Ruim (8 %, cellen 3× normaal), Normaal (5 %, 2×) of Extra (3 %, 1,5×). Zie [Hoe het werkt](03-how-it-works.nl.md#meldingen-en-wegklikken-vanaf-05) |
| Batterijen toevoegen of weghalen | Meer | – | Toevoegen, weghalen, en een genegeerde batterij terugzetten. Weghalen gaat in Home Assistant; de metingen blijven bewaard |
| Model en versie | Doet Battery Capacity Pro zelf | – | Bepaalt de capaciteit, de reserve en de garantie die de app voorstelt; zie [Ondersteunde batterijen](09-supported-batteries.nl.md#fabrieksgegevens-per-model). Een Venus C kan zich melden als Venus E v1/v2: kies dan zelf Venus C |
| Capaciteit | Doet Battery Capacity Pro zelf | 5,12 kWh | Hoeveel er volgens de fabrikant in de batterij past. Dit is niet de gemeten capaciteit |
| Interne reserve | Doet Battery Capacity Pro zelf | 0,51 kWh | Het deel dat de batterij nooit afgeeft: capaciteit × (100 % − ontlaaddiepte). 0,51 = 90 %, 0,61 = 88 % |
| Garantie, in cycli en jaren | Doet Battery Capacity Pro zelf | 6.000 cycli, 10 jaar, 80 % | Specificatie van de fabrikant. De cycli en de capaciteit na die cycli vormen samen de specificatielijn; de jaren zijn alleen ter informatie op de kaart |
| Cycli van vóór het meten | Doet Battery Capacity Pro zelf | 0 | Voor een batterij die al in gebruik was: totaal ontladen kWh ÷ bruikbare capaciteit. Heeft de batterij een teller *totaal ontladen* (Modbus, ESPHome), dan vult Battery Capacity Pro dit zelf in. Die teller meet aan de AC-kant: een schatting, minder precies dan de cycli die de app zelf aan de DC-kant telt. Zie [Extra sensoren gevonden](#extra-sensoren-gevonden) |
| Plus of min van het vermogen | Doet Battery Capacity Pro zelf | automatisch | Alleen aanpassen als de herkenning het mis heeft |
| Celspanning | Doet Battery Capacity Pro zelf | gevonden op hetzelfde apparaat | De hoogste en laagste cel, voor de celbalans. Vul beide in of geen van beide. Alleen cel**spanningen**: sommige koppelingen geven MOSFET-temperaturen door als "celtemperatuur" |

**Ander model kiezen.** De app laat zien wat er dan verandert. Met **Ja, neem over** neem je ook de gegevens van dat model over en worden de percentages opnieuw berekend; de gemeten kWh blijven gelijk. Met **Alleen het model** verandert alleen het model.

#### Andere sensor kiezen

Tik bij **Sensoren: lading en vermogen** op de sensor die er nu staat. Je krijgt een lijst met de sensoren die passen, met hun waarde van nu. Staat de juiste er niet bij, zoek dan in alle sensoren. Daarna vraagt de app:

* **Ja, neem over**: je metingen blijven staan en het meten gaat verder met de nieuwe sensor.
* **Opnieuw beginnen**: voor als de sensor bij een andere batterij hoort. De app maakt dan eerst zelf een back-up.

### Meldingen

| Instelling | Waar | Standaard | Betekenis |
|---|---|---|---|
| Welke telefoons | meteen zichtbaar | alle telefoons met de Home Assistant-app | Kies je er geen, dan krijg je geen berichten op je telefoon. Met **Testmelding sturen** probeer je het uit |
| Per type melding aan of uit | Meer | aan | *Laadniveaumeter klopt niet*, *Cellen uit balans* en *Capaciteit onder de rode grens*. Uit = geen bericht op je telefoon; in Home Assistant zie je het altijd |
| Per batterij aan of uit | Meer | aan | Meldingen voor deze batterij. Zie [Hoe het werkt](03-how-it-works.nl.md#meldingen-en-wegklikken-vanaf-05) |

### Systeem

| Instelling | Waar | Standaard | Betekenis |
|---|---|---|---|
| Aansluiten op EMS | meteen zichtbaar | uit | Deelt gegevens met je andere SatScan-apps, voor alle batterijen tegelijk. Staat ook in de knoppenrij. Zie [EMS-koppeling](01-installation.nl.md#ems-koppeling) |
| Back-up maken en terugzetten | meteen zichtbaar | – | Per batterij. Zie [Back-up](#back-up-maken-en-terugzetten) |
| Tonen in de zijbalk | Meer | aan | **BattCap Pro** in het menu van Home Assistant, met al je batterijen. Zie [Installatie](01-installation.nl.md#vanzelf-in-de-zijbalk-vanaf-051) |
| Afstelling terug naar standaard | Meer | – | Zet gevoeligheid, rode grens en marge terug. Je metingen, sensoren en model blijven staan |
| Volg de kleuren van Home Assistant | Meer | uit | Bij een donker thema is Battery Capacity Pro donkerblauw. Aan = de kleuren van je eigen thema. Bij een licht thema maakt het niets uit |
| Opnieuw beginnen met meten | Meer | – | Zie [Metingen wissen](#metingen-wissen) |

### Experimenten

**Celtemperatuur** (standaard uit) laat zien hoe warm de cellen zijn, nu en in de afgelopen 24 uur. Zet je het aan, dan kies je hier ook de sensoren voor de hoogste en laagste celtemperatuur, en komt er een knop **Celtemperatuur** in de knoppenrij. Alleen celtemperaturen, nooit MOS- of printplaattemperaturen. Zie [Hoe het werkt](03-how-it-works.nl.md#celtemperatuur-experimenteel).

## Controleer mijn installatie

![Controleer mijn installatie](screenshots/nl/07-check.webp)

*Controleer mijn installatie: per batterij zie je wat goed is en wat aandacht vraagt.*

Bovenaan **Instellingen**. Battery Capacity Pro kijkt per batterij de lading, het vermogen, de meting, het model en de celspanning na, en daarna de telefoons en **Aansluiten op EMS**.

* **Groen** is goed, **oranje** vraagt aandacht en **rood** moet je oplossen. Grijs telt niet mee, bijvoorbeeld omdat iets uit staat.
* Bij een probleem staat een knop die je naar de goede plek brengt. Kom je er niet uit, dan opent **Dit melden** het venster [Iets melden](02-screen.nl.md#iets-melden).
* Onderaan staat een tabel met alle bronnen: welke sensor elke meting geeft, met de waarde, de herkomst en de kwaliteit.

Kijken verandert niets.

## Het scherm van Home Assistant

**Instellingen → Apparaten en diensten → Battery Capacity Pro → Configureren** werkt ook, met vier keuzes: **Instellingen**, **Sensoren wisselen (lading en vermogen)**, **Back-up terugzetten** en **EMS-koppeling**.

## Sensoren

| Entiteit | Wat |
|---|---|
| `sensor.marstek_mt1_measured_capacity` | Gemeten capaciteit (kWh). Attributen: `trend` (per maand, nieuw → oud), `trend_2w` (alleen het eerste half jaar: per 2 weken vanaf `first_measurement`, de grafiek op de kaart gebruikt die) en `history` (laatste 10 volledige ontladingen), allebei met `temp_c` als er celtemperatuur-sensoren zijn ingesteld |
| `sensor.marstek_mt1_capacity_pct` | Nog beschikbaar: gemeten capaciteit als % van nieuw |
| `sensor.marstek_mt1_expected_capacity` | Specificatie fabrikant (%) bij het huidige aantal cycli. Attributen: `cycles`, `initial_cycles` (cycli van vóór het meten), `cycle_counter` (de teller waar die vandaan komt, leeg = zelf ingevuld) |
| `sensor.marstek_mt1_margin` | Marge ten opzichte van de specificatie (kWh) |
| `sensor.marstek_mt1_cycles` | Aantal volle cycli |
| `sensor.marstek_mt1_warranty_status` | Status beschikbare capaciteit: `good` / `attention` / `critical` / `no_measurement` |
| `sensor.marstek_mt1_monitor_status` | Werkt de meting zelf: `measuring` (meet) / `collecting` (verzamelt data) / `no_recent_data` (geen recente data) / `sensor_missing` (sensor niet beschikbaar). Attributen: `phase` (volgende stap naar een meting), `soc`, `full_discharges`, `power_sign` |
| `sensor.marstek_mt1_cell_spread` | Alleen met celsensoren: verschil tussen hoogste en laagste cel na de laatste volle lading (mV). Attributen: `trend` (mediaan per maand, nieuw → oud) en `history` |
| `sensor.marstek_mt1_soc_health` | Laadniveaumeter: `ok` / `letop` / `advies`. Attributen: `count` (voorvallen in 45 dagen), `since`, `last_size` (%), `last_calibration` (laatst helemaal vol), `dismissed` (weggeklikt), `notify`, `trend` (per maand: `full_days`, `dev`, `b99`, `jump`, `hang`, `no_full_days`) |
| `sensor.marstek_mt1_cell_health` | Alleen met celsensoren: celkalibratie `ok` / `letop` / `advies`. Attributen: `count`, `since`, `base_mv` (normaal, eerste 3 maanden), `limit_mv` (2× normaal), `last_mv`, `dismissed`, `notify`, `trend` (per maand: `spread_mv`, `n`, `rest_h`, `temp_c`) |
| `sensor.marstek_mt1_last_full_charge` · `_last_full_discharge` | Datum en tijd van de laatste volledige lading (≤ 15 % → ≥ 95 %) en volledige ontlading (≥ 95 % → ≤ 15 %) |
| `sensor.marstek_mt1_nominal_capacity` · `_usable_capacity` · `_red_threshold` · `_warranty_end` · `_dc_discharged` | Diagnostiek. `_dc_discharged` toont ook welke sensoren gebruikt worden en hoe het teken is herkend |
| `sensor.marstek_mt1_ems_capaciteit` · `_ems_cycli` (+ `_health`) | Alleen als de [EMS-koppeling](01-installation.nl.md#ems-koppeling) aan staat: de gedeelde capaciteit (kWh) en cycli |
| `sensor.marstek_capacity_monitor_ems_meldingen` · `_ems_controle` · `_ems_rapport` (+ `_health`) | Alleen als de [EMS-koppeling](01-installation.nl.md#ems-koppeling) aan staat: de open meldingen, de uitslag van Controleer mijn installatie en de cijfers van het rapport |

Na elke vastgelegde beurt verstuurt de integratie het event `marstek_capacity_monitor_session`. Daarmee kun je de records zelf doorsturen, bijvoorbeeld naar InfluxDB.

Verandert de stand van de laadniveaumeter of de celkalibratie, dan verstuurt hij `marstek_capacity_monitor_advice` (`entry_id`, `name`, `battery`, `kind` = `soc` of `cells`, `level`, `count`, `size`). Handig voor een eigen melding, bijvoorbeeld op een speaker.

De schrijfbelasting blijft laag:

* de lijsten `trend` en `history` gaan niet naar de recorder-database;
* de sensoren veranderen alleen na een meting of één keer per uur.

## Extra sensoren gevonden

Staan er op het apparaat van een batterij sensoren die Battery Capacity Pro nog niet gebruikt, dan meldt hij dat onder **Instellingen → Reparaties** (*MT1: extra sensoren gevonden*). Dat gebeurt na het opstarten, dus ook na een update:

* **Celspanning hoogste en laagste**, als die nog niet zijn ingevuld. Daarmee volgt Battery Capacity Pro de celbalans.
* **Teller totaal ontladen**, als *Cycli van vóór het meten* nog 0 is. Battery Capacity Pro rekent uit: (teller − wat hij zelf al heeft geteld) ÷ bruikbare capaciteit. Die teller meet aan de AC-kant, dus dit is een schatting, minder precies dan de cycli die de app zelf aan de DC-kant telt. Een waarde die je zelf hebt ingevuld wordt nooit overschreven.

Open de melding, vink aan wat je wilt toevoegen en kies **Verzenden**. Vink je iets niet aan, dan vraagt hij er niet meer om; later toevoegen kan altijd bij **Instellingen → Batterijen → Doet Battery Capacity Pro zelf**. Bij een nieuwe batterij gebeurt dit meteen bij het toevoegen.

## Een melding wegklikken

De actie `marstek_capacity_monitor.dismiss_advice` met `battery` (bijv. `mt1`) en `kind` (`soc` of `cells`) doet hetzelfde als **Wegklikken** op de kaart: de melding verdwijnt overal en komt pas terug bij een nieuwe reeks.

## Back-up maken en terugzetten

Bij **Instellingen → Systeem → Back-up maken en terugzetten**, per batterij. Er staat bij wanneer de laatste back-up is gemaakt.

* **Back-up maken**: alle metingen van de batterij in één bestand (.html). Het wordt gedownload naar het apparaat waarop je het venster gebruikt en ook bewaard in Home Assistant, in de map `marstek_capacity_monitor/backup`.
* **Back-up terugzetten**: kies het bestand en dan **Samenvoegen** (voegt ontbrekende metingen toe) of **Vervangen** (zet alles terug zoals het toen was). De app maakt eerst zelf een back-up van wat er nu is.

Het bestand wordt eerst gecontroleerd. De teruggezette gegevens worden pas bewaard als Battery Capacity Pro ermee kan rekenen; een beschadigd bestand wordt geweigerd en je gegevens blijven zoals ze waren (vanaf 2.0.0).

Een **rapport** is iets anders: om te lezen en te delen. De knop **Rapport** op de kaart van een batterij geeft een rapport dat anoniem is of voor de fabrikant van die batterij; een beheerder vindt er ook de volledige back-up. De knop **Rapport** in de knoppenrij (vanaf 3.1.0) geeft een beheerder één rapport van de hele app; dat is geen back-up.

## Metingen wissen

Bij **Instellingen → Systeem → Meer → Opnieuw beginnen met meten**, met de knop **Metingen wissen** (vraagt nog één keer). Of de actie `marstek_capacity_monitor.reset_measurements` met de batterij als doel. Alleen een beheerder kan dit. Vanaf 2.0.0 wordt eerst een volledige back-up geschreven (map `marstek_capacity_monitor/backup`, bestandsnaam met `before-reset`), ook als je opnieuw begint met andere sensoren. Lukt de back-up niet, dan wordt er niets gewist. De metingen terughalen: **Back-up terugzetten** → **Vervangen**.

Verwijder je een batterij uit de integratie, dan blijven de metingen in `.storage/` staan. Ze kunnen helpen bij een melding aan Marstek.

Verder: [09 · Ondersteunde batterijen](09-supported-batteries.nl.md)
