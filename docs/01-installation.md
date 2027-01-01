# 01 · Installation

*[Back to the README](../README.md) · Nederlands: [01-installation.nl.md](01-installation.nl.md) · Deutsch: [01-installation.de.md](01-installation.de.md)*

## What you need

Two sensors per battery, which you almost certainly already have:

* the **charge** (SOC, %);
* the **DC battery power** (W or kW), measured on the battery side, not the AC / grid side.

You do **not need to create any sensors**. When you add a battery, the integration scans Home Assistant and proposes the matching sensors for each battery.

Which models and integrations work: see [Supported batteries](09-supported-batteries.md).

**You don't have to set plus or minus.** Some integrations report charging as positive, others as negative. On the first full charge or discharge Battery Capacity Pro detects this and reverses the sign if needed. You are notified when that happens. You can also set the sign manually.

## Install the integration

**Via the Marketplace**

[**Open Battery Capacity Pro in the Marketplace**](https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration)

This link opens Battery Capacity Pro straight in the Marketplace in your own Home Assistant. Or without the link:

1. Go to **Settings → Marketplace** and search for **Battery Capacity Pro**.
2. Choose **Download** and restart Home Assistant.

Not found in the Marketplace? Choose **Add from link** and enter `satscan1/battery-capacity-pro`. Then continue with step 2.

**Manually**

Copy `custom_components/marstek_capacity_monitor` to `/config/custom_components/` and restart.

**Adding a battery**

Go to **Settings → Devices & services → Add integration → Battery Capacity Pro**.

When the button row is on your dashboard, an administrator can also use the button **Add battery**. Home Assistant first asks whether you want to set up the integration; then the same steps follow.

An orange dot on that button means that Battery Capacity Pro finds a battery that is not measured yet. The button then opens **Settings → Batteries**, with the battery that was found at the top. Check that it is not a copy of the sensors of a battery you already measure.

- **Add** opens the form to add the battery.
- **Ignore** is for a battery you do not want to measure. It then no longer counts for the dot and is no longer listed. The add form of Home Assistant still lists it. You can put it back under **Settings → Batteries → More → Add or take away batteries**, with the button **Put back**.

Copies do not count for the dot: a charge from a template sensor, and sensors on the device (or with the power sensor) of a battery you already measure. The add form still lists them.

