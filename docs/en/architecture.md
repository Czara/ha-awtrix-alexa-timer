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

## Source collection

The engine normalizes Alexa sensors and active `timer` entities into a common list (expiry, duration, name, area). Experimental `timer_list` uses the local `timer_list.get_timers` service for active lists. Selection, routing and MQTT publishing are shared.
