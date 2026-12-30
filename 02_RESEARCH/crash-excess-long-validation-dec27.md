# Severe-crash long-window validation — Dec-27

Method: hourly OKX history, up to 3,000 candles (~125 days) per asset, <=-10% trailing-24h crash events, forward 24h BTC-adjusted excess. Data cached locally after validation. Events overlap heavily at raw row level; therefore asset-cluster and cross-asset cluster views matter more than raw n.

## Headline
- Raw asset-hour events: n783, mean +2.07pp, win63.1% — heavily overlapping, not independent evidence.
- Same-asset 24h clusters, first event only: n101, mean +3.42pp, win71.3%, t3.33/p0.00122.
- Cross-asset market-crash clusters: n29, mean +2.38pp, win69.0%, t2.17/p0.0388.

This is stronger evidence than the initial 62d sample, but the effective independent sample remains only ~29 market episodes.

## Asset dispersion
- Strong positive in this window: SOL, SUI, TAO, NEAR, ZEC, VVV.
- Weak positive: ETH.
- Negative: ALGO.
- No reliable edge: STRK (mean positive but median/winrate poor).

## Crucial regime dependence
Raw rows:
- BTC trailing 7d positive: n39 mean -0.26pp/win41%
- BTC trailing 7d negative: n721 mean +2.13pp/win64%
- BTC trailing 28d positive: n199 mean -0.85pp/win44%
- BTC trailing 28d negative: n561 mean +3.02pp/win69%

Cross-asset cluster averages:
- BTC trailing 28d positive: n8 mean -0.57pp/win50%
- BTC trailing 28d negative: n17 mean +2.53pp/win76%

## Conclusion
R-016 is a **structural-bear crash-rebound** phenomenon. It should not be used in bull/trending regimes. The correct executable candidate, after forward validation, is: BTC trailing-28d negative + asset whitelisted by liquidity/edge + severe <=-10% trailing24h crash + delayed entry + small sizing + time-based exit. ALGO/STRK remain excluded or unstable.

## Bear-regime management simulation on same-asset first-events
Using n69 structural-bear first-events and a 0.30% round-trip cost estimate:

|rule|net mean|median|win|worst|
|---|---:|---:|---:|---:|
|hold 24h|+2.08%|+1.16%|58%|-14.4%|
|hard stop -10%|+1.19%|+0.92%|57%|-10.3%|
|hard stop -15%|+1.02%|+0.92%|57%|-15.3%|
|TP +8 / stop -10|+0.66%|+1.16%|58%|-10.3%|
|trail 5 after +8|+0.77%|+1.27%|59%|-14.4%|
|time exit 12h|+0.96%|+0.76%|57%|-13.6%|
|time exit 18h|+1.61%|+1.01%|64%|-16.9%|

The larger sample confirms the original path-geometry result: tight take-profit/trailing/hard-stop logic sacrifices the mean. The edge needs time and small sizing. Risk control cannot come from a comfortable tight stop.

## Beta-adjusted robustness check
Simple BTC subtraction can overstate alpha because alts have high beta. A trailing-30d hourly beta adjustment did **not** destroy the effect:
- all rows beta-adjusted: mean +2.03pp, win63%
- BTC-28d-negative rows beta-adjusted: mean +3.09pp, win69%
- cross-asset bear-regime cluster averages beta-adjusted: n18 mean +2.06pp, win72%, but p≈0.080

Interpretation: the effect is not merely mechanical beta rebound, but effective independent evidence remains marginal. Confidence stays moderate, not high. STRK's beta-adjusted mean is inflated by right tails while median/winrate remain poor; asset-level median and winrate still matter.

## Broad-universe expansion and asset-selection-bias check
Expanded universe: ETH/SOL/XRP/DOGE/ADA/LINK/LTC/BCH/AVAX/DOT/NEAR/SUI/TAO/ZEC/ALGO/STRK/PEPE/UNI. Results:
- raw rows n1095 mean +1.76pp/win64%
- BTC-28d-negative raw rows n856 mean +2.35pp/win68%
- BTC-28d-positive raw rows n239 mean -0.36pp/win51%
- bear-regime cross-asset clusters n17 mean +1.92pp/win76%, but p≈0.115
- bull-regime clusters n8 mean -0.85pp/win50%

