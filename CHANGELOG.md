# Changelog

## v3.3.0 — 2027-01-01

After updating: restart Home Assistant and refresh the page once (Ctrl+F5).

- **More to share, for EMS Command Pro.** EMS Command Pro shows your apps together in one overview. With "Connect to EMS" on, it can now also show the exact percentage of new, whether the battery is still within its warranty, the last ten full discharges, the open messages, the outcome of "Check my installation" and the figures of the report. The names of your sensors and phones are not shared.
- **Shared only when there is news.** A shared value is updated when something changes, and otherwise once every 12 hours. Before, that was at least once an hour.
- **Which report do I need?** The Guide button now explains which report is for yourself, which one you can share and which one is for the manufacturer.
- **Button row on a phone.** The line next to the EMS switch is gone and the date is at the bottom.
- **Report.** A measurement that cannot be right is now marked that way, and no longer counts in the trend arrow.
- **Log.** A warning from Home Assistant about an old way of looking up devices is gone.
- The measurement itself, the domain, the sensor names and the stored measurements have not changed.

## v3.2.0 — 2026-12-25

After updating: restart Home Assistant and refresh the page once (Ctrl+F5).

- **Standing still no longer counts.** At 25 W or less the battery counts as standing still. That energy no longer counts, and neither does the charge that is lost in that time. Before, a battery that stood still for days could show far too much capacity. So new measurements can come out lower than before.
- **Old measurements that were too high.** A measurement from before this version no longer counts when it took longer than 24 hours and came out above 110 %. It is kept and stays in the report, with the reason.
- **Back-up beforehand.** Before the first start with this version, the app makes a back-up of every battery by itself.
- **Settings in four tiles.** Batteries, Notifications, System and Experiments, with a search field. Your own settings stay.
- **Check my installation.** Shows per part what is in order and where to fix something.
- **Guide button.** A page in the app about the measurement, the colours and common situations.
- **An (i) with explanation** at the overview, every battery card, the windows and the settings.
- **Choosing another model.** The app shows the old and new capacity, reserve and warranty, and asks whether to take them over.
- **Notifications.** Choose which phones get a message and which types of notifications, and send a test message. Everything is on by default.
- **Report something.** A bug, a wish or a new device, with anonymous details. You read them first and send it yourself.
- **New screens.** The app's own dark blue with a dark theme. Prefer your own colours? Switch on "Follow the colours of Home Assistant".
- **Another name.** "SOC drift" is now called "Charge level meter".
- **Cell temperature is an experiment with its own switch.** Off for a new installation; if you already used it, it stays on.
- **Colour of a month above 100 %.** Once the value was confirmed, that month stays green, even when the current value changes.
- **Battery cards next to each other** always have the same height.
- **Phone and tablet.** Back and the cross stay in view in every window.
- **Other brands.** For every brand, texts name the manufacturer of your own battery.
- The domain, the sensor names and the stored measurements have not changed.

## v3.1.0 — 2026-12-20

After updating: restart Home Assistant and refresh the page (Ctrl+F5, or reset the frontend cache in the app).

- **Battery database updated.** New brands and models: Hoymiles joins Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron, Fox ESS and Marstek; AECC and HomeWizard are in the database too, but they can only be measured on the AC side, so they are not offered. A profile now says per connection what can be measured (`meetbaar`: battery side, AC side only, nothing, or not known yet) and which sensor holds the cell or battery temperature. The built-in copy is used until the public list has a newer set of the same schema.
- **AC measurement removed.** The experiment that measured a whole cycle on the AC side is gone from the app, the card, the texts and the manual. The sensor `ac_cycle` is removed from the entity registry when the monitor starts; stored AC data is ignored. The DC measurement, the calculation rules, the trend, the entity ids and the sensor names are unchanged.
- **Only batteries that can be measured on the battery side (DC).** The list of found batteries and **Another brand** offer only batteries that the database says can be measured on the battery side. A battery that is only measurable on the AC side is not offered; if the database does not know yet, the add form asks you. Batteries that are measured already do not change.
- **Link with Batterijplan Pro, through the EMS.** Only when **Connect to EMS** is on (off = nothing changes): the shared capacity and cycles now say which device and battery profile they belong to; the battery profile and the cell temperature that Batterijplan Pro shares are read when you add a battery and when you measure, and the card says "via EMS" where a value comes from there. A battery without a device is not linked. The explanation behind the status dot also lists what is read and in which state.
- **One report for the whole app.** The button **Report** in the button row opens a window (made the moment you open it, nothing stored, administrators only) and **Open report** gives one report: the status of the whole app on top (*Everything works.* or what is wrong), then a block per battery with summary, capacity per month, measurements, SOC, cells, settings and runtime. From two batteries every block can be folded. Tables run newest first with the trend right after the label. It is no back-up.
- **The name of the brand in the report for the manufacturer.** On the card of a battery the third report is called *For Marstek*, *For Zendure* and so on, with the name from the database; only an unknown brand says *For the manufacturer*. The title, the status word and the file name of that report carry the name too. The message "capacity below the red line", on your phone and under Repairs, names the Marstek app only for Marstek; for another brand it gives the warranty text of that model or brand, and an unknown brand gets a general text.
- **Discord only in the button row.** The Feedback window has two choices: a new device and a problem or wish. The Discord button in the row stays.
- **Temperature over a period.** With the Venus E v1/v2 the highest and lowest cell temperature are usually the same (a limit of the firmware), so a measurement says little about the swing. The monitor now keeps the temperature it uses (the highest cell value, from the EMS or from your own sensor) for 24 hours and per calendar day, and stores it, so a restart does not empty it. In the settings, tab Experiment, next to *Now* it says for example *Now 12 °C · via EMS · last 24 hours: lowest 9 °C, highest 17 °C* (*not enough data yet* when there is less than half a day). The report of the app has per battery a table *Cell temperature per day* (lowest and highest, newest first, the last 14 days). Batteries whose highest and lowest cell really differ keep the rules for both. The explanation of the experiment names the firmware limit of the Venus E v1/v2. The DC measurement, the calculation rules, the trend, the entity ids and the sensor names are unchanged.
- A report made without an installation date shows a dash instead of "None".

## v3.0.1 — 2026-12-14

After updating: restart Home Assistant and refresh the page (Ctrl+F5, or reset the frontend cache in the app).

Repair version after the first tests on a real installation.

