# Configuration

[Accueil](../../README.fr.md) · [EN](../en/configuration.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

Tous les paramètres sont facultatifs. Les valeurs par défaut sont indiquées ci-dessous.

| Identifiant | Défaut | Fonction |
|---|---|---|
| `awtrix_devices` | [] | Afficheurs destinataires ; vide = découverte |
| `alexa_sensors` | [] | Capteurs de minuteurs ; vide = découverte |
| `source` | auto | auto, alexa_media, alexa_devices |
| `routing` | all | all : tous ; room : même pièce |
| `strategy` | nearest | nearest : échéance proche ; latest : dernier créé ; rotation : alternance |
| `priority` | false | Force la sélection de l’application (expérimental) |
| `icon_id` | 76519 | Icône installée ; vide = aucune |
| `color` | #0088FF | Couleur normale |
| `progress` | true | Progression si durée initiale connue |
| `progress_color` | #0088FF | Couleur de progression |
| `alert` | true | Alerte de fin |
| `alert_color` | #FF0000 | Couleur d’alerte |
| `blink` | false | Clignotement pendant l’alerte |
| `label_mode` | time | time, timer, device |
| `app_name` | alexa_timer | Identifiant unique par afficheur |
| `custom_path` | custom | Chemin AWTRIX 3 |
| `switch_path` | switch | Chemin de sélection AWTRIX 3 |
| `prefix_override` | vide / empty | Préfixe manuel, un seul afficheur sélectionné |
| `debug` | false | Diagnostic périodique |
| `refresh` | 1 s | 1–30 secondes |
| `duration` | 5 s | 1–60 secondes, affichage et rotation |
| `threshold` | 60 s | 1–600 secondes |

Pour le routage room, attribuer les capteurs et afficheurs à leurs pièces dans Home Assistant. La barre représente le temps restant, pas le temps écoulé. Le mode prioritaire peut interrompre la rotation normale. Utiliser des noms d’application distincts si plusieurs automatisations ciblent le même afficheur.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Nouveautés 0.4.0

Le mode `auto` conserve Alexa uniquement. `all` combine Alexa, `timer` et `timer_list`. Les modes `timer` et `timer_list` sélectionnent une source native exclusive. Le nouveau paramètre facultatif `ha_timers` sélectionne les entités natives ; vide = découverte automatique. Seuls les minuteurs actifs sont affichés. Les listes nécessitent Home Assistant 2026.12 et une intégration qui les fournit. La lecture locale `timer_list.get_timers` est effectuée à chaque rafraîchissement si une liste active est sélectionnée. Tester la pause, la reprise, l’ajout de temps, l’annulation, le redémarrage, les réveils Alexa et les anciennes versions HA. Affichage timer validé sur AWTRIX 3 et NG ; timer_list reste expérimental.

https://www.home-assistant.io/integrations/timer_list/
