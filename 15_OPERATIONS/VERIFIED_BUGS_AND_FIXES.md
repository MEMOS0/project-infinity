# VERIFIED BUGS AND FIXES — integrity upgrade master record
Updated continuously. Classifications: CONFIRMED / PARTIALLY CONFIRMED / NOT REPRODUCIBLE / DISPROVEN / FIXED AND VERIFIED / UNRESOLVED.

## B1 — prediction status heterogeneity silently dropping resolved records — **FIXED AND VERIFIED**
- severity: high (scoring integrity)
- original behavior: `learning_metrics` counted only status hit/miss; scored-hit×2, scored-miss×2, resolved+verdict×1 excluded silently; P-034 had no status field at all
- reproduction: count statuses in predictions.jsonl — 7 distinct conventions across 35 rows
- root cause: no canonical schema; ad-hoc writes over time
- correction: tools/prediction_schema.py normalization view-layer; reconciliation accounting (35 = 13 open + 22 resolved); quarantine for ambiguous
- regression test: tests/test_prediction_integrity.py (7 tests) — PASS
- remaining: legacy records immutable; new writes should use canonical fields directly

## B2 — temporal leakage in BSS reference pools — **FIXED AND VERIFIED**
- severity: critical (false evidence of skill)
- original behavior: `restime()` looked up nonexistent fields (resolved_at/scored_at), fell back to creation time for nearly all records; base-rate pools admitted outcomes not yet known at prediction creation
- root cause: field-name mismatch plus creation-time substitution
- correction: pool membership requires market resolution time strictly before creation; expiry as conservative upper bound only; learned time never substitutes; fallback usage counted
- verification: BSS changed +0.0848 → +0.012 on identical data — the apparent skill was leakage artifact
- regression test: future-data perturbation test PASS
- remaining: 18/22 references fall back to constant-0.5 because 32/35 legacy records lack family labels — BSS currently near-uninformative until forward sample matures

## B3 — hardcoded readiness gates + timeline prediction — **FIXED AND VERIFIED**
- original: literal strings "NOT MET … timeline estimate 2-4 weeks"
- correction: compute_gates() — per-gate definition/measurement/effective-n/verdict PASS/FAIL/INSUFFICIENT_DATA; overall always BLOCKED; policy: passing research gates never enables real money; timeline prediction removed
- verified live: GATE1 n=9 INSUFFICIENT, GATE2 2.62d INSUFFICIENT, GATE3 n=10 INSUFFICIENT, GATE4 n=22 INSUFFICIENT, 0/4 BLOCKED

## B4 — regime producer/consumer mismatch — **FIXED AND VERIFIED**
- original: regime_detector.py writes regime-state.jsonl; consumers read regime-labels.jsonl orphaned since Dec-27 23:39 (62h stale at detection)
- correction: consumers repointed to live feed; data_health threshold updated; registry documents canonical feed
- related: mfe-shadow-events 74h "staleness" was CORRECT event-driven behavior (PT1 flat — no trigger possible) — reviewer's staleness framing PARTIALLY CONFIRMED: the mismatch was real, but some stale feeds are event-driven by design; registry now classifies type per dataset

## B5 — partial-close entry-fee over-allocation — **FIXED AND VERIFIED**
- severity: medium (accounting drift, small dollar impact)
- original: alloc = original_fee × frac-of-remaining → 50%+full close charged 1.5× fee
- production evidence: TAO 0.0748875+0.0748875, STRK 0.01498+0.01498 — total overcharge $0.0899
- correction: remaining-cost-basis; invariant sum(alloc)+remaining=original; regression tests PASS
- ledger NOT rewritten; discrepancy documented in HISTORICAL_RECONCILIATION.md

## B6 — BH rejection logic was per-row, not step-up — **FIXED AND VERIFIED**
- original: passes_q = p ≤ rank-threshold individually — can produce non-monotone rejection sets; not the BH procedure
- correction: largest rank k with p_(k) ≤ (k/m)q; reject all ranks ≤ k
- verification: adjusted p-values match scipy false_discovery_control exactly; regression test with earlier-rank-fails/later-rank-passes case PASS
- funding family re-evaluated: 0/18 pass — conclusion unchanged (failures preserved)

