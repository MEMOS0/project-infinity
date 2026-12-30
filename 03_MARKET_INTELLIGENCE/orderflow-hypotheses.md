# ORDERFLOW HYPOTHESES — first live baseline

Created automatically after first flow probe; exact prediction rows P-010/P-011 registered in predictions.jsonl.

## baseline observations
- TAO: last100 trade buy-share ~79%, visible near-support bid depth meaningful, price hovering just above invalidation. Hypothesis: aggressive buyers are defending 181-182; if true, TAO should reclaim 184 before losing 181.
- NEAR: last100 trade sell-share ~93%, yet price stable and 10bp visible bid depth about 2x ask depth. Hypothesis: passive absorption is absorbing market sells; if true, NEAR should hold above 2.14 for 24h.
- ZEC: sell-share ~66% while price stable near 800. Ambiguous: either passive absorption or distribution into bids. No prediction yet — need repeated snapshots.

## measurement design
Flow collector now snapshots spread/depth/trade aggression every 15min. When P-010/P-011 resolve, compare outcome against these snapshots. Goal is not to validate a story; it is to learn whether orderflow imbalance has predictive value in this specific crypto regime.

## caution
Last100-trade windows are activity-dependent and small-sample. Visible depth can be spoofed or pulled. These are hypotheses, not evidence. Confidence deliberately low (0.54-0.56).


## live update � 2026-12-27 03:24 UTC
TAO initial buy aggression did NOT persist. Latest sample: last100 buy share fell to ~32%, price slipped toward invalidation 181. Passive bid depth below 181.5 increased, but aggressive buyers disappeared. This weakens the naive version of P-010 (buyshare >65% near support = reliable bounce). Important early lesson: orderflow signals decay within minutes and passive depth can be spoofed; use confirmation/change-in-aggression, not a single snapshot.
