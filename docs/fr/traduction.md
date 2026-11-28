# Traduction

[Accueil](../../README.fr.md) · [EN](../en/translation.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

Les marqueurs du moteur ont la forme `@@icon_id.name@@`. Les clés JSON doivent correspondre exactement aux marqueurs. Exemple de fragment :

```json
{
  "icon_id.name": "Icône (facultatif)"
}
```


Pour ajouter l’espagnol :
```bash
cp translations/en.json translations/es.json
# Traduire toutes les valeurs dans es.json
python3 scripts/build.py
python3 scripts/build.py --check
```

Sous PowerShell : `Copy-Item translations/en.json translations/es.json`. Le fichier produit est `blueprints/alexa_timer_es.yaml`. Préserver les clés, identifiants, options techniques et indentation YAML. Les valeurs de description peuvent contenir des fragments multilignes échappés. Home Assistant ne choisit pas automatiquement la langue.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)
