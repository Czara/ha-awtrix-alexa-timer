# Alexa Timer for AWTRIX — 0.3.0 beta

[Français](README.fr.md)


Replace the existing YAML with the same filename under `/config/blueprints/automation/alexa_awtrix/`, then reload automations. All 22 input IDs are preserved. Do not run two instances with the same app name on one display.

Requires MQTT, discovered AWTRIX, Alexa Media Player (recommended) or Alexa Devices. No helpers. Empty device/sensor lists enable discovery. Clear icon if 76519 is not installed. Start with priority disabled.

NG model automatically uses `cmd/apps/pushed/<app>` and `cmd/apps/switch`, hexadecimal colors and millisecond durations. AWTRIX 3 keeps `custom/<app>` and `switch` (path overrides apply only to AWTRIX 3). Lifetime is max(10 seconds, three refresh intervals, duration + 2 seconds). Non-retained MQTT; repeated empty payload deletion when idle, unverified on NG. Priority is experimental and off by default.

Auto prefers Alexa Media Player; deduplication uses device names and may fail after renaming. Native Alexa Devices only exposes next expiry in supplied samples. Progress omitted if duration unknown. Routing all/room, strategies nearest/latest/rotation, labels time/timer/device. Configurable colors, alert, blink, refresh and duration. Manual prefix requires one selected display; otherwise mqtt_prefix/device_topic sensors. Debug summary every 60 seconds at debug level.

Test single/multiple timers, multiple Alexa devices, rotation, room routing, alert, cancellation, expiry, HA restart, MQTT loss, pause/resume and priority. Compare expiry against Alexa: calculation anchors on next sensor timestamp and remainingTime differences; pause accuracy unverified. Separate display/progress commands passed on AWTRIX 3 0.98 and NG 1.3.0. Full blueprint has not run in HA. NG deletion, priority and lifetime still require testing. See deletion example above.

Reference: https://blueforcer.github.io/awtrix-ng/esp32/guides/mqtt/


## Maintenance
Edit `src/blueprint.template.yaml` and `translations/*.json`, then run `python scripts/build.py`. Generated files are in `blueprints/`; do not edit them directly. Run `python scripts/build.py --check` to check synchronization. CI checks on push and pull request. Translation values are YAML fragments; preserve multiline indentation. No remote repository or import URL has been published.
