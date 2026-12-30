# Postmortem — VVV PT1-003 — Dec-27 11:12 UTC

Outcome: closed full at 32.64 after 1m close-through of 32.65 invalidation. Net PnL **-$0.052** on $25 — essentially breakeven before costs, small cost loss after costs. MFE reached about 33.44 (+2.55%), so the round trip gave back the entire gain.

## Multi-dimensional decomposition

### Entry quality
Mixed. Fundamental flow was real (credits/buybacks improving, cooldown wave declining), but price was near ATH and the priced-in check was not clearly favorable. Negative funding was later shown not to be a clean VVV edge because positive-funding periods also performed well.

### Catalyst/timing quality
Weak-to-mixed. Jan/Mar emission-cut logic is real but not immediate enough for a short-term trade. ATH proximity historically weakens 24h timing. This was a slower fundamental thesis compressed into a short-term trade structure.

### Target quality
Too optimistic in practice. Price never reached t1 33.7; MFE 33.44 stalled below visible resistance/ATH zone. The systematic target reduction from 34.5 to 33.7 helped but still was not enough for a partial.

### Stop/trailing quality
Execution was mechanically correct: tight stop required a 1m close-through, avoiding pure wick noise. But economically it round-tripped a +2.5% move to a small loss. This is not proof the stop was wrong; it is evidence we need a validated profit-protection rule.

### Orderflow/positioning warning
Seller aggression and weak buy-share mattered. Positive bid depth looked absorptive but did not produce continuation. Negative funding was not sufficient because asset-specific validation is confounded.

### Portfolio/regime fit
VVV has high short-horizon BTC beta (~0.97 in the unstable 30h estimate), so it was not as diversifying as assumed. BTC rejection near 50k likely mattered.

### Cost discipline
Small target/reward geometry makes cost material. A breakeven gross trade becomes negative after costs. This supports the stricter net-of-cost RR standard.

## Forward hypotheses created, not promoted
- R-007 MFE-50 profit-protection shadow: if MFE ≥2% and price retraces 50% before t1, test partial/trailing. No execution influence until forward validation.
- Target-selection hypothesis: t1 should be placed before the first major supply/ATH friction, not merely at an attractive RR level.
- Asset-specific funding hypothesis: VVV funding is context only, not an edge.

## Counterfactual questions to track
1. What happens to price over 1h/4h/24h after this exit?
2. Would MFE-50 have outperformed the structural stop after costs?
3. Would partial at +2% have outperformed both?
4. Does VVV reclaim 33.0/33.4 quickly, making this exit costly, or continue toward 32.39/31.9, validating it?

## Epistemic status
Single-trade observation. No new executable rule. The correct response is forward measurement, not immediate overfitting.
