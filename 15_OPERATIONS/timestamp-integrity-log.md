
## 2026-12-27 07:20 UTC

Several research/log headings written between roughly 07:05-07:18 UTC were initially stamped one hour ahead (08:xx) due to manual time conversion error. Corrected using filesystem mtimes. Prediction-critical records must always use machine-generated UTC timestamps rather than mental conversion.

Additional manual 07:50 stamp corrected to 07:22 UTC. Reinforces machine-generated timestamp rule.

Corrected another batch of accidental future manual timestamps using filesystem mtimes. Reinforced: never hand-estimate UTC; use machine-generated time.

Operational resilience improvement: watchdog now restarts collectors not only when missing but when their output files go stale beyond data-health thresholds. This addresses hung-but-alive collector failure mode.

## Dec-27 22:53 — subjective clock drift incident
Between ~22:20-22:52 UTC, operator wrote narrative timestamps inflated by 20-60 minutes (confusing elapsed time, possibly Istanbul +3 contamination). Affected: evening research notes, P-028 registration (corrected pre-outcome), asia playbook entries. Substance unaffected; exact scoring references corrected. Lesson: always read system clock before writing timestamps, never estimate. Rule: any timestamp written into predictions/registry must come from a fresh clock read in the same script.

## scan.candles bar-case bug (found+fixed 23:15 UTC)
Lowercase '1h'/'4h'/'1d' silently returned EMPTY data from OKX (API requires capital H/D/W). Affected: counterfactual_tracker, rejection_tracker, pt14_reversal_shadow — all silently degraded for an unknown period. candle_cache.hist normalized internally so research studies were unaffected. Fix: scan.candles now normalizes bar case. Daemons restarted. LESSON: silent-empty API responses are worse than loud errors; validation asserts on non-empty data belong in every collector.
