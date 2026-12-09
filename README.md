# Alexa Timer for AWTRIX

[English](README.md) · [Français](README.fr.md)

[![MIT-0](https://img.shields.io/badge/license-MIT--0-blue.svg)](LICENSE) [![Version](https://img.shields.io/badge/version-0.4.0-blue.svg)](CHANGELOG.md) [![Build](https://github.com/Czara/ha-awtrix-alexa-timer/actions/workflows/build.yml/badge.svg)](https://github.com/Czara/ha-awtrix-alexa-timer/actions/workflows/build.yml)

Display Alexa and Home Assistant countdown timers on AWTRIX 3 and AWTRIX NG with Home Assistant and MQTT.

## Quick installation

**Français**

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_fr.yaml)

**English**

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_en.yaml)

Requirements: Home Assistant, working MQTT, AWTRIX 3 or NG, and a timer source: Alexa Media Player (HACS), Alexa Devices or Home Assistant timers. Import the blueprint, create an automation and enable it. No mandatory helpers or Python for end users.

## Features

- Automatic discovery and manual device selection
- Multiple Alexa and Home Assistant timer sources and displays, global or room routing
- Earliest, latest and rotation strategies
- Configurable colors, icon, progress and warning
- Two MQTT protocols and two languages
- Dependency-free Python generator

## Timer sources

- `auto` (default): Alexa only, prefer HACS.
- `alexa_media` / `alexa_devices`: exclusive Alexa integration.
- `timer`: classic Home Assistant timers, no Alexa required.
- `all`: all sources.
- `timer_list`: experimental, requires Home Assistant 2026.12 and a compatible provider; not runtime-tested.

Only active timers are displayed; Alexa alarms are excluded. Classic timers were tested on AWTRIX 3 and NG. Disable overlapping older automations to avoid duplicate countdowns.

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
flowchart LR
 subgraph EXISTING["EXISTING — Alexa"]
 direction TB
 A["Alexa Media Player (HACS)"] --> F["Exclude alarms and reminders"]
 B["Alexa Devices"] --> F
 end
 subgraph NEW["NEW — Home Assistant 0.4.0"]
 direction TB
 C["Home Assistant Timer (timer)"]
 D["Timer List (timer_list) — experimental"]
 end
 F --> N["Timer normalization"]
 C --> N
 D --> N
 N --> M["Existing engine"]
 M --> Q["MQTT"]
 Q --> W["AWTRIX 3"]
 Q --> X["AWTRIX NG"]
 classDef existing fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef added fill:#dcfce7,stroke:#16a34a,color:#14532d
 class A,B,F existing
 class C,D added
```

## Development

```bash
python3 scripts/build.py
python3 scripts/build.py --check
```

Edit the shared template and JSON catalogs, then regenerate outputs. GitHub Actions checks generated files and YAML/Jinja syntax. Alexa Devices may not expose timer names or original durations. Priority mode is experimental.

## Support and license

[Issues](https://github.com/Czara/ha-awtrix-alexa-timer/issues) · [Changelog](CHANGELOG.md) · [MIT-0](LICENSE)

Free use, modification and redistribution without attribution requirements.
