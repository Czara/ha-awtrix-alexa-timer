# Architecture

[Accueil](../../README.fr.md) · [EN](../en/architecture.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Infrastructure fonctionnelle

Les quatre sources alimentent le même moteur de traitement.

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


Home Assistant exécute les fichiers générés, pas Python. Le compte à rebours est calculé localement à partir des échéances Alexa et Home Assistant. La découverte MQTT utilise les appareils Blueforcer et les capteurs de préfixe. Alexa Devices peut ne fournir que la prochaine échéance ; la durée et le nom peuvent manquer.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Collecte des sources

Le moteur normalise les capteurs Alexa et les entités `timer` actives en une liste commune (échéance, durée, nom, pièce). Le mode expérimental `timer_list` utilise le service local `timer_list.get_timers` pour les listes actives. La sélection, le routage et la publication MQTT restent communs.
