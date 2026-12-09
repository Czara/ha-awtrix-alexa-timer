# Troubleshooting

[Home](../../README.md) · [FR](../fr/depannage.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

| Symptom | Action |
|---|---|
| No display | Check MQTT, discovery and prefix |
| No timer | Check Alexa timestamp sensors and selected integration |
| Missing icon | Install icon or clear field |
| No progress | Check original duration, often absent with Alexa Devices |
| Wrong room | Check Home Assistant area assignments |
| Interrupted rotation | Disable priority |
| Excess traffic | Increase refresh |
| Build failure | Check keys and YAML fragments |

Enable debug and inspect Home Assistant logs. When opening an [issue](https://github.com/Czara/ha-awtrix-alexa-timer/issues), include versions, reproduction steps, expected and actual results, sanitized logs; never include MQTT secrets.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

Disable older automations targeting the same timers and displays to avoid duplicate countdowns.
