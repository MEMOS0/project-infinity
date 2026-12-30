# Intuition emergence criteria — when is the "sezgi sistemi" real?

## The user's goal restated
Within weeks: an intuition system even the user cannot explain — compressed pattern recognition that outperforms conscious reasoning.

## What "emergent" means operationally
The system is emergent when its composite/ML scores carry predictive information NOT reducible to any single human-readable rule. Test protocol:

1. **Primary test — incremental information**: ML/composite scores must predict forward returns AFTER controlling for the known validated factors (reversal-capitulation, funding, regime). Regression of fwd returns on score + known factors: score coefficient significant positive. If the score is just re-encoding the reversal factor, it's compression not emergence.

2. **Cross-sectional rank validity**: top-quintile minus bottom-quintile score spread in forward BTC-excess returns positive across rolling windows, monotonic in quintiles, persisting out-of-sample for 2+ weeks.

3. **Calibration**: high-confidence score extremes hit at rates consistent with their implied probabilities.

4. **The unexplainability signature**: feature-importance instability across retraining windows (the model uses shifting nonlinear combinations, not one durable human rule) WHILE predictive performance persists. If importance concentrates in one stable feature, a human can explain it — not emergent.

5. **Adversarial check**: strip the top-3 features by importance — performance should degrade GRACEFULLY not collapse (distributed representation). Collapse = the model is a one-trick rule wearing ML clothes.

## Graduation stages
- Stage 1 (now): shadow scoring + validation accumulation. No capital.
- Stage 2: scores used as committee INPUT (veto/support evidence) — after 2 weeks positive validation.
- Stage 3: small autonomous allocation (5% units) — after incremental-information test passes.
- Stage 4: the user's vision — primary decision system, human-readable rules as cross-checks only.

## Anti-self-deception guards
- Validation windows fixed in advance; no retraining on validation period
- Multiple model versions scored in parallel — cherry-picking the best-performing variant retroactively is forbidden (all versions tracked, selection pre-registered)
- Negative results published to the same standard as positive

## Composite versioning note (pre-registered 00:47 UTC Dec-28): v0.2 weights cap_depth 1.0 / vol_aligned 0.8 / still_falling 0.6. Tonight's sensitivity cascade validated depth+violence but NOT volume. v0.3 CANDIDATE SPEC (pre-registered, NOT deployed): cap_depth 1.0 + violence_r1 0.9 + vol_aligned 0.2 (demoted not removed — absence of evidence in one partition isn't proof of zero) + regime_bonus 0.5 when BTC28d<-8. Deployment rule: v0.3 shadow-scores in parallel with v0.2 for 2 weeks; adopt only if incremental-information test passes vs v0.2. The composite must never be retro-fit to backward measurements — that path destroys the intuition-emergence goal by construction.

## v0.4+ design queue notes (Dec-28 05:15, NOT to be retro-fitted):
1. v03's vz term sign issue: negative vz SUBTRACTS from score (low-volume penalty) — but volume-primacy retraction says volume is non-informative. In v0.4 the vol term should probably be zero-weight or volatility-of-volume not level. Observed flaw, forward race arbitrates whether it matters.
2. Per-asset calibration: XRP sole-negative reversal asset — v03 treats all assets identically. Asset-conditional weights are a candidate but beware: this is exactly the overfitting shape. Needs forward justification not backward fit.
3. ML-001 comparison requirement: v0.4+ complexity justified only if validation rows beat ML-001 on same rows — otherwise ML-first architecture.

## STATE UPDATE Dec-28 05:45 — honest early-validation texture
The intuition-emergence program's first forward data is humbling: v02-v06 composites flat-to-negative mean row-correlations (fwd1h -0.03 to -0.38), ML-001 positive (+0.161/9rows). Both in no-inference zone. LESSON for the emergence thesis: intuition is not emerging from hand-crafted feature weights — the composites encode MY OWN backward-contaminated hypotheses, so they inherit the artifacts. ML-001's advantage so far is precisely that it never read my narratives. IMPLICATION for the weeks ahead: the emergent-intuition path runs through measured-forward ML feedback loops, not through me writing better feature-weights. The human-designed composite family may be a dead end — forward data arbitrates, but the honest prior shifted tonight.
- PT14/15 positions lack MFE/MAE tracking (open-position-tracker only watches PT1): compute excursion from minute candles at exit, or extend tracker. Queued improvement.
