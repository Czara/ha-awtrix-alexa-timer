# Architecture

[Home](../../README.md) · [FR](../fr/architecture.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## Runtime infrastructure

All four sources feed the same processing engine.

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


Home Assistant runs generated YAML, not Python. Countdown is calculated locally from Alexa and Home Assistant deadlines. MQTT discovery uses Blueforcer devices and prefix sensors. Alexa Devices may expose only the next deadline, without original duration or timer name.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## Source collection

The engine normalizes Alexa sensors and active `timer` entities into a common list (expiry, duration, name, area). Experimental `timer_list` uses the local `timer_list.get_timers` service for active lists. Selection, routing and MQTT publishing are shared.
