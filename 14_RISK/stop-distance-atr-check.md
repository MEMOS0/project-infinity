# STOP DISTANCE vs ATR CHECK — 2026-12-27 04:50 UTC

Current open-position stop distances are tight relative to 4h volatility:
- NEAR stop distance 1.63% vs mean 4h ATR ~2.27%, median ~1.93%
- VVV stop distance 2.23% vs mean 4h ATR ~2.80%, median ~2.54%

Implication: both stops can be hit by ordinary noise, not only thesis invalidation. This is accepted deliberately for now because position sizes are small and the exits produce information; but the PT3 exact-rule backtest already showed tight symmetric stops destroy raw mean-reversion edge.

Rule forming: future stop placement must be benchmarked against ATR. A stop inside ~1x 4h ATR is a noise-sensitive stop and needs either smaller size, structural-level justification, or re-entry plan.
