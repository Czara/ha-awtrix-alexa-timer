# Architecture

[Home](../../README.md) · [FR](../fr/architecture.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

The shared template contains YAML and Jinja2 logic. JSON catalogs hold localized fragments. The generator produces a standalone blueprint per language.

```mermaid
flowchart TD
 A[Template YAML] --> D[build.py]
 B[fr.json] --> D
 C[en.json] --> D
 D --> E[Blueprint FR]
 D --> F[Blueprint EN]
 E --> G[Home Assistant]
 F --> G
 G --> H[MQTT]
 H --> I[AWTRIX 3]
 H --> J[AWTRIX NG]
```


Home Assistant runs generated YAML, not Python. Countdown is calculated locally from Alexa deadlines. MQTT discovery uses Blueforcer devices and prefix sensors. Alexa Devices may expose only the next deadline, without original duration or timer name.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## New in 0.4.0

`auto` retains Alexa-only behavior. `all` combines Alexa, `timer` and `timer_list`. `timer` and `timer_list` select an exclusive native source. The optional `ha_timers` input selects native entities; empty enables discovery. Only active timers are displayed. Lists require Home Assistant 2026.12 and a providing integration. Local `timer_list.get_timers` is called at each refresh when an active list is selected. Test pause, resume, time extension, cancellation, restart, Alexa alarms and older HA versions. Native timer display validated on AWTRIX 3 and NG; timer_list remains experimental.

https://www.home-assistant.io/integrations/timer_list/
