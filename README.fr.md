# Alexa Timer for AWTRIX — 0.3.0 beta

## Français

Remplacer le fichier de la version précédente dans `/config/blueprints/automation/alexa_awtrix/` par le fichier de même nom, puis recharger les automatisations. Les identifiants des 22 paramètres sont conservés. Ne pas activer deux instances avec le même nom d'application sur un afficheur.

Prérequis : MQTT, AWTRIX découvert, Alexa Media Player (recommandé) ou Alexa Devices. Aucun helper. Laisser les listes vides pour la découverte automatique ou sélectionner les appareils/capteurs. Vider le champ icône si 76519 n'est pas installée. Tester d'abord sans priorité.

Le modèle AWTRIX NG sélectionne automatiquement `cmd/apps/pushed/<app>` et `cmd/apps/switch`. AWTRIX 3 conserve `custom/<app>` et `switch` (chemins personnalisables pour AWTRIX 3 uniquement). Les couleurs NG sont hexadécimales, les durées en millisecondes. Expiration automatique : max(10 s, 3 intervalles, durée + 2 s). MQTT non retenu. Suppression par payload vide, répétée lorsque inactif ; à valider sur NG. Priorité expérimentale, désactivée par défaut.

Options : auto préfère Alexa Media Player ; déduplication par nom de périphérique, imparfaite si renommé. Alexa Devices ne fournit que la prochaine échéance dans les relevés disponibles. Progression omise si durée inconnue. Routage all ou room (pièce HA identique). Stratégies nearest, latest, rotation. Identification time, timer, device. Alerte, couleurs, clignotement, fréquence et durée configurables. Préfixe manuel pour un seul afficheur sélectionné ; sinon capteurs mqtt_prefix/device_topic. Debug : résumé toutes les 60 s au niveau debug.

### Recette
Tester un minuteur, deux minuteurs sur un Alexa, plusieurs Alexa, rotation, routage, alerte, annulation, expiration, redémarrage HA, perte MQTT, pause/reprise et priorité. Comparer les échéances à Alexa : le calcul utilise le timestamp du premier minuteur et les écarts remainingTime, précision après pause non validée. Les commandes d'affichage et progression ont été testées séparément sur AWTRIX 3 0.98 et NG 1.3.0 ; le Blueprint complet n'a pas été exécuté dans HA. Suppression, priorité et expiration NG restent à confirmer.

Test de suppression NG dans Outils de développement > Actions :
```yaml
action: mqtt.publish
data:
  topic: VOTRE_PREFIXE/cmd/apps/pushed/alexa_test
  payload: ""
  retain: false
```


## Maintenance
Modifier `src/blueprint.template.yaml` et les fichiers `translations/*.json`, puis exécuter `python scripts/build.py`. Les fichiers générés se trouvent dans `blueprints/`. Ne pas modifier directement ces fichiers. `python scripts/build.py --check` vérifie leur synchronisation. La CI vérifie les fichiers à chaque push et pull request. Les traductions contiennent des fragments YAML (les descriptions multilignes conservent leur indentation). Aucun dépôt distant ni lien d’importation publié.

[English](README.md)
