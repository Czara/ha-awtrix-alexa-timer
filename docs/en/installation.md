# Installation

[Home](../../README.md) · [FR](../fr/installation.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## Requirements
Home Assistant, working MQTT, AWTRIX 3 or NG. Alexa is optional when using native timers. No mandatory helpers or Python for end users.

## Import
[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_en.yaml)

Open Settings → Automations & scenes → Blueprints and import the [English YAML](https://github.com/Czara/ha-awtrix-alexa-timer/blob/main/blueprints/alexa_timer_en.yaml). Create an automation, select devices if needed, save and enable it. Start a two-minute voice timer. Clear the icon field if the icon is missing. To update, reimport the blueprint and review existing automations.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## Home Assistant timer without Alexa

In Settings → Devices & services → Helpers, create a timer. In the automation select source `timer`, optionally select that timer and displays. Start the timer in Home Assistant. Use `all` to combine Alexa and native timers. Disable overlapping older automations when upgrading.
