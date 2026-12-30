# Composite v05 design notes (NOT a rule — design exploration, 2026-12-28 23:30 UTC)

## Why v03/v04 are dead ends
- v03 ranked STRK #1 at the exact top of its distributed bleed — composites inherit my measurement artifacts because the features are hand-weighted narratives
- lesson already logged: intuition path runs through measured-forward ML, not hand-crafted weights

## What v05 would need to be (if ever built)
1. Feature inputs ONLY from forward-validated families:
   - violence/volume anatomy at entry time (protocol: violence-vs-volume-forward-protocol.md — needs n>=8+8 before any weight)
   - regime gate state (validated: BTC28d<0 = cash/shorts only for beta)
   - depth-monotonic structure (survivor family)
2. NO hand-set weights — any weighting must come from forward-outcome regression with out-of-sample validation
3. Versioned with rollback: every composite change is a rule-version bump with counterfactual tracking of the prior version
4. Multiple-testing correction across all feature candidates before inclusion

## Current evidence state (honest tally)
- violence>volume: 2 observations, same-episode, correlated — NOWHERE near sufficient
- exit-window (6h vs 12h): 1 mixed observation — nothing
- ML-001: early validation INVERTED — negative trust
- conclusion: there is no v05 yet. The correct composite today is the null composite — no ranking, no sizing, cash in bear.
