# Intuition-shadow forward update — Dec-27 16:05 UTC

Method: matched shadow scores to later hourly closes; outcome is BTC-adjusted excess return. Observations overlap heavily and are same-regime, so this is model validation telemetry, not evidence for inversion or execution.

|model|horizon|n|corr with BTC-adjusted forward|p|
|---|---:|---:|---:|---:|
|v0.2|1h|94|-0.278|0.0066|
|v0.2|4h|67|-0.454|0.0001|
|v0.3|1h|81|-0.213|0.0563|
|v0.3|4h|54|-0.386|0.0039|
|v0.4|1h|45|-0.050|0.7447|
|v0.4|4h|18|+0.036|0.8859|
|v0.5|1h|45|-0.051|0.7389|
|v0.5|4h|18|-0.038|0.8825|

Interpretation:
1. v0.2/v0.3 were anti-predictive in the first regime: high scores underperformed. They must not influence entries or sizing.
2. v0.4/v0.5 are not yet predictive, but at least the negative correlation disappeared in tiny samples. They remain challengers, not improvements.
3. Do **not** invert v0.2/v0.3 mechanically — a negative correlation discovered post hoc in one regime is exactly the overfitting trap the owner warned about.
4. The correct response is feature-level diagnosis: determine whether anti-predictiveness came from leadership crowding, funding misnormalization, acceptance/chase timing, or structural-bear mean reversion.

## v0.2 component diagnosis, 4h BTC-adjusted (exploratory n67)
- funding_streak component: corr -0.611
- funding_score component: corr -0.472
- leadership component: corr -0.392
- acceptance component: corr -0.254
- liquidity component: corr +0.451
- absorption component: corr -0.018 (no signal)

Likely interpretation: the model over-weighted crowded leadership/negative-funding squeeze narratives in a tape where those assets mean-reverted downward, while liquidity-positive majors held up better. This is regime evidence, not proof the components are universally bad. It directly supports the owner's anti-overfitting constraint: do not invert these into new rules; instead downweight them until multi-regime forward data exists.
