# Battery Capacity Pro

[![Release](https://img.shields.io/github/v/release/satscan1/battery-capacity-pro)](https://github.com/satscan1/battery-capacity-pro/releases/latest) [![Marketplace Default](https://img.shields.io/badge/Marketplace-Default-41BDF5.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=satscan1&repository=battery-capacity-pro&category=integration) [![Stars](https://img.shields.io/github/stars/satscan1/battery-capacity-pro?style=flat)](https://github.com/satscan1/battery-capacity-pro/stargazers) [![Ko-fi](https://img.shields.io/badge/Ko--fi-satscan-FF5E5B?logo=kofi&logoColor=white)](https://ko-fi.com/satscan)

*[Nederlands](README.nl.md) · [Deutsch](README.de.md)*

Track in Home Assistant whether your Marstek home battery keeps its capacity, measured on the **DC side** (the battery itself, not the wall socket). Up to **9 batteries**.

> **Is my battery holding its capacity, compared to what the manufacturer specifies?**

✨ **[What makes Battery Capacity Pro so special?](docs/why-battery-capacity-pro.md)** Read the six features →

![Battery Capacity Pro](https://raw.githubusercontent.com/satscan1/battery-capacity-pro/main/docs/images/infographic-en.png) 

## In short

- **Two sensors you already have:** charge and DC battery power. The integration finds them itself. 
- **Measured on a full discharge** (≥ 95 % → ≤ 15 %) and compared with the usable capacity of a new battery.
- **Manufacturer spec** as reference: 80 % after 6,000 cycles. Green within spec, orange below, red at 75 % or lower: report via the Marstek app.
- **Any connection that gives the charge and DC power:** ESPHome, Modbus (RS485 or LAN) or another integration. Venus E v1, v2, v3, 4.0, Max, Pro, Venus A, Venus C, Venus D. **B2500 V2 (test)** through the MQTT integration of the B2500, with *Enable Extra Battery Data* on.
- **Plug & play:** pick your model and installation date; the factory data are filled in for you. Cycles done before Battery Capacity Pro come from the battery's own counter when it has one (AC side, an estimate). Sensors found later show up under Repairs, ready to add.
- **Shows whether it works:** a status per battery, and "collecting data" until the first full discharge.
- **Optional cell balance check:** the spread between the highest and lowest cell after a full charge.
- **Charge level meter and cell balance:** Battery Capacity Pro sees when the charge level meter drifts or the cells get out of balance, and only for a pattern gives a message with what to do. One click dismisses it.
- **Cell temperature as context (experimental)** and the buttons **Chart · Charge level meter · Cells · Report** on the battery card.
- **Settings on the dashboard:** four tiles, a search field and **Check my installation**, which shows whether everything is set up well. A change applies right away, with **Undo** in case you make a mistake. [How it works](docs/02-configuration.md).
- **Report something:** a bug, a wish or a new device, with data you can read first. The app never sends anything itself. [How it works](docs/06-dashboard-gallery.md#report-something).
- **Share your data, anonymously:** Report → Anonymous to share, then [Issues → Share data (anonymous)](https://github.com/satscan1/battery-capacity-pro/issues/new?template=share-data.yml). That way batteries can be compared.
- **Light and local:** everything inside Home Assistant, no InfluxDB or cloud.
- **Button row** (new in 2.0): Report, Guide, Settings, Report something and **Add battery**, with an orange dot when a battery is found that is not measured yet.
- **Other brands** (new in 3.0): Battery Capacity Pro knows battery models from a list of battery profiles (built in, and updated now and then from the profiles repository). Add battery has a choice "Another brand". Marstek works exactly as before. The first other models are the Zendure SolarFlow 2400 AC and the Anker SOLIX Solarbank Max AC. The app only measures on the battery side (DC). A battery that can only be measured on the AC side is therefore not in the list.
- **EMS connection** (new in 2.0, optional, **off by default**): shares the measured capacity and the cycles of every battery with other SatScan apps. No other SatScan apps? Leave it off. The dot next to the switch in the button row gives the status: green when everything is fine and EV-Control Pro or Batterijplan Pro is found; orange when a value is blocked or missing, when a value gives an error or when no other SatScan app is found; red when nothing is shared due to errors; grey when off. Hold the mouse over it, or tap the dot, for the explanation. [How it works](docs/01-installation.md#ems-connection).
- **One report for the whole app, and a link with Batterijplan Pro** (new in 3.1): the button Report in the button row gives an administrator one report with the status of the whole app and a block per battery. With the EMS connection on, Battery Capacity Pro reads the battery profile and the cell temperature that Batterijplan Pro shares. Only batteries that can be measured on the battery side (DC) are offered; the AC measurement experiment is gone.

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

> The screenshots use **demo data**: real models of several brands (Marstek, Zendure, Anker SOLIX, Sessy, Huawei, Sungrow and Sigenergy) with made-up measurements. They show what the screens look like, not how these models actually age.

**The dashboard: the button row and the overview of all batteries**

![The dashboard: the button row and the overview of all batteries](docs/images/01-overzicht-en.png)

**1. Adding a battery: the scan finds the sensors you already have**

![Scan](screenshots/01-scan.png)

**2. Check the proposed sensors (cell voltage and cell temperature are optional)**

![Sensors](screenshots/02-sensors.png)

**3. Pick the model and the installation date: the factory data are filled in for you**

![Model](screenshots/03-model.png)

**4. Change everything later: with the button Settings on the dashboard**

![Settings window](screenshots/07-settings-window.png)

**Or in the settings screen of Home Assistant (Configure): factory data and warranty…**

![Factory data](screenshots/03-factory-data.png)

**…and further down the sign of the power sensor, notifications, the sidebar menu item and the sensitivity for the charge level meter and the cell balance**

![Settings](screenshots/04-settings.png)

**5. One device per battery**

![Integration](screenshots/05-integration.png)

![Device](screenshots/06-device.png)

**6. The battery card. More examples, from 1 to 9 batteries: [gallery](docs/06-dashboard-gallery.md)**

![Battery card](docs/images/03-kaart-marstek-en.png)

After a click on **Chart**: remaining capacity per month, against the manufacturer spec

![Chart](screenshots/card/en/2-chart.png)

After a click on **Charge level meter**: is the charge level meter still right?

![Charge level meter](screenshots/card/en/3-soc.png)

After a click on **Cells**: are the cells still in balance?

![Cells](screenshots/card/en/4-cells.png)

**7. Standard cards (nothing extra needed)**

![Standard cards](screenshots/09-standard-cards.png)

## Questions and problems

Open an issue on [GitHub Issues](https://github.com/satscan1/battery-capacity-pro/issues), or ask on [Discord](https://discord.gg/eASY4eu7rF).

## Support this project

Find this app useful? Give it a ⭐ on GitHub, so others can find it too.

Want to do a little more? Support me on [Ko-fi](https://ko-fi.com/satscan).

## License

[GPL-3.0](LICENSE)
