# Cross-asset high-volume dump validation — exploratory, Dec-27

Universe: BTC/ETH/SOL/SUI/TAO/ZEC/NEAR/PEPE/STRK/ALGO. Event: 4h return <=-0.4%, hourly volume z >=+0.5 vs prior24h, 12h spacing per asset. This is exploratory and cross-sectionally clustered; not execution-ready.

Pooled n195:
- forward4h mean +0.42%, median +0.36%, winrate 59%
- forward24h mean +0.77%, median +0.01%, winrate 50%

Asset dispersion matters:
- positive/better: ZEC mean +1.83%, STRK +1.66%, PEPE +0.63%, TAO +0.49%, SOL +0.36%, BTC +0.31%
- weak/negative: SUI -0.46%, ALGO -0.15%, ETH -0.08%, NEAR +0.07%

Interpretation: this is the first potentially meaningful short-horizon mean-reversion candidate, but the average raw edge (~0.42%) is close to realistic roundtrip cost (~0.30%) before slippage uncertainty. It cannot be traded indiscriminately. Forward shadow must learn which subsets (asset, depth, candle close location, BTC regime, funding, spread) create enough net edge. R-015 logger is now live.

## Filter exploration / multiple-testing caution
Candle close location and dump depth slices:
- close near low (<0.33 of range): n114 fwd4 mean +0.43%, t~1.97, winrate64%
- mild dumps (-0.4% to -1.5% over4h): n95 fwd4 mean +0.58%, t~2.91, winrate64%
- deep dumps (<-1.5%): n100 fwd4 mean +0.27%, t~0.58
- very high volume z (>1.5): n74 mean only +0.18%

Rough BH view: the mild-dump slice is the only potentially interesting survivor, but overlapping cross-asset clustering and post hoc slicing mean it remains shadow-only. Best current hypothesis: **moderate high-volume capitulation, not extreme cascade**, produces 1-4h bounce edge. Forward validation must be non-overlapping and cost-inclusive.

## Canonical event dataset correction
A canonical rebuild with explicit timestamps confirms the original quote-volume dataset: all high-volume dumps n195 fwd4 mean +0.42%, mild dumps n95 fwd4 mean +0.58%, deep dumps n100 mean +0.27%. Base-volume gives a similar direction (mild n96 mean +0.66%), so the result is not solely a volume-field artifact. Canonical file: `highvol-dump-canonical-events-dec27.json`.

## Entry timing observation
For mild high-volume dumps:
- event close to +1h: mean -0.03%, median +0.04%
- event close to +2h: mean +0.07%
- event close to +4h: mean +0.58%, winrate64%
- entering at +1h and holding to +4h residual: mean +0.61%, median +0.58%, winrate67%

Interpretation: immediate entry does not appear necessary. Much of the edge survives a one-hour delay, while the first hour is noisy/flat. This supports a patient confirmation/retest execution style rather than market-order panic buying. Still exploratory; forward shadow required.

## Leave-one-out robustness
For mild high-volume dumps, excluding any single asset still leaves positive fwd4 mean (~+0.52% to +0.68%). Thus the effect is not driven solely by one outlier asset. Asset selection still matters: ETH/SUI are weak in this small sample, while BTC/SOL/TAO/ZEC/ALGO/STRK are stronger. Do not hard-code asset inclusion yet; use as a Bayesian prior in forward shadow labels.

## Barrier/cost reality check — why no immediate execution
Endpoint edge does not automatically survive executable geometry. Using rough 0.30% roundtrip cost, hourly high/low barrier simulation, and conservative stop-first assumption when both barriers touch in one candle:

- Immediate entry at event close: all tested TP/SL grids had negative mean net outcomes.
- Delayed entry at +1h: better, but still mostly negative.
- Best exploratory combination (+1h entry, TP +1.5%, SL -0.8%, max remaining hold to +4h): mean net only +0.093%, median +0.289%, winrate56%.
- Best is tiny and selected from a grid, so it is multiple-testing fragile.

Conclusion: high-volume dump mean reversion is research-worthy but **not yet executable** despite promising endpoint stats. The system must forward-test execution geometry and entry filtering. This is exactly the cost/overtrading discipline the owner demanded.

## Regime dependence
All 92 mild events with sufficient BTC history occurred while BTC trailing28d return was below -10%. There is no evidence the pattern works outside deep structural bear conditions. Within the sample:
- BTC 7d up: n38 fwd4 mean +0.64%, winrate68%
- BTC 7d down: n54 fwd4 mean +0.79%, winrate65%

