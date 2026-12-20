# Battery Capacity Pro 3.1.0 — release notes

Title: v3.1.0 — Works hand in hand with Batterijplan Pro

## 🏠🧭 One layout. Every project. Welcome to SatScan's home.

**Battery Capacity Pro · v3.1.0 · release**

> ### 🔗 The biggest change: it can now work together with Batterijplan Pro
> With **Connect to EMS** on, Battery Capacity Pro and Batterijplan Pro share what they know about a battery: the profile, the capacity, the cycles and the cell temperature. With it off, nothing changes.

| 🔗 **Batterijplan Pro** | Reads the battery profile and the cell temperature that Batterijplan Pro shares, and shares capacity and cycles with it. |
|---|---|
| 🔋 **Battery side only** | Only batteries that can be measured on the battery side (DC) are offered. The AC measurement is gone. |
| 📄 **One report** | The button **Report** gives one report for the whole app: status on top, then a block per battery. |
| 🌡 **Temperature over time** | The lowest and highest temperature of the last 24 hours, and per day in the report. |
| 🗂 **Battery database updated** | Hoymiles added; every profile now says what can be measured and where the temperature is. |

### 🔗 Link with Batterijplan Pro, through the EMS
- Only when **Connect to EMS** is on (off = nothing changes).
- The shared capacity and cycles now say which device and battery profile they belong to.
- The battery profile and the cell temperature that Batterijplan Pro shares are read when you add a battery and when you measure. The card says "via EMS" where a value comes from there.
- A battery without a device is not linked.
- The explanation behind the status dot lists what is read and in which state.

### 🔋 Only batteries that can be measured on the battery side (DC)
- The list of found batteries and **Another brand** offer only batteries that the database says can be measured on the battery side.
- A battery that can only be measured on the AC side is not offered. If the database does not know yet, the add form asks you.
- Batteries that are measured already do not change.
- **AC measurement removed:** the experiment that measured a whole cycle on the AC side is gone from the app, the card, the texts and the manual. The sensor `ac_cycle` is removed from the entity registry when the monitor starts; stored AC data is ignored.
- The DC measurement, the calculation rules, the trend, the entity ids and the sensor names are unchanged.

### 📄 One report for the whole app
- The button **Report** in the button row opens a window (made the moment you open it, nothing stored, administrators only). **Open report** gives one report.
- The status of the whole app on top (*Everything works.* or what is wrong), then a block per battery: summary, capacity per month, measurements, SOC, cells, cell temperature per day, settings and runtime.
- From two batteries every block can be folded. Tables run newest first with the trend right after the label.
- It is no back-up.

### 🌡 Temperature over a period
- With the Venus E v1/v2 the highest and lowest cell temperature are usually the same (a limit of the firmware), so one measurement says little about the swing.
- The monitor now keeps the temperature it uses (the highest cell value, from the EMS or from your own sensor) for 24 hours and per calendar day, and stores it, so a restart does not empty it.
- In the settings, tab Experiment, next to *Now* you read for example *Now 12 °C · via EMS · last 24 hours: lowest 9 °C, highest 17 °C*. With less than half a day of data it says *not enough data yet*.
- The report has a table *Cell temperature per day*: lowest and highest, newest first, the last 14 days.
- Batteries whose highest and lowest cell really differ keep the rules for both.

### 🗂 Battery database updated with:
- New: Hoymiles MS-A2, next to Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron, Fox ESS and Marstek.
- AECC and HomeWizard are in the database too, but they can only be measured on the AC side, so they are not offered.
- A profile now says per connection what can be measured (battery side, AC side only, nothing, or not known yet) and which sensor holds the cell or battery temperature.
- The built-in copy is used until the public list has a newer set of the same schema.

### 🏷 The name of the brand in the report for the manufacturer
- On the card of a battery the third report is called *For Marstek*, *For Zendure* and so on, with the name from the database. Only an unknown brand says *For the manufacturer*.
- The title, the status word and the file name of that report carry the name too.
- The message "capacity below the red line", on your phone and under Repairs, names the Marstek app only for Marstek. For another brand it gives the warranty text of that model or brand; an unknown brand gets a general text.

### ✨ Small things that make a difference
- Discord only in the button row: the Feedback window has two choices, a new device and a problem or wish. The Discord button in the row stays.
- A report made without an installation date shows a dash instead of "None".

### ⬆ Updating
1. Update through HACS, or copy the folder `custom_components/marstek_capacity_monitor` into your Home Assistant.
2. Restart Home Assistant.
3. Refresh the page (Ctrl+F5, or reset the frontend cache in the app).

Questions and problems: [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues) or the Discord button in the button row of the card.

*Facts, only facts matter.* 🔋
