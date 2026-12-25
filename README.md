# Battery Capacity Pro

[![Release](https://img.shields.io/github/v/release/satscan1/battery-capacity-pro)](https://github.com/satscan1/battery-capacity-pro/releases/latest) [![Marketplace Default](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration) [![Stars](https://img.shields.io/github/stars/satscan1/battery-capacity-pro?style=flat)](https://github.com/satscan1/battery-capacity-pro/stargazers) [![Ko-fi](https://img.shields.io/badge/Ko--fi-satscan-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/satscan)

*[Nederlands](README.nl.md) · [Deutsch](README.de.md)*

Follow in Home Assistant whether your home battery keeps its capacity, measured on the **battery side (DC)**, not at the wall socket. For several brands, up to **9 batteries**.

> **How well does my battery hold up, compared with what the manufacturer states?**

✨ **[What makes Battery Capacity Pro so special?](docs/why-battery-capacity-pro.md)** Read the six features →

![Battery Capacity Pro](https://raw.githubusercontent.com/satscan1/battery-capacity-pro/main/docs/images/infographic-en.png)

## In short

- **Two sensors you already have:** the charge and the DC power of your battery. The app finds them itself.
- **Measured on a full discharge** (from 95 % or higher to 15 % or lower). Standing still does not count.
- **Compared with your own manufacturer:** green is within the specification, orange is below it, and red means: report it to the manufacturer.
- **Brands:** Marstek, Zendure, Anker SOLIX, Sessy, Huawei, Sungrow, Sigenergy, Victron, Fox ESS and Hoymiles, if your battery reports its DC power. Your model not in the list? Choose "Other brand". [Supported batteries](docs/05-supported-batteries.md).
- **Ready quickly:** choose your model and the installation date; the factory data are filled in.
- **Charge level meter and cell balance:** you only get a message when a deviation comes back, with what you can do.
- **Settings in four tiles**, with a search field and **Check my installation**.
- **Explanation in the app:** the button Guide, and an (i) where you need it.
- **Notifications:** choose which phones get a message and which types of notifications.
- **Report:** one for the whole app, and one per battery, also for the manufacturer.
- **Report something:** a bug, a wish or a new device. You read first what goes along, and send it yourself.
- **Together with Batterijplan Pro and EV-Control Pro** (off by default): with "Connect to EMS" the apps share their data. [How it works](docs/01-installation.md#ems-connection).
- **In your own Home Assistant:** your measurements stay in your own home.

## Install in 3 steps

1. Go to **Settings → Marketplace**, search for **Battery Capacity Pro**, choose **Download** and restart Home Assistant. (Not found? Choose **Add from link** and enter `satscan1/battery-capacity-pro`.)
2. **Settings → Devices & services → Add integration → Battery Capacity Pro**.
3. Pick the battery that was found, choose its model and fill in the installation date. Done.

Then restart Home Assistant and go to **Settings → Dashboards → Add dashboard → Battery Capacity Pro** (Home Assistant 2026.5+; older versions: see the guide). The dashboard arranges your batteries (1 to 9) by itself. The cards are part of the integration; button-card is no longer needed. Full instructions: [docs/01-installation.md](docs/01-installation.md).

## Documentation

| Document | Contents |
|---|---|
| [01 – Installation](docs/01-installation.md) | What you need, Marketplace, adding a battery, cards |
| [02 – Configuration](docs/02-configuration.md) | Settings, sensors, resetting measurements |
| [03 – How it works](docs/03-how-it-works.md) | Three capacities, measuring, conversion to 100 %, spec and colours |
| [04 – Troubleshooting](docs/04-troubleshooting.md) | Common messages and what to do |
| [05 – Supported batteries](docs/05-supported-batteries.md) | Models, depth of discharge per model, **sources for the manufacturer specs** |
| [06 – Dashboard and gallery](docs/06-dashboard-gallery.md) | Layout for 1 to 9 batteries, the card explained with numbers, gallery with and without chart |
| [07 – How Battery Capacity Pro measures](docs/07-measuring-method.md) | Why only full discharges count, and why measuring while the battery charges in between is not reliable |

Changes per version: [CHANGELOG](CHANGELOG.md).

## Screenshots

> The screenshots use **demo data**: real models of several brands with made-up measurements. They show what the screens look like, not how these models actually age.

**1. All batteries in one overview**

![The dashboard: the button row and the overview](docs/images/01-overzicht-en.png)

**2. The battery card: how much still fits in?**

![Battery card](docs/images/03-kaart-marstek-en.png)

With **Chart** you see the capacity per month, next to the specification:

![The chart: the capacity per month next to the specification](screenshots/card/en/2-chart.png)

**3. Is the charge level meter still right? Are the cells in balance?**

![Charge level meter](screenshots/card/en/3-soc.png)

![Cells](screenshots/card/en/4-cells.png)

**4. Settings in four tiles**

![Settings](docs/images/04-instellingen-en.png)

**5. Check my installation**

![Check my installation](docs/images/05-controle-en.png)

**6. Report and Report something**

![Report](docs/images/07-rapport-en.png)

![Report something](docs/images/06-melden-en.png)

**7. Cell temperature (experiment)**

![Cell temperature](docs/images/08-celtemperatuur-en.png)

**8. Adding a battery in three steps**

Step 1: the scan finds your battery

![Step 1: the scan finds your battery](screenshots/01-scan.png)

Step 2: check the sensors

![Step 2: check the sensors](screenshots/02-sensors.png)

Step 3: choose the model and the installation date

![Step 3: choose the model and the installation date](screenshots/03-model.png)

More examples, from 1 to 6 batteries: [gallery](docs/06-dashboard-gallery.md).

## Questions and problems

Open an issue on [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues), or ask on [Discord](https://discord.gg/eASY4eu7rF).

## Support this project

Find this app useful? Give it a ⭐ on GitHub, so others can find it too.

Want to do a little more? Support me on [Ko-fi](https://ko-fi.com/satscan).

## License

[GPL-3.0](LICENSE)