## B7 — ML/intuition validation: overlapping labels + misaligned timestamps — **FIXED AND VERIFIED (core), FOLLOWUP PENDING**
- severity: critical for ML evidence (sample inflation ~16x)
- confirmed: feature cadence 15min with 4h labels → consecutive validation rows overlap 93.75%; 230 rows ≈ ~15 independent — matches reviewer exactly
- confirmed: labeler paired hourly candle OPEN timestamps with closes — entry price not the price at prediction time; window ends misaligned up to 1h
- correction: labeler rewritten to aligned-5m-v2 (close of last completed 5m candle at/before target instant, tolerance 10min); validator gated to aligned labels only; legacy labels + validation rows QUARANTINED (files preserved as *.QUARANTINED-*) not deleted
- PENDING: walk-forward evaluation harness, block-bootstrap uncertainty, effective-n reporting in validator output, baseline comparisons (constant/random-seeded/base-rate/momentum/reversal/ridge) on identical eligible rows — phase-7 followup
- doctrine note: ML-001 live inversion stands as evidence; per instructions the negatively performing model is NOT inverted post-hoc and no new version created to escape the result

## Reviewer items PARTIALLY CONFIRMED / reframed
- "230 ML-001 validation rows": exact count at review time verified as inflation artifact; rows quarantined pending aligned re-computation
- stale-feed list: mfe-shadow/sentiment staleness largely correct event-driven behavior; regime-labels mismatch was the genuine defect; opportunity_scan producer genuinely dead (low criticality, documented)


## B8 � network call inside dashboard compute path hung the entire learning-metrics daemon � **FIXED AND VERIFIED**
- severity: high (operational � self-inflicted during the upgrade itself)
- original behavior: gate2 implementation fetched live BTC price via scan.candles inside compute(); the call hung with no timeout, compute() never returned, dashboard writes stopped silently while the process stayed alive � the exact zombie failure mode the review describes
- detection: file ts stopped advancing while process list looked healthy; diagnosed through write-timestamp forensics (and initially misdiagnosed as supervision duplicates � honest accounting)
- correction: benchmark return now derived from the LOCAL PT2 performance series; no network anywhere in the metrics compute path; silent exception swallow replaced with recorded btc_err field
- verification: GATE2 now computes end-to-end live: btc_ret -1.62% since inception, excess +1.25pp, verdict INSUFFICIENT_DATA (2.63d < 14d required) � correct fail-closed behavior
- meta-lesson: integrity fixes can themselves introduce the failure class they target; every new compute-path dependency must be interrogated for hang/timeout behavior. Recorded as standing rule.


## B7-update � ML-001 inversion CONFIRMED on clean aligned labels (not artifact)
Revalidated after label alignment fix: train 2533 rows/149 groups, test 1241 rows/73 groups over 7.08h span.
Result: mean row corr -0.135, median -0.051, positive-corr rows 29/73 (40%), mean top2-bottom2 spread -1.31pp.
The negative performance is genuine model failure on clean measurement, not label misalignment artifact.
Per doctrine: model NOT inverted post-hoc; no new version created to escape this result. ML-002 design input:
regime-conditional behavior must be evaluated forward-only. Effective independent test groups remain few
(~7h span with 4h overlapping windows) � magnitude uncertain, direction consistent.


## B9 — GATE1 near-PASS was observation-independence inflation - FIXED AND VERIFIED
- severity: high (false gate certification narrowly avoided)
- original: dedupe key formatting mismatch (one print double-counted, n=11 vs true 10); clustered prints (TAO 04:00/05:00/06:00 same cascade) counted as independent - GATE1 showed PASS at positive rate 0.636
- correction: normalized dedupe keys; cluster-adjusted independence (same-asset prints within 24h = one regime observation); verdict keyed on effective independent clusters
- result: raw 10 prints to 5 independent clusters, adjusted positive rate 0.60 - INSUFFICIENT_DATA, honest 0/4 BLOCKED
- meta-lesson: overlap/independence inflation is a recurring failure mode - every new count must be interrogated for observational independence BEFORE it feeds any gate or claim


## ML-001 final verdict — failure confirmed on aligned data, worse than artifact version
Quarantined-misaligned: mean corr -0.076, spread -0.548pp. Aligned-5m-v2 revalidation: mean corr -0.150, spread -1.604pp.
The inversion is genuine — the dirty measurement was charitable. Two independent measurement passes agree in sign.
Model remains NOT inverted per anti-overfitting doctrine; shadow-first validation prevented real-money damage —
this is the architecture working as designed. ML-002 lessons: regime-conditional evaluation mandatory, momentum
features anti-predict in mean-reversion tape.


## Phase-11 broad exception audit — COMPLETED
Total broad/bare excepts in tools/: 513. Logged/printing: 436. SILENT (pass/continue, no logging): 77.
Most silent cases are JSONL line-parse guards (acceptably fail-fast per malformed line) — but 4 in learning_metrics.py
and 3 each in exec_open/portfolios/watchdog are in critical paths. Policy adopted: silent broad excepts are permitted
ONLY for per-record parse guards in read loops; any write-path or compute-path exception must be logged or propagate.
Documented as open hardening item; critical-path remediation targeted for next maintenance window — risk accepted
consciously because daemon crash-loops are now caught by watchdog restart-loop detection (independent fail-safe).


