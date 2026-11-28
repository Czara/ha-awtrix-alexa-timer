# MQTT

[Accueil](../../README.fr.md) · [EN](../en/mqtt.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)

Les protocoles sont distincts. AWTRIX 3 : `<PREFIX>/custom/alexa_timer`.

```json
{
  "text": "05:32",
  "color": [
    0,
    136,
    255
  ],
  "duration": 5,
  "lifetime": 10,
  "progress": 55,
  "progressC": [
    0,
    136,
    255
  ]
}
```

AWTRIX NG: `<PREFIX>/cmd/apps/pushed/alexa_timer`

```json
{
  "text": "05:32",
  "textColor": "#0088FF",
  "durationMs": 5000,
  "lifetimeMs": 10000,
  "lifetimeExpiry": "remove",
  "progress": 55,
  "progressColor": "#0088FF"
}
```


Exemples indicatifs, non contractuels. La sélection prioritaire utilise respectivement `<PREFIX>/switch` et `<PREFIX>/cmd/apps/switch`. Les messages ne sont pas retenus. La suppression utilise un payload vide ; vérifier le comportement selon firmware. Le lifetime limite les affichages obsolètes. [Documentation AWTRIX NG](https://blueforcer.github.io/awtrix-ng/esp32/guides/mqtt/).

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Développement](developpement.md) · [Traduction](traduction.md) · [MQTT](mqtt.md) · [Dépannage](depannage.md) · [Recette](tests.md)
