// The explanations of this app: what stands behind each (i), and the page Guide. Only texts and the shape of that page; the (i) itself and its window are those of the house style (huisstijl_pro.js).
// What is told here is in the manual too (parts 02, 03, 04 and 07): change both.

// [Dutch, English, German]; the first line of each: the title of the window
const MU = {
  overzicht: [["Capaciteit thuisbatterijen", "Home battery capacity", "Kapazität Heimspeicher"], [
    "Hier zie je hoeveel er nog in je batterijen past, vergeleken met nieuw. 100 % is wat een nieuwe batterij volgens de fabrikant kan leveren.\n\n- **Trend**: of het stijgt, daalt of gelijk blijft.\n- **Nu**: het midden van de laatste 3 metingen.\n- **De maanden**: wat er in die maand gemeten is. Het kleine getal erachter is wat de fabrikant dan verwacht.\n- **Specificatie**: wat de fabrikant nu verwacht, bij het aantal cycli van je batterij.",
    "Here you see how much still fits in your batteries, compared with new. 100 % is what a new battery can deliver according to the manufacturer.\n\n- **Trend**: whether it goes up, goes down or stays the same.\n- **Now**: the middle of the last 3 measurements.\n- **The months**: what was measured in that month. The small number behind it is what the manufacturer expects by then.\n- **Spec**: what the manufacturer expects now, at the number of cycles of your battery.",
    "Hier siehst du, wie viel noch in deine Batterien passt, verglichen mit neu. 100 % ist, was eine neue Batterie laut Hersteller liefern kann.\n\n- **Trend**: ob es steigt, sinkt oder gleich bleibt.\n- **Jetzt**: die Mitte der letzten 3 Messungen.\n- **Die Monate**: was in diesem Monat gemessen wurde. Die kleine Zahl dahinter ist, was der Hersteller dann erwartet.\n- **Herstellerangabe**: was der Hersteller jetzt erwartet, bei der Zahl der Zyklen deiner Batterie."]],
  kaart: [["Capaciteit", "Capacity", "Kapazität"], [
    "- **Opgegeven**: wat er volgens de fabrikant in de batterij past.\n- **Bruikbaar**: wat je daarvan echt kunt gebruiken. De rest houdt de batterij zelf achter.\n- **Gemeten**: het midden van de laatste 3 volledige ontladingen, omgerekend naar het hele bruikbare deel.\n\nEen nieuwe meting komt er vanzelf als de batterij van 95 % of hoger naar 15 % of lager gaat. In de winter kan dat lang duren. Stilstand telt niet mee.\n\n**Marge** is hoeveel kWh je batterij boven (+) of onder (−) de specificatie zit.",
    "- **Rated**: what fits in the battery according to the manufacturer.\n- **Usable**: what you can really use of that. The battery keeps the rest back itself.\n- **Measured**: the middle of the last 3 full discharges, scaled to the whole usable part.\n\nA new measurement comes by itself when the battery goes from 95 % or higher to 15 % or lower. In winter that can take a long time. Standing still does not count.\n\n**Margin** is how many kWh your battery is above (+) or below (−) the specification.",
    "- **Nennwert**: was laut Hersteller in die Batterie passt.\n- **Nutzbar**: was du davon wirklich nutzen kannst. Den Rest hält die Batterie selbst zurück.\n- **Gemessen**: die Mitte der letzten 3 vollständigen Entladungen, umgerechnet auf den ganzen nutzbaren Teil.\n\nEine neue Messung kommt von selbst, wenn die Batterie von 95 % oder höher auf 15 % oder niedriger geht. Im Winter kann das lange dauern. Stillstand zählt nicht mit.\n\n**Abstand** ist, wie viele kWh deine Batterie über (+) oder unter (−) der Herstellerangabe liegt."]],
  grafiek: [["Grafiek", "Chart", "Diagramm"], [
    "Elke stip is een maand; in het eerste halfjaar twee weken. Een dichte stip is een betrouwbare meting. Een open stip is minder zeker, bijvoorbeeld omdat de batterij koud was of lang niet helemaal vol is geweest. De grijze stippellijn is wat de fabrikant verwacht, de rode is de grens om het te melden.",
    "Each dot is a month; in the first half year two weeks. A filled dot is a reliable measurement. An open dot is less certain, for example because the battery was cold or had not been completely full for a long time. The grey dotted line is what the manufacturer expects, the red one is the limit for reporting it.",
    "Jeder Punkt ist ein Monat; im ersten halben Jahr zwei Wochen. Ein gefüllter Punkt ist eine zuverlässige Messung. Ein offener Punkt ist weniger sicher, zum Beispiel weil die Batterie kalt war oder lange nicht ganz voll war. Die graue gestrichelte Linie ist, was der Hersteller erwartet, die rote ist die Grenze zum Melden."]],
  soc: [["Laadniveaumeter", "Charge level meter", "Ladestandsanzeige"], [
    "De laadniveaumeter is het percentage dat je batterij zelf doorgeeft. Dat kan langzaam gaan afwijken, vooral als de batterij lang niet helemaal vol is geweest. Een keer leeg tot de ontlaadgrens en daarna helemaal vol laden zet hem meestal weer goed. Een afwijking zegt niets over slijtage.",
    "The charge level meter is the percentage your battery reports itself. It can slowly start to deviate, especially when the battery has not been completely full for a long time. Emptying it once to the discharge limit and then charging it completely full usually puts it right again. A deviation says nothing about wear.",
    "Die Ladestandsanzeige ist der Prozentwert, den deine Batterie selbst meldet. Er kann langsam abweichen, vor allem wenn die Batterie lange nicht ganz voll war. Einmal bis zur Entladegrenze entladen und danach ganz voll laden stellt ihn meistens wieder richtig. Eine Abweichung sagt nichts über Verschleiß."]],
  cells: [["Cellen", "Cells", "Zellen"], [
    "Je batterij bestaat uit een rij cellen. Ze horen bijna dezelfde spanning te hebben. De app kijkt naar het verschil tussen de hoogste en de laagste cel als de batterij vol is. Wordt dat verschil veel groter dan normaal voor jouw batterij, dan krijg je advies.",
    "Your battery consists of a row of cells. They should have almost the same voltage. The app looks at the difference between the highest and the lowest cell when the battery is full. If that difference gets much bigger than normal for your battery, you get advice.",
    "Deine Batterie besteht aus einer Reihe von Zellen. Sie sollten fast dieselbe Spannung haben. Die App schaut auf den Unterschied zwischen der höchsten und der niedrigsten Zelle, wenn die Batterie voll ist. Wird dieser Unterschied viel größer als normal für deine Batterie, bekommst du einen Rat."]],
  x_temp: [MI.temp1, MI.tempuitleg],
};
// The (i) next to a title. The last word of the title and the (i) stay together: never an (i) alone on a line.
const mcI = (id, lang) => ` <button class="i" data-mc="uitleg:${id}" aria-label="${mcEsc(`${mcKies(MCP.WOORD.hoeLees, lang)}: ${mcKies(MU[id][0], lang)}`)}">(i)</button>`;
const mcMetI = (tekst, id, lang) => String(tekst).replace(/(\S+)\s*$/, (w) => `<span style="white-space:nowrap">${w.trim()}${mcI(id, lang)}</span>`);
const mcToonUitleg = (id, lang, stand) => mcUitleg(lang, stand, mcKies(MU[id][0], lang), mcKies(MU[id][1], lang));
const MC_I_CSS = MCP.IN_CSS.match(/\.i(::after)?\{[^}]*\}/g).join(""); // the look of the (i), for on a card

