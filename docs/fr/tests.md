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

## Résultats 0.4.0

Tests utilisateur sur AWTRIX 3 et NG : affichage natif, couleurs, icône, progression décroissante, pause/reprise, annulation et fin ; Alexa et exclusion des réveils, mode all. `timer_list` non testé. Les contrôles CI ne remplacent pas une recette exhaustive.
