# MQTT

[Home](../../README.md) · [FR](../fr/mqtt.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

The two firmware generations use distinct protocols. AWTRIX 3: `<PREFIX>/custom/alexa_timer`.

```json
{
  "text": "05:32",
  "color": [
    0,
    136,
    255
  ],
  "duration": 5,
  "lifetime": 10,
  "progress": 55,
  "progressC": [
    0,
    136,
    255
  ]
}
```

AWTRIX NG: `<PREFIX>/cmd/apps/pushed/alexa_timer`

```json
{
  "text": "05:32",
  "textColor": "#0088FF",
  "durationMs": 5000,
  "lifetimeMs": 10000,
  "lifetimeExpiry": "remove",
  "progress": 55,
  "progressColor": "#0088FF"
}
```


Illustrative payloads. Priority selection uses `<PREFIX>/switch` and `<PREFIX>/cmd/apps/switch` respectively. Messages are not retained. Removal uses an empty payload; verify firmware behavior. Lifetime limits stale displays. [AWTRIX NG MQTT documentation](https://blueforcer.github.io/awtrix-ng/esp32/guides/mqtt/).

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)
