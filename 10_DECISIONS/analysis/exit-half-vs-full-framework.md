# EXIT HALF vs FULL — counterfactual measurement framework (pre-committed)

## The decision: at shelf-break 01:42 UTC, exited 50% at $183.46. Kept 50% with inv $181.

## Measurement plan:
### Scenario A: TAO breaks $181 → full exit triggered
- Half-exit cost: sold half at 183.46 vs would-have-been ~181 — SAVED ~1.3% on half
- Full-exit alternative: would have saved additional ~1.3% on remaining half (~$0.65)
- Verdict: half-exit suboptimal by ~$0.65 but within noise; discipline value positive

### Scenario B: TAO holds $181+ and recovers
- Half-exit cost: missing upside on half position
- Measure: at each checkpoint, (current_price - 183.46) * 0.2686 = opportunity cost
- If recovery to $190+: cost ~$1.75 — meaningful but bounded

### Scenario C: TAO grinds sideways 181-186 for days
- Half-exit roughly neutral; neither scenario dominant

## PRE-COMMITTED SCORING: at Monday close (00:00 UTC Tuesday), score which decision was optimal. Compare actual P&L vs counterfactual full-exit and counterfactual no-exit. Feed result into exit-sizing rules for future shelf-breaks.

## KEY QUESTION for learning: does the Monday-fade base rate (4/4) justify FULL exits at shelf-breaks on weekends? If yes, update exit framework rule.
