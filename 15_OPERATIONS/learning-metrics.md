# Learning Metrics Dashboard
2026-12-30T16:06:56.526748+00:00

## Prediction quality
- Brier score: 0.2579 (usable but still small), scored n=25, open=10
- Naive-0.5 Brier comparator: 0.25 — skill requires my Brier clearly BELOW this
- Brier Skill Score vs lookahead-free base-rate: 0.0065 (positive = skill beyond base-rate; negative = worse; point-in-time pools only (resolution time strictly before creation))
- Confidence calibration buckets: [{"confidence_bucket": 0.5, "n": 11, "empirical_hit_rate": 0.3636, "calibration_gap": -0.1364}, {"confidence_bucket": 0.6, "n": 14, "empirical_hit_rate": 0.4286, "calibration_gap": -0.1714}]

## Portfolio quality
- Alpha vs BTC: -1.5698339246947057 USD (-0.785% of initial)
- Alpha vs CASH (honesty benchmark): -3.0956 USD — negative means doing-nothing beats the system
- PT1 max drawdown since start: -1.548%

## Execution quality
- Net expectancy / closed trade: -0.3095 USD
- Net expectancy / $100 notional: -1.1396%
- Explicit cost drag: 0.8116 USD = 0.4122% of current equity; rolling-7d 0.4122%

## Rejection / MFE-MAE quality
- Rejection outcomes labeled: 147; mean forward return -1.906%; protective rate 0.6735
- MFE/MAE closed n=7; mean MFE 2.537763309465215%; mean MAE -0.7551130575309254%; capture mean 0.25664447657219436
- MFE optimization: insufficient closed high-quality samples; need at least 10 before stop/target grid claims

## Counterfactual quality
- Approx counterfactual PnL if held: -0.7425 USD (positive means exits were costly so far; negative means exits protected capital)

## Rule versioning / out-of-sample
- Rules total=25, active=7, deprecated=1, evidence-tagged=6
- Out-of-sample validated rules: 0 — no rule has completed enough forward validation yet; forward validation is mandatory before promotion

## Validation architecture
- Hypothesis graveyard entries: 30
- Multiple-testing strict BH q10 passes: 0 / 18 funding family tests
- Current regime: {'btc_trend': 'up', 'vol_state': 'normal', 'dispersion_state': 'alt-strong', 'breadth_pos': 88, 'btc_ret28d': -18.05}
- Cash posture shadow: active; flatness is scored as an active decision at +1h/+4h/+24h

## Real-money readiness gates (computed, machine-readable — v1)
- GATE1_forward_edge_sample: INSUFFICIENT_DATA — effective independent clusters too few (n=5)
- GATE2_shadow_portfolios_beat_btc: INSUFFICIENT_DATA — 2.71 days elapsed (<14) or insufficient closed trades (n=2)
- GATE3_net_expectancy_positive: INSUFFICIENT_DATA — n=10 (<20 required) (n=10)
- GATE4_prediction_skill: INSUFFICIENT_DATA — n=25 (<30 required); current brier 0.2579, bss 0.0065 (n=25)
- Verdict: 0/4 gates PASS. Overall: BLOCKED.
- Policy: Passing research gates never automatically enables real-money trading. Real-money deployment requires owner decision; the system never approves its own deployment.
- No timeline predictions: gates flip when evidence flips them, not on schedule.
