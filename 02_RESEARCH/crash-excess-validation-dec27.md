# Severe-crash mean reversion — BTC-adjusted validation, Dec-27

Method: 10-asset liquid OKX universe, hourly candles (~1500h). Event = asset trailing 24h return <= threshold; non-overlap enforced per asset for 24h. Outcome = forward 24h return minus same-window BTC return. Cross-asset events can still overlap in market-wide crashes, so this is not fully independent.

## Pooled results

| threshold | n | raw fwd24 mean | BTC-adjusted excess mean | excess median | excess winrate | t-test p |
|---|---:|---:|---:|---:|---:|---:|
| <=-8% | 104 | +1.02% | **+2.31pp** | +1.55pp | 62.5% | 0.0095 |
| <=-10% | 71 | +2.36% | **+3.74pp** | +2.02pp | 71.8% | 0.0109 |
| <=-15% | 19 | +3.08% | +3.17pp | +1.25pp | 57.9% | 0.286 |

## Asset dispersion at <=-8% excess
Positive: VVV n18 mean +4.59pp/win72%, ZEC n17 +2.37/71%, SUI n7 +2.67/57%, TAO n8 +2.12/75%, ETH n7 +1.30/86%, NEAR n14 +0.95/57%, SOL n6 +1.63/67%.
Negative: ALGO n8 mean -2.07pp/win38%. STRK n19 mean +3.45pp but median -0.39pp/win47%, so mean is right-tail driven.

## Robustness
Leave-one-out means at <=-8% stay positive (+1.83pp to +2.67pp), so the pooled edge does not depend on one asset. However asset selection remains decisive: ALGO fails, STRK is unreliable/median-negative, and cross-asset market-crash overlap inflates effective sample size.

## Execution interpretation
This is materially stronger than the high-volume mild-dump hypothesis because it survives BTC-adjustment. Still not executable as a blanket rule: entry must be asset-specific, severe (prefer <=-10%), liquidity/cost-aware, and forward-validated. Best current use is as a watchlist trigger for VVV/ZEC/SUI/TAO/ETH/NEAR/SOL after <=-10% 24h crashes, not immediate blind buying.

## MFE/MAE and execution geometry — decisive
For <=-10% events n71:
- MFE mean +7.87%, median +4.83%
- MAE mean -5.86%, median -4.78%
- endpoint fwd24 raw mean +2.36%, BTC-adjusted excess mean +3.74pp

Tight or moderate fixed TP/SL grids destroy the edge:
- TP2/SL1.5 mean +0.32% before costs
- TP3/SL2 mean -0.24%
- TP4/SL2.5 mean -0.43%
- TP5/SL3 mean -0.53%

Time geometry:
- +1h raw mean -0.02%; +2h -0.35%; +4h -0.35%
- +8h +1.03%; +12h +1.30%; +24h +2.36%
- BTC-adjusted excess grows to +1.20pp at 8h, +1.90pp at 12h, +3.74pp at 24h

Delayed-entry residuals from event time to event+24h:
- enter +1h: raw mean +2.39%, excess +3.86pp
- enter +2h: raw mean +2.73%, excess +3.89pp
- enter +4h: raw mean +2.80%, excess +3.64pp
- enter +8h: raw mean +1.40%, excess +2.60pp

Catastrophic-stop simulations with 24h time exit:
- stop6 mean +0.69% (too tight)
- stop8 mean +1.30%
- stop10 mean +1.61%
- stop12 mean +1.52%

Interpretation: severe-crash reversion is a patient 8-24h edge, not a scalp. The first 2-4 hours are often flat/negative, so delayed confirmation entry is compatible with — and possibly improves — the edge. Fixed moderate stops are structurally wrong because normal post-crash noise is large. Any future executable design must use small size, wide/catastrophic invalidation or explicit time-stop logic, and delayed entry. Forward shadow remains mandatory.

## Liquidity feasibility snapshot (normal conditions, not crash conditions)
Current 10bp one-sided depth/spread:
- ETH: spread ~0.06bp, depth ~$337k bid / $368k ask — excellent
- SOL: ~1.65bp, ~$75k/$79k — good
- ZEC: ~1.48bp, ~$38k/$29k — good
- SUI: ~1.74bp, ~$21k/$7k — adequate but asymmetric
- NEAR: ~4.56bp, ~$29k/$15k — adequate but costly
- TAO: ~1.63bp, ~$6k/$3k — moderate/thin for size
- VVV: ~6.23bp, only ~$0.9k/$0.9k within10bp — strongest backward excess but weakest execution feasibility

This creates a key anti-overfitting constraint: do not select VVV merely because backward excess is strongest if live liquidity cannot support the trade. During actual crashes spreads/depth will likely worsen, so VVV requires extra-small size or exclusion unless depth improves.

Multiple-testing note: across the three threshold tests, <=-8% and <=-10% pass a simple BH q10 screen (p=0.0095/0.0109), while <=-15% does not. This strengthens but does not validate the hypothesis because cross-asset observations are correlated.

## Regime dependence
All <=-10% events in the validation window occurred while BTC's trailing 28d return was negative. Therefore the edge is validated only as a **structural-bear crash-rebound** phenomenon, not as a universal bull-market or sideways-market rule.

Within the sample:
- BTC trailing 7d negative: n67 excess mean +3.64pp/win70%
- BTC trailing 7d positive: only n4 excess mean +5.33pp/win100% — far too small to trust
- BTC trailing 28d positive: n0

Regime conclusion: R-016 must remain tagged `structural_bear` until forward evidence exists in other regimes. It is not a universal “buy every crash” rule.

## Event-management simulation, hourly path, net of 0.30% round-trip cost
This is a coarse path simulation, not execution proof. Intra-hour sequence is unknown, so stop-first conservative ordering was used where relevant.

