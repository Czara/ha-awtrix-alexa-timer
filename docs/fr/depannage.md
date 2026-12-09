# Dépannage

[Accueil](../../README.fr.md) · [EN](../en/troubleshooting.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

| Symptôme | Action |
|---|---|
| Aucun afficheur | Vérifier MQTT, découverte et préfixe |
| Aucun minuteur | Vérifier la source choisie, les capteurs Alexa ou les entités natives actives |
| Deux compteurs ou couleurs incohérentes | Désactiver les automatisations concurrentes ; supprimer les anciennes applications MQTT si nécessaire |
| Minuteur natif absent | Choisir timer ou all ; vérifier état active et sélection ha_timers |
| timer_list absent | Vérifier le fournisseur compatible ; support expérimental |
| Icône absente | Installer l’icône ou vider le champ |
| Pas de progression | Vérifier la durée initiale, souvent absente avec Alexa Devices |
| Mauvaise pièce | Vérifier les affectations Home Assistant |
| Rotation interrompue | Désactiver priority |
| Trafic élevé | Augmenter refresh |
| Génération en erreur | Vérifier les clés et fragments YAML |

Activer debug et consulter les journaux Home Assistant. Pour une [issue](https://github.com/Czara/ha-awtrix-alexa-timer/issues), joindre versions, étapes, résultat attendu et observé, logs anonymisés ; ne jamais joindre de secrets MQTT.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

Désactivez les anciennes automatisations ciblant les mêmes minuteurs et afficheurs pour éviter les doubles comptes à rebours.
