# 09 · Supported batteries

*[Back to the README](../README.md) · Nederlands: [09-supported-batteries.nl.md](09-supported-batteries.nl.md) · Deutsch: [09-supported-batteries.de.md](09-supported-batteries.de.md)*

| Marstek | Usually connected via | Charge | DC power |
|---|---|---|---|
| Venus E v1 / v2, Venus C | RS485, through ESPHome (LilyGo, M5Stack) or an RS485 network bridge (Elfin EW11) with a Modbus integration | register 32104 | register 32102 |
| Venus E v3, Venus A, Venus D | Built-in LAN port with Modbus TCP | register 34002 | register 30001 |
| B2500 V2 | the MQTT integration of the B2500 (local MQTT), *Enable Extra Battery Data* on | *Host Battery SoC* | *Host Battery Voltage* × *Host Battery Current* |

**Modbus is not required.** Any connection works as long as it provides the charge and the **DC** battery power as Home Assistant sensors: ESPHome, Modbus (RS485 or LAN) or another integration. The table lists the models and Modbus routes; only the registers differ, the data is the same.

**MQTT (Venus E v1/v2):** the scan looks for *Battery State of Charge* and *Battery Power*. If your battery does not send *Battery Power*, the app cannot measure with it this way; use another connection then. For the cell balance check, turn on *Cell Data* in the MQTT integration and enable the entities *Max Cell Voltage* and *Min Cell Voltage* in Home Assistant (they are off by default).

**Marstek B2500 V2 (from 1.1.0):** If a measurement does not look right, let us know with **Report something**. The B2500 has no battery power sensor, so Battery Capacity Pro calculates the DC power from *Host Battery Voltage* × *Host Battery Current* (the MQTT integration of the B2500). Those two sensors only exist when **Enable Extra Battery Data** is turned on in the MQTT integration of the B2500 (add-on option, Docker: `POLL_EXTRA_BATTERY_DATA=true`); it is off by default. This is still a real DC measurement on the battery itself. Values derived from solar input minus output, or from daily counters, are deliberately not used: they are not a DC measurement of the battery. The B2500 V1 does not report voltage and current and cannot be measured.

**Cell temperatures:** some connections (including MQTT on the v1/v2) report MOSFET temperatures as "cell temperature". Battery Capacity Pro only uses real cell temperatures (optional, as context per measurement), never MOS temperatures; the scan skips sensors with MOS, board or internal in the name. For the cell balance check it uses the highest and lowest cell **voltage**.

