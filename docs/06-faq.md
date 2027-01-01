# 06 · Frequently asked questions

*[Back to the README](../README.md) · Nederlands: [06-faq.nl.md](06-faq.nl.md) · Deutsch: [06-faq.de.md](06-faq.de.md)*

Is something going wrong, or does something stay empty? Then see [05 · Troubleshooting](05-troubleshooting.md).

## 1. Do I need extra hardware?

No. You need two sensors in Home Assistant that you almost certainly already have: the charge (%) and the DC power of your battery. The app finds them itself.

## 2. Does it work with my battery?

Yes, if your battery reports its DC power in Home Assistant. The known models are in [09 · Supported batteries](09-supported-batteries.md). Is yours not in the list? Choose **Other brand** or **Other model** and fill in the factory data yourself. A battery that only reports its AC power cannot be measured.

## 3. Does the app control my battery?

No. Battery Capacity Pro only watches and advises.

## 4. When do I see the first measurement?

After the first full discharge: from 95 % or higher to 15 % or lower, in one go. Was there one in the history of Home Assistant (usually the last 10 days)? Then the first measurement is there right away.

## 5. Why do I see more than 100 %?

That can be right. New cells often deliver a little more than the type plate says. The value stays grey with "provisional" until five measurements in a row confirm it. See [07 · How Battery Capacity Pro measures](07-measuring-method.md#why-a-battery-can-come-out-above-100-).

## 6. Why does the app of my battery show a different number?

Because it can measure on another side. The Marstek app, for example, measures on the AC side, with the losses of the inverter and of charging. Battery Capacity Pro measures on the battery side (DC): what really comes out of the battery.

## 7. Do I need the other SatScan apps?

No. Battery Capacity Pro works on its own. With **Connect to EMS** it shares its results with Batterijplan Pro, EV-Control Pro and EMS Command Pro. That switch is off by default.

## 8. Does my data leave my home?

No. Everything runs in your own Home Assistant. A report or message only leaves your home when you send it yourself.

Next: [07 · How Battery Capacity Pro measures](07-measuring-method.md)