Broad universe confirms regime dependence, but independent market-episode evidence is weaker than raw asset-row statistics imply.

### Critical overlap warning on asset-specific stats
Raw per-asset p-values are inflated by overlapping hourly crash rows. When reduced to same-asset first-events-per-24h-cluster, most assets have only n3-13 and statistical significance largely disappears. Examples: SOL n3, TAO n4, SUI n6, ZEC n13, STRK n13. Therefore asset-specific whitelist confidence is low. Liquidity and tail-behavior filtering remain necessary, but we must not pretend that raw n30-100 per asset equals independent evidence.

## Updated confidence
R-016 is still the best current research candidate, but confidence is **low-to-moderate**, not high. The core validated statements are narrower:
1. severe crash rebound is regime-dependent;
2. bull/trend regime does not show the edge;
3. patient time-based holding beats tight TP/SL in path simulations;
4. asset dispersion and tail behavior matter;
5. forward validation is mandatory.

Forward shadow universe expanded after broad validation to include XRP/DOGE/ADA/LINK/LTC/BCH/AVAX/DOT/PEPE/UNI alongside the original assets. This is evidence expansion, not execution permission. ALGO/STRK/LTC are logged but not R-016 candidates by default because of negative/unstable/backward behavior.

## Threshold robustness in structural-bear regime
Cross-asset cluster averages, broad universe:

|threshold|raw rows|clusters|mean excess|median|win|p|
|---:|---:|---:|---:|---:|---:|---:|
|<=-8%|1454|17|+1.94pp|+1.72pp|71%|0.032|
|<=-10%|856|17|+1.91pp|+1.85pp|76%|0.115|
|<=-12%|523|15|+1.58pp|+1.68pp|67%|0.347|
|<=-15%|241|8|-0.91pp|+1.11pp|50%|0.682|

Deeper crashes are not better. Very deep crashes often reflect asset-specific failure/continuation rather than buyable capitulation. Do not optimize precisely to one threshold; operationally, <=-8% can be an early research alert and <=-10% a severe candidate, with asset/liquidity/regime filters deciding quality.

## First-2h rebound conditioning (exploratory)
Using same-asset first-events in structural-bear regime (n109):
- first-2h rebound >+2%: n19, remaining excess mean +1.32pp/win68%
- first-2h rebound 0 to +2%: n30, remaining excess mean +0.56pp/win50%
- still down after 2h: n60, remaining excess mean +3.91pp/win67%

This does not justify a nonmonotonic filter. It does support patience: immediate knife-catching is not required, and weakness after the delay is not automatically invalidating. The nonmonotonic middle bucket is probably noise/regime mixing.

## Post-delayed-entry MAE distribution
For broad-universe structural-bear same-asset first-events (n109), measuring after the +2h delayed entry through +24h:
- MAE mean -5.05%, median -3.84%
- 46% touch at least -5%
- 19% touch -8%
- 12% touch -10%
- 7% touch -12%
- 5% touch -15%; worst observed -20.8%

This is the direct geometric justification for tiny size and catastrophic-only invalidation. A -12% invalidation is not a normal stop; it is a tail-risk breaker expected to trigger in a small minority of cases. Tight 2-5% stops would convert ordinary noise into realized losses.

## Fixed-target/trailing comparison without hard stops
After +2h delayed entry, broad structural-bear first-events (n109):

|management|mean|median|win|note|
|---|---:|---:|---:|---|
|time24|+1.58%|+1.29%|62%|baseline|
|TP4 no stop|+0.62%|+4.00%|68%|higher hit rate, lower mean — cuts fat tails|
|TP6 no stop|+0.98%|+2.09%|65%|still inferior mean|
|TP8 no stop|+1.02%|+1.61%|64%|still inferior mean|
|trail10 no stop|+0.46%|+1.24%|59%|worst mean|
|trail15 no stop|+1.07%|+1.29%|62%|inferior|
|trail20 no stop|+1.48%|+1.49%|63%|near baseline but rarely triggers|

This strongly supports the current probe design: no auto-target exits and no trailing stop. The edge lives partly in fat-tail continuation; taking modest targets improves winrate but destroys expectancy.

