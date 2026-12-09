# Alexa Timer for AWTRIX

[English](README.md) · [Français](README.fr.md)

[![MIT-0](https://img.shields.io/badge/license-MIT--0-blue.svg)](LICENSE) [![Version](https://img.shields.io/badge/version-0.4.0-blue.svg)](CHANGELOG.md) [![Build](https://github.com/Czara/ha-awtrix-alexa-timer/actions/workflows/build.yml/badge.svg)](https://github.com/Czara/ha-awtrix-alexa-timer/actions/workflows/build.yml)

Affichez les comptes à rebours Alexa et Home Assistant sur AWTRIX 3 et AWTRIX NG avec Home Assistant et MQTT.

## Installation rapide

**Français**

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_fr.yaml)

**English**

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_en.yaml)

Prérequis : Home Assistant, MQTT opérationnel, AWTRIX 3 ou NG, et une source de minuteurs : Alexa Media Player (HACS), Alexa Devices ou minuteurs Home Assistant. Importer le Blueprint, créer une automatisation et l’activer. Aucun helper obligatoire, ni Python pour l’utilisateur.

## Fonctionnalités

- Découverte automatique et sélection manuelle des équipements
- Plusieurs sources Alexa et Home Assistant, plusieurs afficheurs, routage global ou par pièce
- Stratégies prochaine échéance, dernier créé et rotation
- Couleurs, icône, progression et alerte configurables
- Deux protocoles MQTT et deux langues
- Générateur Python sans dépendances

## Sources de minuteurs

- `auto` (défaut) : Alexa uniquement, priorité HACS.
- `alexa_media` / `alexa_devices` : intégration Alexa exclusive.
- `timer` : minuteurs Home Assistant classiques, sans Alexa.
- `all` : toutes les sources.
- `timer_list` : expérimental, Home Assistant 2026.12 et intégration compatible nécessaires ; non testé en conditions réelles.

Les minuteurs actifs sont affichés, les réveils Alexa sont exclus. Les minuteurs classiques ont été testés sur AWTRIX 3 et NG. Désactivez les anciennes automatisations concurrentes pour éviter les doublons.

## Documentation

- [Installation](docs/fr/installation.md)
- [Configuration des 23 paramètres](docs/fr/configuration.md)
- [Architecture](docs/fr/architecture.md)
- [Développement et générateur Python](docs/fr/developpement.md)
- [Traduction et ajout de langues](docs/fr/traduction.md)
- [Protocoles MQTT](docs/fr/mqtt.md)
- [Dépannage](docs/fr/depannage.md)
- [Procédure de recette](docs/fr/tests.md)

## Architecture

```mermaid
flowchart LR
 subgraph EXISTING["EXISTANT — Alexa"]
 direction TB
 A["Alexa Media Player (HACS)"] --> F["Filtrage des réveils et rappels"]
 B["Alexa Devices"] --> F
 end
 subgraph NEW["NOUVEAU — Home Assistant 0.4.0"]
 direction TB
 C["Home Assistant Timer (timer)"]
 D["Timer List (timer_list) — expérimental"]
 end
 F --> N["Normalisation des minuteurs"]
 C --> N
 D --> N
 N --> M["Moteur existant"]
 M --> Q["MQTT"]
 Q --> W["AWTRIX 3"]
 Q --> X["AWTRIX NG"]
 classDef existing fill:#dbeafe,stroke:#2563eb,color:#172554
 classDef added fill:#dcfce7,stroke:#16a34a,color:#14532d
 class A,B,F existing
 class C,D added
```

## Développement

```bash
python3 scripts/build.py
python3 scripts/build.py --check
```

Modifier le moteur commun et les catalogues JSON, puis régénérer les fichiers. La génération et la syntaxe YAML/Jinja sont contrôlées par GitHub Actions. Alexa Devices peut ne pas fournir le nom ou la durée initiale du minuteur. Le mode prioritaire est expérimental.

## Assistance et licence

[Issues](https://github.com/Czara/ha-awtrix-alexa-timer/issues) · [Changelog](CHANGELOG.md) · [MIT-0](LICENSE)

Utilisation, modification et redistribution libres sans obligation d’attribution.
