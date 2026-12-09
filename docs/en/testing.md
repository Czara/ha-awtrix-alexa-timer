# Testing

[Home](../../README.md) · [FR](../fr/tests.md)

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## Manual acceptance tests
- [ ] Import and enable blueprint
- [ ] Start a two-minute timer
- [ ] Check countdown and normal color
- [ ] Check progress when duration is known
- [ ] Check warning at 60 seconds
- [ ] Check removal on expiry and cancellation
- [ ] Test two timers and all three strategies
- [ ] Test all and room routing
- [ ] Test AWTRIX 3 and NG separately
- [ ] Restart Home Assistant during a timer
- [ ] Test Alexa unavailable
- [ ] Run python3 scripts/build.py --check

Record versions, results and defects. Full acceptance testing has not been performed; the Python check is not a runtime test.

---

[Installation](installation.md) · [Configuration](configuration.md) · [Architecture](architecture.md) · [Development](development.md) · [Translation](translation.md) · [MQTT](mqtt.md) · [Troubleshooting](troubleshooting.md) · [Testing](testing.md)

## 0.4.0 results

User tests on AWTRIX 3 and NG: native display, colors, icon, decreasing progress, pause/resume, cancellation and expiry; Alexa, alarm exclusion and all mode. `timer_list` not tested. CI checks do not replace exhaustive runtime testing.
