# BTC 49.75k acceptance-failure liquidity sweep — Dec27 case study

## Sequence
- 13:30 UTC 5m candle: BTC flash-dumped from ~49.83k to low 49.255k and closed 49.55k.
- 14:00 UTC hourly close printed 49.595.9/49.6k, below the pre-committed 49.75k acceptance-failure threshold.
- SUI/PEPE exits were executed near 14:01 per precommit.
- By 14:15 BTC had already reclaimed ~49.758k; by 14:45 it was ~49.955k.
- Post-exit by 19:10: SUI +0.56%, PEPE +1.56% above exit prices.

## Interpretation
The acceptance failure was real under the pre-committed rule, so the exit was disciplined. But structurally it looked like a liquidity sweep/stop-run rather than durable acceptance failure: one hourly close below threshold was followed by immediate reclamation. This strengthens R-018: exact-level and single-close invalidation can be noise-sensitive.

## Hypothesis refinement
Future BTC-regime invalidation should test **time-confirmed failure**: either
1. two consecutive hourly closes below threshold, or
2. one hourly close below plus failure to reclaim within15-30m, or
3. close below plus alt-specific invalidation also breaking.

Do not adopt yet. Shadow-log all three variants against actual exits. The goal is not to avoid all losses; it is to distinguish durable regime failure from stop-run noise without increasing tail risk.

## Delayed-exit shadow measurements now live
Counterfactual tracker now records whether waiting 15m/30m/1h/2h/4h after each actual exit would have improved execution. First rows:
- VVV hard invalidation exit: delayed exit was worse at every horizon (4h -0.77%), supporting that exit.
- SUI acceptance-failure exit: delayed exit better at every horizon (4h +0.94%).
- PEPE acceptance-failure exit: delayed exit better at every horizon (4h +1.79%).
- ETH operational-correction exit: delayed exit also better (4h +1.04%), though this was not a market-thesis exit.

Preliminary interpretation: the problem is not “all exits are too early.” Hard asset-specific invalidation can be correct, while broad BTC liquidity-sweep exits need time confirmation. This distinction is exactly what R-018 forward validation must preserve.
