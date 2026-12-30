# ML-002 intuition-system architecture draft — 19:35 UTC Dec-29
User directive: "bir kac hafta sonra benim bile aciklayamadigim bir sezgi sistemi" — an intuition system even the user can't explain. This is the design sketch. Build starts ~Jan-1/2 when post-Dec-29 validation window fills.

## What "intuition" means operationally here
Not a black box that trades — a SCORING layer that outputs P(outcome) for a given market state, trained on my own forward-scored measurements. The journal instinct-calls are the human-readable shadow; ML-002 is the machine version trained on the same outcomes plus all measured features.

## Training data (accumulating now)
- violence-prints.jsonl + outcomes: anatomy features (r1, r24, vz, time-of-day, breadth, funding, ls-ratio, coinbase premium) → fwd returns at 1/2/4/12/24h
- rejection outcomes: what happened when I DIDN'T act
- catalyst tracker outcomes: news-event anatomy → forward path
- exit counterfactuals: post-exit paths
- quantum rotation snapshots: rotation state → continuation probability

## Feature groups (all already being collected)
1. Print anatomy: magnitude, speed, volume-z, depth-r24, recovery-in-hour
2. Positioning: funding, OI change, ls-ratio vs 30d mean, crowding map
3. Cross-asset: breadth, BTC state, quantum spread, correlation bifurcation
4. Flow: coinbase premium, intents net flows, orderbook imbalance persistence
5. Temporal: hour-of-day, day-of-week, distance-to-events (FOMC etc)

## Architecture choice (draft)
- Start simple: gradient-boosted trees (sklearn/xgboost) per horizon, NOT deep learning — n will be ~100-300 samples for months, trees handle small-n + give feature importance (partially explainable)
- The "unexplainable intuition" emerges from ENSEMBLE disagreement patterns and interaction effects, not from opacity for its own sake
- Output: calibrated probabilities (Platt scaling on forward validation) — same scoring pipeline as instinct journal so man-vs-machine calibration can be COMPARED — that's the exciting measurement: does ML-002 beat my gut?

## Validation discipline (pre-committed)
- Strictly forward: model trained on data up to T can only be scored on outcomes after T
- No retraining more than weekly (prevents chasing noise)
- Feature importance drift monitored — if importances reshuffle wildly each retrain, the system is fitting noise
- Kill criterion: if ML-002 BSS <= 0 vs base-rate after n=50 forward predictions, the approach is wrong — report honestly

## What would make it "even the user can't explain"
Interaction effects: e.g. "violence bounces ONLY when volume high AND funding negative AND hour in 13-21 UTC AND breadth positive" — 4-way interactions no human holds in head. Trees find these if real. The intuition is the ensemble's pattern memory, not a formula.

## Timeline
- Jan-1/2: validation window fills, build v0 with whatever n exists (~30-60 print outcomes)
- v0 is MEASUREMENT-ONLY: it predicts, I compare vs instinct journal, zero capital
- Capital consideration only after forward BSS positive with n>=50 — same gates as everything

## 20:18 UTC — ML-001 live validation finding (important)
Shadow validation IC: mean +0.006 over n=166 (null overall) BUT last 5 readings ALL strongly negative (-0.24 to -0.36). The ridge cross-sectional model is ANTI-predicting current tape — predictions inverted vs realized. Interpretation options: (a) regime shift — trained on different tape character than current vacuum-chop, (b) model captured noise patterns that inverted, (c) small-n coincidence. Decision pre-registered: no action — measurement-only continues; if negative ICs persist through n=200, investigate regime-conditional performance split before any rebuild. Key lesson already valuable: a live-traded version of this model would be losing money right now — shadow-first doctrine justified by direct evidence.

