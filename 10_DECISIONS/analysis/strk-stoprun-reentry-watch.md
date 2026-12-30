# SETUP-14 — STRK STOP-RUN RE-ENTRY WATCH — machine-generated precommitment

The runner stop was hit by a single high-volume 1m wick below an obvious structural level, followed by immediate recovery. That does not automatically prove a stop-run, but it invalidates treating the wick as clean thesis failure.

No immediate revenge re-entry. Re-entry is allowed only on acceptance:

- confirmed 1h close back above 0.0650
- volume z positive
- aggregate 50bp depth imbalance positive
- funding still not crowded long
- size small (~$15) because vote is consensus and supply-discipline/sell-news risk remains
- invalidation 0.0618, wide enough to respect ATR/noise rather than sitting at the obvious stop shelf
- t1 0.0677, t2 0.075

If price never reclaims 0.065, no trade. If it reclaims weakly without depth/volume, no trade.

## stricter manual-committee amendment

Because the lower-wick study found no generic reversal edge, a single 1h reclaim close is insufficient for re-entry. Manual committee may only consider re-entry if ALL of the following occur:

- first 1h close above 0.065
- next 1h candle holds above roughly 0.0645 (successful retest/hold, not just a wick reclaim)
- aggregate 50bp depth imbalance remains positive
- buy aggression improves toward/above 50% on the last100 sample
- no BTC breakdown below 49.28k
- any re-entry is capped at $15 and must place invalidation below the reclaim wick/structure, not merely at a round number

This turns a weak candle pattern into an acceptance test rather than revenge re-entry.

## crowding check

Latest thematic basket data shows STRK already ~+103% over 30d with ~23.5% volume/market-cap turnover, far hotter than ZEC/ALGO. This is strong validation for requiring a second-hour acceptance test before re-entry: the asset has leadership but is also the most crowded/overheated candidate in the basket.

## manual committee scoring template when trigger logs

Score quickly, do not narrate:

1. Reclaim quality: first close >0.065 plus next-hour hold >0.0645?
2. Participation: buy share >=45% and depth50 imbalance positive?
3. Positioning: negative funding streak still >=8?
4. Market regime: BTC above49.28k and no 1h rejection?
5. Event risk: Dec-29 vote expectations and Jan-15 unlock acknowledged?
6. Execution: spread/depth sufficient for $15, stop below reclaim wick rather than round level?

Minimum for re-entry: 5/6 yes, max $15. Otherwise watch only.

## executable plan if second-hour acceptance passes

If confirmed 08:00 UTC close is above 0.0645 and orderflow remains positive, open only a $15 manual probe. Invalidation: 0.0632, below the current 0.06339 reaction wick. T1: 0.0675. T2: 0.0710. No larger size because liquidity score is poor, spread is wide, and the asset is crowded after +103%/30d.
