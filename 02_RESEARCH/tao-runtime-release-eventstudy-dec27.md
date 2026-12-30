# TAO runtime-release event study — Dec 27 20:50 UTC

## Naive clustered result (do not use directly)
GitHub release timestamps for runtime502-603 show TAO/BTC forward excess returns of roughly:
- post4h mean +0.43pp, 5/10 positive
- post24h mean +3.12pp, 8/10 positive
- post72h mean +5.50pp, 7/10 positive

This looks strong but is **not credible as written**: releases are clustered in a period when TAO itself was strong, windows overlap heavily, and several releases occurred within days of each other.

## Proper thinning/control check
After thinning releases by72h, only4 independent-ish events remained:
- post4h mean -0.14pp
- post24h mean +0.85pp
- post72h mean +1.85pp

Time baselines over the same broad period were similar or stronger:
- daily baseline post24 mean +0.85pp; 72h-thinned baseline post24 mean +1.30pp
- daily baseline post72 mean +3.43pp; 72h-thinned baseline post72 mean +3.39pp

## Conclusion
There is currently **no validated TAO outperformance edge after runtime releases** once overlap and period drift are controlled. The naive release effect was mostly period beta/narrative drift. This supports treating v603 as implementation context, not a buy signal. It does not prove underperformance either; P-027 is a forward calibration test, not an established rule.