// ---- the page Guide, opened with the button in the row
// The shape of the page: a page below the dashboard with Back, the other languages at the top,
// one block per subject in two columns, situations between quotes, the table, where to look and the link at the end. Every text is about this app.
const MC_GIDS_ICOON = "mdi:book-open-variant";
const MC_GIDS = {
  nl: { pad: "guide-nl", naam: "Uitleg", taal: "Nederlandse versie", kop: "De capaciteit van je batterij uitgelegd",
    sub: "Een uitleg voor iedereen: wat Battery Capacity Pro meet, waarom het soms even duurt, en wat je zelf nog doet.",
    links: [
      `### In het kort

Battery Capacity Pro meet hoeveel stroom er echt nog in je thuisbatterij past, en vergelijkt dat met een nieuwe batterij. Zo zie je over de maanden of de batterij minder wordt.

De app **kijkt alleen en stuurt nooit**. Hij leest de lading en het vermogen van je batterij, en rekent daarmee. Het meten gaat vanzelf.`,
      `### Waarom het even kan duren

Een meting komt pas na een **volledige ontlading**: in één keer van **95 % of hoger** naar **15 % of lager**.

- In het najaar en de winter kan dat lang duren. Er is dan niets mis.
- Laadt de batterij onderweg 3 punten of meer bij, dan telt die ontlading niet mee.
- De meting verschijnt zodra de batterij daarna weer begint te laden.

Wil je snel een eerste meting? Laat de batterij een keer vol laden en daarna helemaal leeglopen.`,
      `### Hoe de meting werkt

1. De app telt op hoeveel energie er tijdens een volledige ontlading uit de batterij komt.
2. Dat rekent hij om naar het hele bruikbare deel van de batterij.
3. Dat vergelijkt hij met wat een nieuwe batterij volgens de fabrikant kan leveren. Dat is 100 %.

Op de kaart staat het midden van de laatste 3 metingen. Eén vreemde meting verandert het getal dus nauwelijks.

**Stilstand telt niet mee.** Bij 25 W of minder staat de batterij stil. Wat de sensor dan meldt, telt niet mee. Zakt de lading tijdens een lange stilstand, dan gaan die punten er ook af.

De app meet wat er echt uit de batterij komt. De app van de fabrikant telt vaak ook de verliezen van het laden mee. Daarom is dat getal hoger.`,
      `### Wat de kleuren betekenen

| Kleur | Betekenis |
|---|---|
| **Groen** | Volgens de specificatie van de fabrikant, of hooguit 5 punten eronder. Of boven 100 %, als dat vaststaat. |
| **Oranje** | Onder de specificatie, maar nog boven de rode grens. |
| **Rood** | Op of onder de rode grens. Tijd om het bij de fabrikant te melden. De grens is 75 % bij Marstek; bij een ander merk het percentage van die fabrikant. |
| **Grijs** | Nog niet zeker: de waarde is voorlopig of nog niet bevestigd. |

De grenzen kun je aanpassen bij **Instellingen → Batterijen → Meer → Rode grens en marge**.`,
    ],
    rechts: [
      `### Situaties

#### "Er staat nog steeds: verzamelt data"

De batterij is sinds het begin van het meten nog niet van 95 % of hoger naar 15 % of lager gegaan. Er is niets mis. In de winter kan het lang duren.

#### "Mijn batterij is boven 100 %"

Dat kan kloppen. Nieuwe cellen leveren vaak iets meer dan er op het typeplaatje staat. De waarde is eerst grijs met *voorlopig*. Na 5 metingen achter elkaar die dicht bij elkaar liggen, wordt hij groen met *boven nieuw*.

#### "De waarde is ineens lager"

Echte slijtage gaat langzaam. Een sprong van meer dan 5 punten komt bijna altijd doordat de laadniveaumeter van de batterij tijdelijk verschuift, bijvoorbeeld bij kou. Er staat dan *nog niet bevestigd*. Ontlaad de batterij één keer tot de ontlaadgrens en laad hem daarna in één keer vol. Blijft de waarde 5 metingen laag, dan telt hij als echt.

#### "Hij staat op oranje"

De batterij levert minder dan de fabrikant bij dit aantal cycli verwacht, maar zit nog boven de rode grens. Je hoeft niets te doen. Kijk in de grafiek of het over de maanden verder daalt.

#### "Hij staat op rood, wat nu?"

Eén rare meting is geen bewijs. Pas na 5 volledige ontladingen op rij onder of op de rode grens krijg je een melding. Open dan op de kaart van de batterij **Rapport**, kies het rapport voor de fabrikant en stuur dat mee als je het meldt.

#### "Welk rapport heb ik nodig?"

Er zijn twee knoppen **Rapport**:

- **In de knoppenrij bovenaan**: één rapport van de hele app, met al je batterijen. Alleen een beheerder kan het openen. De namen van je apparaten en sensoren staan erin.
- **Op de kaart van een batterij**: een rapport van die ene batterij. Je kiest uit drie soorten:
  - **Volledige back-up**: alles, ook de namen van je apparaten en sensoren. Om zelf te bewaren of terug te zetten. Alleen voor een beheerder.
  - **Anoniem om te delen**: zonder de namen van je apparaten en sensoren. Kies deze als je iets meldt op GitHub of een vraag stelt in Discord, en stuur het bestand mee. Dan zijn de gegevens van je batterij er meteen bij.
  - **Voor de fabrikant**: een samenvatting in het Engels. Op de knop staat het merk van je batterij, bijvoorbeeld *Voor Marstek*.

#### "Mijn laadniveaumeter klopt niet"

Je batterij schat zelf hoe vol hij is, en dat kan gaan afwijken. Ontlaad hem tot de ontlaadgrens en laad hem daarna in één keer vol, tot het laden echt stopt. In het venster **Laadniveaumeter** staat of dat één of twee keer nodig is. De app ziet zelf dat je het gedaan hebt.

#### "Ik heb een nieuwe batterij"

Voeg hem toe bij **Instellingen → Batterijen → Meer → Batterijen toevoegen of weghalen**. Kijk daarna of het model en de installatiedatum kloppen. Haal je een oude batterij weg, dan blijven de metingen bewaard.

#### "Ik heb Batterijplan Pro of EV-Control Pro erbij"

Zet **Aansluiten op EMS** aan. De apps kunnen dan gegevens met elkaar delen, zoals de gemeten capaciteit. Er wordt niets bediend. Zonder andere app laat je het uit.`,
      `### Wat je één keer instelt

| Instelling | Waar | Standaard | Tip |
|---|---|---|---|
| Sensoren: lading en vermogen | Instellingen, *Batterijen* | gevonden bij het toevoegen | Het vermogen aan de batterijkant (DC) |
| Installatiedatum | Instellingen, *Batterijen* | – | Leeftijd en garantie tellen vanaf deze dag |
| Model en versie | Instellingen, *Batterijen*, *Doet Battery Capacity Pro zelf* | – | Bepaalt de capaciteit, de reserve en de garantie die de app voorstelt |
| Welke telefoons | Instellingen, *Meldingen* | alle telefoons met de Home Assistant-app | Probeer het met *Testmelding sturen* |
| Aansluiten op EMS | Instellingen, *Systeem* | uit | Alleen met een andere SatScan-app |`,
      `### Waar je kijkt

- **Overzicht** (bovenaan): al je batterijen onder elkaar, met de trend en de laatste maanden.
- **Kaart van een batterij**: opgegeven, bruikbaar en gemeten, en de volgende stap op weg naar een meting.
- **Grafiek**: hoe het over de maanden gaat, met de lijn van de fabrikant.
- **Laadniveaumeter** en **Cellen**: of er iets aandacht nodig heeft, en wat je dan doet.
- **Rapport**: alles bij elkaar, voor jezelf of om te delen.
- **Controleer mijn installatie** (in Instellingen): of alles goed staat.`,
    ],
    meer: "De volledige handleiding", engels: "" },
  en: { pad: "guide", naam: "Guide", taal: "English version", kop: "The capacity of your battery explained",
    sub: "A guide for everyone: what Battery Capacity Pro measures, why it sometimes takes a while, and what you still do yourself.",
    links: [
      `### The short version

Battery Capacity Pro measures how much power really still fits in your home battery, and compares that with a new battery. So over the months you see whether the battery is getting less.

The app **only looks and never controls anything**. It reads the charge and the power of your battery, and calculates with that. Measuring goes by itself.`,
      `### Why it can take a while

A measurement only comes after a **full discharge**: in one go from **95 % or higher** to **15 % or lower**.

- In autumn and winter that can take a long time. Nothing is wrong then.
- If the battery charges 3 points or more on the way, that discharge does not count.
- The measurement appears as soon as the battery starts charging again after that.

Do you want a first measurement soon? Let the battery charge fully once and then run completely empty.`,
      `### How the measuring works

1. The app adds up how much energy comes out of the battery during a full discharge.
2. It scales that to the whole usable part of the battery.
3. It compares that with what a new battery can deliver according to the manufacturer. That is 100 %.

The card shows the middle of the last 3 measurements. So one odd measurement hardly changes the number.

**Standing still does not count.** At 25 W or less the battery stands still. What the sensor reports then does not count. If the charge drops while the battery stands still for a long time, those points are taken off as well.

The app measures what really comes out of the battery. The app of the manufacturer often counts the losses of charging too. That is why that number is higher.`,
      `### What the colours mean

| Colour | Meaning |
|---|---|
| **Green** | According to the specification of the manufacturer, or at most 5 points below it. Or above 100 %, once that is settled. |
| **Orange** | Below the specification, but still above the red limit. |
| **Red** | At or below the red limit. Time to report it to the manufacturer. The limit is 75 % for Marstek; for another brand the percentage of that manufacturer. |
| **Grey** | Not certain yet: the value is provisional or not confirmed yet. |

You can change the limits at **Settings → Batteries → More → Red limit and margin**.`,
    ],
    rechts: [
      `### Situations

#### "It still says: collecting data"

Since measuring began the battery has not gone from 95 % or higher to 15 % or lower yet. Nothing is wrong. In winter it can take a long time.

#### "My battery is above 100 %"

That can be right. New cells often deliver a little more than the rating plate says. The value is first grey with *provisional*. After 5 measurements in a row that are close together it turns green with *above new*.

#### "The value is suddenly lower"

Real wear goes slowly. A jump of more than 5 points almost always comes from the charge level meter of the battery shifting for a while, for example in the cold. It then says *not confirmed yet*. Discharge the battery once to the discharge limit and then charge it fully in one go. If the value stays low for 5 measurements, it counts as real.

#### "It is orange"

The battery delivers less than the manufacturer expects at this number of cycles, but is still above the red limit. You do not have to do anything. Look in the chart whether it keeps going down over the months.

#### "It is red, what now?"

One odd measurement is no proof. Only after 5 full discharges in a row at or below the red limit do you get a notification. Then open **Report** on the card of the battery, choose the report for the manufacturer and send it along when you report it.

#### "Which report do I need?"

There are two buttons **Report**:

- **In the button row at the top**: one report of the whole app, with all your batteries. Only an administrator can open it. It holds the names of your devices and sensors.
- **On the card of a battery**: a report of that one battery. You choose from three kinds:
  - **Full back-up**: everything, also the names of your devices and sensors. To keep yourself or to restore. For an administrator only.
  - **Anonymous to share**: without the names of your devices and sensors. Choose this one when you report something on GitHub or ask a question in Discord, and attach the file. Then the data of your battery is there right away.
  - **For the manufacturer**: a summary in English. The button shows the brand of your battery, for example *For Marstek*.

#### "My charge level meter is not right"

Your battery estimates itself how full it is, and that can start to deviate. Discharge it to the discharge limit and then charge it fully in one go, until charging really stops. The window **Charge level meter** says whether you need to do that once or twice. The app sees by itself that you did it.

#### "I have a new battery"

Add it at **Settings → Batteries → More → Add or take away batteries**. Then check that the model and the installation date are right. If you take an old battery away, its measurements are kept.

#### "I also have Batterijplan Pro or EV-Control Pro"

Switch on **Connect to EMS**. The apps can then share data with each other, such as the measured capacity. Nothing is controlled. Without another app you leave it off.`,
      `### What you set once

| Setting | Where | Standard | Tip |
|---|---|---|---|
| Sensors: charge and power | Settings, *Batteries* | found when adding | The power on the battery side (DC) |
| Installation date | Settings, *Batteries* | – | Age and warranty count from this day |
| Model and version | Settings, *Batteries*, *Battery Capacity Pro does this itself* | – | Sets the capacity, the reserve and the warranty the app proposes |
| Which phones | Settings, *Notifications* | all phones with the Home Assistant app | Try it with *Send test message* |
| Connect to EMS | Settings, *System* | off | Only with another SatScan app |`,
      `### Where to look

- **Overview** (at the top): all your batteries below each other, with the trend and the last months.
- **Card of a battery**: rated, usable and measured, and the next step on the way to a measurement.
- **Chart**: how it goes over the months, with the line of the manufacturer.
- **Charge level meter** and **Cells**: whether something needs attention, and what you do then.
- **Report**: everything together, for yourself or to share.
- **Check my installation** (in Settings): whether everything is set up right.`,
    ],
    meer: "The full manual", engels: "" },
  de: { pad: "guide-de", naam: "Anleitung", taal: "Deutsche Version", kop: "Die Kapazität deiner Batterie erklärt",
    sub: "Eine Anleitung für alle: was Battery Capacity Pro misst, warum es manchmal dauert, und was du noch selbst tust.",
    links: [
      `### Kurz gesagt

Battery Capacity Pro misst, wie viel Strom wirklich noch in deinen Heimspeicher passt, und vergleicht das mit einer neuen Batterie. So siehst du über die Monate, ob die Batterie nachlässt.

Die App **schaut nur und steuert nie**. Sie liest die Ladung und die Leistung deiner Batterie und rechnet damit. Das Messen geht von selbst.`,
      `### Warum es dauern kann

Eine Messung kommt erst nach einer **vollständigen Entladung**: in einem Zug von **95 % oder höher** auf **15 % oder niedriger**.

- Im Herbst und Winter kann das lange dauern. Dann ist alles in Ordnung.
- Lädt die Batterie unterwegs 3 Punkte oder mehr nach, zählt diese Entladung nicht mit.
- Die Messung erscheint, sobald die Batterie danach wieder zu laden beginnt.

Möchtest du schnell eine erste Messung? Lass die Batterie einmal voll laden und danach ganz leer laufen.`,
      `### Wie das Messen funktioniert

1. Die App zählt zusammen, wie viel Energie bei einer vollständigen Entladung aus der Batterie kommt.
2. Das rechnet sie auf den ganzen nutzbaren Teil der Batterie um.
3. Das vergleicht sie mit dem, was eine neue Batterie laut Hersteller liefern kann. Das sind 100 %.

Auf der Karte steht die Mitte der letzten 3 Messungen. Eine auffällige Messung ändert die Zahl also kaum.

**Stillstand zählt nicht mit.** Bei 25 W oder weniger steht die Batterie still. Was der Sensor dann meldet, zählt nicht. Sinkt die Ladung während eines langen Stillstands, werden auch diese Punkte abgezogen.

Die App misst, was wirklich aus der Batterie kommt. Die App des Herstellers zählt oft auch die Verluste beim Laden mit. Deshalb ist diese Zahl höher.`,
      `### Was die Farben bedeuten

| Farbe | Bedeutung |
|---|---|
| **Grün** | Nach der Herstellerangabe, oder höchstens 5 Punkte darunter. Oder über 100 %, wenn das feststeht. |
| **Orange** | Unter der Herstellerangabe, aber noch über der roten Grenze. |
| **Rot** | Auf oder unter der roten Grenze. Zeit, es dem Hersteller zu melden. Die Grenze liegt bei 75 % für Marstek; bei einer anderen Marke beim Prozentwert dieses Herstellers. |
| **Grau** | Noch nicht sicher: Der Wert ist vorläufig oder noch nicht bestätigt. |

Die Grenzen kannst du ändern unter **Einstellungen → Batterien → Mehr → Rote Grenze und Spielraum**.`,
    ],
    rechts: [
      `### Situationen

#### „Da steht immer noch: sammelt Daten“

Die Batterie ist seit Beginn des Messens noch nicht von 95 % oder höher auf 15 % oder niedriger gegangen. Es ist alles in Ordnung. Im Winter kann es lange dauern.

#### „Meine Batterie liegt über 100 %“

Das kann stimmen. Neue Zellen liefern oft etwas mehr, als auf dem Typenschild steht. Der Wert ist zuerst grau mit *vorläufig*. Nach 5 Messungen hintereinander, die nah beieinander liegen, wird er grün mit *über neu*.

#### „Der Wert ist plötzlich niedriger“

Echter Verschleiß geht langsam. Ein Sprung von mehr als 5 Punkten kommt fast immer daher, dass sich die Ladestandsanzeige der Batterie vorübergehend verschiebt, zum Beispiel bei Kälte. Dann steht dort *noch nicht bestätigt*. Entlade die Batterie einmal bis zur Entladegrenze und lade sie danach in einem Zug voll. Bleibt der Wert 5 Messungen lang niedrig, gilt er als echt.

#### „Sie steht auf Orange“

Die Batterie liefert weniger, als der Hersteller bei dieser Zahl von Zyklen erwartet, liegt aber noch über der roten Grenze. Du musst nichts tun. Schau im Diagramm, ob es über die Monate weiter sinkt.

#### „Sie steht auf Rot, was nun?“

Eine auffällige Messung ist kein Beweis. Erst nach 5 vollständigen Entladungen hintereinander auf oder unter der roten Grenze bekommst du eine Meldung. Öffne dann auf der Karte der Batterie **Bericht**, wähle den Bericht für den Hersteller und schicke ihn mit, wenn du es meldest.

#### „Welchen Bericht brauche ich?“

Es gibt zwei Knöpfe **Bericht**:

- **In der Knopfreihe oben**: ein Bericht der ganzen App, mit allen deinen Batterien. Nur ein Administrator kann ihn öffnen. Er enthält die Namen deiner Geräte und Sensoren.
- **Auf der Karte einer Batterie**: ein Bericht dieser einen Batterie. Du wählst aus drei Arten:
  - **Vollständiges Backup**: alles, auch die Namen deiner Geräte und Sensoren. Zum selbst Aufbewahren oder Wiederherstellen. Nur für Administratoren.
  - **Anonym zum Teilen**: ohne die Namen deiner Geräte und Sensoren. Wähle diesen, wenn du etwas auf GitHub meldest oder eine Frage in Discord stellst, und hänge die Datei an. Dann sind die Daten deiner Batterie gleich dabei.
  - **Für den Hersteller**: eine Zusammenfassung auf Englisch. Auf dem Knopf steht die Marke deiner Batterie, zum Beispiel *Für Marstek*.

#### „Meine Ladestandsanzeige stimmt nicht“

Deine Batterie schätzt selbst, wie voll sie ist, und das kann abweichen. Entlade sie bis zur Entladegrenze und lade sie danach in einem Zug voll, bis das Laden wirklich stoppt. Im Fenster **Ladestandsanzeige** steht, ob das einmal oder zweimal nötig ist. Die App sieht selbst, dass du es getan hast.

#### „Ich habe eine neue Batterie“

Füge sie hinzu unter **Einstellungen → Batterien → Mehr → Batterien hinzufügen oder entfernen**. Schau danach, ob das Modell und das Datum der Inbetriebnahme stimmen. Entfernst du eine alte Batterie, bleiben ihre Messungen erhalten.

#### „Ich habe auch Batterijplan Pro oder EV-Control Pro“

Schalte **Mit dem EMS verbinden** ein. Die Apps können dann Daten miteinander teilen, zum Beispiel die gemessene Kapazität. Es wird nichts gesteuert. Ohne andere App lässt du es aus.`,
      `### Was du einmal einstellst

| Einstellung | Wo | Standard | Tipp |
|---|---|---|---|
| Sensoren: Ladung und Leistung | Einstellungen, *Batterien* | beim Hinzufügen gefunden | Die Leistung auf der Batterieseite (DC) |
| Datum der Inbetriebnahme | Einstellungen, *Batterien* | – | Alter und Garantie zählen ab diesem Tag |
| Modell und Version | Einstellungen, *Batterien*, *Macht Battery Capacity Pro selbst* | – | Bestimmt die Kapazität, die Reserve und die Garantie, die die App vorschlägt |
| Welche Telefone | Einstellungen, *Benachrichtigungen* | alle Telefone mit der Home-Assistant-App | Probiere es mit der Testbenachrichtigung aus |
| Mit dem EMS verbinden | Einstellungen, *System* | aus | Nur mit einer anderen SatScan-App |`,
      `### Wo du nachschaust

- **Übersicht** (oben): alle deine Batterien untereinander, mit dem Trend und den letzten Monaten.
- **Karte einer Batterie**: Nennwert, nutzbar und gemessen, und der nächste Schritt auf dem Weg zu einer Messung.
- **Diagramm**: wie es über die Monate läuft, mit der Linie des Herstellers.
- **Ladestandsanzeige** und **Zellen**: ob etwas Aufmerksamkeit braucht, und was du dann tust.
- **Bericht**: alles zusammen, für dich selbst oder zum Teilen.
- **Meine Installation prüfen** (in Einstellungen): ob alles richtig eingestellt ist.`,
    ],
    meer: "Die vollständige Anleitung", engels: "auf Englisch" },
};
// The parts of the manual at the end of the page: [file, in which languages it is there, its name]. A part that is not there in German: the English one.
const MC_GIDS_DELEN = [
  ["02-configuration", "nl en", ["Instellingen", "Settings", "Einstellungen"]], ["03-how-it-works", "nl en", ["Hoe het werkt", "How it works", "So funktioniert es"]],
  ["04-troubleshooting", "nl en de", ["Problemen oplossen", "Troubleshooting", "Probleme lösen"]], ["07-measuring-method", "nl en de", ["Hoe de app meet", "How the app measures", "Wie die App misst"]],
];
const mcGidsLinks = (lang) => MC_GIDS_DELEN.map(([f, er, naam]) => { const is = er.split(" ").includes(lang); return `[${mcKies(naam, lang)}](${MC_DOCS}/${f}${lang === "en" || !is ? "" : `.${lang}`}.md)${is ? "" : ` (${MC_GIDS[lang].engels})`}`; }).join(" · ");

