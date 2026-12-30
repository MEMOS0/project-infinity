# Fresh extreme-negative funding episode validation — exploratory, Dec27 evening

## Motivation
Prior funding validation was dominated by overlapping snapshots and did not separate a fresh transition into extreme negative funding from chronic negative funding. This study reconstructs actual OKX funding prints and treats each funding timestamp as an episode, averaging assets within the same print to reduce cross-asset pseudoreplication.

## Method
- Universe: 19 liquid-ish alt assets.
- Funding normalized to bp-per-8h using observed print spacing (4h assets doubled).
- Extreme negative: <= -1 bp/8h.
- Fresh: current print extreme, previous print not extreme.
- Chronic: current and previous print both extreme.
- Forward returns are BTC-adjusted; episodes thinned by 72h.
- Still exploratory: ~1 month of funding history, small n, multiple-testing risk remains high.

## Core result
Fresh episodes, 72h-thinned:
- fwd24: n10, mean +0.95pp, median +0.92pp, 7/10 positive
- fwd48: n10, mean +2.05pp, median +1.76pp, 8/10 positive
- fwd72: n10, mean +6.31pp, median +3.65pp, 9/10 positive

Chronic episodes, 72h-thinned:
- fwd24: n10, mean +0.37pp, median +0.00pp, 5/10 positive
- fwd48: n10, mean +2.43pp, median +1.80pp, 7/10 positive
- fwd72: n10, mean +2.33pp, median +2.72pp, 8/10 positive

## Delay robustness
For fresh episodes, entering 1h, 2h, or even 4h after the print did not destroy the result. At +4h delayed entry: fwd48 mean +2.49pp and fwd72 mean +6.67pp. Interpretation: this is a slow positioning/short-covering effect, not a latency game. It should be traded patiently if at all.

## Caveats
- n=10 episodes and many episodes contain only one asset.
- STRK +29.9pp is a major outlier, but median/sign consistency remains positive.
- Almost the whole sample is inside a BTC structural-bear regime, so there is no regime contrast yet.
- Results are BTC-adjusted; raw long-only spot PnL can still be negative.
- Not executable yet. This becomes a shadow forward-validation rule first.

## Live implication
ADA/LTC printed fresh extreme funding at 08:00 UTC Dec27 but funding had already normalized/flipped by 16:00. By the evening they had not outperformed BTC, meaning the clean entry window was missed and the signal is stale. No chase.

## Operational response
Created PT11 shadow portfolio and `tools/funding_freshness_shadow.py`: future fresh extreme-negative prints get small shadow entries, max5 concurrent, catastrophic -8% or72h time stop. This is research forward validation, not PT1 execution.

## Controls and mechanism checks
Fresh extreme prints are not simply post-crash mean reversion: episode-average pre24h BTC-adjusted return was mixed (mean +0.94pp, median -0.06pp), and several strong forward winners followed positive pre24h moves.

Neutral-funding control episodes (abs funding <1bp/8h, same universe, episode-clustered, 72h-thinned, avg ~11 assets/episode):
- fwd24 mean +0.11pp/median +0.39pp
- fwd48 mean +0.73pp/median +0.31pp
- fwd72 mean +1.20pp/median +0.40pp

Fresh extreme funding therefore looks stronger than neutral funding in this sample, especially at48-72h. However neutral episodes are more diversified (more assets per timestamp), so variance is not directly comparable. This remains shadow-only until forward validation.

## Live positioning color after the Dec27 16:00 UTC prints
Between 16:00 and19:00 UTC, NEAR OI rose ~2.8% while price rose and funding became less negative; ZEC OI rose only ~1.0% after an intraperiod dip while funding normalized toward zero. PEPE OI rose ~3.0% with still-chronic negative funding, and STRK funding became more negative while OI rose. Interpretation: NEAR/ZEC already experienced partial squeeze/positioning normalization before PT11 entry, while PEPE/STRK still show active short pressure. TAO OI rose ~1.8% with positive funding, supporting the no-chase/crowded-long caution.

## Critical asset-matched control correction — edge mostly erased
The first neutral-control comparison was too optimistic because neutral episodes averaged ~11 assets and diversified away idiosyncratic noise. A stricter same-asset matched-control test was then run: for each asset in the 10 mature fresh episodes, choose the nearest non-extreme funding print for the same asset at least72h away and compare fwd72 BTC-adjusted returns.

Result:
- fresh episode mean fwd72: +6.31pp
- same-asset matched-control mean fwd72: +5.85pp
- episode difference: mean +0.46pp, median -0.37pp, only5/10 positive

Conclusion: most of the apparent fresh-funding edge is confounded by asset/time/regime selection. R-019 remains a legitimate forward-shadow hypothesis, but it is **not** a strong validated edge and must not influence PT1 sizing or entries. PT11/PT12 are now even more important as clean out-of-sample measurements.
