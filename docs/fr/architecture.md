# Architecture

[Accueil](../../README.fr.md) · [EN](../en/architecture.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Infrastructure fonctionnelle

Les quatre sources alimentent le même moteur de traitement.

```mermaid
flowchart TD
 subgraph HA["Home Assistant"]
 A["Alexa Media Player (HACS)"] --> F["Filtrage des réveils et rappels"]
 B["Alexa Devices"] --> F
 C["Minuteurs natifs : timer"] --> N
 D["timer_list — expérimental"] --> N
 F --> N["Normalisation des minuteurs actifs"]
 N --> M["Blueprint — moteur commun"]
 M --> S["Sélection et routage"]
 S --> P["Décompte, couleurs, icône et progression"]
 end
 P --> Q["Broker MQTT"]
 Q --> W["AWTRIX 3"]
 Q --> X["AWTRIX NG"]
```


Home Assistant exécute les fichiers générés, pas Python. Le compte à rebours est calculé localement à partir des échéances Alexa et Home Assistant. La découverte MQTT utilise les appareils Blueforcer et les capteurs de préfixe. Alexa Devices peut ne fournir que la prochaine échéance ; la durée et le nom peuvent manquer.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Collecte des sources

Le moteur normalise les capteurs Alexa et les entités `timer` actives en une liste commune (échéance, durée, nom, pièce). Le mode expérimental `timer_list` utilise le service local `timer_list.get_timers` pour les listes actives. La sélection, le routage et la publication MQTT restent communs.
