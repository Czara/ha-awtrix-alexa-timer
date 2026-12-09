# Recette

[Accueil](../../README.fr.md) · [EN](../en/testing.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Recette manuelle
- [ ] Importer et activer le Blueprint
- [ ] Lancer un minuteur de deux minutes
- [ ] Vérifier le décompte et la couleur normale
- [ ] Vérifier progression si durée connue
- [ ] Vérifier alerte à 60 secondes
- [ ] Vérifier disparition à la fin et après annulation
- [ ] Tester deux minuteurs et les trois stratégies
- [ ] Tester routage all et room
- [ ] Tester AWTRIX 3 et NG séparément
- [ ] Redémarrer Home Assistant pendant un minuteur
- [ ] Tester Alexa indisponible
- [ ] Exécuter python3 scripts/build.py --check

Consigner versions, résultats et anomalies. La recette complète n’a pas été exécutée ; ne pas assimiler le contrôle Python à une validation fonctionnelle.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

## Nouveautés 0.4.0

Le mode `auto` conserve Alexa uniquement. `all` combine Alexa, `timer` et `timer_list`. Les modes `timer` et `timer_list` sélectionnent une source native exclusive. Le nouveau paramètre facultatif `ha_timers` sélectionne les entités natives ; vide = découverte automatique. Seuls les minuteurs actifs sont affichés. Les listes nécessitent Home Assistant 2026.12 et une intégration qui les fournit. La lecture locale `timer_list.get_timers` est effectuée à chaque rafraîchissement si une liste active est sélectionnée. Tester la pause, la reprise, l’ajout de temps, l’annulation, le redémarrage, les réveils Alexa et les anciennes versions HA. Affichage timer validé sur AWTRIX 3 et NG ; timer_list reste expérimental.

https://www.home-assistant.io/integrations/timer_list/
