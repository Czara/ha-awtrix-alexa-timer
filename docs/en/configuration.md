# Configuration

[Home](../../README.md) · [FR](../fr/configuration.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

All inputs are optional. Defaults are listed below.

| Input | Default | Purpose |
|---|---|---|
| `awtrix_devices` | [] | Destination displays; empty = discovery |
| `alexa_sensors` | [] | Timer sensors; empty = discovery |
| `source` | auto | auto, alexa_media, alexa_devices |
| `routing` | all | all: all displays; room: same area |
| `strategy` | nearest | nearest: earliest expiry; latest: newest; rotation: alternate |
| `priority` | false | Force app selection (experimental) |
| `icon_id` | 76519 | Installed icon; empty = none |
| `color` | #0088FF | Normal text color |
| `progress` | true | Progress if original duration is known |
| `progress_color` | #0088FF | Progress color |
| `alert` | true | End warning |
| `alert_color` | #FF0000 | Warning color |
| `blink` | false | Blink during warning |
| `label_mode` | time | time, timer, device |
| `app_name` | alexa_timer | Unique app ID per display |
| `custom_path` | custom | AWTRIX 3 publish path |
| `switch_path` | switch | AWTRIX 3 switch path |
| `prefix_override` | vide / empty | Manual prefix, exactly one selected display |
| `debug` | false | Periodic diagnostics |
| `refresh` | 1 s | 1–30 seconds |
| `duration` | 5 s | 1–60 seconds, display and rotation |
| `threshold` | 60 s | 1–600 seconds |

For room routing, assign sensors and displays to Home Assistant areas. Progress represents remaining time. Priority may interrupt normal rotation. Use distinct app names for automations targeting the same display.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## New in 0.4.0

`auto` retains Alexa-only behavior. `all` combines Alexa, `timer` and `timer_list`. `timer` and `timer_list` select an exclusive native source. The optional `ha_timers` input selects native entities; empty enables discovery. Only active timers are displayed. Lists require Home Assistant 2026.12 and a providing integration. Local `timer_list.get_timers` is called at each refresh when an active list is selected. Test pause, resume, time extension, cancellation, restart, Alexa alarms and older HA versions. Native timer display validated on AWTRIX 3 and NG; timer_list remains experimental.

https://www.home-assistant.io/integrations/timer_list/
