# METRICS BEFORE/AFTER — Phase 1+2 normalization and leakage fix
Generated: 2026-12-30 ~13:45 UTC. Test commands: `python tests/test_prediction_integrity.py` (7/7 PASS).

## Prediction scoring metrics

| Metric | BEFORE (old code) | AFTER (canonical schema + PIT-safe pools) | Interpretation |
|---|---|---|---|
| scored predictions counted | 17 | 22 | 5 resolved records (scored-hit×2, scored-miss×2, resolved+verdict×1) were silently excluded by the status filter — CONFIRMED exclusion bug, now fixed |
| Brier | 0.2499 | 0.2528 | slightly worse once all resolved outcomes honestly counted |
| Brier SE | not reported | 0.0132 | uncertainty now visible |
| BSS vs base-rate | +0.0848 | **+0.012** | the apparent skill was largely leakage-inflated: old reference pools used creation-time ordering that admitted outcomes not yet known at prediction time |
| reconciliation | none | 35 total = 13 open + 22 resolved + 0 cancelled/invalid/quarantined | full accounting, nothing disappears |
| fallback usage | hidden | family-pool 0, overall-pool 4, constant-0.5 18 of 22 | family labels missing on 32/35 legacy records — per-family base-rates mostly impossible for the legacy set; most reference rates are the trivial 0.5, so current BSS is close to a comparison against noise |
| records excluded from pools (no market resolution time) | n/a | 6 | conservative exclusion; never substituted with creation time |

## Honest conclusion
The old BSS +0.0848 must NOT be cited as evidence of skill. Corrected BSS +0.012 is statistically indistinguishable from zero at this sample size — **no demonstrated predictive skill beyond trivial reference as of 2026-12-30**. This matches the reviewer's warning. New predictions will carry explicit `family` labels so per-family base-rates become computable; until the forward sample matures, coverage of family-pool reference rates remains the binding limitation.

## Reproduced discrepancies (Phase 1 verification)
- Status values in file: miss 9, hit 8, open 12, resolved 1, scored-hit 2, scored-miss 2, missing 1 — exactly the reviewer's snapshot. CONFIRMED.
- P-006: `status='resolved'` + separate `verdict='miss'` — split representation. CONFIRMED.
- P-034: no `status` field at all; `type='barrier-touch'`, manual scoring, expires 2026-12-30T15:00Z. CONFIRMED — now inferred-open with a quality flag rather than silently dropped.
- Timestamp field chaos confirmed: ts/created_utc/scored_utc/resolved_ts/resolution_market_ts/expires/expires_utc/score_after across records with no consistent convention. CONFIRMED.

## Temporal leakage mechanism (Phase 2 verification)
Old `restime()` looked for `resolved_at`/`scored_at` — fields that virtually never exist in the records (actual fields: `scored_utc`/`resolved_ts`) — and therefore fell back to creation time for nearly every record. Sorting by creation time means "prior" pools admitted any earlier-created prediction regardless of whether its outcome was actually known at the candidate's creation. CONFIRMED leakage. Fixed: pool membership now requires a known market resolution time strictly before candidate creation; expiry is used only as a conservative upper bound (delays pool entry, never leaks); learned-time (scored_utc) is tracked separately and never substitutes for market time.