- **The Choose window of the AC measurement works.** Under Settings → Experiment → AC measurement, the windows for the AC power sensor and the two AC counters said "Nothing found" at once, also when empty and while typing, so you could not choose yourself. The list was filtered on units, and these three had none. They now list power sensors (W, kW) and energy counters (Wh, kWh, MWh). The windows for the charge level, the power and the cell voltage and temperature were checked: they were fine.
- **The AC discharge counter is found too.** When the monitor did not know a discharge counter yet (a battery added without one), the AC measurement did not suggest "energy out", also when the sensor was there. It now looks for it by name, as it already did for "energy in" (for example `…total_discharging_energy`). A counter the monitor already knows still goes first.
- **The (i) text of the AC measurement** showed `\n\n` instead of a blank line, in Dutch, English and German. All other texts were checked for the same mistake.
- **Report window for another brand.** The choice "For Marstek" is now "For the manufacturer" (nl: "Voor de fabrikant", de: "Für den Hersteller") for a battery of another brand, and the status word in its report is "Report to the manufacturer" instead of "Report to Marstek". Marstek stays as it was.
- **Red line of another brand.** A battery of another brand that still has the standard red limit (75 %) now has its red line at the end percentage of its own manufacturer (for example 80 % for the Anker SOLIX Solarbank Max AC), in the chart, the colours and the settings. A value you set yourself stays. Marstek stays at 75 %.
- **Label in the settings.** "Red threshold (report to Marstek)" is "Red threshold (report to the manufacturer)" for a battery of another brand.
- **Report window of another brand, also in the demo.** The choice "For Marstek" is "For the manufacturer" for a battery of another brand. In the demo the card did not know the brand of the demo batteries (only the app passed it), so the demo board still showed "For Marstek"; the demo now hands the brand over in the battery itself.
- **A logical order in every Choose window** (charge level, power, cell voltage and temperature, AC power and the AC counters). The sensor that fits best is at the top: first the sensors of the same Home Assistant device as the battery that also fit the field (unit, device class and name, Wh counters too), then the other sensors of that device, then fitting sensors of other devices, then the rest. The current choice is marked with a tick. Searching still works over everything. This is the same for every brand; without a device only the last three groups count.

## v3.0.0 — 2026-12-14

After updating: restart Home Assistant and refresh the page (Ctrl+F5, or reset the frontend cache in the app).

