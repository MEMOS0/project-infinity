# WEEKEND/MONDAY TIMING REPLICATION — 2026-12-27 04:54 UTC

Initial belief: after big weekend pumps, Monday fades (based on TAO 4/4, avg -4.8%). Extended replication contradicts generalization.

Method: paginated OKX 4h history (~18 weekends per asset where available), assets TAO/ZEC/NEAR/ALGO/STRK/VVV/CC/BTC. Weekend defined Sat00→Mon00 UTC. Monday decomposed into early Mon00-08 and late Mon08-24.

## pooled results
- all weekends n=140: Monday full-day mean +1.87%, winrate 58%
- weekend gain >3% n=31: full Monday mean +2.88%, winrate 68%
- weekend gain >3%: early Monday mean +2.10%, winrate 71%; late Monday mean +0.86%, winrate 68%
- weekend gain >5%: early +2.61%, winrate 64%; late -0.39%, winrate 57%
- weekend loss <-3%: full Monday mean +3.69%, winrate 75%

## interpretation
The general Monday-fade claim is not validated. If anything, weekend strength often continues into early Monday, with late-day deceleration only after very large (>5%) weekends. The original TAO observation may have been regime-specific, magnitude/threshold-specific, timezone-specific, or small-n noise.

## caveats
- cross-asset rows share the same weekends, so effective independent sample is smaller than n=140
- mean returns are regime-dependent; this sample covers a specific alt rotation period
- does not invalidate pre-committed risk exits; it invalidates using 'Monday fade' as a standalone short/exit rule

## decision consequence
Do not exit positions merely because it is Monday. Use price acceptance, orderflow, catalyst state, and invalidation levels instead. If sizing weekend momentum, watch late-Monday decay after >5% weekend gains rather than assuming morning weakness.


## pseudoreplication control — 2026-12-27 04:56 UTC
To reduce cross-asset correlation, rows were aggregated into one cross-asset mean per weekend (n=18 independent weekends). Result remains contrary to Monday-fade:
- all weekends: early Monday mean +1.01%, winrate 72%
- cross-asset weekend gain >3% (n=6): early Monday mean +2.04%, winrate 100%; late Monday +0.91%
- cross-asset weekend gain >5% (n=3): early Monday mean +2.52%, winrate 100%; late Monday +1.47%

This strengthens the correction: the generalized Monday-fade belief is not merely a pseudoreplication artifact. It is unsupported in this sample. Historical cache saved under 03_MARKET_INTELLIGENCE/cache/.