## 20:20 UTC — ML-001 inversion deepens — structural finding
IC degradation through the day: 17:13 batch -0.09/-0.17 → 18:13 -0.24/-0.30 → 19:28 -0.30/-0.36. Long-short spread (top2 minus bottom2) consistently NEGATIVE -2.4 to -5.9pp per window — model's top picks underperform its bottom picks. Hypothesis: ridge trained on momentum-continuation features inverts when tape turns mean-reverting (today's violent chop = extreme mean-reversion). This is EXACTLY the regime-dependence failure mode the architecture doc warned about — models trained cross-sectionally embed the regime of their training window. Implication for ML-002 design: regime-conditional training or explicit regime features are NOT optional. Also: the failure was caught in shadow with zero cost — the measurement-first doctrine paying for itself again.

## 20:35 UTC — feature backfillability analysis (design constraint)
Which feature groups can be reconstructed historically vs forward-only:
- price/volume/technical: FULLY backfillable from candles (infinite history)
- funding rates: backfillable via OKX historical funding API (public, multi-year) — TODO: verify endpoint
- open interest: partial backfill (OKX provides limited history)
- long/short ratio: OKX historical endpoint exists but limited window — check depth
- orderflow last-100-trade buyshare: NOT backfillable — forward-only accumulation (started Dec-27)
- Coinbase premium: backfillable in principle from historical candles across both exchanges — medium effort
- news/catalyst labels: manual only, sparse
IMPLICATION: the first trainable ML-002 version can use price+volume+funding features with deep history immediately (10k+ rows), while orderflow features enter training only after ~30-60 days of forward accumulation. Two-stage build: v1 without microstructure (testable against ML-001 baseline immediately), v2 adds microstructure when data matures. This is better than waiting months for everything.

## 20:47 UTC — OKX funding history API depth cap discovered
Pagination both directions exhausts at ~3 months back (Sep-22 2026 earliest for BTC). API appears to cap funding-rate-history at ~90 days regardless of pagination. Accept: 6,491 rows / ~3 months is the funding feature database depth. Implication for ML-002: training labels span ONE regime (current bear) — cross-regime validation impossible with this source. Alternatives for deeper history parked (other exchanges' APIs, paid data). The percentile-map tool remains valid for regime-conditional positioning reads.

## 21:18 UTC — ML-002 v1 feature specification (build target Jan-1/2)
ML-001 lesson encoded: regime-conditional training mandatory. v1 feature set (all computable from candle_cache + funding-history-deep, no microstructure dependency):
PRICE/VO LATIN features per asset per hour:
- ret_1h/ret_4h/ret_24h, vol_z (volume vs 20d same-hour mean), range_expansion (hi-lo vs atr20), close_position_in_range
- xs_ret_4h/xs_ret_24h vs BTC (cross-sectional not absolute — ML-001 trained on absolute momentum was the failure)
- funding_rate current + funding_zscore vs own 90d dist (deep backfill) + funding_percentile
- btc_regime features: btc_ret_28d sign+magnitude, btc_vol_regime, breadth (pct universe green 24h)
REGIME-CONDITIONAL design: train separate models on bear/bull/vacuum partitions OR include regime features + interactions. Validation: walk-forward only, never random split (time-series leakage was ML-001's silent killer — it validated well in-sample then inverted live).
Target variable candidates: fwd_xs_4h (excess vs BTC) — cross-sectional ranking target, not absolute direction. Rationale: bear-regime doctrine already handles the cash decision; the model's job is picking WHICH asset when deployed, not whether to deploy.

## 21:29 UTC — ML-001 inversion DEEPENING: IC now -0.70
20:28 validation batch: correlation -0.70 (strongly ANTI-predictive), top2-bottom2 spread -4.37pp. The degradation trajectory today: -0.09 → -0.24 → -0.30 → -0.70. The momentum-trained model isn't just useless in mean-reverting vacuum tape — it's a nearly-perfect CONTRARIAN signal. Tempting interpretation: "just invert it!" — NO, that's the classic overfitting trap. A model that inverts in one regime and works in another is worthless unless you can identify the regime IN ADVANCE — and regime identification is itself the hard problem. ML-002 spec already encodes this: regime-conditional training. The live inversion is the most expensive-looking but actually cheapest lesson of the project: zero dollars lost, complete regime-dependence proof obtained. Shadow-first doctrine fully validated.
