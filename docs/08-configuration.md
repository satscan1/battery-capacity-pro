# 08 · Settings and sensors

*[Back to the README](../README.md) · Nederlands: [08-configuration.nl.md](08-configuration.nl.md) · Deutsch: [08-configuration.de.md](08-configuration.de.md)*

All values are set when you add a battery. Change them later in the window **Settings**. Open it with the button **Settings** in the [button row](02-screen.md#the-button-row-from-200), or with the gear ⚙ on the card of a battery: the tile **Batteries** then opens right away at that battery. In the windows **Charge level meter**, **Cells**, **Cell temperature** and **Connect to EMS** the button **Settings ›** takes you to the setting that goes with it.

Only an administrator of Home Assistant can change something.

## The window Settings

![The window Settings](screenshots/en/06-settings.webp)

*The window Settings: at the top the check and the search field, below them four tiles.*

From top to bottom:

* **[Check my installation](#check-my-installation)**: checks in one go whether everything is set up well.
* A **search field**: type a word, for example *warranty*, *model* or *phone*, and go straight to the setting.
* Four tiles: **Batteries**, **Notifications**, **System** and **Experiments**.

A tile first shows what you need most. The rest is below it, in layers that you open:

* **More**: what you only need now and then.
* **Battery Capacity Pro does this itself**: what the app already fills in for you. You can change it; with **Automatic again** the app takes over again.

Behind an **(i)** is an explanation.

**A change applies right away**; there is nothing to save. At the bottom you see what you changed, with the button **Undo**. That bar stays for 10 seconds. A button that changes a lot at once or clears something first asks if you are sure.

### Batteries

| Setting | Where | Default | Meaning |
|---|---|---|---|
| Sensors: charge and power | visible right away | found when adding | The two sensors the app measures with. See [Choosing another sensor](#choosing-another-sensor) |
| Installation date | visible right away | – | Age and warranty count from this day |
| Red limit and margin | More | 75 % and 5 points | At or below the red limit it is time to report it to the manufacturer. The margin (0 to 25 points) sets how far below the specification you can be before it turns orange |
| Sensitivity | More | Normal | Separately for the **Charge level meter** and the **Cell balance**: Off (only on the card), Relaxed (8 %, cells 3× normal), Normal (5 %, 2×) or Strict (3 %, 1.5×). See [How it works](03-how-it-works.md#messages-and-dismissing-from-05) |
| Add or take away batteries | More | – | Adding, removing, and putting back an ignored battery. Taking away is done in Home Assistant; the measurements are kept |
| Model and version | Battery Capacity Pro does this itself | – | Sets the capacity, the reserve and the warranty the app proposes; see [Supported batteries](09-supported-batteries.md#factory-data-per-model). A Venus C can report itself as a Venus E v1/v2: then choose Venus C yourself |
| Capacity | Battery Capacity Pro does this itself | 5.12 kWh | How much fits in the battery according to the manufacturer. This is not the measured capacity |
| Internal reserve | Battery Capacity Pro does this itself | 0.51 kWh | The part the battery never gives: capacity × (100 % − depth of discharge). 0.51 = 90 %, 0.61 = 88 % |
| Warranty, in cycles and years | Battery Capacity Pro does this itself | 6,000 cycles, 10 years, 80 % | Manufacturer spec. The cycles and the capacity after those cycles together are the spec line; the years are shown on the card for information only |
| Cycles from before measuring | Battery Capacity Pro does this itself | 0 | For a battery already in use: total discharged kWh ÷ usable capacity. If the battery has a *total discharged* counter (Modbus, ESPHome), Battery Capacity Pro fills this in itself. That counter measures on the AC side: an estimate, less exact than the cycles the app counts itself on the DC side. See [Extra sensors found](#extra-sensors-found) |
| Plus or minus of the power | Battery Capacity Pro does this itself | automatic | Only change it if the detection gets it wrong |
| Cell voltage | Battery Capacity Pro does this itself | found on the same device | The highest and lowest cell, for the cell balance. Fill in both or neither. Only cell **voltages**: some connections report MOSFET temperatures as "cell temperature" |

**Choosing another model.** The app shows what changes then. With **Yes, take over** you also take over the data of that model and the percentages are calculated again; the measured kWh stay the same. With **Only the model** only the model changes.

#### Choosing another sensor

At **Sensors: charge and power**, tap the sensor that is there now. You get a list of the sensors that fit, with their value now. If the right one is not listed, search in all sensors. The app then asks:

* **Yes, take over**: your measurements stay and measuring goes on with the new sensor.
* **Start again**: for when the sensor belongs to another battery. The app then makes a back-up itself first.

### Notifications

| Setting | Where | Default | Meaning |
|---|---|---|---|
| Which phones | visible right away | every phone with the Home Assistant app | If you choose none, you get no messages on your phone. Try it with **Send test message** |
| On or off per type of notification | More | on | *Charge level meter is off*, *Cells out of balance* and *Capacity below the red limit*. Off = no message on your phone; in Home Assistant you always see it |
| On or off per battery | More | on | Notifications for this battery. See [How it works](03-how-it-works.md#messages-and-dismissing-from-05) |

### System

| Setting | Where | Default | Meaning |
|---|---|---|---|
| Connect to EMS | visible right away | off | Shares data with your other SatScan apps, for all batteries at once. Also in the button row. See [EMS connection](01-installation.md#ems-connection) |
| Make and restore a back-up | visible right away | – | Per battery. See [Back-up](#making-and-restoring-a-back-up) |
| Show in the side bar | More | on | **BattCap Pro** in the menu of Home Assistant, with all your batteries. See [Installation](01-installation.md#in-the-sidebar-by-itself-from-051) |
| Tuning back to standard | More | – | Puts sensitivity, red limit and margin back. Your measurements, sensors and model stay |
| Follow the colours of Home Assistant | More | off | With a dark theme, Battery Capacity Pro is dark blue. On = the colours of your own theme. With a light theme it makes no difference |
| Start measuring again | More | – | See [Resetting measurements](#resetting-measurements) |

### Experiments

**Cell temperature** (off by default) shows how warm the cells are, now and in the past 24 hours. When you switch it on, you also choose the sensors for the highest and lowest cell temperature here, and a button **Cell temperature** appears in the button row. Only cell temperatures, never MOS or board temperatures. See [How it works](03-how-it-works.md#cell-temperature-experimental).

## Check my installation

![Check my installation](screenshots/en/07-check.webp)

*Check my installation: per battery you see what is fine and what needs attention.*

At the top of **Settings**. For every battery, Battery Capacity Pro checks the charge, the power, the measuring, the model and the cell voltage, and after that the phones and **Connect to EMS**.

* **Green** is fine, **orange** needs attention and **red** has to be solved. Grey does not count, for example because something is switched off.
* With a problem there is a button that takes you to the right place. If you cannot solve it, **Report this** opens the window [Report something](02-screen.md#report-something).
* At the bottom is a table with all sources: which sensor gives each measurement, with the value, the origin and the quality.

Looking changes nothing.

## The screen of Home Assistant

**Settings → Devices & services → Battery Capacity Pro → Configure** works too, with four choices: **Settings**, **Change sensors (charge and power)**, **Restore back-up** and **EMS connection**.

## Sensors

| Entity | What |
|---|---|
| `sensor.marstek_mt1_measured_capacity` | Measured capacity (kWh). Attributes: `trend` (per month, newest → oldest), `trend_2w` (first half year only: per 2 weeks from `first_measurement`, the chart on the card uses it) and `history` (last 10 full discharges), both with `temp_c` when cell temperature sensors are set |
| `sensor.marstek_mt1_capacity_pct` | Remaining capacity: measured capacity as % of new |
| `sensor.marstek_mt1_expected_capacity` | Manufacturer spec (%) at the current number of cycles. Attributes: `cycles`, `initial_cycles` (cycles from before measuring), `cycle_counter` (the counter it came from, empty = entered by hand) |
| `sensor.marstek_mt1_margin` | Margin vs spec (kWh) |
| `sensor.marstek_mt1_cycles` | Number of full cycles |
| `sensor.marstek_mt1_warranty_status` | Capacity status: `good` / `attention` / `critical` / `no_measurement` |
| `sensor.marstek_mt1_monitor_status` | Is the measurement itself working: `measuring` / `collecting` / `no_recent_data` / `sensor_missing`. Attributes: `phase` (next step to a measurement), `soc`, `full_discharges`, `power_sign` |
| `sensor.marstek_mt1_cell_spread` | Only with cell sensors: spread between highest and lowest cell after the last full charge (mV). Attributes: `trend` (monthly median, new → old) and `history` |
| `sensor.marstek_mt1_soc_health` | Charge level meter: `ok` / `letop` (attention) / `advies` (advice). Attributes: `count` (occurrences in 45 days), `since`, `last_size` (%), `last_calibration` (last time completely full), `dismissed`, `notify`, `trend` (per month: `full_days`, `dev`, `b99`, `jump`, `hang`, `no_full_days`) |
| `sensor.marstek_mt1_cell_health` | Only with cell sensors: cell calibration `ok` / `letop` / `advies`. Attributes: `count`, `since`, `base_mv` (normal, first 3 months), `limit_mv` (2× normal), `last_mv`, `dismissed`, `notify`, `trend` (per month: `spread_mv`, `n`, `rest_h`, `temp_c`) |
| `sensor.marstek_mt1_last_full_charge` · `_last_full_discharge` | Date and time of the last full charge (≤ 15 % → ≥ 95 %) and full discharge (≥ 95 % → ≤ 15 %) |
| `sensor.marstek_mt1_nominal_capacity` · `_usable_capacity` · `_red_threshold` · `_warranty_end` · `_dc_discharged` | Diagnostics. `_dc_discharged` also shows which sensors are used and how the sign was detected |
| `sensor.marstek_mt1_ems_capaciteit` · `_ems_cycli` (+ `_health`) | Only with the [EMS connection](01-installation.md#ems-connection) on: the shared capacity (kWh) and cycles |
| `sensor.marstek_capacity_monitor_ems_meldingen` · `_ems_controle` · `_ems_rapport` (+ `_health`) | Only with the [EMS connection](01-installation.md#ems-connection) on: the open messages, the outcome of Check my installation and the figures of the report |

After every recorded swing, the integration fires the event `marstek_capacity_monitor_session`. You can use it to forward the records yourself, for example to InfluxDB.

When the charge level meter or cell calibration level changes, it fires `marstek_capacity_monitor_advice` (`entry_id`, `name`, `battery`, `kind` = `soc` or `cells`, `level`, `count`, `size`). Use it for your own notification, for example on a speaker.

Write load stays low:

* the `trend` and `history` lists are not written to the recorder database;
* the sensors only change after a measurement or once per hour.

## Extra sensors found

If a battery's device has sensors Battery Capacity Pro does not use yet, it says so under **Settings → Repairs** (*MT1: extra sensors found*). This happens after start-up, so also after an update:

* **Highest and lowest cell voltage**, if not filled in yet. With these Battery Capacity Pro follows the cell balance.
* **Total discharged counter**, if *Cycles from before measuring* is still 0. Battery Capacity Pro works out: (counter − what it already counted itself) ÷ usable capacity. That counter measures on the AC side, so this is an estimate, less exact than the cycles the app counts itself on the DC side. A value you entered yourself is never overwritten.

Open the message, tick what you want to add and press **Submit**. Leave something unticked and it will not ask again; you can always add it later under **Settings → Batteries → Battery Capacity Pro does this itself**. For a new battery this happens right when you add it.

## Dismissing a message

The action `marstek_capacity_monitor.dismiss_advice` with `battery` (e.g. `mt1`) and `kind` (`soc` or `cells`) does the same as **Dismiss** on the card: the message disappears everywhere and only comes back with a new series.

## Making and restoring a back-up

Under **Settings → System → Make and restore a back-up**, per battery. It says when the latest back-up was made.

* **Make back-up**: all measurements of the battery in one file (.html). It is downloaded to the device you use the window on and also kept in Home Assistant, in the folder `marstek_capacity_monitor/backup`.
* **Restore back-up**: choose the file, then **Merge** (adds missing measurements) or **Replace** (puts everything back as it was then). The app first makes a back-up itself of what is there now.

The file is checked first. The restored data is only saved when Battery Capacity Pro can calculate with it; a damaged file is refused and your data stays as it was (from 2.0.0).

A **report** is something else: for reading and sharing. The button **Report** on the card of a battery gives a report that is anonymous or for the manufacturer of that battery; an administrator also finds the full back-up there. The button **Report** in the button row (from 3.1.0) gives an administrator one report of the whole app; that is no back-up.

## Resetting measurements

Under **Settings → System → More → Start measuring again**, with the button **Clear measurements** (asks once more). Or the action `marstek_capacity_monitor.reset_measurements` with the battery as target. Only an administrator can do this. From 2.0.0 a full back-up is written first (folder `marstek_capacity_monitor/backup`, file name with `before-reset`), also when you start measuring over with other sensors. When the back-up cannot be written, nothing is cleared. To get the measurements back: **Restore a back-up** → **Replace**.

If you remove a battery from the integration, its measurements stay in `.storage/`. They may be needed as evidence when you report a problem to Marstek.

Next: [09 · Supported batteries](09-supported-batteries.md)
