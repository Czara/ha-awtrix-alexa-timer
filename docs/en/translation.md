# Translation

[Home](../../README.md) · [FR](../fr/traduction.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

Template markers look like `@@icon_id.name@@`. JSON keys must exactly match the markers. Example fragment:

```json
{
  "icon_id.name": "Icon (optional)"
}
```


To add Spanish:
```bash
cp translations/en.json translations/es.json
# Translate every value in es.json
python3 scripts/build.py
python3 scripts/build.py --check
```

PowerShell: `Copy-Item translations/en.json translations/es.json`. Output: `blueprints/alexa_timer_es.yaml`. Preserve keys, technical options, identifiers and YAML indentation. Description values may contain escaped multiline fragments. Home Assistant does not automatically select a blueprint language.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)
