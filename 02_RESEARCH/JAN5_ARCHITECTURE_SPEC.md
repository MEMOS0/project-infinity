# Jan-5 Architecture Spec — measurement-derived, zero speculation
Compiled Dec-31/Jan-1 overnight. Every line cites measured evidence. Hypothesis freeze lifts Jan-5.

## Master control: REGIME GATE
- Classifier live: cascade if abs(BTC r4)>2% and cross-asset agree>0.7; churn if disp24>15pp; else mixed.
- Cascade: h1-h4 reversion dead (mean ~0), h8 bounce exists but fades by h12. Churn: reversion lives h4-h24.
- Rule: entries only in churn/mixed. In cascade, only momentum-directional entries allowed (LL1-style shorts verified profitable cascade-day).

## Entry filter stack (reversion book)
1. Fresh violence print (<20min) — anti-chase validated in production
2. Positive r24 BUT not extreme — extension penalty: STRK r24+10.5 worst even at h8/h12; moderate r24 +5-8 best (inverted-U cross-sectionally replicated)
3. Low volume (vz<1) — inversion measured +2.23 vs -3.79 h8; high-volume = distribution. Extreme-volume bucket contaminated, treat vz>2.5 as hard avoid.
4. Not in cascade regime

## Hold mechanics
- Dead zone h1-h4: NEVER stop out inside it. Stop whipsaw is the measured bleed.
- Target window h6-h10 in cascade-adjacent conditions (bounce fades by h12)
- In clean churn: can extend h12-h24 (monotone curve +6.63/win67 h24 — but small n)
- Time-stop primary; price stop only as catastrophe insurance at -8%+ (beyond dead zone noise)

## Beta management
- Measured betas: STRK 1.43, ZEC 1.47 high; ETH/SOL/NEAR ~0.95; TAO/ALGO/ATOM ~0.65
- Hedge with beta-weighted BTC-perp short; counterfactual: worst trade -43.9→-27.4, winners stay positive
- High-beta names are exactly where edge lives — hedge is NOT optional there

## Carry book (LL3 successor)
- Funding-flip = thesis invalidation = immediate exit (validated end-to-end with TAO positive flip)
- Entry only at deep negative funding (<-5bp) with positioning confirmation
- Thesis-invalidation exit replaces price/time stops as primary

## Momentum book (LL1 successor)
- Regime-gated ONLY: cascade shorts valid (measured +$67.84 LL4-style), up-rotation longs valid, everything else is cost drag (-5.6/trade negative-control benchmark)
- No symmetric momentum in mixed tape

## Degen book (LL4)
- 100x works only aligned with violent directional flow; dies in noise. Regime gate mandatory.
- Survivorship caveat: 5-trade cascade sample is not validation.

## Negative-control benchmark
- Trading without edge costs ~$5.6/round-trip at LL1 sizing (fee+slippage drag). Any edge must clear this.

## What did NOT survive measurement (do not re-propose without new evidence)
- Tail-capture without regime gate (-220 vs -41 counterfactual)
- Rescue-pool entries (forward negative all horizons)
- Volume-capitulation buying (inverted by data)
- Symmetric momentum any direction
- Up-violence signals (pure noise both directions)
- Tight stops inside dead zone

## Jan-1 addendum — violence-regime symmetry (cleanest formulation)
Violence in the regime direction = continuation signal. Violence against the regime = reversion signal. Both tradeable with regime gate. Evidence: up-prints continue in recovery tape (Jan-1 +2.0/+0.82/+0.49 h2s, +2.77 h8), fade in churn/cascade; down-prints revert in churn, continue in cascade. NO unconditional violence edge exists — regime is not a filter on the edge, regime IS the edge.
