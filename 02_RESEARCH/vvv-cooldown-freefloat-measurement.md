# VVV COOLDOWN/FREE-FLOAT MEASUREMENT — 2026-12-27 05:52 UTC

I initially read the cooldown spike as straightforwardly bearish. A timestamp-aligned 90d study gives a more nuanced result:

## measured relationships (overlapping daily observations, exploratory not proof)
- free-float 3d growth:
  - lowest/free-float shrinking: fwd7 mean +9.45%, win 76%
  - highest/free-float expanding: fwd7 mean -2.29%, win 35%
- total-staked 3d change:
  - strongest staking growth: fwd7 mean +9.66%, win 77%
  - staking decline: fwd7 mean -3.21%, win 32%
- cooldown wave alone is inconsistent:
  - low cooldown: fwd7 +6.42%, win64%
  - mid cooldown: fwd7 -1.59%, win36%
  - high cooldown: fwd7 +3.97%, win54%

## current timestamp-aligned state
- 3d free float: **down ~0.84%** (bullish)
- 3d total staked: **up ~0.72%** (bullish)
- 3d cooldown wave: **up ~10.8%** to ~484k VVV (warning, but not decisive alone)
- 3d price: +1.17%

Interpretation: the earlier warning was too strong because point-count interpolation over irregular 5.4h/daily mixed series distorted the 7d change. Current staking/free-float state is actually constructive, while elevated cooldown remains a supply-overhang warning. This supports keeping the small VVV position but not adding.

## methodology lesson
VeniceStats chart series are not uniformly spaced; never compute N-day changes by array offsets. Use timestamp alignment.
