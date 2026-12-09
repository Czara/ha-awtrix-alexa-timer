# Installation

[Accueil](../../README.fr.md) · [EN](../en/installation.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Prérequis
Home Assistant, MQTT fonctionnel, AWTRIX 3 ou NG. Alexa est facultatif si vous utilisez les minuteurs natifs. Aucun helper obligatoire ni Python pour l’utilisateur.

## Importation
[![Import Blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FCzara%2Fha-awtrix-alexa-timer%2Fblob%2Fmain%2Fblueprints%2Falexa_timer_fr.yaml)

Dans Paramètres → Automatisations et scènes → Blueprints, importer le [YAML français](https://github.com/Czara/ha-awtrix-alexa-timer/blob/main/blueprints/alexa_timer_fr.yaml). Créer une automatisation, sélectionner les appareils si nécessaire, enregistrer et activer. Lancer un minuteur vocal de deux minutes. Si l’icône manque, vider son champ. Pour mettre à jour, réimporter le Blueprint et contrôler les automatisations existantes.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Minuteur Home Assistant sans Alexa

Dans Paramètres → Appareils et services → Entrées (helpers), créer un minuteur. Dans l’automatisation, choisir la source `timer`, sélectionner éventuellement ce minuteur et les afficheurs. Démarrer le minuteur depuis Home Assistant. Pour combiner Alexa et les minuteurs natifs, choisir `all`. Désactiver les anciennes automatisations concurrentes lors de la mise à jour.
