# CROSS-SECTIONAL RELATIVE-STRENGTH MOMENTUM STUDY — 2026-12-27 06:12 UTC

Universe: ZEC/TAO/NEAR/ALGO/STRK/VVV/SUI/SOL vs BTC, daily candles, 96 overlapping observations.

Rule tested: rank assets by prior 5d return; compare forward 3d excess return vs BTC for top-2, middle, bottom-2.

| group | forward 3d excess vs BTC | winrate |
|---|---:|---:|
| top-2 strongest | **+2.95pp** | 57% |
| middle | +0.41pp | 45% |
| bottom-2 weakest | +0.78pp | 46% |

Persistence check: top-2 effect was stable across first/second half (+3.06pp and +2.84pp). Bottom-2 was regime-unstable (-1.27pp first half, +2.83pp second half), so mean-reversion is less reliable than leadership.

## implications
- Relative-strength leadership is a real candidate edge in this narrative-driven universe.
- This supports holding STRK/ZEC leadership rather than rotating into laggards purely because they are 'cheaper'.
- It does **not** mean chase every breakout: entry timing still matters, and prior breakout backtests were negative. The correct synthesis is: use cross-sectional leadership to choose the asset, then use structure/flow to time entry.
- Overlapping observations and narrative-regime dependence remain important caveats; forward validation required.

## Forward shadow check — Dec27 20:45 UTC (~14h)
PT6 entered the then-top leadership pair ZEC/STRK at06:21 UTC. Since then BTC +1.86%, ZEC +1.35% (-0.51pp BTC-adjusted), STRK -4.49% (**-6.35pp BTC-adjusted**). This is early single-window evidence, but it currently contradicts the historical top-2 leadership edge and reinforces the original caveat: leadership alone is not enough when the leader is already crowded/event-priced. Entry timing, catalyst freshness, funding, and acceptance remain necessary.

## Stronger non-overlap / regime validation — Dec27 evening
Rebuilt daily candles from 187d hourly cache and thinned events every3d (32 independent-ish events). The broad top-2 effect weakened materially:
- thin top2 mean +2.53pp but median only +0.12pp / 52% win;
- thin middle mean +0.70pp; bottom mean +0.40pp;
- in structural-bear periods (`BTC28<-10%`), top2 mean +2.20pp but middle +2.68pp and bottom +2.47pp — **no asset-selection edge**;
- current-like bear-rebound subsample was tiny (n3 events) and cannot rescue the rule.

Asset-specific results are heterogeneous: VVV top-leadership looked strong (n12 mean +5.57pp/median +5.28/75% win), NEAR positive but modest median, while ZEC/TAO/SOL/SUI did not show robust leadership continuation. STRK mean positive only because of outliers; median was -3.35pp.

Conclusion: the earlier simple top-2 leadership result was mostly overlapping-sample/fat-tail/regime artifact. Leadership remains a context variable, not a standalone executable selection rule. This helps explain PT6's forward failure in ZEC/STRK. Do not use leadership alone for PT1 entries.
