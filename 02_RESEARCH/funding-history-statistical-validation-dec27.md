# Funding-history statistical validation — Dec-27

Purpose: apply owner-required measurement trust standard to the earlier asset-specific funding lesson.

## Method
- Source: OKX funding-rate-history plus OKX hourly history candles.
- Window with overlapping price coverage: SUI/ALGO 2026-11-24 08:00 UTC through 2026-12-26 08:00 UTC; STRK 2026-12-10 20:00 UTC through 2026-12-26 08:00 UTC.
- Forward return: approximately 24h close-to-close from funding print, excess over same-window BTC return.
- Both all overlapping 8h events and a non-overlapping 00:00 UTC daily subset reported.
- Limitations: hourly alignment approximation, short regime window, overlapping observations inflate t-stats, non-overlap subset reduces n sharply.

## Results: BTC-adjusted forward 24h excess, percentage points

|asset|class|all overlapping n/mean/median/win/t|daily non-overlap n/mean/median/win/t|interpretation|
|---|---|---|---|---|
|SUI|negative funding|36 / +0.663 / +0.649 / 55.6% / 1.35|12 / +0.500 / +0.335 / 50.0% / 0.57|weak, not significant|
|SUI|extreme negative <-0.5bp|11 / +2.260 / +2.039 / 90.9% / 3.73|5 / +2.479 / +2.039 / 80.0% / 1.92|best support, but only marginal after non-overlap|
|SUI|positive funding|61 / -0.111 / -0.485 / 41.0% / -0.36|20 / -0.016 / -0.593 / 30.0% / -0.03|no positive edge|
|ALGO|negative funding|67 / +1.684 / +1.049 / 61.2% / 1.38|22 / +3.082 / +1.545 / 68.2% / 1.16|suggestive, not significant|
|ALGO|extreme negative <-0.5bp|53 / +0.611 / +0.401 / 54.7% / 0.45|17 / +0.312 / +0.394 / 58.8% / 0.12|weak/no standalone edge|
|ALGO|positive funding|30 / +1.815 / -1.464 / 43.3% / 0.94|10 / -1.265 / -1.464 / 40.0% / -2.03|contradictory/unstable; small non-overlap inverse|
|STRK|negative funding|75 / +1.456 / +1.275 / 53.3% / 1.58|15 / +1.582 / -1.083 / 46.7% / 0.67|not reliable; median flips negative in non-overlap|
|STRK|extreme negative <-0.5bp|68 / +1.085 / +0.672 / 51.5% / 1.15|13 / +0.642 / -1.083 / 46.2% / 0.32|not reliable|
|STRK|positive funding|19 / +6.398 / +5.716 / 63.2% / 3.13|1 / +15.773 / +15.773 / 100% / NA|strong in overlapping rally regime but non-overlap unusable|

## Corrections to earlier lesson
1. SUI broad negative-funding evidence is weaker than initially stated. The valid edge is concentrated in the extreme-negative bucket, and even there non-overlap significance is only marginal.
2. ALGO negative-funding evidence is suggestive but not statistically strong. It should not justify more than a small probe even if technicals align.
3. STRK negative funding remains non-edge. STRK positive funding looked strong during the rally regime, but the non-overlapping sample is too small to validate.

## Confidence grades
- SUI extreme negative funding: weak-to-moderate, suitable only for small measurement probes.
- ALGO negative funding: weak.
- STRK positive funding continuation: weak-to-moderate regime observation, not a general rule.

## Rule consequence
Funding can influence weighting but cannot independently trigger normal-sized positions. Any funding-based entry must remain probe-sized until forward out-of-sample validation accumulates.

## VVV addendum
Window 2026-12-10 20:00 UTC through 2026-12-26 08:00 UTC, 94 overlapping funding events with price coverage.

- Negative funding: all-overlap n16, BTC-adjusted mean +2.962pp, median +2.478pp, win68.8%, t1.63; daily non-overlap n2 only.
- Extreme negative: all-overlap n10, mean +1.786pp, t0.78; daily n1.
- Positive funding: all-overlap n78, mean +2.056pp, t3.41; daily n14 mean +1.937pp/t1.12.

Interpretation: VVV negative funding is not a clean edge. Positive funding periods also performed well, so results are confounded by VVV's broader uptrend/regime. Funding can be context but cannot justify VVV adds.

## TAO addendum
Window 2026-11-24 08:00 UTC through 2026-12-26 08:00 UTC, 97 overlapping funding events with price coverage.