// The three pages below the dashboard; base: the address of that dashboard
function mcGidsPaginas(base) {
  return ["en", "nl", "de"].map((lang) => {
    const G = MC_GIDS[lang], blok = (content) => ({ type: "markdown", content, grid_options: { columns: "full" } });
    const andere = ["en", "nl", "de"].filter((l) => l !== lang).map((l) => `[${MC_GIDS[l].taal}](${base}/${MC_GIDS[l].pad})`).join(" · ");
    const kop = `### <ha-icon icon="${MC_GIDS_ICOON}" style="--mdc-icon-size:22px;vertical-align:-5px;margin-right:4px"></ha-icon> ${G.kop}\n\n*${G.sub}*\n\n${andere}`;
    const rechts = G.rechts.map((t, i) => (i === G.rechts.length - 1 ? `${t}\n\n${G.meer}: ${mcGidsLinks(lang)}` : t));
    return { title: G.naam, path: G.pad, icon: MC_GIDS_ICOON, subview: true, back_path: `${base}/marstek`, type: "sections", max_columns: 2,
      sections: [{ type: "grid", cards: [kop, ...G.links].map(blok) }, { type: "grid", cards: rechts.map(blok) }] };
  });
}
// Where the page is: on the dashboard this card stands on (the strategy says so), else on the dashboard in the side bar. "" = nowhere: no button.
const MC_EIGEN_PAD = "marstek-capacity";
function mcGidsPad(hass, config) {
  const base = (config && config.gids) || (hass && hass.panels && hass.panels[MC_EIGEN_PAD] ? `/${MC_EIGEN_PAD}` : "");
  return base && `${base}/${MC_GIDS[mcLang(hass, config)].pad}`;
}