Integrations such as [marstek_venus_modbus](https://github.com/ViperRNMC/marstek_venus_modbus) and [Omnibattery](https://github.com/ffunes/Omnibattery), as well as the common ESPHome configs, provide both sensors.

**Not supported:** connections that only provide AC power, which includes most cloud connections. AC values include conversion losses and would give a wrong capacity. If you pick a sensor that looks like AC, you get a warning.

## Factory data per model

When adding a battery you pick the model; these values are filled in. You can change them later under **Settings → Batteries → Battery Capacity Pro does this itself**.

| Model | Rated capacity | Reserve (DoD) | Cycles · capacity after | Warranty period |
|---|---|---|---|---|
| Venus E v1 / v2 | 5.12 kWh | 0.51 kWh (90 %) | 6,000 · 80 % | 10 years |
| Venus E v3 | 5.12 kWh | 0.51 kWh (90 %) | 6,000 · 80 % | 10 years |
| Venus C | 2.56 kWh | 0.26 kWh (90 %) | 6,000 · 80 % ⁴ | 10 years |
| Venus D | 2.56 kWh per pack (1–6 packs) | 10 % of rated (90 %) | 6,000 · 80 % ¹ | 10 years ² |
| Venus E 4.0 | 5.024 kWh | 0.60 kWh (88 %) | 10,000 · 80 % ³ | 10 years ² |
| Venus E Max | 10.048 kWh | 1.00 kWh (90 %) | 10,000 · 80 % ³ | 10 years ² |
| Venus E Pro | 2.08 kWh per pack (1–6 packs: base unit plus 0–5 extra) | 10 % of rated (90 %) | 10,000 · 80 % ³ | 10 years ² |
| Other model | enter yourself | enter yourself | enter yourself | enter yourself |

¹ Marstek lists more than 10,000 cycles for the Venus D but no capacity percentage; Battery Capacity Pro uses the more cautious Venus E line.
² Not listed for this model; check your own terms.
³ Marstek lists more than 10,000 cycles (25 °C) but no capacity percentage; Battery Capacity Pro assumes 80 % after 10,000 cycles. The line is flatter than that of the older models.
⁴ Marstek lists more than 6,000 cycles for the Venus C but no capacity percentage; Battery Capacity Pro uses the same line as for the Venus E.

The Venus C is half a Venus E (2.56 kWh) with the same Modbus registers as the Venus E v1/v2. It can also report the same model code (HMG). So when you add it, pick *Venus C* yourself, also when *Venus E v1 / v2* is already selected. If the Venus E was picked anyway, the measurement comes out at about half. The card then shows *Check the model* instead of red, and Repairs says how to change it.

The Venus E Mini is not in the list: it only connects via Bluetooth and Wi-Fi, so there is no local DC power sensor. If you do have charge and DC power locally, choose *Other model*. Venus E v1 and v2 stay one choice: same firmware, registers and model code.

The Venus A has no preset yet: no public capacity figure was found. Choose *Other model* and enter its factory data.

## Depth of discharge per model

**The band is not the same for every model.** You set it per battery through the internal reserve (rated capacity × (100 % − depth of discharge)):

| Model | Depth of discharge | Reserve at 5.12 kWh | Source |
|---|---|---|---|
| Venus E v1 / v2 | 90 % per datasheet; in practice some units stop around 11–12 %, i.e. 88 % | 0.51 kWh (or 0.61 kWh at 88 %) | Venus E datasheet / own measurement |
| Venus E v3 | 90 % | 0.51 kWh | Venus E 3.0 manual |
| Venus C (2.56 kWh) | 90 % per a reseller; Marstek does not state it; in practice it sometimes stops around 11 % | 0.26 kWh (or 0.28 kWh if it stops around 11 %) | Reseller product page (sun.store) / user |
| Venus D (2.56 kWh) | Not listed as a spec; Marstek's product page calculates with 90 % | 0.26 kWh | Venus D product page |
| Venus E 4.0 (5.024 kWh) | 88 % | 0.60 kWh | Venus E 4.0 brochure |
| Venus E Max (10.048 kWh) | 90 % | 1.00 kWh | Venus E Max brochure |
| Venus E Pro (2.08 kWh per pack) | 90 % | 0.21 kWh per pack | Venus E Pro brochure |

Tip: check down to which percentage your battery goes during a full discharge. If it stops around 10 %, use 90 %; if it stops around 12 %, use 88 %. A Venus C that stops around 11 % (about 0.28 kWh stays in) gets a reserve of 0.28 kWh. Do check that the discharge limit in the Marstek app is at its lowest; otherwise you measure your own setting, not the battery's reserve. This only changes the **kWh** (usable and measured), not the **percentage remaining**: that follows from the rated capacity. So it does not fix a percentage above 100 %; see [Troubleshooting](05-troubleshooting.md).

## Sources for the manufacturer specs

Checked on 20 October 2026 (new models on 22 October 2026). Where sources disagree, Battery Capacity Pro uses the most cautious value; you can change everything yourself.

| Item | Value | Source |
|---|---|---|
| Capacity retention after cycles | 80 % after more than 6,000 cycles | [Marstek – Venus E Gen 3.0 (English)](https://marstekenergy.com/en-us/products/marstek-venus-e-gen-3) |
| Same, other language version | 80 % after more than 10,000 cycles (monitor uses 6,000) | [Marstek – Venus E Gen 3.0 (Dutch)](https://marstekenergy.com/nl-nl/products/marstek-venus-e-gen-3) |
| Rated capacity Venus E, cycles, warranty | 5,120 Wh · more than 6,000 cycles · 10-year warranty | [Marstek – Venus C/E](https://marstekenergy.com/en-us/pages/marstek-venus-c-e) |
| Depth of discharge Venus E 3.0 | 90 % · 5,120 Wh · more than 6,000 cycles (25 °C) | [Marstek – Download Center, Venus E 3.0 user manual](https://marstekenergy.com/en-us/pages/download-center) |
| Depth of discharge Venus E (earlier version) | 90 % · 5,120 Wh · more than 6,000 cycles (25 °C) | Venus E "plug-in battery" spec sheet as distributed by resellers (no public link at Marstek) |
| Venus C | 2,560 Wh (51.2 V, LiFePO4 16S) · more than 6,000 cycles · 10-year warranty · RS485 | [Marstek – Venus C/E](https://marstekenergy.com/en-us/pages/marstek-venus-c-e), [Marstek.de – Venus C](https://marstek.de/en/products/venus-c) |
| Depth of discharge Venus C | 90 % | [sun.store – Venus C](https://sun.store/en/product/marstek-venus-c-47353) |
| Venus D | 2.56 kWh per unit · more than 10,000 cycles · examples calculated with 90 % DoD | [Marstek – Venus D](https://marstekenergy.com/en-us/products/marstek-venus-d-ac-version) |
| Venus E 4.0 | 5,024 Wh (314 Ah, 16 V) · 88 % DoD · more than 10,000 cycles (25 °C) | [Marstek – Venus E 4.0 brochure (PDF)](https://cdn.shopify.com/s/files/1/0746/1575/0952/files/MARSTEK_VENUS-4.0.pdf) |
| Venus E Max | 10,048 Wh (314 Ah, 32 V) · 90 % DoD · more than 10,000 cycles (25 °C) | [Marstek – Venus E Max brochure (PDF)](https://cdn.shopify.com/s/files/1/0746/1575/0952/files/VENUS_E_MAX.pdf) |
| Venus E Pro | 2,080 Wh per pack (41.6 V), base unit plus up to 5 extra packs · 90 % DoD · more than 10,000 cycles (25 °C) · LAN with Modbus | [Marstek – Venus E Pro brochure (PDF)](https://cdn.shopify.com/s/files/1/0746/1575/0952/files/VENUS_E_Pro_EU_EN.pdf), [product page](https://marstekenergy.com/de-de/products/venus-e-pro) |
| Warranty | Material and manufacturing defects; no capacity percentage; normal wear and use with third-party hardware/software excluded | [Marstek – Warranty policy](https://marstekenergy.com/en-us/pages/warranty) |

Check your own terms. You can change the values under **Settings → Batteries → Battery Capacity Pro does this itself** (or under Settings → Devices & services → Battery Capacity Pro → Configure).

## Other brands (from 3.0.0)

Besides Marstek, Battery Capacity Pro knows these models from its battery profiles. **Add battery → Another brand** lists them. The numbers below come from the data sheets of the manufacturers. What a profile does not know, you fill in yourself when you add the battery; the app never takes the values of another battery for it. Battery Capacity Pro only measures on the battery side (DC): a battery that can only be measured on the AC side is not in the list.

| Model | Capacity | Reserve | Cycles | Warranty | You fill in |
|---|---|---|---|---|---|
| Zendure SolarFlow 2400 AC with AB3000X | 2.88 kWh per AB3000X (60 Ah, 48 V) | unknown | 6,000 | 10 years | the reserve and the capacity left after the cycles |
| Anker SOLIX Solarbank Max AC | 7.0 kWh | 0 kWh (100 % depth of discharge) | 10,000 | 10 years | the capacity left after the cycles |

The database also holds these models, offered in the same way and filled with their own numbers when you add the battery: Sessy, Huawei LUNA2000, Sungrow SBR, Sigenergy SigenStor, Victron GX (Pylontech US5000), Fox ESS EP5 and Hoymiles MS-A2. AECC and HomeWizard are in the database too, and so is the Marstek B2500 V1, but they can only be measured on the AC side, so Battery Capacity Pro does not offer them.

Both give one sensor for the charging power and one for the discharging power (both positive). Battery Capacity Pro calculates the net power from them (a sensor "Battery power (DC, calculated)") and measures on the DC side, as for every battery.