- **New name: Battery Capacity Pro.** The monitor is now called Battery Capacity Pro, and the item in the sidebar *BattCap Pro*. The links go to the new repository (`satscan1/battery-capacity-pro`). Nothing else changes: the integration name `marstek_capacity_monitor`, all sensors and entity ids, the settings, the measurements and the back-ups are the same, and so are the calculations and the trend. The package for HACS keeps its name `marstek_capacity_monitor.zip`.
- **Support.** Questions and problems: [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues) or [Discord](https://discord.gg/eASY4eu7rF).
- **Other brands, by battery profiles.** The monitor has a built-in set of battery profiles (merk, model, version, the sensors, capacity, reserve and warranty). Five minutes after the start and then every 24 hours it asks the profiles repository whether there is a newer set; a set is used only when all of it is correct, and only for batteries that are added later: a battery that is already measured never changes by itself. Add battery has a choice "Another brand" with a list of brand, model and version, and found batteries of other brands are listed too (and counted by the blue dot). When the profile does not say whether the power sensor measures the battery side (DC) or the AC side, you are asked, with an explanation. The warranty text comes per brand (a model may have its own). Marstek works exactly as before. Nothing about you is sent.
- **One button "Feedback" in the button row** (administrators; "Melden" in Dutch and German), with three choices: a new device (the profiles repository), a problem or a wish (GitHub Issues) and Discord. The Report window has the issues page and Discord as options too. They only open a page in a new tab; nothing is sent.
- **A Discord button in the button row**, next to Feedback, for everyone (also in the demo), and the Report window shows the issues page and Discord from its first step. In the demo the Feedback window opens too: it only holds links to public pages.
- **The dashboard says what is wrong.** A battery whose monitor does not run (sensors unavailable) or is not loaded says so on its card and where to look (Settings → Devices & services), instead of "collecting data".
- **Back-ups are never overwritten.** A second back-up in the same minute gets a number (`-2`, `-3`). Existing back-ups and their names stay as they are.
- **More brands (from the profiles).** Sessy, Huawei LUNA2000, Sungrow SBR, Sigenergy SigenStor, Victron GX with Pylontech US5000 and Fox ESS EP5, next to the Zendure SolarFlow 2400 AC and the Anker SOLIX Solarbank Max AC. The numbers come from the data sheets of the manufacturers; what the profile does not know (for example the percentage left after the cycles) you fill in when you add the battery.
- **Frozen values.** A number that a source of the manufacturer confirms is frozen in the profile, with the source and the date. Reports of users cannot change it; only a newer source of the manufacturer can, with a line in the changelog of the set. The monitor refuses a new set of profiles that breaks this rule.
- **Share profile.** If you had to fill in numbers yourself when you added a battery, its settings have a part **Share profile**. It shows what would be shared (brand, model, the integration, the ends of the sensor names and the numbers) and opens the form of the profiles repository with that filled in. You send it yourself; nothing goes automatically. We build a shared database of brands and models together, so that other users can measure their battery straight away with the right data.
- **Two power sensors.** A battery that has one sensor for charging and one for discharging power (both positive), such as the Zendure SolarFlow and the Anker SOLIX Solarbank, is measured on the DC side: the integration calculates the net power from the two (a sensor "Battery power (DC, calculated)"). Add battery has these two models under *Another brand* (the numbers come from the data sheets).
- **What a profile does not know, you fill in.** If a profile has no value for the reserve, the warranty or the capacity left after the cycles, the form asks for it. No value of another battery is filled in for you.
- **AC measurement of a whole cycle (experiment).** Under Settings → Experiment a battery can switch on a moment measurement on the AC side: the energy in from empty to full, the energy out from full to empty, and the efficiency of that cycle, in one line on the battery card. Empty and full are the same limits as the DC measurement. The sources are the AC counters (they count) or the AC power (added up; it is the check when both are there: more than 10 % apart shows no value). Off by default; it does not count for the warranty, the colours or the report, and the DC measurement does not change. Only the last cycle is kept.
- **Ignore a battery that is found.** The list behind the **(i)** of **Add battery** now has a button **Ignore** next to every battery. An ignored battery no longer counts for the blue dot and is no longer in that list. The add form of Home Assistant still shows it. Under **Settings** (the gear of a battery) the part **Ignored batteries** puts it back with **Put back**. Only administrators can do this.

## v2.0.1 — 2026-12-01

After updating: restart Home Assistant and refresh the page (Ctrl+F5, or reset the frontend cache in the app).

- **A status dot instead of the EMS tile.** The tile with the line "EMS coupling" and its (i) are gone. The switch **Connect to EMS** in the button row keeps its place; the dot next to it gives the status. Hold the mouse over the switch, or tap the dot on a phone or tablet, to read what the colour means, what is shared, which apps are found and which value has a problem. If you added the card *Marstek capacity (connect to EMS)* to a dashboard of your own, it now shows nothing: delete it there.
- **The question on the dashboard went with the tile.** The monitor still asks once under Settings → Repairs.
- **Colours of the dot.** Green: every shared value is fine and at least one other SatScan app is found (HESC or Batterijplan Pro). Orange: a shared value is blocked, missing or gives an error, or no other SatScan app is found. Red: nothing is shared due to errors. Grey: off. A coordinating app does not count, and the card no longer reads whether it is there.
- **Repairs question "Shall I connect to the EMS?".** The explanation moved into the step of the question, which fixes the hassfest check of the translation files.

## v2.0.0 — 2026-11-30

**EMS connection, a button row and Add battery.** The name of the integration is unchanged, and so are your sensors, cards, dashboards and stored measurements. After updating: restart Home Assistant and refresh the page (Ctrl+F5, or reset the frontend cache in the app).

- **EMS connection, off by default.** The switch **Connect to EMS** (also under Configure → EMS connection) is one setting for all batteries. On: the monitor shares the capacity and the cycles of every battery with other apps — the measured capacity when the latest measurement is at most 7 days old, otherwise the usable capacity from the settings (marked as such), updated at least once an hour. It adds two sensors per battery, each with a health sensor; the demo battery is never shared. Off: no extra sensors, nothing read from other apps, everything as before. When another app that shares data is found, the monitor asks once under Repairs. If you use no other apps of this kind, leave it off. See the guide.
- **Status line.** A tile with the line "EMS coupling": grey (off), green (all fine), orange (on, something does not work or the coordination is missing) or red (on, nothing shared). The (i) shows every shared value per battery. Turning the connection off on the dashboard asks for a yes first.
- **Button row** at the top of the dashboard (card `custom:marstek-capacity-buttons-card`): the switch, Report and Settings with a choice of battery, Experiment (administrators), "New version" when the page runs an older card, and the date and code of the card.
- **Add battery** in the button row, for administrators: opens the form of Home Assistant. A blue dot shows that a battery is found that is not measured yet; the (i) names its sensors. Copies (template sensors, or a second pair of a measured battery) do not count for the dot.
- **Last full charge** is now shown before **last full discharge**.
- **A rejected discharge is shown.** When a full discharge after the last counted one was not counted, the card says so with the reason (Home Assistant restarted, no power value received, or measurement interrupted).
- **Above new stays green.** A confirmed value above 100 % is no longer marked "not confirmed yet" after one or two deviating measurements; it lapses after three in a row.
- **Reset measurements** is for administrators only, and a full back-up (`before-reset`) is written first, also when starting over with other sensors. When the back-up cannot be written, nothing is cleared.
- **Restore** checks the file first and saves only after a successful recalculation; a damaged file is refused and the stored data stays as it was.
- **Demo mode** for the button row and the tile (`demo: true`), for demo dashboards and screenshots: made-up batteries, nothing is read from or sent to Home Assistant.

## v1.1.0 — 2026-11-06

**Up to 9 batteries, and the Marstek B2500 (test).** Everything since v1.0.0 in one version; the test versions 1.0.1 to 1.1.0-dev2 below show each step.

- **Up to 9 batteries** instead of 6: Marstek couples up to 9 (3 per phase). The dashboard puts batteries 7 to 9 in rows of three under the overview; the overview lists all 9. Ready-made dashboards for 7, 8 and 9 batteries (EN/NL/DE). Thanks to Hammer-NL for the request (#17).
- **Marstek B2500 V2 (test).** Measured with battery voltage × battery current of the main unit (the MQTT integration of the B2500, with *Enable Extra Battery Data* on). The monitor checks the sensors when adding, refuses a wrong sensor and gives a message under Repairs when the values stop. Only a real DC measurement counts. Thanks to ZakOyten for testing (#16).
- **From 1.0.1 and 1.0.2:** back in the sidebar after an update, choose the model under the gear ⚙, details of every ⚠ month below the table, *Days charged to 100 %*.

## v1.1.0-dev2 — 2026-11-04 (test version)

**B2500: plug and play.** The monitor now checks the B2500 itself and says what is missing, instead of staying silent. Thanks to ZakOyten for testing (#16).

- **Check when adding.** The B2500 step looks on the device for *Host Battery Voltage* and *Host Battery Current*. Not there: it says to turn on **Enable Extra Battery Data** in the MQTT integration of the B2500 (off by default). Disabled in Home Assistant: it names them. No value yet: it names them and waits; the battery is only added once both give a number.
- **Wrong sensor refused.** An extra pack, a solar input or output, a cell, or a sensor that is not in V or A cannot be chosen.
- **Message under Repairs.** When the voltage or current gives no number for 15 minutes, a message under **Settings → Repairs** names the sensor and what to do. It disappears by itself when the values are back.
- **In the report.** The full report (back-up) shows the two B2500 sensors and their value at that moment.
- **Fix:** a device name with *PV* in it (for example "Batterie PV Balkon") made the scan skip the B2500 sensors.
- **Only DC.** The B2500 is measured only with voltage × current of the battery itself. Estimates from solar input minus output or from daily counters are deliberately not used.

## v1.1.0-dev1 — 2026-11-02 (test version)

- **Marstek B2500 (test).** The B2500 V2 can be added: it has no battery power sensor, so the monitor calculates the DC power from the battery voltage × battery current of the main unit (the MQTT integration of the B2500, local MQTT) and finds both sensors itself. Factory data: 2.24 kWh, 6,000 cycles to 80 %, 10 years (depth of discharge 90 % assumed; change it under the gear ⚙). The card shows a small *test* tag: support is new and not tried on a real B2500 yet. A measurement looks wrong? Please open an issue.
- **B2500 V1** is in the list, but cannot be measured yet: it does not report the battery voltage and current. Choosing it says so.
## v1.0.2 — 2026-10-31

**Repair release.** No change to how the monitor measures.

- **Back in the sidebar.** The download of v1.0.1 was packed one folder too deep, so Home Assistant did not find the monitor and *BattCap Pro* disappeared from the sidebar. Your measurements were not lost. Update to 1.0.2 and restart Home Assistant. Thanks to dannyro for the report.
- **Model in the settings window.** Batteries added before the monitor asked for the model showed an empty model in the report. Under the gear ⚙ on the card, section Battery, you can now choose the model. It only changes the name and the advice (such as UPS mode); your factory data and measurements stay as they are. The report says where to set it when it is empty, and shows *Other model* instead of a dash.
- **Clearer name for a counter.** *Days completely full* is now *Days charged to 100 %*: such a day calibrates the SOC meter, it is not a capacity measurement. The SOC window says so under the table. Thanks to 3DWim for the question.
- Guide (EN/NL/DE): two new rows in *Troubleshooting*.

## v1.0.1 — 2026-10-31

- **Details below the table.** In the SOC and Cells windows the details of every ⚠ month are always shown below the table. Before they only appeared when you pointed at a box with the mouse, so never on a phone or in the app. "Cell" in the explanation meant a box of the table, not a battery cell. Thanks to 3DWim.

## v1.0.0 — 2026-10-30

**One layout. Every project. Facts, only facts matter.** Everything since v0.5.2 in one version. The test versions v0.5.5-dev1 to rc5 below show each step.

**Settings on the card.**

- The gear ⚙ on a battery card opens an own settings window: tabs **Standard** and **Experiment**, columns by subject (sensors · battery · messages and data), own fields (−/+, sliders, switches, choice buttons) and an ⓘ with the explanation for every setting. Only for an administrator; the settings screen of Home Assistant stays as a fallback.
- **Sensors, plug and play:** your state of charge and power sensor with their value of now; choose another pair from what Home Assistant has, or search yourself. Your measurements stay with the battery; **Start measuring over** clears them.
- **Make a back-up** and **restore a back-up** in the window. **Clear measurements** asks twice, in red, and offers a back-up first.

**Facts, only facts matter.**

- Above 100 % stays *provisional* and a sudden drop stays *not confirmed yet*, until 5 measurements in a row show the same. *Provisional x/5* counts only measurements above 100 % that lie within 3 points of each other; the ⓘ shows how far apart the last 5 are. A small line shows the change since monitoring began.
- **Chart fills sooner:** the first half year shows a point per 2 weeks (open dot below 3 measurements), after that per month.
- **Red only when it is sure:** after 5 full discharges in a row at or below 75 %, one message under Repairs and on the phone, with the Marstek report to attach.
- A measurement above **130 %** of new cannot be right and never counts: status *Check the power sensor*, with what to check.

**Report, back-up and sharing.**

- Button **Report** on the card: full, anonymous to share, or for Marstek (English). Share your anonymous report on GitHub via the issue form **Share data (anonymous)**, so batteries can be compared.
- One versioned data format: a newer monitor always reads an older back-up.

**Smooth updates and installs.**

- After an update the card offers one tap to load the new card; before the restart it says to restart Home Assistant.
- Right after adding the first battery the monitor says to refresh the page once (no more *Timeout waiting for strategy element*).
- Removing a battery also removes its messages under Repairs.
- The card says when a full discharge has been reached and that the measurement is saved as soon as the battery charges again.

**Demo of every situation** (action `marstek_capacity_monitor.demo`) and a guide in English, Dutch and German, with the new page *How the monitor measures*.

Thanks to everyone on the Home Assistant forum who tested and reported, among them dannyro, amvolleb, 3DWim, DeBeginner and Driek.

## v0.5.5-rc5 — release candidate (not released, became v1.0.0)

**Settings window, polished.**

- Three columns on a wide screen, grouped by subject: **sensors** (state of charge and power, sign of the power sensor, cell voltage) · **battery** (factory data, warranty, limits) · **messages and data**. Two columns on a medium screen, one on a phone.
- **Make a back-up right in the window:** one file with all measurements of the battery, downloaded to your device and also kept in Home Assistant (folder `marstek_capacity_monitor/backup`). A report (button Report on the card) stays something else: for reading and sharing.
- **Restore a back-up right in the window:** press **Run** and choose the back-up file, pick **Merge** or **Replace**, then **Restore**. A full back-up of the current data is always made first. No more detour through the settings screen of Home Assistant.
- Every sensor button now says **Choose**.
- **Clear measurements** asks twice, in red: what will be cleared, whether you made a back-up (with a button to make one), a switch *I know all measurements will be gone*, and only then **Yes, clear everything**.
- **Margin below spec** goes from 0 to 25 % (was 50 %), also in the settings screen of Home Assistant.
- Tab Experiment: "Experiments that are not finished yet."
- Card: once a full discharge has gone down to 15 % or lower, it says **Full discharge reached** and that the measurement is saved as soon as the battery charges again.
- Card: right after an update, before Home Assistant has been restarted, the card no longer gives the advice about the app cache. It now says: **New version installed, restart Home Assistant to finish it.** The cache advice stays for a page that really runs an old card.

## v0.5.5-rc4 — release candidate (pre-release)

**Just installed? Refresh once.**

- Right after adding the first battery, *BattCap Pro* is already in the sidebar, but a page that was open before does not have the card yet. Opening it gave *Timeout waiting for strategy element*, and the Home Assistant app kept that page. Now the window after adding the battery says to refresh the page once, and a notification says the same (it goes away when clicked away or at the next restart). No file to add yourself. Thanks to DeBeginner and Driek.
- Guide (EN/NL/DE): new row under Troubleshooting for this message.

## v0.5.5-rc3 — release candidate (pre-release)

**Settings in an own window, behind the gear on the card.**

- The gear ⚙ on a battery card now opens an own settings window instead of the general forms of Home Assistant. Two tabs: **Standard** and **Experiment**. Own fields: −/+ for numbers (tap the number to type it), sliders for the limits, switches, choice buttons, and an ⓘ with the explanation per setting.
- **Sensors**: the state of charge and power sensor with their value now, name and entity id. **Change** shows the pairs Home Assistant has, with their value of this moment, or search yourself by name or entity id. Same checks as before (not twice the same sensor, a warning for an AC-side sensor). **Start measuring over** clears the old measurements; without it they stay.
- All other settings are in the same window: factory data and warranty, red limit and margin, messages, menu item, sensitivities, sign of the power sensor, cell voltage sensors. **Save** stores the changes at once, with the same checks as the form.
- **Experiment**: cell temperature sensors, and a place for trials that are not finished yet (a weak cell, later). Off by default.
- **Clear measurements** in the window itself (asks once more). Restoring a back-up still goes through the settings screen of Home Assistant; the window has a button for it. That screen (Configure) also stays available, as a fallback.
- Only for an administrator; anyone else still goes to the screen of Home Assistant.
- Two columns on a wide screen, one below the other on a phone. Sensor values are rounded as Home Assistant shows them. Cycles step per 1000, the warranty per whole year.
- Back (Esc, the back button, the back gesture on a phone) goes one step back: first an open list or explanation, then the window. It never leaves the dashboard.
- Messages under Repairs and the guide now point to the gear on the card.
- Fix: removing a battery also removes its messages under **Settings → Repairs**, and the made-up sensors of the demo battery.

## v0.5.5-rc2 — release candidate (pre-release)

**Change sensors without starting over.**

- New under **Configure → Change sensors**: pick another state of charge or power sensor for a battery. The scan proposes the pairs it finds, each with its value now (a power sensor that is not at about 0 W while the battery is idle is usually the wrong one); or choose them yourself, with the same checks as when adding a battery (not twice the same sensor, a warning for an AC-side sensor).
- The measurements stay with the battery. A discharge in progress and the automatic plus/minus detection start again, as they belonged to the old sensor. **Start measuring again** deletes the old measurements, for when they were made with a wrong sensor.
- Fix: the messages *Check the power sensor* and *impossible power value*, and the guide, sent you to Configure to choose another sensor, but that choice was not there. They now point to **Configure → Change sensors**. Thanks to dannyro for spotting it.

## v0.5.5-rc1 — release candidate (pre-release)

**Facts, only facts matter.** Everything since v0.5.2 in one version: v0.5.5-dev1 and dev2 below, plus:

**A measurement that cannot be right does not count.**

- Above **130 %** of new, more energy was counted than fits in the battery. That is not the SOC meter (it explains at most about 120 %) but the power sensor: stuck on its last value instead of falling back to 0 W, the wrong sensor, or the wrong scaling factor. A user saw 1,300 % with status *Good*.
- Such a measurement is kept in the history but never counts: not in the measured value, the monthly trend, red or *provisional*. Between 100 and 130 % everything stays as it was (*provisional*).
- When the newest full discharge is one of these, the status is **Check the power sensor** (orange), the card shows *check sensor* with an explanation behind ⓘ, the overview shows ⚠, and a message appears under **Settings → Repairs** with what to check. It disappears by itself at the first credible full discharge.
- The numbers in that message are whole numbers without separators (*1301 %*, *60 kWh*), so they read right in every language, whatever the system language of Home Assistant.
- New attributes on `sensor.marstek_<id>_capacity_pct`: `impossible_count`, `impossible_last_pct`, `impossible_limit_pct`. History entries have `impossible`.
- Demo: new situation *Check the power sensor*.

**After an update: tap to load the new card.**

- The Home Assistant app on a phone keeps a page open for days and, after a restart, only reconnects: the old card keeps running, sometimes with an error. The card now compares its own version with the one installed (new attribute `version` on `sensor.marstek_<id>_monitor_status`). When they differ, a blue bar appears: *New version of the monitor installed — tap here to load the new card*.
- Still the old card after that tap? An orange bar explains the app's own button: Settings → Companion app → Troubleshooting → Reset frontend cache.
- No automatic reload: the page never jumps by itself. Works from this version on; a card from before 0.5.5 cannot show the bar yet.

**Guide.** Troubleshooting (EN/NL/DE): new rows for *far above 100 %* and for the refresh bar.

## v0.5.5-dev2 — test version (pre-release)

**Facts, only facts matter.** The monitor no longer jumps to conclusions on one odd measurement: above 100 %, a sudden drop and red each wait for 5 measurements in a row.

**Red is reported, once it is sure.**

- After 5 full discharges in a row at or below 75 %, one message under **Settings → Repairs** (red) and on the phone: measured value, how many in a row, and the hint to download the Marstek report and attach it in the Marstek app. One odd measurement never gives this message. It disappears by itself when the capacity is above 75 % again; *Ignore* dismisses it for this series.
- New attributes on `sensor.marstek_<id>_capacity_pct`: `red_count`, `red_confirmed`, `red_since`.

**Small things.**

- The report has **← Back to Home Assistant** when opened from Home Assistant (on a phone the report replaces the app view). A downloaded or shared copy has no such button.
- *Let op* and advice are coloured icons on the card and in the overview: an orange triangle and a red wrench, instead of grey emoji that hardly stood out.
- The anonymous report shows what you share in two blocks: green *This is in the file*, grey *This is not in it* (no names, sensor names, address or town).
- After *Reset measurements* the card starts from the state of charge the battery shows now, instead of *now – %* until it moves.
- Demo: new situation *Report to Marstek, confirmed* (red + message).

## v0.5.5-dev1 — test version (not released)

**How sure is the latest value?**

- **Above 100 %:** grey with *provisional 3/5* until 5 measurements in a row are above 100 % and no more than 3 points apart; then green with *above new* (new cells often deliver more than the rating plate, and the plate assumes 51.2 V while the battery works around 52–53 V). The real value is always shown, never cut off at 100 %.
- **Suddenly lower:** a drop of more than 5 points against the 3 measurements before it, that also moves the value shown, is grey with *not confirmed yet* and status *Not confirmed yet* instead of orange or red. Real wear is slow; such a jump is nearly always the battery's SOC meter shifting for a while. After 5 low measurements in a row it counts as real; when it recovers the note goes away. No Repairs or phone message for this.
- **Since monitoring began:** a small line in the Measured box, e.g. *−1.2 % since monitoring began*, against the middle of the first 3 measurements of this monitor (not against new). Appears after 3 full discharges.
- New attributes on `sensor.marstek_<id>_capacity_pct`: `display_state`, `baseline_pct`, `since_start_pct`, `confirm_count`, `confirm_needed`, `drop_ref_pct`.

**Report, back-up and restore.**

- New button **Report** on the battery card: *Full back-up*, *Anonymous to share* or *For Marstek* (in English). The report opens in a new tab, in the same style as the HESC report, behind the login of Home Assistant (a short-lived signed link; nothing in the public `www` folder). **Download report** saves it as one HTML file with the data embedded: what you see is what you share.
- **Restore:** Configure → *Restore back-up* (report or JSON file; merge or replace). A full back-up of the current data is written first to `/config/marstek_capacity_monitor/backup/`.
- One versioned format (`schema`), so a newer monitor always reads an older back-up. When a future version changes how data is stored, a back-up is written automatically before converting.
- **Download diagnostics** (Settings → Devices & services → the monitor → ⋮) now works, with the battery name left out.
- New issue form **Share data** on GitHub, for the anonymous report.

**Demo of every situation.**

- Action `marstek_capacity_monitor.demo` with a situation (normal, above 100 %, sudden drop, below spec, red, check the model, SOC drift, cell calibration, …). It adds a battery *Demo* once and fills it with made-up data; the card, Repairs and phone messages react as for a real battery. Your own batteries are untouched; remove *Demo* like any other battery.

**Guide.**

- New page *07 – How the monitor measures* (EN/NL/DE): why only full discharges count, why measuring while the battery charges in between is not reliable, why a battery can come out above 100 %.
- Troubleshooting (EN/NL/DE): rows rewritten or added for above 100 %, suddenly lower, since monitoring began, measuring in between, report and back-up; the battery scan row mentions German and Dutch names.

## v0.5.2 — 2026-10-25

**Lost in translation... fixed!**

- The search for batteries now also knows German and Dutch names. In a German Home Assistant the sensors are called *SoC Batterie* and *Batterieleistung*, in Dutch *Laadtoestand* and *Batterijvermogen*; until now only English names such as *battery power* were found. Thanks to the simon42 community for the report.
- Phones and tablets with the Home Assistant app are no longer offered as a battery (the app reports a battery level and a battery power too).

**Impossible power values are ignored.**

- A power sensor that reports more than 25 kW is ignored: no home battery charges or discharges that fast. Usually the unit is wrong (kW while the value is in W) or a self-made sensor multiplies mA or mV. Before, such a sensor made the full cycles jump by hundreds in a day.
- A message under **Settings → Repairs** says which sensor, which value, and what to check. It goes away by itself after 24 hours without such values. Already counted too much? *Reset measurements* starts the count again.

## v0.5.1 — 2026-10-24

**BattCap Pro in the sidebar by itself.**

- After adding the first battery, **BattCap Pro** appears in the sidebar, with all your batteries arranged for you (1 to 6). Nothing to set up. It is read-only; for your own layout, make a dashboard from *Marstek battery capacity* under Add dashboard as before.
- Off under **Configure → Menu item in the sidebar**. Off for one battery = no menu item. An existing dashboard of your own at `/marstek-capacity` is left alone.
- The one-click dashboard with `lang: nl` (or `de`, `en`) now also gives that language to the cards, not only to the title.

**Above 100 %: explained instead of a surprise.**

- A measured value above 100 % now reads *provisional* on the card (after 3 measurements: *check*), with the explanation when you point at it. Higher than new is hardly possible; it usually comes from the battery's SOC meter standing still at the top or bottom while energy keeps flowing.
- The monitor now sees that itself: if the first or last 3 SOC points of a discharge cost 2× (or more) the energy per point of the middle (30–80 %), the measurement is shown as an open dot (○ less reliable) with the reason when you point at it. Applies to new measurements.
- Troubleshooting (EN/NL/DE): the row *Percentage above 100 %* is rewritten. The old advice (adjust the internal reserve) was wrong: the reserve only changes the kWh, not the percentage.

- Easier to find: tap or click *provisional ⓘ* (or *check the model ⓘ*) on the card and a small window explains it, also on a phone. A value above 100 % is shown in grey instead of green: not certain yet. The overview has an ⓘ after such a value.

**Venus C.**

- New model: **Venus C** (2.56 kWh, 90 %, more than 6,000 cycles; 80 % after 6,000 assumed, as for the Venus E). Same Modbus registers as the Venus E v1/v2. Picked by itself when its name says Venus C.
- A Venus C can report the same model code as a Venus E v1/v2 (HMG). The model step now says: Venus C? Pick Venus C, also when Venus E v1 / v2 is already selected.
- Safety net: a measurement of about half (40–60 %) is no longer red *report to Marstek* but orange **Check the model**, with a message under Settings → Repairs on how to change it. A Venus C set up as a Venus E measures about 50 %.
- Supported batteries (EN/NL) and Troubleshooting (EN/NL/DE) updated.

**Dashboard in Firefox and on Android.**

- Fix: *Timeout waiting for strategy element ll-strategy-dashboard-marstek-capacity to be registered* in Firefox and in Chrome or Brave on Android (#5). The card file was ready before Home Assistant itself and registered its cards and dashboard in a place Home Assistant no longer looks once it starts. The card now waits until Home Assistant has started.

**Guides and smaller things.**

- Installation (EN/NL/DE): the sidebar item, how to turn it off and how to bring a hidden item back. Venus C in the model lists (README, Installation, Configuration).
- Troubleshooting (EN/NL/DE): no measurement while the battery often runs far down (charging back 3 points ends the swing; thanks to @brauwers1981 for the tip in #1), sidebar item missing, nothing under Resources is correct, and the timeout error in Firefox/Android.
- The card texts about the colours now use your own settings (tolerance and red limit) instead of the fixed 5 points and 75 %.
- Supported batteries: the 88 % tip only changes the kWh, not the percentage.
- New screenshot of the standard cards.
- Gear on the card: the back arrow on the settings page now takes you back to the dashboard you came from, instead of the integrations overview.
- Supported batteries: a Venus C that stops around 11 % gets a reserve of 0.28 kWh (thanks to Flori on simon42).
- README (EN/NL/DE): a *Support this project* section. Find the tool useful? A ⭐ on GitHub helps others find it, and there is a Ko-fi button.

## v0.5.0 — 2026-10-22

**SOC drift and cell calibration: the monitor sees when the SOC meter drifts or the cells get out of balance, and tells you what to do. Plus three new models.**

SOC drift
- New: `sensor.marstek_<id>_soc_health` — `ok` / `letop` (attention) / `advies` (advice). The monitor compares every step of the state of charge with the DC energy that went in or out. A jump the energy does not explain, extra charging while it says 99 %, hanging at 100 % while discharging, or 14 days never completely full: that is an occurrence (5 % or more). Gaps in the data, restarts, a brief 0 % and jumps on two batteries at the same time (the connection) do not count; neither does a battery that is full almost every day.
- Only for a pattern, within **45 days**: 1× is only recorded, 2× is **attention** (discharge once to the discharge limit and charge to full in one go), 3× is **SOC drift detected** (do that twice). The monitor sees when you have done it and the message disappears; also after 45 quiet days.

Cell calibration (with cell voltage sensors)
- New: `sensor.marstek_<id>_cell_health`. Normal is what your own battery did in its first 3 months; an occurrence is a cell spread of 2× that. 2 in a row is **attention** (keep it full for about 4 hours), 3 in 45 days is **cell calibration advised** (8 hours in UPS mode, or in charge mode without UPS mode; if it stays high, report it via the Marstek app). The monitor sees how long the battery stood full and at rest.

Messages
- **Sensitivity** per battery under Configure, separately for SOC drift and cell calibration: Off, Relaxed (8 % / 3×), Normal (5 % / 2×, default) or Strict (3 % / 1.5×).
- **Attention** and advice as a message on your phone (Home Assistant app) and under Settings → Repairs, in English, Dutch or German. On by default; per battery under **Configure → Notifications**.
- **Dismiss** once — on the card, in the phone message, or *Ignore* under Repairs — and it is gone everywhere until a new series. Also as the action `marstek_capacity_monitor.dismiss_advice`, and the event `marstek_capacity_monitor_advice` for your own automations.

Card
- Three small buttons under the status: **Chart · SOC · Cells**. *Chart* opens in place of the capacities, so the card keeps its height; *SOC* and *Cells* open as a window in the middle of the screen. ⚠ or 🔧 on a button means: look inside.
- Calmer and the same height side by side: the monthly row is gone (the chart shows the months), the spec line is one short line (*Margin · cycles · age*, details when you point at it), the next-step line only shows while collecting data or during a full discharge, and the foot line sits at the bottom with the version of the card.
- A cog next to the buttons takes you to the battery's settings.
- SOC panel: *Days completely full* and *SOC meter was right* (✓ or ⚠ with how much it was off) per month; Cells panel: *Cells in balance* (mV, ⚠ at 2× normal). Details when you point at a cell.
- Chart, simpler: ● measured, calibrated · ○ less reliable (not completely full in the 14 days before, or cells below 5 °C) · grey dashed line expected per spec · red dashed line report to Marstek. The *How to read this?* text is gone; details when you point at a dot.
- The cell spread moved from the card into the Cells panel.
- Overview: ⚠ or 🔧 after the battery name.
- The cards follow the light or dark theme of Home Assistant.
- The foot line no longer shows *n=*; the status line already says how many full discharges were measured.
- The button-card templates follow the language of Home Assistant too when `lang` is left out (as the integration's own cards already did).
- After an update the browser loads the new card by itself, also for a test version with the same number.
- Button-card templates and ready-made dashboards updated: paste the new `marstek_capacity_templates.yaml` again if you use them.

Cycles before monitoring and extra sensors
- New: **cycles before monitoring filled in by itself.** If the battery has its own *total discharged* counter (Modbus, ESPHome), the monitor uses it when you add a battery: counter ÷ usable capacity. That counter measures on the AC side, so this is an estimate, less exact than the cycles the monitor counts itself on the DC side; the settings screen and the card (point at the cycles line) say so. A value you entered yourself is never overwritten.
- New: **extra sensors found** under Settings → Repairs, after start-up (so also after this update): cell voltage sensors that are not filled in yet, and the *total discharged* counter while *cycles before monitoring* is still 0. Tick what you want to add and press Submit; what you leave unticked is not asked again.

Models
- New: **Venus E 4.0** (5.024 kWh, 88 %), **Venus E Max** (10.048 kWh, 90 %) and **Venus E Pro** (2.08 kWh per pack, 1–6 packs, 90 %). Marstek lists more than 10,000 cycles without a capacity percentage; the monitor assumes 80 % after 10,000. See [Supported batteries](docs/05-supported-batteries.md).

Upgrade: update in HACS, restart Home Assistant and refresh your browser (Ctrl+F5). Measurements and settings are unchanged. SOC drift is tracked from the update onwards (a newly added battery also looks at the recorder history); cell calibration uses the cell measurements you already have. Older capacity measurements show as a filled dot.

## v0.4.0 — 2026-10-21

**Plug & play cards: no button-card, a dashboard in one click, and a first measurement from history.**

- New: the integration brings its own cards, **Marstek capacity (battery)** and **Marstek capacity (overview)**. After restarting Home Assistant (with at least one battery added) they are in the card picker; no button-card, no templates, no resources. They find your batteries, their names and the Home Assistant language by themselves, and look the same as the button-card cards.
- New: **dashboard in one click**: Settings → Dashboards → Add dashboard → *Marstek battery capacity* (Home Assistant 2026.5 and later). It arranges 1 to 6 batteries by itself and picks up new batteries. Older versions: two lines in the raw configuration editor (see the installation guide).
- New: when you add a battery, the recorder history (usually 10 days) is checked for full discharges that already happened, so there can be a measurement right away.
- New: **German** (Deutsch): settings screens, cards, the one-click dashboard, ready-made dashboards (`dashboard/ready-made/de/`) and the guides [README.de.md](README.de.md), [01 – Installation](docs/01-installation.de.md) and [06 – Dashboard und Galerie](docs/06-dashboard-gallery.de.md). The cards follow the Home Assistant language; `lang: de` forces German.
- The chart always shows the most recent 3 years; the header says *recent 3 years of warranty*. The *full warranty* choice is gone (it read as one phrase with *3 years* and added little while a battery is still young). Applies to the button-card templates too: paste the new `marstek_capacity_templates.yaml` again if you use them.
- The button-card templates and ready-made dashboards keep working.
- Home Assistant 2025.3 or newer is required (it already was in practice; now HACS says so too).

Upgrade: update in HACS, restart Home Assistant and refresh your browser (Ctrl+F5). Measurements and settings are unchanged.

## v0.3.2 — 2026-10-21

**Measurements survive a restart, ready-made dashboards and no false "no recent data" at night.**

- Fix: a battery standing still (empty or full, around 0 W) no longer shows *no recent data · check the connection*. Its state of charge and power simply do not change for hours. The status now only appears when the battery was charging or discharging (more than 50 W) and no new value came in for an hour. The minutes shown are now updated every hour.
- Fix: a Home Assistant restart in the middle of a full discharge no longer throws the measurement away. A restart of up to 10 minutes is bridged: the energy in that gap is estimated from the power just before and just after. Such a measurement is marked `bridged_s` (seconds bridged).
- Fix ([#1](https://github.com/satscan1/battery-capacity-pro/issues/1)): when the power sensor was briefly *unavailable* during a discharge, the energy of those minutes was silently missing and the measurement still counted, so the capacity came out too low. An outage of up to 5 minutes is now bridged the same way; a longer one makes the discharge not count. Thanks to @brauwers1981.
- New: ready-made dashboards for 1 to 6 batteries, in English and Dutch, in `dashboard/ready-made/`. Paste one into a new dashboard and you are done.
- Fix: *Reset measurements* (service `reset_measurements`) gave an error and did nothing.
- Installation guide: step by step how to add the cards, in a new or an existing dashboard.

Upgrade: update in HACS and restart Home Assistant. Measurements, settings and cards are unchanged.

## v0.3.1 — 2026-10-21

**Icon and automatic checks.**

- The integration now has its own icon, shown in Home Assistant 2026.3 and later.
- Every change on GitHub is checked automatically (HACS validation and hassfest).
- Preparation for the HACS default list.

Upgrade: update in HACS and restart Home Assistant. Measuring, settings and cards are unchanged.

## v0.3.0 — 2026-10-21

**Plug & play: pick your model and installation date. Plus a monitor status per battery, an optional cell balance check, cell temperature as context, a chart on the battery card and measurements kept for the whole 10-year warranty.**

Adding a battery
- New step: choose the model (Venus E v1/v2, Venus E v3, Venus D or other) and the installation date. For a known model the factory data are filled in; only "other" asks for them. The model is pre-selected when the device name or model gives it away.
- Venus D: asks for the number of packs (1–6) and calculates rated capacity and reserve from it.
- "Purchase date" is now called "Installation date".
- Optional: highest and lowest cell voltage. Filled in when the scan finds them on the same device.

Measuring
- New: `sensor.marstek_<id>_monitor_status` — measuring / collecting data / no recent data / sensor unavailable, with the next step towards a measurement (charge to ≥ 95 %, then discharge to ≤ 15 %). Only written when something changes, to keep the database load low.
- Measurements are kept for the whole warranty period: full discharges are no longer removed with the other swings (previously only the last 500 swings were kept, roughly 8 months). The monthly trend now covers 10 years instead of 12 months.
- New, experimental (with cell temperature sensors): the average cell temperature during every full discharge is stored with the measurement and shown per month, so a lower value in winter can be explained.
- New (with cell sensors): `sensor.marstek_<id>_cell_spread` — spread between the highest and lowest cell after a full charge, measured after 5 minutes at rest; one sample per full charge, monthly median. No colours yet: Marstek publishes no normal value.

Dashboard
- button-card battery card: a small "Chart" button under the status opens and closes a chart. It shows the last 3 years, or the whole warranty period with "full warranty"; subtle dots per month, the manufacturer spec as a dashed line, 75 % as a red line, and a short "How to read this?" text. Hover over a dot for the value and the cell temperature.
- button-card battery card: status line with the next step; "collecting data" instead of an empty measured value; cell spread section (trend column first, new → old).
- button-card overview card: "collecting data" in the Now column and a status symbol per battery (✓ ⏳ ⚠).
- Examples: `triggers_update` added to both cards, so they redraw when a battery changes.
- New: `layout-sections.yaml` — layout for 1 to 6 batteries in a Sections dashboard (three per row; the overview next to 1–2 batteries, two thirds wide above 3 or more).
- The cards accept a `demo` variable with fake data, used for the gallery. Nothing is written to Home Assistant.
- Standard battery card: monitor status row; cell spread as an optional row.

Documentation
- Modbus is not required: any connection with state of charge and DC power works. MQTT (the B2500 integration) tested with a simulated Venus E v1/v2, not yet with a real battery.
- Factory data per model, with sources.
- New: [06 – Dashboard and gallery](docs/06-dashboard-gallery.md): layout, the battery card explained with numbers, and screenshots for 1 to 6 batteries with and without chart.

Upgrade: install v0.3.0 over v0.2.1 and restart Home Assistant. Existing batteries and measurements are kept. Replace the three templates in your dashboard with the new `marstek_capacity_templates.yaml`. To use the cell balance check or cell temperature on an existing battery, fill in the sensors under **Configure**.

## v0.2.1 — 2026-10-20

**Cleaner battery scan and the date of the last full discharge and full charge.**

Adding a battery
- The scan no longer proposes car batteries (e.g. BYD, Tesla, EV), phones or tablets.
- The scan no longer proposes sum sensors such as "house total" or "all batteries".

Measuring
- New: `sensor.marstek_<id>_last_full_discharge` and `sensor.marstek_<id>_last_full_charge` (date and time).

Dashboard
- button-card detail card: the footer shows the last full discharge and full charge.
- button-card detail card: the warranty date line is removed from the footer (manufacturer spec is not a warranty); the explanation now also names orange.
- button-card overview card: compact columns instead of full width.
- Standard battery card: the warranty end row is removed.

Upgrade: install v0.2.1 over v0.2.0 and restart Home Assistant. Existing measurements are kept; the two dates fill in from the measurements already stored.

## v0.2.0 — 2026-10-20

**First release: measured DC capacity of up to six Marstek batteries, compared with the manufacturer spec.**

Measuring
- Measures the usable capacity on every full discharge (≥ 95 % → ≤ 15 %) on the battery (DC) side; the value shown is the median of the last 3.
- Rated, usable and measured capacity are kept apart; the usable band (depth of discharge) is set per battery.
- Measurements are stored in Home Assistant itself (`.storage`); no InfluxDB needed.
- A gap of more than 5 minutes in the power data invalidates that swing.

Manufacturer spec and status
- The measurement is compared with the manufacturer spec per cycle (default 80 % after 6,000 cycles; not a warranty).
- `sensor.marstek_<id>_warranty_status`: good · below spec · report to Marstek (75 % or lower, via the Marstek app).

Adding a battery
- Scans Home Assistant for existing state-of-charge and DC power sensors and proposes each battery.
- Warns when a power sensor looks like the AC / grid side.
- Detects automatically whether the power sensor shows charging as positive or negative.
- Fixed: an abandoned attempt to add a battery no longer blocks a new one.

Dashboard
- button-card: overview of up to 6 batteries (trend column first, newest → oldest) and a detail card per battery, in English and Dutch.
- Standard cards that need no extra installation.

Upgrade from an earlier test version: remove the old `custom_components/marstek_capacity_monitor` folder, install v0.2.0, then restart Home Assistant.