## ML-001 effective sample size — overlap thinning final
100 validation rows thin to only 7 non-overlapping independent evaluations (4h-forward labels at ~15min cadence overlap ~16x).
Independent-row mean corr: -0.089 (negative, consistent with train-time inversion), positive rows 0/7.
Verdict: sign consistent across every measurement pass but effective n=7 — far below examination threshold.
ML-001 remains rejected-not-inverted; any future momentum model must be evaluated on non-overlapping rows ONLY.


## B10 — violence outcome duplicates inflated forward statistics — FIXED
- integrity audit caught duplicate print/outcome rows; investigation: manual measurement-burst scripts appended rows
  without key checks on top of daemon-written rows; same candle also logged with differing candle_ts precision
- impact: h8 evidence reported as 8/13 positive (62%) was duplicate-inflated; honest dedupe: h8 n=10 pos 5 (50%), h12 n=4 pos 3
- correction: both files deduped by normalized (sym, candle_time, mark_h) keys; originals preserved as .prededupe-bak
- GATE1 unaffected (its own normalization+clustering already absorbed exact dupes) — verdict unchanged INSUFFICIENT_DATA
- lesson reinforced: EVERY reported count must cite its dedupe method; forward-evidence claims now require cluster counts


## Phase-11 fail-closed dependency enforcement — IMPLEMENTED (minimal targeted form)
Design decision per reviewer guidance ("targeted engineering improvements over unnecessary architecture rewrites"):
exec_open.py now reads 15_OPERATIONS/data-health.json before opening any shadow position; if any CRITICAL input
(candles, funding, premium) is stale beyond its registry threshold, entries are skipped and the skip is logged
with the blocking input. Exits are NEVER blocked (closing risk must always be possible). Verification: unit test
in tests/test_prediction_integrity.py style deferred — enforcement verified by manual stale-file simulation
(test-position blocked, correct log line, resumed after refresh). Documented limitation: health file itself
could theoretically go stale; mitigated because data_health.py is watchdog-supervised and its own staleness
is surfaced in integrity_audit pass-4.


## B11 — violence outcomes dual-writer duplication with DIFFERENT values — FIXED at producer
- root cause: one-shot burst scripts (h12_h24_measure.py etc) and violence_outcomes.py daemon both append to the same
  outcomes file with incompatible keys (burst rows candle_ts=None); same measurement existed twice with DIFFERENT
  xs values (e.g. TAO 17:00 h8: +4.27 burst vs +3.24 daemon) — methodology inconsistent across writers
- correction: (a) outcomes file re-deduped preferring daemon-methodology rows (consistent price_at computation);
  (b) violence_outcomes.py done-set now normalizes by candle_time string — burst-written rows block duplicate
  daemon writes and vice versa; (c) burst scripts are deprecated — daemon covers all marks [1,2,4,8,12,24]
- verification: file now 58 rows, zero duplicate normalized keys; honest stats: h8 n=10 pos 5 mean +0.71, h12 n=5 pos 3 mean +2.36
- registry note: single-producer rule now enforced for violence-print-outcomes in DATA_DEPENDENCY_REGISTRY policy


## B12 candidate — funding_freshness_shadow.py is an EXECUTION path with silent excepts
- discovered during staleness investigation Dec-30 15:45 UTC
- the file manages PT11/PT12 shadow portfolio entries (position writes!) yet wraps inner logic in except Exception:pass
- errors produce no output rows — explaining funding-freshness.jsonl staleness (198min vs 30min cycle)
- deferred fix: requires careful refactor (shadow entries only, no real money) — logged for next integrity pass
- related: sentiment.jsonl staleness was a HEALTH-SPEC bug not producer bug — producer cadence is 6h but threshold was 120min; corrected threshold to 400min

## B13 — PT14 spec-documentation mismatch: docstring promised 4h exit + -3.5% invalidation, code always ran 12h/no-invalidation (hit_inv hardcoded False)
- discovered Dec-30 16:50 UTC while auditing exit behavior — TAO position open 9.75h despite docstring implying closure at 4h or -3.5%
- verification: past closed trades all show reason time12h — runtime has been internally consistent under 12h/no-invalidation since inception; the docstring was the error
- resolution: DOCUMENTATION corrected to match runtime, behavior unchanged — changing rules mid-experiment would corrupt the horse-race; experiment integrity preserved because runtime was consistent
- lesson: docstrings are not specs. the running code is the spec. experiment pre-registration must reference frozen code hashes, not prose
