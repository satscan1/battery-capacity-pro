# 02 · The screen

*[Back to the README](../README.md) · Nederlands: [02-screen.nl.md](02-screen.nl.md) · Deutsch: [02-screen.de.md](02-screen.de.md)*

This page shows how the cards look with 1 to 9 batteries, what each part of the battery card means and how to arrange the cards.

> All images on this page use **demo data**: six made-up batteries of different ages and conditions. They show how the cards look, not how a real battery ages. The gallery screenshots are in Dutch; the numbered card below is shown in English.

## The main screen

<p align="center"><img src="images/overview-numbered-en.webp" width="95%" alt="The main screen"></p>

1. **Connect to EMS**: the connection with your other SatScan apps, on or off. Tap the dot for an explanation.
2. **Buttons**: Report, Guide, Settings, Add battery, Report something and Discord.
3. **Cell temperature**: only there when this experiment is on.
4. **Your batteries**: the dot shows the state, the mark behind the name whether the measuring works.
5. **Trend**: rising, stable or falling over the months shown.
6. **Now**: how much of the usable capacity is left, by the latest measurement.
7. **Months**: new to old. The large number is measured, the small one is the spec for that month.
8. **Spec**: what the manufacturer expects now, at your number of cycles.
9. **Colours and marks**: what green, orange and red mean, and the marks behind a name.

## Layout

The battery card is made for **one third of the width**: three batteries side by side.

| Number of batteries | Layout |
|---|---|
| 1 or 2 | The batteries, with the overview to the right (one row of three) |
| 3 | Overview two thirds wide, then 3 batteries |
| 4 | Overview two thirds wide, then 2 × 2 |
| 5 | Overview two thirds wide, then 3 + 2 |
| 6 | Overview two thirds wide, then 3 + 3 |
| 7 to 9 | Overview two thirds wide, then rows of three (3 + 3 + 1 / 3 + 3 + 2 / 3 + 3 + 3) |

From 3 batteries on, one third next to the overview is free for a card of your own. If you leave it empty, Home Assistant moves the first battery up next to the overview; to start the batteries on a new row, put a card there (the one-click dashboard and the ready-made dashboards use a text card "Free spot").

