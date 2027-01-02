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

## Jan-1 PM addendum — measurement-honesty corrections

1. **Episode-dedup is the master constraint.** All backward violence-reversion evidence = ~2 independent episodes (one Dec-31 cascade dominates). Per-print win rates are cluster illusions. Validation target: 5+ independent forward episodes positive before any edge claim. Spec confidence must be labeled hypothesis-grade throughout.

2. **MAE-quantified hold mechanics.** 8h MAE after down-prints: mean -3.07%, median -2.84%, worst -7.85%, 43% worse than -3%. Therefore: leverage cap 5-8x, catastrophe stop at -8%+ only (would have triggered zero times backward), time-stop primary, no stops inside dead zone. A -3% stop is a ~50% whipsaw machine — measured, not theorized.

3. **Entry timing irrelevant in xs.** Entry at print close vs +1h vs +2h vs +4h: h24 xs +2.56/+2.37/+2.62/+2.19. Confirmation entries at h1-h2 cost nothing — enter after regime check, no knife-catching needed.

4. **Asset selection inversion.** xs edge strongest in mid-beta liquid majors (+3.25/win100: ETH SOL NEAR ADA AVAX DOT FIL LINK), weaker in high-beta (+2.07 STRK ZEC PEPE) and low-beta (+1.03). Prefer liquid majors for the xs-capture book.

5. **Meta-lesson: simplicity mandate.** Composite refinement scores FAIL backward (score>=2 +2.23 vs score<2 +2.94) — with 2 episodes all cross-sectional slicing is noise-mining. Build the SIMPLE core: regime gate + beta hedge + wide-stop/h24-hold on liquid majors. Every refinement (size, volume, r24 interactions, funding) is a forward hypothesis to measure, not a filter to apply.

6. **Regime determines path, not endpoint.** Reconstructed regimes backward: cascade prints h24 +3.27/win100, churn +2.09/win93 — both positive at h24 (single-episode caveat). Regime gate's real function: avoid entries during active cascade because the dead zone is deeper/longer there (path risk at leverage), not because the endpoint differs.

## Jan-1 late-evening addendum — DEEP HISTORY REWRITE (supersedes prior filters)

50-day deep-history study (738 prints, 88→38 independent episodes depending on clustering) rewrote the architecture overnight:

**VALIDATED CORE (backward-significant):**
- Universal xs reversion: h24 +1.69, h48 +2.96 — ALL 14 assets positive
- Episode economics: 5x hedged after costs mean +8.4%/median +6.0% per episode, t=2.0
- Time-stable: no decay older vs recent halves
- Leverage ceiling 3-4x from xs-wick measurement (not 5-8x)
- Optimal hold ~48h not 24h

**REFUTED AT SCALE (all small-sample structure was noise):**
- r24 matrix (weak-side actually reverts MORE +1.70 vs +1.04)
- extension penalty (r24>10 no penalty +1.80)
- volume inversion (lowvol weakest +0.49)
- composite quality scores

**THE SIMPLE SYSTEM (only surviving design):**
1. Violence print detected (r1<=-1.5% hourly close, any asset in universe)
2. Enter long small slice + short BTC-perp hedge at stress-adjusted measured beta
3. Leverage 3x, position size small (many concurrent slices for tail diversification)
4. Hold 48h, time-stop only, no price stops in xs space except catastrophe (-15% xs?)
5. Exit mechanically. Most trades lose small, few win big — 8-loss streaks are NORMAL
6. Forward validation gate before any real money: 10+ independent forward episodes positive after costs

Everything else — regime gates, r24, volume, size, extension — is unvalidated noise until forward data says otherwise.

## Jan-1 night addendum 2 — LEG-2 CANDIDATE: up-print fade (backward, hypothesis-grade)

Episode-dedup deep scan of UP-violence prints (r1>=+1.5%): 891 prints / 125 episodes.
- h8xs episode mean **-0.48%, t=-1.98, 58% negative-rate** — up-prints FADE at h8 in xs space
- h24xs +0.37 t=0.68 — noise; the fade lives in the h4-h12 window specifically
- per-print h8xs +0.52 continuation is a cluster-correlation illusion — dedup flips the sign
- stable across halves (-0.34 / -0.62)

Candidate leg-2 for the simple system: up-print -> small-slice SHORT + BTC-perp hedge (beta-neutral short), 3x, time-stop ~12h. DOUBLES the opportunity set and is directionally complementary (down-leg harvests reversion, up-leg harvests fade). Forward validation gates apply identically — no real money on either leg until 10+ independent forward episodes positive after costs.

## Jan-1 night addendum 3 — hedge-ratio design resolution

The backward-validated edge quantity is xs = alt_ret - btc_ret (UNWEIGHTED, 1:1 relative). Therefore the hedge that captures exactly the validated edge is a 1:1-notional BTC-perp short, NOT a beta-weighted one. Beta-weighted hedging captures ra - beta*rb — a DIFFERENT quantity that was never validated. In cascades betas spike toward 1+ anyway, making 1:1 the conservative choice. Decision for implementation: 1:1 notional hedge; record betas for risk monitoring only. Shadow portfolio measures exactly the validated quantity (its xs formula is the ratio form, beta recorded but unused in PnL — correct-by-design for validation purposes).


## Jan-2 early-morning addendum � episode-size gate candidate

Backward: clusters >=8 prints (cascades) mean +0.42 xs/56% pos with -11.86 tail vs small clusters +1.79/62%. The simple system should consider reducing or skipping entries once a live episode exceeds ~15-20 concurrent prints � cascade-size is a regime variable (surviving filter class), not outcome conditioning. Forward data from the Jan-1 36-print mega-episode will be the first direct test.
