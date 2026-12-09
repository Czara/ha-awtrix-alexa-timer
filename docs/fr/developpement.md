# Développement

[Accueil](../../README.fr.md) · [EN](../en/development.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Prérequis
Git et Python 3 ; aucune dépendance pip.

```bash
git clone https://github.com/Czara/ha-awtrix-alexa-timer.git
cd ha-awtrix-alexa-timer
python3 scripts/build.py
python3 scripts/build.py --check
```


Sous Windows, utiliser `python` ou `py -3`. Modifier le moteur dans `src/blueprint.template.yaml`, jamais uniquement les YAML générés. Le script remplace les marqueurs par les valeurs JSON et écrase les sorties. `--check` compare les sorties sans écrire.

```bash
git add src translations blueprints
git commit -m "Update blueprint"
git push origin main
```

GitHub Actions lance le contrôle sur push et pull request. Ce contrôle ne valide pas le comportement Home Assistant. La synchronisation initiale du dépôt reste à confirmer.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Génération des Blueprints

```mermaid
flowchart TD
 A[Shared YAML template] --> D[build.py]
 B[fr.json] --> D
 C[en.json] --> D
 D --> E[Blueprint FR]
 D --> F[Blueprint EN]
```
