# Funding-signal stop/target geometry — exploratory MFE/MAE validation (Dec-27)

Data: OKX hourly candles + funding events, roughly 98 funding events per asset where available. Conservative sequence assumption: if stop and target both touch inside the same hourly candle, stop is counted first. Results are hypothesis-generating, not promoted rules.

## Core excursion finding
Negative-funding events frequently produce large favorable excursions **and** large adverse excursions. Endpoint-only validation hides this geometry problem.

- PEPE deep-negative funding: median MFE +3.95%, probability MFE>4% = 50%, but probability MAE<-2% = 63%.
- SUI extreme-negative funding: median MFE +2.77%, probability MFE>4% = 36%, probability MAE<-2% = 55%.
- TAO extreme-negative funding: median MFE +3.98%, probability MFE>4% = 50%, MAE profile relatively better than PEPE/SUI.
- STRK positive funding historically stronger than negative funding; negative-funding longs remain suspect.
- ALGO deep-negative funding has large MFE but even larger MAE and negative fwd24 mean; avoid treating it as clean bullish edge.

## Current-position geometry stress test

### PEPE current geometry: stop -2.58%, target +4.79%
Historical deep-negative bucket:
- hold24 mean +2.68%
- current barrier mean **-0.126%**
- target hit only **26.7%**
- stop hit **56.7%**

Interpretation: the current PEPE geometry is fragile. Even when the raw 24h funding effect is positive, this exact stop/target pair often converts it into a loss because the adverse noise band is wide.

Alternative exploratory geometries:
- tight -1.5/+2.0 mean +0.133%, winrate 46.7%, stop rate 53.3%
- wide -4.0/+3.0 mean +0.283%, winrate 60%, target rate 56.7%, stop rate 33.3%

This does **not** mean wide_small is validated. It means the current geometry is not obviously optimal and requires forward testing.

### SUI current geometry: stop -1.84%, target +3.89%
Extreme-negative bucket:
- hold24 mean +2.0%
- current barrier mean +0.454%
- target hit 36.4%
- stop hit 54.5%

Exploratory tight-small (-1.2/+2.0) had mean +0.836%, winrate 63.6%, but n=11 and multiple-geometry comparison risk is high. Wide-small was worse on mean despite better median.

## Important interpretation
- Funding edges are noisy excursion trades, not smooth directional edges.
- Tight invalidations near 1-2% often sit inside normal noise for high-beta alt funding probes.
- Wider stops improve hit geometry in some buckets but create larger tail losses and worse expectancy in others.
- Small probe sizing is therefore rational while geometry remains unresolved.

## Decision discipline
No immediate stop/target rewrite. The live positions remain under pre-committed invalidation. New forward measurement will compare:
1. existing hard invalidations,
2. shadow MFE-50 trailing,
3. hypothetical wider/smaller-target barriers,
4. time-stop outcomes.

Promotion requires forward non-overlapping outcomes, multiple-comparison discipline, and cost inclusion.

## Cost-adjusted endpoint reality check
Assuming only a minimum ~0.30% roundtrip cost:
- PEPE negative funding median net return is about **-0.03%**; extreme-negative median net about **-0.27%**; deep-negative median net only about **+0.02%**. Mean remains positive mainly because of right-tail outcomes.
- SUI negative/extreme-negative median net remains positive (+0.56/+0.73%) but extreme bucket n=11.
- TAO extreme-negative is the cleanest median net (+1.84%) among the majors studied, n20.

Interpretation: PEPE funding probes are tail-driven, not reliable median-edge trades. Small sizing is appropriate; adding or scaling would be unjustified. This reinforces the cost-drag gate and the decision not to average down.

## Early-drawdown conditional check
A direct conditional exploration asks: after extreme-negative funding, what happens if the trade is already down ~1% after 2-4h?

- PEPE down>=1% at 2h: n10, end-24h mean ~0.0%, median -0.81%, winrate 30%. Down at 4h: n12, mean -0.98%, median -0.87%, winrate 25%. When not down at 2h: n42, mean +1.62%, median +0.50%.
- SUI down>=1% at 2h: n3, mean -2.62%. Not down at 2h: n8, mean +3.73%. Very small but directionally consistent.
- TAO shows similar split but n too small in the down branch.

Interpretation: early negative path is not just noise; it meaningfully worsens the funding-probe distribution, especially in PEPE/SUI. This supports strict BTC-regime/time-stop discipline. It is still exploratory overlapping data, so it does not justify a new universal stop rule by itself.
