# High-volume capitulation systemic validation — Dec27

Status: hypothesis-generating backtest, not executable evidence. Forward-only validation required.

## Setup tested
Universe: 20 liquid-ish crypto assets, ~125d OKX hourly cache.
Event: confirmed 1h candle where trailing4h return <= -0.4%, volume z-score >= +0.5 vs prior24h, then forward outcomes raw and BTC-adjusted.
Main refinement: deep negative candle means trailing4h return < -1.5% and close < open.

## Corrections to earlier R-015 interpretation
- Mild high-volume dumps remain weak/no-edge. After 24h thinning, mild-negative BTC-adjusted fwd4 mean +0.031pp (win46%, p~0.59) and fwd24 mean +0.225pp (win44%, p~0.12). Do not trade mild dumps as capitulation.
- Deep negative high-volume dumps superficially looked strong (thin24 all-regime fwd24 excess +0.768pp, p~0.002), but same-hour clustered mean fell to +0.246pp. Much of the naive edge was crisis-episode weighting/pseudoreplication.

## Regime + systemic interaction
In BTC trailing28d-negative regimes, deep negative high-volume dumps:
- thin24 row-level n526: fwd4 excess +0.291pp/win54%; fwd24 excess +0.778pp/win54%.
- same-hour clustering reduces confidence but systemic episodes remain economically large.
- isolated stress breadth (<3 assets <=-5% trailing24h): n302, fwd24 excess -0.272pp/win47%.
- systemic stress breadth (>=8): n136 rows/37 same-hour episodes; fwd24 same-hour mean +1.99pp/win62%.
- 72h-thinned systemic episodes: n12, fwd24 median +2.756pp, 10/12 positive, trim-no-max mean +2.015pp.

Interpretation: the effect is not generic dip-buying. It appears specifically when broad market stress indicates liquidation/capitulation rather than isolated adverse selection. This converges with R-016 v1.8's systemic-crash refinement, but the trigger is different: R-016 uses severe trailing24h crash; this uses high-volume deep 4h capitulation candles.

## Statistical caution
Many slices were examined. Because of multiple testing and small clustered episode count, p-values are exploratory. This must be forward-validated. It is not enough for normal-size execution.

## Forward validation requirement
The high-volume shadow daemon now tags `stress5_breadth`, `stress3_breadth`, `btc28_pct`, and `systemic_capitulation_candidate` on new events. Measure raw and BTC-adjusted fwd1/4/24h. Promotion requires:
1. at least ~10 independent forward episodes or sufficient pre-registered sample,
2. positive median BTC-adjusted net return after realistic costs,
3. no dependence on one tail episode,
4. liquidity/spread pass,
5. explicit comparison against simply buying BTC or a broad basket during the same crisis.

## Horizon and MFE/MAE geometry
For 72h-thinned systemic episodes (n12 clusters/111 asset rows), BTC-adjusted horizon curve rises slowly: little edge at1-2h, fwd4 cluster median +0.34pp, fwd8 median +1.03pp, fwd24 median +1.8pp, then flattens/decays by36-48h. This is patient crisis mean-reversion, not a scalp.

Row-level practical geometry within24h: MAE mean -3.47%/median -2.71%; MFE mean +5.19%/median +3.89%. Simulated hard stops hurt expectancy: no-stop fwd24 mean +3.77/median +2.61/win85% vs 3% stop mean +2.11/win69% and5% stop mean +2.37/win77%. Mechanical targets reduce tail upside: no-target mean +3.77 vs5% target mean +3.21, though the5% target improves median slightly (+3.06 vs +2.61). Small-n/hypothesis only, but it reinforces the same geometry as R-016: wide/no hard stop, patient time stop, no tight profit target.

## Critical same-episode control check — asset-selection edge not proven
For the 72h-thinned systemic episodes, comparing event assets with same-hour non-event assets weakens the interpretation substantially. In 10 episodes with both groups available, event-minus-nonevent fwd24 mean was -3.76pp and median -0.59pp; only4/10 episodes favored the capitulation assets. One episode had an extreme non-event outlier, but even the median is negative. Interpretation: systemic capitulation timing may mark broad crisis rebound beta, but buying the specific deep-dumped asset does **not** yet prove asset-selection alpha versus buying other liquid assets or a broad basket. This directly parallels the R-016 matched-control falsification. R-017 must remain low-confidence shadow-only.

## Raw-return reality check
BTC-adjusted outperformance does not imply positive spot PnL. In the 12 systemic episodes, the fixed broad basket had BTC-adjusted fwd24 mean +1.19pp/median +0.79pp, but raw fwd24 mean was -0.44% before costs. Event assets had raw mean only +0.07%/median +0.79%/win58% before costs, while BTC itself averaged -1.63%. After realistic roundtrip costs, the absolute edge is not yet executable. This is a crucial distinction: crisis capitulation may improve relative performance versus BTC without producing positive long-only returns. Any promotion must evaluate raw net PnL, not only alpha vs BTC.

## Entry-delay test
Delaying entry by1-4h does not solve the raw-return problem. For event assets, entry+2h to event+24h raw mean -0.13%/median +0.97%/win67%; for fixed basket, raw mean -0.60%/median +0.22%/win58%. Excess vs BTC persists but absolute long-only expectancy remains weak after costs. Therefore PT8/PT9 are measurement portfolios, not precursors to automatic execution.
