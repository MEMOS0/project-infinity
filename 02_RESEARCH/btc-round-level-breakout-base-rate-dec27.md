# BTC round-level breakout base rate — exploratory, Dec-27

Method: hourly BTC close crossing above a round $500 level after the prior 24h had stayed below that level (+0.5% tolerance). Clustered to one event per 24h to reduce overlap.

Clustered sample n8:
- forward4h mean +0.41%, median +0.54%, winrate 75%
- forward24h mean +0.40%, median +0.36%, winrate 62%

Caveats: tiny sample, strong path dependence, current 30d window includes a major rebound, and round levels are partly arbitrary. This is hypothesis-grade, not a validated rule.

Decision relevance: if BTC confirms above 50k, the cleanest expression may be BTC itself rather than correlated alt beta, because BTC is leading and microstructure/liquidity are best. Any trade remains probe-grade and short-horizon unless acceptance persists.
