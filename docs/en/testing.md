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

## New in 0.4.0

`auto` retains Alexa-only behavior. `all` combines Alexa, `timer` and `timer_list`. `timer` and `timer_list` select an exclusive native source. The optional `ha_timers` input selects native entities; empty enables discovery. Only active timers are displayed. Lists require Home Assistant 2026.12 and a providing integration. Local `timer_list.get_timers` is called at each refresh when an active list is selected. Test pause, resume, time extension, cancellation, restart, Alexa alarms and older HA versions. Native timer display validated on AWTRIX 3 and NG; timer_list remains experimental.

https://www.home-assistant.io/integrations/timer_list/
