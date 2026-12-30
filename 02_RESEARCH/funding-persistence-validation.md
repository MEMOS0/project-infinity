# FUNDING-PERSISTENCE VALIDATION — 2026-12-27 06:38 UTC

A direct historical test of OKX realized funding persistence was run across STRK/NEAR/VVV/ZEC/TAO, using funding-rate history and forward 24h spot returns. n=469 overlapping event observations.

| condition | n | fwd24 mean | winrate | median |
|---|---:|---:|---:|---:|
| negative current funding | 162 | +1.43% | 56% | +0.88% |
| deep negative funding | 115 | +2.04% | 61% | +1.51% |
| negative streak 2+ settlements | 102 | +2.10% | 57% | +1.49% |
| negative streak 4+ settlements | 65 | +2.76% | 63% | +3.06% |
| positive/crowded funding | 195 | +0.46% | 51% | +0.09% |

Asset-specific for negative streak 2+:
- STRK: n=65, mean +2.56%, winrate 63%
- ZEC: n=11, mean +2.96%, winrate only 45%
- VVV: n=9, mean +2.02%, winrate 56%
- TAO: n=14, mean -0.12%, winrate 43%
- NEAR: insufficient sample and weak

## interpretation
Funding persistence is meaningfully better evidence than a single negative funding print. It is especially supportive for STRK, where negative funding has persisted and historical response has been positive. This strengthens the STRK pilot's positioning leg.

## caveats
Overlapping observations, recent-regime dependence, small asset-specific samples, and funding is still not causal by itself. Use as a positioning modifier inside structure/flow setups, not a standalone buy signal.
