# Alexa Timer for AWTRIX

[English](README.md) · [Français](README.fr.md)

[![MIT-0](https://img.shields.io/badge/license-MIT--0-blue.svg)](LICENSE) [![Version](https://img.shields.io/badge/version-0.4.0-blue.svg)](CHANGELOG.md) [![Build](https://github.com/Czara/ha-awtrix-alexa-timer/actions/workflows/build.yml/badge.svg)](https://github.com/Czara/ha-awtrix-alexa-timer/actions/workflows/build.yml)

Affichez les comptes à rebours Alexa sur AWTRIX 3 et AWTRIX NG avec Home Assistant et MQTT.

## Installation rapide

**Français**

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_fr.yaml)

**English**

[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_en.yaml)

Prérequis : Home Assistant, MQTT opérationnel, AWTRIX 3 ou NG, Alexa Media Player (HACS) ou Alexa Devices. Importer le Blueprint, créer une automatisation et l’activer. Aucun helper obligatoire, ni Python pour l’utilisateur.

## Fonctionnalités

- Découverte automatique et sélection manuelle des équipements
- Plusieurs Alexa et afficheurs, routage global ou par pièce
- Stratégies prochaine échéance, dernier créé et rotation
- Couleurs, icône, progression et alerte configurables
- Deux protocoles MQTT et deux langues
- Générateur Python sans dépendances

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
flowchart TD
 A[Shared YAML template] --> D[Python build]
 B[FR JSON] --> D
 C[EN JSON] --> D
 D --> E[FR Blueprint]
 D --> F[EN Blueprint]
 E --> G[Home Assistant]
 F --> G
 G --> H[MQTT]
 H --> I[AWTRIX 3]
 H --> J[AWTRIX NG]
```

## Développement

```bash
python3 scripts/build.py
python3 scripts/build.py --check
```

Modifier le moteur commun et les catalogues JSON, puis régénérer les fichiers. Version bêta : la synchronisation exacte du dépôt et la recette complète Home Assistant restent à valider. Alexa Devices peut ne pas fournir le nom ou la durée initiale du minuteur. Le mode prioritaire est expérimental.

## Assistance et licence

[Issues](https://github.com/Czara/ha-awtrix-alexa-timer/issues) · [Changelog](CHANGELOG.md) · [MIT-0](LICENSE)

Utilisation, modification et redistribution libres sans obligation d’attribution.

## Nouveautés 0.4.0

Le mode `auto` conserve Alexa uniquement. `all` combine Alexa, `timer` et `timer_list`. Les modes `timer` et `timer_list` sélectionnent une source native exclusive. Le nouveau paramètre facultatif `ha_timers` sélectionne les entités natives ; vide = découverte automatique. Seuls les minuteurs actifs sont affichés. Les listes nécessitent Home Assistant 2026.12 et une intégration qui les fournit. La lecture locale `timer_list.get_timers` est effectuée à chaque rafraîchissement si une liste active est sélectionnée. Tester la pause, la reprise, l’ajout de temps, l’annulation, le redémarrage, les réveils Alexa et les anciennes versions HA. Affichage timer validé sur AWTRIX 3 et NG ; timer_list reste expérimental.

https://www.home-assistant.io/integrations/timer_list/

**Important :** désactivez les anciennes automatisations ciblant les mêmes minuteurs et afficheurs pour éviter les doubles comptes à rebours. Le support `timer_list` reste expérimental et non testé en conditions réelles.
