# Microstructure short-label exploration — first forward sample

Owner standard: exploratory only. Observations overlap heavily and cover roughly one day/regime. Nothing here is executable alone.

## Method
- 96 short-horizon feature labels across ALGO/CC/NEAR/STRK/TAO/VVV/ZEC.
- Targets: forward 1h/4h excess vs BTC.
- No independent holdout yet; overlapping labels mean effective n is far below nominal n.

## Bucket results: excess vs BTC, percentage points

|feature bucket|fwd1 n / mean / median / win|fwd4 n / mean / median / win|
|---|---|---|
|negative funding|32 / +1.286 / +0.355 / 75%|32 / +0.774 / +0.163 / 53%|
|positive funding|61 / +0.061 / -0.060 / 48%|61 / -0.097 / -0.251 / 33%|
|buy share >55%|33 / +0.939 / +0.076 / 52%|33 / +0.900 / +0.298 / 58%|
|buy share <45%|32 / +0.175 / +0.144 / 62%|32 / -0.092 / -0.048 / 34%|
|significant depth positive|28 / +0.394 / +0.144 / 54%|28 / +0.137 / -0.266 / 29%|
|significant depth negative|18 / +0.034 / +0.176 / 56%|18 / +0.441 / +0.676 / 72%|

## Correlation snapshot
- funding_bp vs fwd1h excess: -0.491 (negative funding associated with better returns)
- depth10_significant_mean vs fwd1h excess: +0.437
- buy_share_100 vs fwd4h excess: +0.343
- ret_4h vs fwd1h +0.336 but vs fwd4h -0.239: possible short momentum then reversal

## Interpretation
1. Negative funding again looks useful, but this sample is overlapping and one-regime; it does not override the statistical validation downgrade.
2. Strong buy aggression may have 4h continuation value, unlike the earlier generic breakout-chasing rule. This is a hypothesis worth forward-testing.
3. Depth alone is ambiguous: positive significant depth helps 1h slightly, negative significant depth looked better at 4h, possibly passive absorption. No simple rule.

## Next validation
Pre-register a shadow-only combined score using negative funding + positive buy aggression, but do not trade it. Evaluate next 20-50 non-overlapping labels. If positive, only then consider probe-sized execution.

## update at n=110 unique feature/symbol labels — still overlapping/exploratory

BTC-adjusted continuous correlations:

|variable / horizon|corr|raw p|n|
|---|---:|---:|---:|
|funding_bp vs fwd1h excess|-0.343|0.0003|107|
|rel_btc_1h vs fwd4h excess|-0.280|0.0031|110|
|buy_share_100 vs fwd4h excess|+0.223|0.0355|89|

Categorical:
- fwd1h negative funding n43 mean +0.969pp vs positive funding n64 mean +0.055pp.
- fwd4h negative funding n43 mean +0.975pp vs positive n64 mean +0.862pp — funding edge mostly disappears at 4h.
- fwd4h buyshare>55 n37 mean +1.485pp vs buyshare<45 n59 mean +0.804pp.

Multiple-testing note across the 10 continuous variable/horizon tests: funding-vs-1h and short-term-relative-strength-mean-reversion survive strict BH q10 thresholds; buy-aggression-vs-4h is marginal but does not clearly pass after correction. The sample is still overlapping and regime-clustered, so these are hypothesis upgrades, not execution rules.

Interpretation: short-horizon negative funding and mean-reversion after immediate outperformance are the most promising microstructure hypotheses. They must be tested on non-overlapping forward windows before sizing influence.

## approximate non-overlap sanity check
A crude 4h-per-asset spacing filter currently leaves only n7 labels. Signs are unstable and insignificant (example: rel_btc_1h corr vs fwd4h becomes +0.408, p0.364, opposite the overlapping estimate). This does not refute the hypotheses yet; it proves the overlapping sample cannot yet justify execution. Continue collection.

## Funding-normalization correction — Dec-27 12:38 UTC
Earlier microstructure validation used raw `funding_bp` across assets. This was methodologically invalid for cross-asset comparison because OKX funding intervals differ by asset/regime (1h/4h/8h). The validator now uses `funding_bp_per8h` only. Historical feature rows do not have that normalized field, so funding microstructure evidence intentionally resets to n=0 and must recollect forward rather than mixing incompatible units. Other non-funding microstructure series remain usable.