Cross-asset clustered robustness (n19 clusters) weakens but does not reverse the management conclusion: time24 mean +1.18%, TP4 +0.52%, TP8 +1.18%, trail20 +1.20%. Thus the strongest inference is against tight/intermediate profit-taking and tight trailing; distant TP8 or very loose trail20 are not clearly worse once market-wide clustering is accounted for. Keep no-auto-target probe design for forward evidence because it is the cleanest measurement of the raw edge, not because distant exits are decisively harmful.

## Net-of-cost delayed-entry validation
Using cost model v2 roundtrip estimates on the broad structural-bear same-asset first-event cohort:
- all first-events n109: raw mean +1.58%, net mean +1.31%, average roundtrip cost 0.269%, net winrate61%
- cross-asset cluster averages n19: net mean +0.91%, median +1.00%, win63%
- executable-whitelist subset n78: net mean +0.79%, median +1.14%, win63%

Interpretation: the edge survives realistic cost modeling but is not large relative to variance. This justifies small forward-validation probes, not normal sizing. Whitelist results are weaker than the all-asset cohort because excluded unstable assets contributed some positive tails; this is another reason not to overstate confidence.

## Entry-delay curve, net of cost
Broad structural-bear same-asset first-events n109, time exit at event+24h:

|entry delay|net mean|median|winrate|
|---:|---:|---:|---:|
|immediate|+0.89%|+0.87%|55%|
|+1h|+0.89%|+1.07%|58%|
|+2h|+1.31%|+1.03%|61%|
|+4h|+1.12%|+1.03%|57%|
|+6h|+0.76%|+0.45%|57%|

The +2h/+4h window is robust enough for probe design, but the exact +2h optimum is not large enough to treat as precise. Do not overfit the exact hour.

## Actual holding-time curve from +2h entry, net of cost
Correcting the endpoint convention so holding time starts at actual entry (n109):

|actual hold|net mean|median|winrate|
|---:|---:|---:|---:|
|8h|+1.24%|+1.70%|72%|
|12h|+0.74%|+0.38%|56%|
|18h|+1.25%|+1.35%|61%|
|24h|+1.83%|+1.52%|62%|
|36h|+2.00%|+2.23%|66%|
|48h|+2.19%|+2.64%|64%|

This is nonmonotonic and overlapping, so do not overfit exact hours. It does support using close to the owner's normal 24h maximum rather than cutting at 18-20h without evidence. The probe runner was corrected before any trade: its time stop is now anchored to actual entry time, not crash-candle close.

## Exploratory conditional slices — multiple-comparison warning
Same broad structural-bear first-event cohort (n109), raw +2h-entry to event+24h returns before costs. These are hypothesis-generating only; many slices were inspected, so no filter is promoted without forward validation.

- depth -10% to -12%: n81 mean +2.23%/win68%
- depth -12% to -15%: n17 mean -0.30%/win47%
- depth <=-15%: n11 mean -0.34%/win45%
- weekday: n70 mean +0.96%/win54%
- weekend: n39 mean +2.69%/win77%
- UTC 0-5: n22 mean +1.19%/win68%
- UTC 6-11: n11 mean -0.37%/win36%
- UTC 12-17: n35 mean +0.06%/win51%
- UTC 18-23: n41 mean +3.60%/win76%
- prior-7d return below median (~-14.65%): n54 mean +3.38%/win76%
- prior-7d return above median: n55 mean -0.19%/win49%

Most economically interesting hypothesis: severe crashes after already-deep 7d weakness may represent capitulation, while sharp crashes in otherwise stronger assets may be first-leg/news shocks. Weekend/UTC effects may reflect liquidity/regime artifacts. All require pre-registered forward validation.
Forward shadow rows now pre-register the exact conditional dimensions being tested: prior7d return, UTC hour, weekday/weekend, threshold class, BTC-28d regime, and entry microstructure. This prevents post-hoc filter invention.

## Candle/volume microstructure slices — exploratory
Same cohort n109. Event-hour volume z alone does not strongly separate outcomes: high-volume-z half mean +1.68% vs low half +1.47%; volz>1 mean +1.58% vs volz<0 +1.14%. Close-location upper-third is rare (n5) but strong (+4.39%/win80%), consistent with the idea that confirmed early rebound is favorable; too small to use as a filter. Negative-body events dominate the sample and perform similarly to positive-body events. Volume/candle shape therefore remains context, not an entry gate.

