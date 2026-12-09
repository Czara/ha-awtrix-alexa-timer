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

## Collecte des sources

Le moteur normalise les capteurs Alexa et les entités `timer` actives en une liste commune (échéance, durée, nom, pièce). Le mode expérimental `timer_list` utilise le service local `timer_list.get_timers` pour les listes actives. La sélection, le routage et la publication MQTT restent communs.
