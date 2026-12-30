# Post-exit counterfactual dimensional review — Dec-27 late morning

Small sample, forward measurement only — not enough for a new rule.

|exit|latest hold-return since exit|max up after exit|max down after exit|interpretation|
|---|---:|---:|---:|---|
|TAO shelf partial @183.46|+1.18%|+1.45%|-2.05%|currently costly, but did protect against a deeper path intratrade|
|TAO full stop @181.13|+2.42%|+2.75%|-0.80%|currently costly; wick-stop recovery is a real problem|
|NEAR thesis exit @2.226|-0.09%|+1.03%|-0.27%|roughly neutral/protective|
|STRK manual partial @0.06539|-2.34%|+2.78%|-3.40%|strongly protective so far|
|ZEC thesis downgrade @811|-0.78%|+0.99%|-0.97%|protective so far|
|STRK full stop @0.0636|+0.41%|+3.35%|-0.68%|slightly costly; large missed upside wick-to-recovery path|
|VVV full close-through @32.64|-0.03%|+0.49%|-0.12%|neutral so far|

## Dimensional lesson
- **Thesis/research-driven exits** (NEAR/ZEC/STRK partial) have mostly protected capital or been neutral.
- **Mechanical tight/wick-sensitive exits** (TAO/STRK) are the ones most vulnerable to recovery-after-stop.
- This supports the existing ATR-aware close-through direction, but does not yet prove a better alternative.
- Correct forward measurement question: after a stop breach, what happens conditional on reclaiming the stop within N minutes with depth/volume? Do not invent a re-entry rule until that sample exists.

## No new rule yet
This is hypothesis generation, not rule promotion. It feeds R-007/MFE shadow and future stop-reclaim studies.

## 21:30 UTC update — late-day reversal changed the scoreboard
Current hold-since-exit returns now make most recent discipline exits look protective again:

|exit|latest hold-return since exit|read|
|---|---:|---|
|STRK partial @0.06539|-7.95%|very strongly protective|
|STRK runner stop @0.0636|-5.42%|protective despite intraday rebound|
|NEAR thesis exit @2.226|-1.44%|protective|
|ZEC thesis exit @811|-1.26%|protective|
|SUI regime exit @0.572|-1.01%|protective|
|VVV close-through exit @32.64|-0.89%|protective|
|ETH invalid operational exit @1592.83|-0.57%|protective|
|PEPE regime exit @0.000003779|-0.26%|mildly protective|
|TAO shelf partial @183.46|-0.24%|roughly neutral/protective|
|TAO full stop @181.13|+1.04%|still the main costly exit|

Important nuance: several 15m-4h delayed-exit alternatives were better during the afternoon rebound, but latest prices reversed below exit levels. This is exactly why counterfactual scoring must use fixed horizons and late-window outcomes rather than the most convenient current snapshot.

Updated dimensional lesson: the day's cluster of exits was not overtrading noise; it protected against the evening broad/narrative fade. The persistent exception is TAO's tight full stop, which remains costly even after the close-confirmed alternative would have been slightly worse. TAO stop placement still needs volatility-aware research, not a wider-stop assumption.

## 22:25 UTC update — delayed exits and TAO divergence
Latest counterfactual state is no longer uniformly protective:

|exit|latest hold return since exit|interpretation|
|---|---:|---|
|STRK partial @0.06539|-7.60%|still extremely protective|
|STRK runner stop @0.0636|-4.81%|strongly protective|
|VVV close-through exit @32.64|-0.80%|protective|
|NEAR thesis exit @2.226|-0.22%|mildly protective|
|ZEC thesis exit @811|-0.23%|mildly protective|
|ETH invalid operational exit @1592.83|-0.12%|roughly neutral/protective|
|SUI regime exit @0.572|-0.10%|roughly neutral|
|PEPE regime exit @0.000003779|+0.10%|roughly neutral|
|TAO shelf partial @183.46|+0.45%|mildly costly|
|TAO full stop @181.13|+1.74%, max rebound +4.69%|clearly costly|

Delayed-exit alternatives are mixed but often positive small: SUI/PEPE/ETH 4h delays were +0.94/+1.79/+1.04%, while STRK/VVV delays remained negative. Interpretation: delayed exits may help in **regime/acceptance exits** where the asset-specific thesis is not broken, but not in **narrative failure / momentum breakdown** exits like STRK/VVV. This is still only n10 and post-hoc; use as a forward-shadow hypothesis, not a stop-rule change.

## 23:05 UTC update — acceptance-failure exits validated at 9h
Yesterday 14:05 UTC acceptance-failure exits (BTC close <49.75k):
- SUI exit 0.572 → 9h later 0.5659 (-1.07%): protective at current mark despite +1.66% maxup excursion
- PEPE exit 3.779e-6 → 9h later 3.7526e-6 (-0.70%): protective despite +2.57% maxup

Measured lesson: the 15-minute liquidity-sweep recovery was real but faded; acceptance failure reasserted within hours. The exits were correct at the horizon that matters for capital protection, even though a perfect-timer could have scalped the bounce. The earlier "exits too early" concern is NOT confirmed at 9h — delay would have helped only if paired with active profit-taking during the bounce, which is a different (harder) strategy than passive holding. Keep the acceptance-failure exit rule; optionally study whether post-exit bounces are systematically scalp-able as a separate strategy (needs its own validation, not conflated).
