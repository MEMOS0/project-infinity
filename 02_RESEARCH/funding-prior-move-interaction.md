# FUNDING x PRIOR-MOVE INTERACTION STUDY — 2026-12-27 03:31 UTC

## method
Pooled TAO/NEAR/ZEC/ALGO. 35 funding observations per asset max, aligned to exact hourly candles. Conditions measured at funding timestamps; forward returns over 8h/24h. Rows overlapping and autocorrelated — exploratory, not yet proof.

## pooled result (n=128)
Negative funding:
- prior24h mean -0.82%
- forward8h +0.99%
- forward24h +3.31%
- 24h winrate 66%

Nonnegative funding:
- prior24h mean +2.02%
- forward8h +0.30%
- forward24h +0.80%
- 24h winrate 53%

## crucial interaction
Negative funding + prior24h down (n=16): forward24h mean +6.58%, winrate 75%.
Negative funding + prior24h up (n=13): forward24h mean -0.70%, winrate 54%.
Positive funding + prior down: +0.60%, winrate 50%.
Positive funding + prior up: +0.92%, winrate 54%.

## interpretation
The edge is NOT "negative funding is always bullish." It is conditional: negative funding after a decline implies shorts are paying while price already fell — potential squeeze/mean-reversion fuel. Negative funding after a rise does not show the same edge.

## current application
At measurement time:
- NEAR realized funding negative, prior24h approximately -0.76% — valid conditional setup support.
- ALGO prior24h down but current-period funding mixed/positive — weaker/inconsistent signal.
- TAO prior24h up and funding positive — no squeeze edge.

## limitations
Small sample, overlapping observations, shared market regime, no transaction-cost modeling. This is a hypothesis refined enough for pre-registration, not a proven edge.

## ZEC replication addendum — 15:05 UTC
A fresh ZEC-specific check directionally confirms the interaction: negative funding after prior24h up had n8 fwd24 mean -2.88%, median -2.61%, winrate 12%, while negative funding after prior24h down was mixed/right-tail (mean +2.33%, median -2.72%, win42%). Thus the interaction remains one of the more durable framing rules, but even the favorable down-state is not robust enough for standalone sizing.