The [one-click dashboard](01-installation.md#quickest-way-dashboard-in-one-click) uses this layout by itself. The dashboard **BattCap Pro** in the sidebar has a layout of its own: there the overview is over the full width, with the batteries below it and without a free spot. For button-card there are [ready-made dashboards](01-installation.md#ready-made-dashboard-with-button-card), one per number of batteries.

Arranging it yourself? Use Home Assistant's standard **Sections** layout. An example is in [`dashboard/button-card/layout-sections.yaml`](../dashboard/button-card/layout-sections.yaml). Give each card a width with `grid_options`: in a section three columns wide, `columns: 12` is one third and `columns: 24` is two thirds. With 4 batteries use `columns: 18` per battery.

## The button row (from 2.0.0)

![The button row and the overview](screenshots/en/01-overview.webp)

The one-click dashboard and the dashboard in the sidebar show a button row at the top. In your own dashboard: **Add card** → search **Marstek** → *Battery Capacity Pro (button row)*. The ready-made button-card dashboards do not have it. The screenshots in the gallery show the dashboard in the sidebar; they are in Dutch.

| In the row | What it does |
|---|---|
| **Connect to EMS** | The switch of the [EMS connection](01-installation.md#ems-connection), with its state and the [status dot](01-installation.md#the-status-dot). Off by default. |
| **Report** | One [report of the whole app](#report). |
| **Guide** | A page of its own with an explanation in plain words: how the measuring works, what the colours mean and what to do when something stands out. At the top you choose another language, with **Back** you return to the dashboard. In your own dashboard this button is only there when Battery Capacity Pro is in the sidebar too: that is where the page is. |
| **Settings** | The window [Settings](08-configuration.md#the-window-settings), with the search field, **Check my installation** and four tiles. |
| **Add battery** | Only for an administrator. Opens the form to add a battery. An orange dot: a battery was found that is not measured yet. The button then opens the tile **Batteries**, with that battery at the top. |
| **Report something** | [Report](#report-something) a bug, a wish or a new device. |
| **Discord** | A link to Discord, for questions and chat. |
| **Cell temperature** | Only when this experiment is on. Per battery the temperature now, and the lowest and highest of the past 24 hours. See [How it works](03-how-it-works.md#cell-temperature-experimental). |
| **New version — tap to refresh** | Only when the page still runs an older card. |
| Date and code | Which card the page runs. |

**Report**, **Settings** and **Cell temperature** appear once there is a battery.

Behind the title of the overview, a battery card, the chart and the windows there is a blue **(i)**. Tap it to read what you see. The ready-made button-card dashboards do not have the button row and the (i).

### Report

The button **Report** in the button row opens a window. **Open report** makes one report of the whole app in a new tab. It is made the moment you open it; nothing is stored. Only an administrator can open it. It holds names and sensor names: read it before you share it.

![The window Report](screenshots/en/08-report.webp)

*The button Report: one report of the whole app.*

The report of one battery, to share or for the manufacturer, is on the [card of that battery](#the-battery-card).

### Report something

![The window Report something](screenshots/en/09-report-something.webp)

*Report something: choose what you want to report and how you share it.*

1. Choose **Bug**, **Wish** or **New device** and write down what you want to report.
2. At **When?** choose **Now** or **Date and time**.
3. **Add the details for the developer** adds versions, the model and the measured capacity of your batteries, what is not right, and whether the EMS is on. There are no names or addresses in it. With **Read everything that goes along** you read it first.
4. Choose how you share it: **Open on GitHub**, **Copy for Discord** or **Save as a file**.

Battery Capacity Pro never sends anything itself. On GitHub you press send yourself; you need a free account for that, and everybody can read your report.

## The battery card

![Battery card](screenshots/en/02-battery-card.webp)

![Battery card with numbers](screenshots/en/14-card-numbered.webp)

1. **Status**: *Good*, *Below spec*, *Report to the manufacturer* or *Collecting data*. The colour follows the latest measurement.
2. **Does the measuring work?** Green: working, with the number of full discharges measured. Blue: still collecting data. Orange or red: no new data, or a sensor is missing. While collecting data or during a full discharge, a second line tells the next step; otherwise point at the line to see it.
3. **Chart · Charge level meter · Cells · Report**: press *Chart* to see the chart in place of the capacities (press again to go back); the card keeps its height. The other buttons open a window in the middle of the screen; **Back**, ✕ or a click next to it closes it. A ⚠ (attention) or 🔧 (advice) on *Charge level meter* or *Cells* means: look inside. *Cells* only appears when the cell voltages are filled in.
4. **Settings** (gear): opens the tile **Batteries** at this battery. See [Configuration](08-configuration.md).
5. **Three capacities**: *Rated* (on the type plate), *Usable* (rated minus the reserve the battery keeps) and *Measured* (what really comes out now, and what percentage of usable that is).
6. **Bar**: the measured capacity, with a mark for the manufacturer spec and a red mark at 75 %.
7. **Margin**: how far above (+) or below (−) the manufacturer spec you are, with the cycles and the age. Point at it for the spec in kWh and where the cycles from before measuring come from.
8. **Last full charge and last full discharge** and the version of the card. When a full discharge (≥ 95 % → ≤ 15 %) after the last counted one was not counted, an orange line says so, with the reason: Home Assistant restarted, no power value received, or measurement interrupted (from 2.0.0).

**The chart** shows the most recent 3 years. Each dot is one month: how much of the usable capacity was left. ● measured, calibrated · ○ less reliable (not completely full in the 14 days before, or cells colder than 5 °C) · grey dashed line: expected per spec · red dashed line: report to Marstek (75 %). Point at a dot for the value, the spec and the cell temperature that month.

**Charge level meter and Cells** answer *Is my charge level meter still right?* (per month *Days charged to 100 %* and *Charge level meter was right*) and *Are my cells still in balance?* (cell spread per month). With attention or advice the window shows what to do and a **Dismiss** button. An administrator also has the button **Settings ›** there, which goes to the setting that goes with it. See [How it works](03-how-it-works.md#charge-level-meter-from-05).

If you linked sensors for the highest and lowest cell voltage, the **cell spread after full charge** is in the window **Cells**.

**Report** opens the window *Report and back-up*: a **Full back-up** (administrator only), **Anonymous to share**, or a report for the manufacturer, with the name of the brand (for example *For Marstek*).

## The overview

The overview lists all batteries (up to 9):

- **Battery**: with ✓ (measuring works), ⏳ (collecting data) or ⚠ (check the connection). From 0.5 also ⚠ (attention) or 🔧 (advice) for the charge level meter or the cell calibration; point at it for which one, and open the card of that battery.
- **Trend**: ▲ rising, ▬ stable, ▼ falling over the months shown.
- **Now**: the latest measurement.
- **Months**, new to old: large number = measured, small number = spec for that month.
- **Spec**: what the manufacturer expects now.

Green: within 5 points of the spec. Orange: below that. Red: 75 % or lower, report via the Marstek app.

## Gallery

Each of the six demo batteries shows a different situation:

| Battery | Situation |
|---|---|
| Demo 1 | 4 years old, good; outside, so open dots in winter; charge level meter clearly off twice: ⚠ attention on Charge level meter |
| Demo 2 | 1.6 years old, good, with cell spread: 🔧 cell calibration advised |
| Demo 3 | Just installed: collecting data for the first measurement |
| Demo 4 | 6.5 years old, below spec (orange) |
| Demo 5 | 9 years old, just below 75 %: report to Marstek (red), cells in balance |
| Demo 6 | 2.8 years old, good, but no new data for a while (⚠) |

### 1 battery

![1 battery](../screenshots/gallery/1-battery.png)
![1 battery with chart](../screenshots/gallery/1-battery-chart.png)

### 2 batteries

![2 batteries](../screenshots/gallery/2-batteries.png)
![2 batteries with charts](../screenshots/gallery/2-batteries-chart.png)

### 3 batteries

![3 batteries](../screenshots/gallery/3-batteries.png)
![3 batteries with charts](../screenshots/gallery/3-batteries-chart.png)

### 4 batteries

![4 batteries](../screenshots/gallery/4-batteries.png)
![4 batteries with charts](../screenshots/gallery/4-batteries-chart.png)

### 5 batteries

![5 batteries](../screenshots/gallery/5-batteries.png)
![5 batteries with charts](../screenshots/gallery/5-batteries-chart.png)

### 6 batteries

![6 batteries](../screenshots/gallery/6-batteries.png)
![6 batteries with charts](../screenshots/gallery/6-batteries-chart.png)

## Trying a demo yourself

The cards accept fake data with the `demo` option (for button-card: the `demo` variable); the gallery above was made with it. That data lives only in the dashboard configuration: no sensors are created and nothing goes into your history. You do not need this for normal use.

Next: [03 · How it works](03-how-it-works.md)