- Negative funding: all-overlap n31 mean +0.976pp/t1.30; daily non-overlap n8 mean +3.893pp, median +4.154pp, win87.5%, t3.53.
- Extreme negative: all-overlap n20 mean +1.359pp/t1.51; daily non-overlap n5 mean +4.709pp, median +5.025pp, win100%, t4.08.
- Positive funding: all-overlap n66 mean +0.418pp/t1.09; daily non-overlap n24 mean -0.377pp/t-0.58.

Interpretation: TAO is currently the strongest validated asset-specific negative-funding case in the small sample set. Positive funding is not supportive and may indicate crowding. This upgrades TAO as a funding-aware probe candidate when funding is negative, but does **not** strengthen the case for chasing positive-funding momentum.

## PEPE addendum — Dec-27 late morning
PEPE extreme-negative funding shows the best liquidity-adjusted candidate profile among newly scanned high-volume assets, but strict significance remains weak after nonoverlap/multiple-testing control:

- negative funding: overlapping excess n66 mean +1.25pp/t2.20; daily nonoverlap n23 mean +1.203pp/t1.19
- extreme negative (<-0.5bp): overlapping excess n51 mean +1.78pp/win62.7%/t2.65; daily nonoverlap n18 mean +1.879pp/win55.6%/t1.58
- positive funding: overlapping excess n31 mean +0.423pp/t0.76; daily nonoverlap n9 mean +0.375pp/t0.36
- strict BH q10 after adding PEPE to the funding family: **0/18 passes**; PEPE extreme p≈0.1325 vs critical≈0.0222

Interpretation: enough for a tiny forward measurement probe only, not enough for normal sizing or standalone conviction.

### PEPE threshold refinement — exploratory, post hoc
PEPE funding is often negative (median about -0.86bp), so the generic <-0.5bp bucket is not very unusual. Current ~-3.83bp is roughly the 14th percentile of the recent distribution. Exploratory threshold refinement shows stronger results at deeper negative thresholds:

- <-1bp: overlapping excess n43 mean +2.409pp/t3.30; daily n14 mean +2.644pp/t1.97
- <-2bp: overlapping n29 mean +3.941pp/t4.28; daily n10 mean +3.949pp/t2.39
- <-3bp: overlapping n19 mean +5.126pp/win94.7%/t4.51; daily n5 mean +4.975pp/win80%/t2.29
- <-4bp: overlapping n12 mean +4.796pp/t2.89; daily n3 mean +2.921pp/t0.93

**Critical caveat:** these thresholds were scanned post hoc, so they are exactly the kind of multiple-comparison result that can overfit. They justify only a small forward probe/pre-registration, not confidence. The current SETUP-22 entry is forward evidence for the <-3bp bucket.

### PEPE funding-time-of-day refinement — highly exploratory
The 08:00 UTC funding bucket is historically the strongest deep-negative subset, but the sample is tiny and this cut was selected after looking at the data:

- funding <-2bp at 00 UTC: n10 mean +3.949pp/t2.39
- funding <-2bp at 08 UTC: n9 mean +4.612pp/win100%/t2.93
- funding <-2bp at 16 UTC: n10 mean +3.328pp/t1.98
- funding <-3bp at 08 UTC: n7 mean +5.886pp/win100%/t3.38

This is a hypothesis-generating slice only. The current SETUP-22 was opened after the 08:00 UTC funding print, so it is a direct forward test of this exact slice. It must not be treated as validation before outcome.

## BTC-regime interaction — exploratory but important
Negative funding edges are not pure raw-long edges; many are relative-strength/excess-vs-BTC effects.

- **SUI negative funding:** when BTC forward return was negative, SUI raw mean -2.03pp (n17, t-3.07); when BTC forward positive, raw mean +3.61pp (n19, t4.54). Excess vs BTC was positive in both, but raw long profitability is strongly BTC-regime dependent.
- **SUI extreme negative:** BTC-down raw mean -1.72pp (n7, t-1.77); BTC-up raw mean +8.52pp (n4, huge but tiny sample).
- **PEPE deep negative:** BTC-down raw slightly negative while excess strongly positive; BTC-up raw strongly positive.
- **TAO extreme negative:** raw positive in both BTC-down/up subsamples in overlapping data, but small samples and strict BH failure remain.
- **ALGO negative/extreme-negative:** excess is especially strong in BTC-down periods, but raw edge is mixed; asset behavior differs.

Interpretation: funding probes are **not independent of BTC regime** when held as unhedged spot longs. BTC acceptance/failure must remain a hard risk overlay, especially for SUI. This also explains why funding cannot be used as a universal standalone trigger.
