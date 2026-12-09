# Architecture

[Accueil](../../README.fr.md) · [EN](../en/architecture.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

Le moteur commun contient le YAML et les expressions Jinja2. Les catalogues JSON contiennent les fragments localisés. Le générateur produit un Blueprint autonome par langue.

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


Home Assistant exécute les fichiers générés, pas Python. Le compte à rebours est calculé localement à partir des échéances Alexa. La découverte MQTT utilise les appareils Blueforcer et les capteurs de préfixe. Alexa Devices peut ne fournir que la prochaine échéance ; la durée et le nom peuvent manquer.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Nouveautés 0.4.0

Le mode `auto` conserve Alexa uniquement. `all` combine Alexa, `timer` et `timer_list`. Les modes `timer` et `timer_list` sélectionnent une source native exclusive. Le nouveau paramètre facultatif `ha_timers` sélectionne les entités natives ; vide = découverte automatique. Seuls les minuteurs actifs sont affichés. Les listes nécessitent Home Assistant 2026.12 et une intégration qui les fournit. La lecture locale `timer_list.get_timers` est effectuée à chaque rafraîchissement si une liste active est sélectionnée. Tester la pause, la reprise, l’ajout de temps, l’annulation, le redémarrage, les réveils Alexa et les anciennes versions HA. Affichage timer validé sur AWTRIX 3 et NG ; timer_list reste expérimental.

https://www.home-assistant.io/integrations/timer_list/