## Same-regime control-group validation — major robustness upgrade
Compared severe-crash events with non-crash control windows in the same BTC-28d-negative structural-bear regime, same +2h delayed-entry convention and event+24h measurement:

- events n109, controls n1166
- net raw return: events +1.31% vs controls -0.83%; difference +2.14pp, Welch p≈0.014
- BTC-adjusted excess: events +2.53pp vs controls +0.02pp; difference +2.51pp, Welch p≈0.0084
- event net winrate61% vs control41%; excess winrate62% vs46%

Interpretation: severe-crash reversion is not merely the average drift of the structural-bear rebound regime. This is the strongest evidence so far for R-016. Caveats remain: controls/events are still cross-asset correlated, market episodes overlap, per-asset samples are small, and STRK contributes large right tails. This supports small forward-validation probes, not normal sizing.

Asset-level excess event-vs-control differences are positive for NEAR/PEPE/SOL/SUI/TAO/UNI/ZEC and especially STRK/LINK, but negative or weak for ALGO/ETH/XRP/AVAX/BCH. Asset filtering remains uncertain rather than solved.

## Tail-exclusion robustness
The control-group result is not only a STRK artifact:

- excluding STRK: events n93 net raw +0.73% vs controls -0.86% (difference +1.58pp, p≈0.018); BTC-adjusted excess +1.86pp vs -0.01pp (difference +1.87pp, p≈0.0007), excess winrate65%
- excluding STRK/LINK/AVAX/LTC: events n85 net raw +0.63% vs controls -0.87% (difference +1.50pp, p≈0.035); excess difference +1.90pp, p≈0.0014

This materially strengthens R-016. The remaining reasons for probe-only sizing are cross-asset episode dependence, forward-validation absence, execution uncertainty, and cost drag — not merely tail deletion sensitivity.

## Same-episode matched-control falsification — important correction
A stricter control asks: when one asset crashes, how do calm assets perform over the exact same market episode? This test weakens the naive R-016 interpretation.

- matched pairs n80: severe-crash events mean BTC-adjusted excess +2.78pp, but same-hour calm controls +4.00pp; event-minus-control -1.22pp
- excluding STRK n66: event-minus-control -2.80pp (p≈0.032)
- matched-event net raw excluding STRK is approximately zero (-0.02%), while calm-control net raw is +2.78%

Interpretation: much of the broad control-group edge was **episode timing**, not crash-asset-specific alpha. Crisis hours are rebound-prone, but the crashed asset is often not the best asset to buy. However, splitting matched vs unmatched events reveals a crucial refinement:

- events with no calm controls (systemic/broad crashes), excluding STRK: n27 net +2.54%, win78%
- events with many calm controls (more idiosyncratic/asset-specific crashes) perform poorly; excluding STRK, events with stress breadth <8 assets down at least5%: n18 net -1.63%, win44%; breadth >=8: n75 net +1.29%, win65%

Refined hypothesis R-016-v1.8: severe-crash reversion is primarily a **systemic liquidation/rebound** phenomenon. Isolated asset crashes are often continued weakness or adverse-selection, not buyable dips. This is economically plausible but still exploratory; forward validation is mandatory. Probe eligibility should require contemporaneous market-wide stress breadth, not merely one asset <=-10%.

## Resilient-leader alternative and clustering correction
A natural alternative hypothesis is to buy the most resilient assets during systemic crashes rather than the crashed asset. Row-level results looked promising (systemic rows excluding STRK-event crashes: top2 resilient mean net +3.73% vs crashed asset +1.29% and average other assets +2.13%), but this was mostly pseudoreplication: many rows belong to the same crisis episode.

After clustering all severe-crash rows globally into 12 crisis episodes, the apparent resilient-leader advantage disappears:

- crashed asset mean net +0.66%, win67%
- top2 resilient mean net +1.10%, win75%
- average other assets mean net +1.09%, win75%
- top2-minus-crashed mean difference +0.44pp, p≈0.63
- top2-minus-average mean difference +0.01pp, p≈0.99

Conclusion: there is no validated resilient-leader stock-selection edge. There may be a small systemic-crisis rebound beta, but asset selection is unresolved and the clustered crashed-asset edge is modest. R-016 remains probe-only for measurement, not a profit-confirmed rule.
