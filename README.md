# Alexa Timer for AWTRIX

[English](README.md) · [Français](README.fr.md)

[![MIT-0](https://img.shields.io/badge/license-MIT--0-blue.svg)](LICENSE) [![Version](https://img.shields.io/badge/version-0.4.0-blue.svg)](CHANGELOG.md) [![Build](https://github.com/Czara/ha-awtrix-alexa-timer/actions/workflows/build.yml/badge.svg)](https://github.com/Czara/ha-awtrix-alexa-timer/actions/workflows/build.yml)

Display Alexa countdown timers on AWTRIX 3 and AWTRIX NG with Home Assistant and MQTT.

## Quick installation

**Français**

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_fr.yaml)

**English**

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_en.yaml)

Requirements: Home Assistant, working MQTT, AWTRIX 3 or NG, Alexa Media Player (HACS) or Alexa Devices. Import the blueprint, create an automation and enable it. No mandatory helpers or Python for end users.

## Features

- Automatic discovery and manual device selection
- Multiple Alexa devices and displays, global or room routing
- Earliest, latest and rotation strategies
- Configurable colors, icon, progress and warning
- Two MQTT protocols and two languages
- Dependency-free Python generator

## Documentation

- [Installation](docs/en/installation.md)
- [All 23 configuration inputs](docs/en/configuration.md)
- [Architecture](docs/en/architecture.md)
- [Development and Python generator](docs/en/development.md)
- [Translation and new languages](docs/en/translation.md)
- [MQTT protocols](docs/en/mqtt.md)
- [Troubleshooting](docs/en/troubleshooting.md)
- [Acceptance testing](docs/en/testing.md)

## Architecture

```mermaid
flowchart TD
 A[Shared YAML template] --> D[Python build]
 B[FR JSON] --> D
 C[EN JSON] --> D
 D --> E[FR Blueprint]
 D --> F[EN Blueprint]
 E --> G[Home Assistant]
 F --> G
 G --> H[MQTT]
 H --> I[AWTRIX 3]
 H --> J[AWTRIX NG]
```

## Development

```bash
python3 scripts/build.py
python3 scripts/build.py --check
```

Edit the shared template and JSON catalogs, then regenerate outputs. Beta: exact repository synchronization and full Home Assistant acceptance testing remain unverified. Alexa Devices may not expose timer names or original durations. Priority mode is experimental.

## Support and license

[Issues](https://github.com/Czara/ha-awtrix-alexa-timer/issues) · [Changelog](CHANGELOG.md) · [MIT-0](LICENSE)

Free use, modification and redistribution without attribution requirements.

## New in 0.4.0

`auto` retains Alexa-only behavior. `all` combines Alexa, `timer` and `timer_list`. `timer` and `timer_list` select an exclusive native source. The optional `ha_timers` input selects native entities; empty enables discovery. Only active timers are displayed. Lists require Home Assistant 2026.12 and a providing integration. Local `timer_list.get_timers` is called at each refresh when an active list is selected. Test pause, resume, time extension, cancellation, restart, Alexa alarms and older HA versions. Native timer display validated on AWTRIX 3 and NG; timer_list remains experimental.

https://www.home-assistant.io/integrations/timer_list/

**Important:** disable older automations targeting the same timers and displays to avoid duplicate countdowns. `timer_list` support remains experimental and has not been runtime-tested.
