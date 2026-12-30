# Post-large-up-day follow-through — exploratory Dec-27

Question: after a large daily gain, is next-day continuation positive enough to justify momentum chasing?

Method: approximate daily bars from OKX hourly history, last ~50 days where available. Event: daily open-to-close gain >5%. Outcome: next day open-to-close. Small samples, overlapping consecutive events in some assets, regime-clustered.

|asset|n|next-day mean|next-day median|interpretation|
|---|---:|---:|---:|---|
|TAO|4|-1.31%|-1.62%|weak evidence against chasing big daily moves|
|STRK|7|-4.23%|-5.73%|strongly negative mean/median but huge-volatility regime and overlapping cases|
|ALGO|8|+2.15%|-1.76%|mean/median divergence; no clean edge|

## Consequence
This supports the existing anti-chase discipline, especially for TAO/STRK after large daily moves. It does not justify shorting because spot-only long system and sample are small. It also means acceptance-triggered probes must have strong flow/catalyst justification; acceptance alone is insufficient.