1. Pick a battery that was found, or choose the sensors yourself.
2. Check the short id (`mt1` … `mt9`), the name and the two sensors. Optional: the highest and lowest cell voltage, for the [cell balance check](03-how-it-works.md#cell-balance). These are filled in when the scan finds them.
3. Choose the model and fill in the installation date. For a known model (Venus E v1/v2, v3, 4.0, Max or Pro, Venus C or Venus D) the factory data are filled in for you (Venus D and Venus E Pro: also the number of packs). For another model you enter the factory data yourself.
   A **Venus C** can report the same code as a Venus E v1/v2. Then pick **Venus C** yourself, also when Venus E v1 / v2 is already selected.

**Another brand (from 3.0.0).** In the first step of the add form, **＋ Another brand** lists the models that Battery Capacity Pro knows from its battery profiles (Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron with Pylontech and Fox ESS; Marstek has its own list as always). A battery of those brands that Home Assistant already shows is offered in the same step, with the brand and model next to it. You then choose the version, the installation date (and the number of packs, if the model has them), and the sensors. Some batteries have one sensor for charging and one for discharging power: you choose both, and the app calculates the net power from them. The numbers come from the data sheets of the manufacturers. What a profile does not know, for example the reserve or the capacity left after the cycles, you fill in yourself; Battery Capacity Pro does not fill in a value of another battery. See [Other brands](09-supported-batteries.md#other-brands-from-300) for the list. **Battery side only.** The app only measures on the battery side (DC). A battery that can only be measured on the AC side is therefore not in the list, and the orange dot does not count it. If the profile does not know which side the power sensor measures, the form asks; the battery is only added when you choose DC.

You can change all factory data later under **Settings → Batteries → Battery Capacity Pro does this itself**.

When you add a battery, the app looks in the Home Assistant history (usually the last 10 days) for a full discharge that already happened. If there is one, you get a first measurement right away. Otherwise the battery shows **collecting data** until its first full discharge (≥ 95 % → ≤ 15 %). The status line on the card tells you the next step.

## Add the cards

From version 0.4.0 the integration has its own cards. You do not need to install anything else: no button-card and no templates. Add at least one battery first. Then restart Home Assistant and refresh the page in your browser (Ctrl+F5, on a Mac Cmd+Shift+R); do the same after every update.

### In the sidebar by itself (from 0.5.1)

After adding the first battery and a restart, **BattCap Pro** appears in the sidebar by itself, with all your batteries in it (1 to 9): the button row at the top, then the overview over the full width, and the batteries below it. Nothing to set up. You cannot change this dashboard; for a layout of your own, make a dashboard yourself as described below.

- **Turn it off:** **Settings → System → More → Show in the side bar**. This applies to the whole menu item, with all your batteries.
- **Hidden or in the wrong place?** Long-press **Home Assistant** at the top of the sidebar (or go to your profile → change the sidebar). There you bring items back, hide them or move them. This is per device: set it separately on your phone.
- If you already have a dashboard of your own at `/marstek-capacity`, Battery Capacity Pro leaves it alone.

### Quickest way: dashboard in one click

1. Go to **Settings → Dashboards → Add dashboard**.
2. At the bottom, under **Community dashboards**, pick **Battery Capacity Pro**.
3. Give it a name (for example *BattCap Pro*) and click **Create**.

The dashboard puts your batteries in the [layout](02-screen.md#layout) of the gallery by itself, for 1 to 9 batteries. If you add a battery later, it appears by itself too.

This choice is in Home Assistant 2026.5 and newer. With an older version: make a **New dashboard from scratch**, open it, click the **pencil**, then the **three dots → Raw configuration editor**, replace everything with these two lines and save:

```yaml
strategy:
  type: custom:marstek-capacity
```

### Single cards in your own dashboard

Open your dashboard, click the **pencil** and then **Add card**. Search for **Marstek**:

- **Battery Capacity Pro (battery)**: one battery, with the chart. Without settings it takes your first battery.
- **Battery Capacity Pro (overview)**: all your batteries per month.
- **Battery Capacity Pro (button row)** (from 2.0.0): see [The button row](02-screen.md#the-button-row-from-200).

The cards find your batteries, their names and the Home Assistant language by themselves. To change something, use the card's code editor:

```yaml
type: custom:marstek-capacity-card
battery: mt2        # the battery code (see the sensor names, e.g. sensor.marstek_mt2_capacity_pct)
name: Garage        # other name on the card
months: 6           # number of months in the trend
lang: en            # en, nl or de; default is the Home Assistant language
```

For the overview you can choose which batteries it shows: `batteries: [mt1, mt2]`.

How to arrange the cards and what everything on the card means: [02 · The screen](02-screen.md).

### With button-card (as before 0.4.0)

If you already use the button-card cards, they keep working. There is no need to switch, but you can: the new cards look the same.

These cards use [button-card](https://github.com/custom-cards/button-card). Install it first: in the Marketplace search for **button-card** → **Download**, then refresh the page in your browser (Ctrl+F5).

#### Ready-made dashboard with button-card

[`dashboard/ready-made/en/`](../dashboard/ready-made/en/) has a complete dashboard per number of batteries: `1-battery.yaml` up to `9-batteries.yaml`. Everything is in it, in the [layout](02-screen.md#layout) of the gallery.

1. Go to **Settings → Dashboards → Add dashboard → New dashboard from scratch**. Give it a name, for example *BattCap Pro*, and open it.
2. Click the **pencil** at the top right, then the **three dots → Raw configuration editor**.
3. Open the file for your number of batteries on GitHub, copy everything (button *Copy raw file*) and paste it over what is in the editor (Ctrl+A, then Ctrl+V).
4. Did you keep the suggested codes `mt1`, `mt2`, … when adding the batteries? Then you do not need to change anything. Otherwise replace them with your own codes; you see them in the sensor names, for example `sensor.marstek_mt1_capacity_pct`. Change the names on the cards at `name:`.
5. Click **Save** and close the editor.

#### In an existing dashboard

1. **Templates (once per dashboard):** open the dashboard, click the **pencil**, then the **three dots → Raw configuration editor**. Copy everything from [`marstek_capacity_templates.yaml`](../dashboard/button-card/marstek_capacity_templates.yaml) and paste it at the very top, above the line `views:`. Is there already a line `button_card_templates:` (from other cards)? Then paste only what is below it, under your existing templates. Save and close the editor.
2. **Cards:** still in edit mode: **Add card** → at the bottom **Manual**. [`examples.yaml`](../dashboard/button-card/examples.yaml) has two examples, separated by a line `---`: first the overview of all your batteries, then the card for one battery. Paste one example at a time, not the whole file. Replace `mt1` everywhere with your own code and save. The text follows the language of Home Assistant; for a fixed language add `lang: en`, `lang: nl` or `lang: de` under `variables`. Repeat this per battery and for the overview.

How to arrange the cards and what everything on the card means: [02 · The screen](02-screen.md).

#### Only Home Assistant standard cards

[`dashboard/standard/`](../dashboard/standard/) has an entities card and a statistics graph (remaining capacity vs spec per month) that work with Home Assistant's standard cards. Add them as in step 2 of *In an existing dashboard*.

## EMS connection

*From 2.0.0.* If you use more SatScan apps in Home Assistant, Battery Capacity Pro can share its results with them. **The switch is off by default.** If you use no other SatScan apps, simply leave it off: the app then measures and works exactly as it does without the connection.

### What it does

When the connection is on, Battery Capacity Pro shares for every battery:

* the **capacity** (kWh): the measured capacity when the latest measurement is at most 7 days old. Otherwise it shares the usable capacity from your settings, and says that it is the setting;
* the number of **cycles** since purchase.

For this it adds two sensors per battery, each with a health sensor: `sensor.marstek_mt1_ems_capaciteit` and `sensor.marstek_mt1_ems_cycli` (health: the same name with `_health`). The capacity is updated when something changes, the cycles after a new measurement, and both at least once every 12 hours. The demo battery is never shared. Nothing leaves your Home Assistant.

For the whole app it also shares three things, so another SatScan app can show them:

* the **messages** that are open now, with what you can do about them;
* the outcome of **Check my installation**;
* the figures of the **report**, without your settings.

The short name of a battery, such as MT1, goes along in all three. The names of your sensors and phones do not. Their sensors are `sensor.marstek_capacity_monitor_ems_meldingen`, `_ems_controle` and `_ems_rapport`, each with a `_health`. With the capacity it also shares the percentage of new, whether the battery is still within its warranty, and the last ten measurements.

Every shared value also says which battery it belongs to: the device in Home Assistant (`apparaat_id`) and the battery profile (`profiel`). Other apps recognise the battery by its device, so the short names do not have to be the same.

*From 3.1.0* Battery Capacity Pro also reads, when Batterijplan Pro shares it (the link with Batterijplan Pro runs through the EMS):

* the **battery profile**: a battery that Batterijplan Pro knows and that you do not measure here yet is listed under **Add battery**, followed by "via EMS". Its sensors and factory data are then already filled in. What you enter yourself always goes first;
* the **cell temperature** (experiment): only when the other app reads the same sensor as Battery Capacity Pro. The window **Cell temperature** says whether it comes "via EMS" or from its "own measurement", and it says so when it is the temperature of the battery and not of the cells.

When the other app is gone or its value is not up to date, Battery Capacity Pro searches and measures by itself, as without the connection.

While the connection is on, Battery Capacity Pro looks whether another SatScan app is installed (EV-Control Pro or Batterijplan Pro).

### Turning it on and off

* with the switch **Connect to EMS** in the [button row](02-screen.md#the-button-row-from-200), or
* under **Settings → System → Connect to EMS**, or
* under **Settings → Devices & services → Battery Capacity Pro → Configure → EMS connection**.

The choice is for all batteries. When Battery Capacity Pro finds another SatScan app while the connection is off, it asks once under **Settings → Repairs**: *Shall I connect to EMS?* The box is ticked; untick it and submit to answer no. The question then does not come back. When you turn the connection off with the switch, the app first asks if you are sure. After that the extra sensors disappear again.

### The status dot

The switch **Connect to EMS** in the button row has a coloured dot. Hold the mouse over the switch or the dot to read what the colour means, what is shared, which apps are found and, when it is orange or red, which value has the problem. Or tap the dot: that opens a window with the same explanation and does not press the switch. From 3.1.0 it also says per battery what is read from other apps (battery profile and cell temperature) and whether that value is used. A value that is not there is not a fault and does not change the colour.

| Colour | Meaning |
|---|---|
| Grey | The connection is off. Nothing is shared. |
| Green | The connection is on, all shared values are fine and at least one other SatScan app is found (EV-Control Pro or Batterijplan Pro). |
| Orange | The connection is on, but a shared value is blocked, missing or gives an error, or no other SatScan app is found. |
| Red | The connection is on, but because of errors nothing is shared, or there is no battery to share. |

A newly installed app is seen within ten minutes. Right after a restart the dot can be orange for about a minute and a half.

## Share a battery profile (from 3.0.0)

We are building a shared database of brands and models together, so that other users can measure their battery straight away with the right data. Sharing is voluntary.

If you had to fill in numbers yourself when you added a battery (for example the reserve or the warranty), you find the button **Share profile** at the bottom of **Settings → Batteries → Battery Capacity Pro does this itself**. It shows what would be shared: only brand, model, the integration, the ends of the sensor names and the numbers you filled in. Nothing personal goes with it: no names, entity ids or addresses. The button **Open the form** opens the form of the profiles repository in a new tab with this already filled in; you can still change everything there and you send it yourself. Nothing is sent automatically.

A number that the manufacturer confirms in a data sheet or in the warranty terms is frozen in the profile: reports of users cannot change it, only a newer source of the manufacturer can.

Next: [02 · The screen](02-screen.md)
