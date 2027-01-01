<p align="center"><img src="docs/images/logo.png" width="200" alt="Battery Capacity Pro"></p>

<p align="center"><a href="https://github.com/satscan1/battery-capacity-pro/releases/latest"><img src="https://img.shields.io/github/v/release/satscan1/battery-capacity-pro" alt="Release"></a> <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration"><img src="https://img.shields.io/badge/Marketplace-Default-41BDF5.svg" alt="Marketplace Default"></a> <a href="https://github.com/satscan1/battery-capacity-pro/stargazers"><img src="https://img.shields.io/github/stars/satscan1/battery-capacity-pro?style=flat" alt="Stars"></a> <a href="https://ko-fi.com/satscan"><img src="https://img.shields.io/badge/Ko--fi-satscan-FF5E5B?logo=kofi&logoColor=white" alt="Ko-fi"></a></p>

# Battery Capacity Pro

*How well does my battery hold up, compared with what the manufacturer states?*

*Nederlands: [README.nl.md](README.nl.md) · Deutsch: [README.de.md](README.de.md)*

*Version 3.3.0*

Follow in Home Assistant whether your home battery keeps its capacity, measured on the **battery side (DC)**, not at the wall socket. For several brands, up to **9 batteries**.

✨ **[What makes Battery Capacity Pro so special?](docs/why-battery-capacity-pro.md)** Read the six features →

<p align="center"><img src="docs/images/infographic-en.webp" width="95%" alt="Battery Capacity Pro"></p>

## What Battery Capacity Pro does

