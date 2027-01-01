# 04 · Maintenance and updating

*[Back to the README](../README.md) · Nederlands: [04-maintenance.nl.md](04-maintenance.nl.md) · Deutsch: [04-maintenance.de.md](04-maintenance.de.md)*

## What you do now and then

Nothing special. Let the battery run from full to empty in one go now and then: only a full discharge (from 95 % or higher to 15 % or lower) gives a new measurement. When something needs your attention, you see it on the card of the battery and under **Settings → Repairs**. Want to look yourself? Open **Settings → Check my installation**.

## Updating

1. Update Battery Capacity Pro in the Marketplace.
2. Restart Home Assistant.
3. Refresh the page once (Ctrl+F5). In the Home Assistant app: close the app completely and open it again.

Your settings, sensors and measurements stay. What changed is in the [CHANGELOG](../CHANGELOG.md).

## Adding or removing a battery

- **Adding:** the button **Add battery**, or **Settings → Devices & services → Add integration → Battery Capacity Pro**. See [01 · Installation](01-installation.md).
- **Removing:** **Settings → Batteries → More → Add or take away batteries**. The measurements are kept.

## Another sensor or another model

Did the name of a sensor change, or do you use another connection? Choose the new sensor under **Settings → Batteries → Sensors: charge and power**. With **Yes, take over** your measurements stay. See [08 · Settings and sensors](08-configuration.md#choosing-another-sensor).

## Back-up

Make a back-up per battery under **Settings → System → Make and restore a back-up**. You get one file with all measurements; a copy also stays in Home Assistant. Restoring is in the same place. See [08 · Settings and sensors](08-configuration.md#making-and-restoring-a-back-up).

## Removing the app

1. Make a back-up of every battery if you want to keep the measurements.
2. Remove the batteries under **Settings → Devices & services → Battery Capacity Pro**.
3. Remove Battery Capacity Pro in the Marketplace and restart Home Assistant.

The measurements stay in the folder `.storage` of Home Assistant.

Next: [05 · Troubleshooting](05-troubleshooting.md)
