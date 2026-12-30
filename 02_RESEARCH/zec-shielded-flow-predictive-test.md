# ZEC SHIELDED-FLOW PREDICTIVE TEST — machine-generated 2026-12-27 07:33 UTC

The public ZecStats API exposes a full shield/deshield flow CSV beginning 2026-06-29. Aligning 179 overlapping daily observations with OKX daily ZEC candles overturns the naive thesis and reveals a possible inverse signal.

## next-day results

| group | n | next-day mean | winrate | median |
|---|---:|---:|---:|---:|
| positive net shielding | 92 | -0.35% | 51% | +0.21% |
| negative net shielding | 87 | +1.55% | 59% | +1.14% |
| top net-shielding quartile | 45 | -1.02% | 47% | -0.59% |
| bottom net-shielding quartile | 45 | +1.36% | 56% | +1.00% |
| large positive >5k ZEC | 9 | -1.09% | 33% | -2.33% |
| large negative <-5k ZEC | 11 | +0.87% | 45% | -0.85% |

Correlation: net flow vs same-day return only +0.047; net flow vs next-day return -0.082. The inverse relation is not just a contemporaneous mechanical artifact.

## horizon persistence for quartiles

| horizon | top-net mean/win | bottom-net mean/win |
|---|---|---|
| 1d | -1.02% / 47% | +1.36% / 56% |
| 2d | -0.92% / 45% | +1.37% / 58% |
| 3d | -1.76% / 36% | +0.96% / 59% |
| 5d | -3.74% / 35% | +2.73% / 53% |

## controls / robustness checks

- Bottom-net outperformed top-net both when the same day was up (+1.11% vs -1.67% next-day) and when the same day was down (+1.62% vs -0.27%).
- Versus BTC next-day, negative-net days showed mean excess +1.60%, median +1.41%, 62% positive-excess rate. Bottom-net quartile mean excess +1.90%, median +1.14%, 62% positive.
- In BTC-up days both groups rose, but bottom-net still beat top-net (+4.79% vs +3.47%). In BTC-down days both fell, but bottom-net fell less (-1.15% vs -4.29%).

## statistical-strength caveat

The next-day bottom-net minus top-net spread is about +2.37 percentage points, but the simple Welch-style t statistic is only ~1.6. That is suggestive, not decisive. Daily autocorrelation/regime clustering further weakens effective sample size. Therefore this is a forward-test candidate, not an established edge.

## monthly stability check

The inverse spread is not stable across the whole six-month sample. It is strongest in November-December 2026, while August showed the opposite sign and September was positive for both groups. Therefore the candidate may be regime-specific to the current privacy/speculation market structure rather than a timeless ZEC law.

## mechanism hypothesis — not proof

Negative shielding may reflect coins moving toward transparent/exchange-tradable form during speculative demand, while strong positive shielding may occur after rallies as profit warehousing or migration rather than fresh demand. This is plausible but not proven.

## trading rule candidate — forward validation only

Do not use positive shielded inflow as a bullish timing trigger. Candidate inverse rule: if ZEC prints bottom-quartile/strongly negative daily net shielding while price structure is not breaking down, that may be a contrarian short-term bullish signal. This must be forward-tested and cannot yet justify trades alone.

Current implication: ZEC was correctly closed. Re-entry requires either fresh structural acceptance or a forward-validated inverse-flow setup.
