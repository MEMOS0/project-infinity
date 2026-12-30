# ML-002 design — registered Dec-29 morning BEFORE training anything
## Learning from ML-001 failure
ML-001 shadow was anti-predictive AND degrading. Post-mortem hypotheses: (a) feature set too noisy/undirected; (b) labels overlapping so model fit noise clusters; (c) wrong target (4h xs demeaned in bear tape is mostly mean-reversion noise).

## ML-002 principles (pre-registered)
1. Feature selection ONLY from pre-registered hypothesis families — no fishing:
   - momentum family: rel_btc_24h, rel_btc_1h, ret_4h, high_24h_dist, low_24h_dist (justified by H-MOMPERSIST registration)
   - violence family: r24 depth, vz volume deviation, r1 violence — justified by PT14 doctrine
   - microstructure: spread_bp, depth imbalance — weak prior, included for completeness
   - funding: context only, NOT directional (graveyard)
2. Target: forward 4h BTC-adjusted return, but trained on NON-OVERLAPPING episodes only (6h min spacing) — kills the overlap noise-fit
3. Validation: strictly temporal split — train on data before Dec-29, validate ONLY on data after. Forward validation continues rolling.
4. Rejection criteria pre-registered: if out-of-sample top2-bottom2 spread <= 0 or corr <= 0 on the post-Dec-29 window, model is dead, no retries with same features (anti-overfitting: max 2 architecture iterations per feature family per month)
5. No capital allocation regardless of validation until n>=30 independent forward episodes post-deployment shadow

## Status: registered, NOT yet built. Build when post-Dec-29 validation window has enough rows (est. 2-3 days).

## Amendment 1 — Dec-29 23:00, BEFORE any training (still pre-registration)
ML-001 live inversion proof (corr -0.31, t2b2 -3.6pp in rotation regime) requires explicit regime handling:
6. Regime features mandatory: btc_ret28d sign, rotation-spread state (ex-BTC 24h quantum spread percentile),
   breadth (% universe red), premium sign. Model must either (a) include regime x momentum interaction terms,
   or (b) train separate heads per regime. Rationale: momentum features demonstrated inverted sign in rotation
   regime — a single unconditional model will fit the dominant regime and anti-predict in the other.
7. Evaluation must report per-regime out-of-sample metrics separately, not just pooled. A model that works
   in only one regime is acceptable IF regime is knowable at prediction time (it is — all regime features are
   observable in real time).

## Amendment 2 — Dec-30 00:15 UTC, still pre-training: operational regime definitions
Removing ambiguity before build time (vague regime labels invite post-hoc regime-shopping):
- btc_ret28d sign: sign of BTC close/close-28d using daily UTC closes, computed at prediction time.
- rotation-spread state: mean 24h return of {ZEC,NEAR,ALGO,STRK} minus BTC 24h return, in pp. Percentile computed against trailing 90d of daily observations, expanding window, NO lookahead. State ROTATION if percentile >= 70, ANTI-ROTATION if <= 30, else NEUTRAL.
- breadth: fraction of the scan universe with negative 1h return at prediction time. Universe frozen as the current scan list (documented in scan.py); if universe changes, feature history is invalidated and rebuilt.
- premium sign: sign of BTC coinbase-okx premium in bp at prediction time, using the live collector series; missing data -> previous valid reading, staleness flagged beyond 10 min.
- Interaction spec choice: start with (a) linear interaction terms (momentum x ROTATION dummy, momentum x btc28d-positive dummy). Separate heads (b) only if interactions validate poorly — and that counts as one of the 2 monthly architecture iterations.
- Per-regime evaluation cells: (ROTATION, ANTI-ROTATION, NEUTRAL) x (btc28 positive, negative) = 6 cells; report t2b2 spread and IC per cell. Cells with fewer than 15 validation episodes reported as insufficient, not pooled away.

## Amendment 3 — Dec-30 02:52 UTC, still pre-training: regime-feature collection gap

Current features.jsonl rows capture per-asset momentum/violence family + btc_ret_1h/4h/24h + fng. MISSING for the regime spec in Amendment 2: btc_ret28d sign, rotation-spread state, breadth, premium sign. Rather than rebuild the collector mid-window (invalidates consistency), compute these ex-post at build time from the existing independent series: derivatives.jsonl (funding/premium), coinbase-premium.jsonl (premium sign), candles (btc28d, rotation-spread, breadth all derivable). Alignment rule: regime features must be reconstructed using ONLY data timestamped <= prediction-row ts. Document any reconstruction gaps as missing-data flags, never forward-fill across regime boundaries.