Thus the pattern is specifically a **structural-bear mean-reversion** candidate, not a universal market law. Current regime matches the sample, but out-of-regime performance is unknown.

## Cost-model-v2 barrier refinement
Using asset-tier cost model v2 instead of flat 0.30%, the pre-selected delayed-entry geometry (+1h entry, TP+1.5%, SL-0.8%, remaining hold to +4h) improves:
- all mild events: mean net +0.144%, median +0.363%, winrate56%
- liquid subset BTC/SOL/ZEC/TAO/PEPE: mean net +0.182%, median +0.344%, winrate59%

This is the first positive cost-inclusive geometry, but it is still small, grid-selected, overlapping/clustered, and below the system's reward/risk gate. Correct action: forward shadow and possibly a tiny probe on a future day when cost budget is not already elevated. No entry today merely to force activity.

## Event-candle body filter
Within mild high-volume dump events:
- positive-body event candles n15: fwd4 mean -0.19% (no edge)
- negative-body event candles n80: fwd4 mean +0.72%, median +0.74%, winrate66%
- strongly negative body (<-0.3%) n70: fwd4 mean +0.64%, winrate66%

This is critical: the edge appears tied to capitulation candles that are still bearish at close, not candles that already rebound within the hour. The live NEAR shadow event at 14:00 had a positive body (~+0.5%) and therefore is **not** a valid R-015 execution candidate even though the crude ret4/volz screen fired.

## Negative-body capitulation timing
For the negative-body mild subset (n80):
- event close to +1h: mean -0.05%, median +0.04%, winrate51%
- +1h to +4h residual: mean +0.77%, median +0.61%, winrate70%
- event close to +4h: mean +0.72%, median +0.74%, winrate66%

Interpretation: there is no need for immediate panic entry at the capitulation close. Most measured edge appears after the first hour, so a patient confirmation/retest entry is compatible with the edge and reduces adverse selection. This is still post-hoc slicing and must remain shadow-only until forward validation.

## Volume-z necessity check (10-asset liquid subset)
Within all mild 4h dump events in BTC/ETH/SOL/SUI/NEAR/TAO/ZEC/VVV/ALGO/STRK:
- volume-z >= 0.5, negative body n44: fwd4 mean +0.39%, median +0.71%, winrate61%
- volume-z < 0.5, negative body n185: fwd4 mean -0.26%, median -0.25%, winrate41%
- volume-z >= 0.5 all bodies n58: fwd4 mean +0.18%, winrate55%
- volume-z < 0.5 all bodies n266: fwd4 mean -0.25%, winrate43%

This supports the volume component as more than cosmetic: low-volume mild dumps do not show the same bounce tendency. Numbers differ from the broader 35-asset canonical run, so exact magnitudes are universe-sensitive; direction of the volume-z contrast is the useful robust feature.

## Multiple-testing check on body/location slices
A small predefined slicing family was tested for fwd4 mean != 0 and Benjamini-Hochberg q10 applied across 7 variants:
- lower close-location (<0.33) n51: mean +0.98%, t=3.95, p=0.0002 — passes BH
- negative body n80: mean +0.72%, t=3.42, p=0.0010 — passes BH
- strong negative body (<-0.3%) n70: mean +0.64%, t=3.01, p=0.0037 — passes BH
- all mild events n95: mean +0.58%, t=2.91, p=0.0045 — passes BH
- mid/upper close-location and positive-body variants fail

Interpretation: the capitulation/close-near-low component is statistically stronger than a generic dump screen even after this limited BH correction. Caveats remain decisive: all events are from the current structural-bear sample, cross-asset events are correlated, and this is still backward-looking. Forward shadow validation remains mandatory before executable promotion.

## BTC-adjusted reality check — critical downgrade
Raw fwd4 bounce is mostly market beta, not asset-specific alpha:
- all mild events n95: raw mean +0.58%, BTC-adjusted excess mean only +0.03%, median 0.00%, excess winrate44%
- negative body n80: raw mean +0.72%, excess mean +0.10%, median 0.00%, excess winrate44%
- lower close-location n51: raw mean +0.98%, excess mean +0.30%, median +0.01%, excess winrate51%
- positive body n15: raw mean -0.19%, excess mean -0.34%

This is a decisive measurement upgrade: the apparent high-volume-dump edge is largely a broad market rebound effect. R-015 remains shadow-only and must be evaluated primarily on BTC-adjusted excess returns, not raw returns. Lower-third capitulation retains only a small mean excess and is not executable evidence.
