# H-CATSQZ: Catalyst-squeeze hypothesis — registered 2026-12-29 17:00 UTC

## Observation motivating this (NOT evidence — the trigger case)
STRK v0.14 vote 2026-12-29: funding negative (-8.96bp easing to -3.78bp/8h) into a scheduled positive-expected catalyst (support ~91%). Price action: -14.7% bleed in 48h pre-event, then +14% squeeze in 6h through the event, resolution upward. Mechanism story: crowded shorts into positive outcome = forced covering.

## Hypothesis (forward-testable)
When ALL conditions hold:
1. funding <= -2bp/8h normalized in 24h before a SCHEDULED catalyst
2. catalyst has measurable public expectation of positive outcome (vote support, consensus)
3. price bled >= -8% in 72h before the event (shorts comfortable)
Then: from T-6h to T+24h the asset outperforms BTC by > +2pp median.

## Anti-overfitting guards
- This is ONE observation. Registration does not make it a rule.
- Need >= 5 forward instances before any sizing decision.
- Must compare against control: negative funding + NO catalyst (should not squeeze the same way).
- The entry timing question (T-6h? T-24h? post-event?) is deliberately NOT pre-answered — measure first, no backward curve-fit.

## Measurement protocol
- Every scheduled catalyst in universe gets the funding/bleed/expectation triple recorded at T-24h automatically.
- Outcomes measured at T+6h, T+24h, T+72h xs vs BTC.
- STRK Dec-29 is episode ZERO (the trigger) — it does NOT count toward the validation sample.
