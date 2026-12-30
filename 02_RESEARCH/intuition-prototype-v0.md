# INTUITION PROTOTYPE v0 — 2026-12-27 05:09 UTC

A frozen hypothesis-only composite scorer is now logging every 15 minutes to `03_MARKET_INTELLIGENCE/timeseries/intuition-scores.jsonl`.

Purpose: create pre-registered rankings that can be scored against forward outcomes later. This is the first concrete step toward the user's requested emergent-intuition system.

Important epistemic boundary: weights are hand-set hypotheses, not learned edges. No trades may be justified by v0 score alone. Only after forward labels accumulate and component-level predictive power is measured can weights change.

Current first snapshot was not actioned. The key value is the immutable time series: every future claim of improvement can be tested rather than narrated.

Amendment: before any outcome labels existed, v0.1 replaced forecast funding with settled realized funding in the funding component and separated negative-funding squeeze from baseline-crowded longs. This is a data-quality correction, not a learned weight change. Rows are labeled `intuition-v0.1-settled-funding-hypothesis`.