- **Two sensors you already have:** the charge and the DC power of your battery. The app finds them itself.
- **Measured on a full discharge** (from 95 % or higher to 15 % or lower). Standing still does not count.
- **Compared with your own manufacturer:** green is within the specification, orange is below it, and red means: report it to the manufacturer.
- **Brands:** Marstek, Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron, Fox ESS and Hoymiles, if your battery reports its DC power. Your model not in the list? Choose "Other brand". [Supported batteries](docs/09-supported-batteries.md).
- **Ready quickly:** choose your model and the installation date; the factory data are filled in.
- **Charge level meter and cell balance:** you only get a message when a deviation comes back, with what you can do.
- **Settings in four tiles**, with a search field and **Check my installation**.
- **Explanation in the app:** the button Guide, and an (i) where you need it.
- **Notifications:** choose which phones get a message and which types of notifications.
- **Report:** one for the whole app, and one per battery, also for the manufacturer.
- **Report something:** a bug, a wish or a new device. You read first what goes along, and send it yourself.
- **Together with Batterijplan Pro and EV-Control Pro** (off by default): with "Connect to EMS" the apps share their data. [How it works](docs/01-installation.md#ems-connection).
- **In your own Home Assistant:** your measurements stay in your own home.

## What you see

<p align="center"><img src="docs/images/overview-numbered-en.webp" width="95%" alt="The main screen"></p>

The pictures show real models with made-up measurements, not how these models really age.

1. **Connect to EMS**: the connection with your other SatScan apps, on or off. Tap the dot for an explanation.
2. **Buttons**: Report, Guide, Settings, Add battery, Report something and Discord.
3. **Cell temperature**: only there when this experiment is on.
4. **Your batteries**: the dot shows the state, the mark behind the name whether the measuring works.
5. **Trend**: rising, stable or falling over the months shown.
6. **Now**: how much of the usable capacity is left, by the latest measurement.
7. **Months**: new to old. The large number is measured, the small one is the spec for that month.
8. **Spec**: what the manufacturer expects now, at your number of cycles.
9. **Colours and marks**: what green, orange and red mean, and the marks behind a name.

The explanation per part is in [02 · The screen](docs/02-screen.md).

**Other screens**

The battery card, the chart, the charge level meter, the cells, the settings, Check my installation, the report, Report something and the cell temperature.

<p align="center"><img src="docs/screenshots/en/02-battery-card.webp" width="48%" alt="Battery card"> <img src="docs/screenshots/en/03-chart.webp" width="48%" alt="The chart: the capacity per month next to the specification"> <img src="docs/screenshots/en/04-charge-level-meter.webp" width="48%" alt="Charge level meter"> <img src="docs/screenshots/en/05-cells.webp" width="48%" alt="Cells"> <img src="docs/screenshots/en/06-settings.webp" width="48%" alt="Settings"> <img src="docs/screenshots/en/07-check.webp" width="48%" alt="Check my installation"> <img src="docs/screenshots/en/08-report.webp" width="48%" alt="Report"> <img src="docs/screenshots/en/09-report-something.webp" width="48%" alt="Report something"> <img src="docs/screenshots/en/10-cell-temperature.webp" width="48%" alt="Cell temperature"></p>

**Adding a battery in three steps**

<p align="center"><img src="docs/screenshots/en/11-add-scan.webp" width="32%" alt="Step 1: the scan finds your battery"> <img src="docs/screenshots/en/12-add-sensors.webp" width="32%" alt="Step 2: check the sensors"> <img src="docs/screenshots/en/13-add-model.webp" width="32%" alt="Step 3: choose the model and the installation date"></p>

More examples, from 1 to 6 batteries: [gallery](docs/02-screen.md#gallery).

## New in 3.3.0

- **More to share with EMS Command Pro**, the app that shows your SatScan apps in one overview: the exact percentage of new, the warranty, the last ten full discharges, the open messages, the outcome of Check my installation and the figures of the report. Only with **Connect to EMS** on.
- **Shared only when there is news**, and otherwise once every 12 hours.
- **Which report do I need?** The button Guide now explains it.

All changes are in the [CHANGELOG](CHANGELOG.md) and the [release notes of 3.3.0](docs/release-notes-3.3.0.md).

## What you need

| | |
|---|---|
| Home Assistant | 2025.3 or newer. The dashboard in one click needs 2026.5 |
| Your battery | Two sensors in Home Assistant: the charge (%) and the DC power. Models: [09 · Supported batteries](docs/09-supported-batteries.md) |
| For the cell balance (optional) | The highest and lowest cell voltage |

Nothing else: no extra meter and no database of your own.

## Installation

1. Go to **Settings → Marketplace**, search for **Battery Capacity Pro**, choose **Download** and restart Home Assistant. (Not found? Choose **Add from link** and enter `satscan1/battery-capacity-pro`.)
2. **Settings → Devices & services → Add integration → Battery Capacity Pro**.
3. Pick the battery that was found, choose its model and fill in the installation date. Done.

Then restart Home Assistant and go to **Settings → Dashboards → Add dashboard → Battery Capacity Pro** (Home Assistant 2026.5+; older versions: see the guide). The dashboard arranges your batteries (1 to 9) by itself. The cards are part of the integration; button-card is no longer needed. Full instructions: [docs/01-installation.md](docs/01-installation.md).

## Documentation

| Part | About |
|---|---|
| [What makes Battery Capacity Pro so special?](docs/why-battery-capacity-pro.md) | The six features |
| [01 · Installation](docs/01-installation.md) | What you need, installing, adding a battery, cards, EMS connection |
| [02 · The screen](docs/02-screen.md) | What every part shows, layout for 1 to 9 batteries, gallery |
| [03 · How it works](docs/03-how-it-works.md) | Three capacities, the measuring, spec and colours, cell balance |
| [04 · Maintenance and updating](docs/04-maintenance.md) | Updating, back-up, adding or removing a battery |
| [05 · Troubleshooting](docs/05-troubleshooting.md) | Common messages and what to do |
| [06 · Frequently asked questions](docs/06-faq.md) | Eight short answers |
| [07 · How Battery Capacity Pro measures](docs/07-measuring-method.md) | Why only full discharges count |
| [08 · Settings and sensors](docs/08-configuration.md) | All settings, the sensors, back-up, clearing measurements |
| [09 · Supported batteries](docs/09-supported-batteries.md) | Models, depth of discharge, **sources for the manufacturer specs** |

## Questions and problems

Open an issue on [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues), or ask on [Discord](https://discord.gg/eASY4eu7rF).

## Support this project

Find this app useful? Give it a ⭐ on GitHub, so others can find it too.

Want to do a little more? Support me on [Ko-fi](https://ko-fi.com/satscan).

## License

Code: [GPL-3.0](LICENSE). Logo and pictures: see [LICENSE-ICONS.md](LICENSE-ICONS.md).
