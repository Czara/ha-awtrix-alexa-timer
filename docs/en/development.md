# Development

[Home](../../README.md) · [FR](../fr/developpement.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## Requirements
Git and Python 3; no pip dependencies.

```bash
git clone https://github.com/Czara/ha-awtrix-alexa-timer.git
cd ha-awtrix-alexa-timer
python3 scripts/build.py
python3 scripts/build.py --check
```


On Windows use `python` or `py -3`. Edit `src/blueprint.template.yaml`, not just generated YAML. The generator substitutes JSON fragments and overwrites outputs. `--check` compares outputs without writing.

```bash
git add src translations blueprints
git commit -m "Update blueprint"
git push origin main
```

GitHub Actions runs the check on pushes and pull requests. It is not a Home Assistant runtime test. Initial repository synchronization remains unverified.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## Blueprint generation

```mermaid
flowchart TD
 A[Shared YAML template] --> D[build.py]
 B[fr.json] --> D
 C[en.json] --> D
 D --> E[Blueprint FR]
 D --> F[Blueprint EN]
```
