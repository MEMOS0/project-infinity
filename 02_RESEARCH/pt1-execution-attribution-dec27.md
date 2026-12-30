# PT1 execution attribution — Dec-27 14:40 UTC

## Headline
Closed-action count n9: 1 winner, 8 losers, total realized -$3.015. Explicit allocated costs about $0.736. The account is flat at about $196.98.

## Attribution
- TAO: two close actions, total -$2.233. This is ~74% of all realized loss. The original TAO entry was a narrative/momentum breakout-style trade made before the later measured finding that simple breakout chasing is negative expectancy. This is the dominant error.
- NEAR: -$0.703. Tez için erken girilmiş; funding edge later shown beta/regime dependent and quantum information asymmetry weakened.
- SUI: -$0.185. Small controlled probe exit under BTC acceptance failure.
- PEPE: -$0.096. Small controlled probe exit under BTC acceptance failure.
- VVV: -$0.052. Tiny controlled invalidation.
- ZEC: -$0.011. Essentially flat.
- STRK: net +$0.265 across partial+runner, the only positive closed sequence.

## Execution-quality interpretation
- Risk control after the initial TAO/NEAR mistakes improved materially: later losers were small and controlled.
- The dominant problem is no longer catastrophic stop failure; it is **entry selection quality** and cost drag from probes.
- MFE/MAE confirms different failure modes:
  - VVV MFE +2.55% but final -$0.05: profit giveback problem.
  - STRK MFE +6.63% and net positive only because manual partial captured some profit.
  - SUI MFE only +0.54% / MAE -1.63%: thesis never really worked.
  - PEPE MFE only +0.78% / MAE -1.87%: thesis never really worked.
- Therefore the next improvement is not one universal trailing rule. It is separating trades that never work early (SUI/PEPE) from trades that work then give back (VVV/STRK).

## Action rules already enforced
- No simple breakout chasing.
- Funding is probe weight only, not normal-size signal.
- Funding must be abnormal within asset baseline and not structurally confounded.
- Entry must pass cost, liquidity, priced-in, regime and trigger-band gates.
- MFE-50 and alternative barrier geometries remain shadow-only until forward evidence accumulates.

## Cost vs raw price decomposition update
Across 9 closed actions:
- net realized PnL: -$3.015
- raw price PnL before allocated costs: -$2.278
- allocated explicit costs: about -$0.736

Interpretation: costs are material (~24% of the net loss) and they completely explain several tiny losing exits (ZEC raw +$0.049 but net -$0.011; VVV raw +$0.023 but net -$0.052; STRK runner raw +$0.022 but net -$0.008). However costs are not the main problem yet: the dominant loss remains raw entry/thesis quality, especially TAO/NEAR. The correct fix is both fewer low-quality small probes and better entries, not merely lower fees.
