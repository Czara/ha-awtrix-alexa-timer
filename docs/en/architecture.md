# Architecture

[Home](../../README.md) · [FR](../fr/architecture.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## Runtime infrastructure

All four sources feed the same processing engine.

```mermaid
flowchart TD
 subgraph HA["Home Assistant"]
 A["Alexa Media Player (HACS)"] --> F["Exclude alarms and reminders"]
 B["Alexa Devices"] --> F
 C["Native timers: timer"] --> N
 D["timer_list — experimental"] --> N
 F --> N["Normalize active timers"]
 N --> M["Blueprint — shared engine"]
 M --> S["Selection and routing"]
 S --> P["Countdown, colors, icon and progress"]
 end
 P --> Q["MQTT broker"]
 Q --> W["AWTRIX 3"]
 Q --> X["AWTRIX NG"]
```


Home Assistant runs generated YAML, not Python. Countdown is calculated locally from Alexa and Home Assistant deadlines. MQTT discovery uses Blueforcer devices and prefix sensors. Alexa Devices may expose only the next deadline, without original duration or timer name.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## Source collection

The engine normalizes Alexa sensors and active `timer` entities into a common list (expiry, duration, name, area). Experimental `timer_list` uses the local `timer_list.get_timers` service for active lists. Selection, routing and MQTT publishing are shared.