|rule|net mean|median|win|worst|interpretation|
|---|---:|---:|---:|---:|---|
|hold 24h|+2.06%|+1.27%|59%|-19.9%|best mean but catastrophic tail remains|
|hard stop -8%|+1.00%|+0.92%|52%|-8.3%|tail cut, but mean halved|
|hard stop -10%|+1.31%|+1.16%|58%|-10.3%|tail cut, still large mean sacrifice|
|TP +5 / stop -10|+0.17%|+2.82%|61%|-10.3%|classic fixed geometry destroys mean despite high winrate|
|TP +8 / stop -10|+0.74%|+1.27%|59%|-10.3%|take-profit caps too much of the edge|
|trail 4 after +6|-0.05%|+1.72%|61%|-19.9%|tight trailing gets whipsawed; mean destroyed|
|trail 5 after +8|+0.68%|+1.72%|61%|-19.9%|still inferior to simple 24h hold|
|trail 5 after +8 + stop -10|+0.52%|+1.27%|59%|-10.3%|tail capped but too much upside lost|
|time exit 8h|+0.73%|+0.20%|54%|-11.0%|edge needs time|
|time exit 12h|+1.00%|+0.76%|56%|-14.0%|better than 8h but below 24h|

Design implication: R-016 must not use conventional tight TP/SL. The strongest initial design is delayed entry, 18-24h time stop, wide/catastrophic invalidation, and small sizing. A fixed-profit target or tight trailing stop is exactly the kind of plausible but harmful rule the owner warned about.

## Delayed-entry endpoint grid, BTC-adjusted forward-to-event+24h
|entry delay|n|mean excess|median|win|
|---:|---:|---:|---:|---:|
|0h|71|+3.74pp|+2.02pp|72%|
|1h|71|+3.86pp|+2.62pp|66%|
|2h|71|+3.89pp|+2.50pp|68%|
|4h|71|+3.64pp|+1.94pp|68%|
|6h|71|+3.22pp|+1.73pp|69%|
|8h|71|+2.60pp|+1.21pp|68%|

The +2h delay looks marginally best on mean/median, but differences among 0-4h are small. This supports a patient confirmation window rather than immediate knife-catching. It does not justify optimizing precisely to +2h; the executable shadow can use +2h as pre-registered center, with acceptable +2-4h execution window.

## Wide catastrophic-stop sensitivity
Even wide hard stops sacrificed more mean than they protected in this sample:

|hard stop|net mean|median|win|worst|stop hits|
|---:|---:|---:|---:|---:|---:|
|none|+2.06%|+1.27%|59%|-19.9%|0|
|-8%|+1.00%|+0.92%|52%|-8.3%|18|
|-10%|+1.31%|+1.16%|58%|-10.3%|10|
|-12%|+1.22%|+1.16%|58%|-12.3%|8|
|-15%|+1.10%|+1.16%|58%|-15.3%|5|
|-20%|+2.06%|+1.27%|59%|-20.3%|1|

Implication: catastrophic hard stops are not automatically optimal in crash mean reversion because the edge is created partly by surviving deep adverse excursions. Risk must instead come from small position sizing, asset/liquidity whitelist, delayed entry, portfolio-level exposure caps, and time stop. This does **not** mean unlimited risk tolerance; it means stop placement must be justified by path data, not comfort.

## Liquidity/core subset check
- All events: n71 mean +3.74pp/win72%
- Excluding unstable STRK: n58 mean +2.87pp/win76%
- Excluding STRK+VVV: n48 mean +2.21pp/win75%
- Liquid core ETH/SOL/ZEC only: n21 mean +3.27pp/win81%

This is encouraging for the liquidity whitelist, but n21 is small and ZEC dominates the core sample. It does not justify normal sizing. It does justify prioritizing liquid/core crashes in forward validation over illiquid right-tail names.

## Multiple-testing note on crash thresholds
Within the three-threshold family:
- <=-8%: n104 mean +2.31pp, t2.64/p0.00954
- <=-10%: n71 mean +3.74pp, t2.62/p0.01088
- <=-15%: n19 mean +3.17pp, t1.10/p0.28592

Benjamini-Hochberg q10 within this small family would retain the <=-8% and <=-10% results, but the samples overlap heavily and share the same structural-bear window. This is not independent replication. Forward validation remains mandatory.

## Overlap thinning check
Clustering same-asset events occurring within 24h leaves n67 clusters from n71 raw events, so hourly event overlap is not the main driver here:
- first-event-per-cluster: mean +3.93pp, win72%, t2.62/p0.0109
- cluster-average: mean +4.28pp, win72%, t2.94/p0.0045

This reduces concern about within-asset duplicate windows. It does **not** remove cross-asset correlation or the single-regime problem: many events share the same market-wide crash/rebound days.

## Cross-asset clustering check — stricter independence view
Clustering events within 24h across **all assets** leaves only n18 market-crash clusters. Cluster-average forward excess:
- mean +3.38pp
- median +3.58pp
- win78%
- t2.38/p0.0294

This is still directionally positive but much weaker statistically because the effective independent sample is market episodes, not individual asset rows. It barely passes a small-family BH threshold and remains confined to one structural-bear window. Therefore R-016 confidence must be treated as **promising but low-to-moderate**, not strong.

## Isolated vs co-crash structure
Only 3 asset-rows were isolated single-asset crashes within their 24h cross-asset cluster; 68 rows occurred during co-crash episodes. Therefore the measured effect is primarily a **market-wide crash rebound with alt beta/outperformance**, not evidence about idiosyncratic single-asset crashes. BTC adjustment removes market beta in return terms, but does not make the episodes independent.
