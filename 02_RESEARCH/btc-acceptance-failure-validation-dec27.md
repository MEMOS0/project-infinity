# BTC round-level acceptance-failure validation — Dec-27

Question: is “BTC closes back below round-level acceptance” a good mechanical risk-off switch for alt positions?

Method: scanned BTC hourly history for upward round-level crosses (45k-50k family in available window), then marked acceptance failure when price closed back below the level within the next few hours. Deduped events within 12h: n18. Forward alt outcomes across 10-asset universe overlap and are same-regime; exploratory only.

## Forward means after failure
|horizon|BTC mean|alts raw mean|alts raw median|alts winrate|alts BTC-adjusted mean|
|---:|---:|---:|---:|---:|---:|
|1h|-0.17%|-0.13%|-0.21%|41%|+0.04pp|
|4h|-0.44%|-0.08%|-0.15%|44%|+0.36pp|
|8h|-0.48%|-0.04%|-0.55%|40%|+0.44pp|
|24h|-0.74%|-0.02%|-0.51%|43%|+0.72pp|

## Interpretation
Acceptance failure is mildly bearish for BTC, but not a clean mechanical alt-exit signal:
- mean alt damage is small relative to realistic round-trip cost;
- medians are negative, so it may reduce noise/tail exposure;
- alts often outperform BTC after the failure even when absolute returns are mixed.

Therefore binary BTC-close risk switches must not automatically liquidate positions without considering position-specific invalidation, cost, time-in-trade, and tail-risk objective. The 14:00 exits were precommitted and must be tracked, but this exact rule is not promoted.
