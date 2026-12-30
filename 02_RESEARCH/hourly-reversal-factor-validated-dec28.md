# HOURLY REVERSAL-CAPITULATION FACTOR — RESEARCH STATE (corrected through Dec-28 01:30 UTC measurement cascade)

## EXECUTIVE TRUTH (read this first — supersedes everything below where conflicting)
1. The factor's excess edge is REAL: positive every month, 10/11 assets, monotonic in depth+violence, replicates across timeframes. BTC-excess fwd12h ~+1.0/64 regime-gated.
2. The factor does NOT monetize long-only in bear regime: absolute fwd12h ~0/50 at best configurations, negative in December violent cohort (-0.92/39). Beta drag eats the excess. Cash beats it after costs.
3. It DOES monetize in bull regime: absolute +0.54/58 dip-buy. ONE factor, beta overlay decides monetization.
4. Bear rallies (+13-23%!) all fade — depth is no bottom signal; rip-selling correct, dip-buying suspended in bear.
5. Nearly every decomposition (session/cluster/weekday/volume/vacuum) was a sampling artifact. Surviving structure: DEPTH + VIOLENCE + REGIME-GATE + TIME-IN-POSITION.
6. PT14 (v1.1) vs PT15 (v1.2 violence-spec) horse-race running with pre-registered absolute-negative backward expectation — the arbitration of whether backward measurement predicts forward at all.
7. Design validated: no hard stops (destroys 70-80% expectancy), time-stop 12h+, entry delay peak +2h, no profit-taking, size-as-risk-control, max-3 concurrent.

---
## Original documented measurements below (chronological, includes corrected artifacts with their corrections inline)

# HOURLY REVERSAL-CAPITULATION FACTOR — VALIDATED (canonical doc)

## CANONICAL EDGE ESTIMATE (non-overlap corrected, supersedes overlapping figures)
**n201 independent events: mean +0.83% / win 61% / median +0.59% BTC-excess fwd12h.** Overlapping-sample figures (+1.31-1.84) are upward-inflated by cluster correlation — use the non-overlap number for expectancy math. Net of ~0.3% round-trip costs: +0.5% expectancy per trade. Still the only validated positive-expectancy edge in the system. All decomposition tables below retain overlapping-sample caveats unless marked non-overlap.

---
# Cross-sectional hourly reversal — validated significant factor (2026-12-27 ~22:20 UTC)

## Study design
- Universe: 18 assets, 1h candles, 125 days, 3,006 common bars
- Observations thinned every 4h → non-overlapping forward windows per asset: n=13,392 asset-obs
- Target: forward-4h return in excess of BTC
- Feature slices tested univariately; multiple-testing noted (6 primary slices)

## Results

| slice | n | fwd4h BTC-excess mean | t-stat (raw) |
|---|---|---|---|
| trailing-1h ret < -1% | 1273 | **+0.27%** | 4.22 |
| trailing-1h ret > +1% | 1205 | +0.15% | 1.72 |
| trailing-24h ret < -5% | 1519 | **+0.32%** | 5.47 |
| trailing-24h ret > +5% | 1378 | +0.02% | 0.22 |
| volume z > 2 | 634 | +0.33% | 3.40 |
| volume z < -0.5 | 3964 | +0.02% | 0.73 |
| unconditional | 13392 | +0.05% | 3.37 |

## Key asymmetry — the core finding
**Losers bounce; winners neither continue nor revert.** Trailing-24h losers (<-5%) outperform by +0.32%/4h. Trailing-24h winners (>+5%) show exactly zero excess — no momentum continuation AND no reversal penalty. The edge is one-sided: reversal-of-losers only.

## Honest caveats
1. Cross-asset correlation inflates raw t-stats (excess returns share residual beta). Deflated significance maybe t~2-3 for strongest slices — still meaningful.
2. Bear-regime-dominated sample (125d mostly drawdown) — reversal may be regime-specific. Cannot test bull regime in-sample. **Regime tag: bear/chop validated only.**
3. Mean effect +0.27-0.32% per 4h barely covers round-trip costs as a standalone trade (~0.2%+). This is a TILT, not a strategy.
4. Effect concentrated in tail events; median effects smaller.

## Rule extracted (R-REV-v1, weighting input — NOT standalone trigger)
- When other entry conditions are met, prefer assets with trailing-1h < -1% or trailing-24h < -5%; penalize entries with trailing-24h > +5% (zero expected excess — no chase edge).
- Consistent with rejection-quality finding (chase/late entries 75% protective). Now validated at scale with significance.
- Forward-validation: apply as scoring tilt in trade committee; measure whether tilted entries outperform non-tilted over next 20 entries.

## Refinement wave (~22:30 UTC) — factor strengthens with interaction slices

| slice | n | mean fwd4 excess | t | win% |
|---|---|---|---|---|
| ret24<-5% & volz>1 (capitulation) | 251 | **+0.583%** | 3.92 | 64 |
| ret24<-5% & volz<0 (quiet bleed) | 896 | +0.227% | 2.96 | 55 |
| losers still falling (ret1<-1) | 390 | **+0.681%** | 5.66 | 65 |
| losers already bouncing (ret1>+0.5) | 266 | +0.429% | 2.34 | 55 |
| losers flat last hour | 603 | +0.093% | 1.21 | 55 |

**Asset consistency: positive in ALL 18 assets** (STRK weakest +0.05, LTC +0.06; SOL/AVAX/SUI/PEPE/ADA/LINK/TAO all +0.4-0.54). Universal cross-asset consistency is the strongest anti-overfit evidence in the study.

Economic rationale: liquidity-provision premium — buying forced selling earns the spread. Capitulation volume marks forced flow.

## Rule upgrade R-REV-v1.1
Strongest honest form: ret24 < -5% AND volz > 1 AND ret1 < -1% (still falling). NOT yet a PT1 strategy — shadow validation first via PT14.

## Hold-curve measurement (~22:45 UTC) — edge GROWS with holding period
Triple-slice signals (ret24<-5 & volz>1 & ret1<-1), n=136:

| horizon | mean excess | t | win% |
|---|---|---|---|
| fwd1h | -0.03 | -0.29 | 58 |
| fwd2h | +0.13 | 1.19 | 58 |
| fwd4h | +0.69 | 4.15 | 63 |
| fwd8h | +1.03 | 4.67 | 68 |
| fwd12h | +1.44 | 3.70 | 69 |
| fwd24h | +1.94 | 4.20 | 71 |

**The edge is a 12-24h recovery, not a quick bounce.** fwd1h flat-to-negative: immediate bounce-chasing gets nothing. PT14 time-stop updated 4h→12h accordingly. Ideal hold may be 12-24h — shadow will measure realized curve.

## BTC-conditioning (robustness): NOT disguised beta-timing
- BTC 24h also down (<-2%): fwd12 excess +1.00% (n=111) — edge survives
- BTC 24h flat: fwd12 excess **+3.37%** (n=24) — idiosyncratic capitulation recovers hardest
- BTC-up cases nearly absent in bear sample — bull-regime behavior unknown
Conclusion: the factor is genuine cross-sectional alpha, not market-timing in disguise.

## Cluster-robustness (final validation): 26 independent clusters (48h merge)
Cluster-mean fwd12 excess +1.84%, median +1.15%, win 69%, n=26. Survives the pseudoreplication test.
Signal frequency ~1 cluster per 4-5 days; mixed size distribution (singleton idiosyncratic capitulations + market-wide crash waves).
R-REV-v1.1 status: VALIDATED-in-sample-bear-regime, forward-shadow PT14 live. Graduation gate: 20+ forward PT13 trades with positive net expectancy, then small PT1 allocation allowed.

## Winner-side mirror study (n=171 winner events) — asymmetry confirmed, chase penalty measured
- All winners (r24>+5): fwd12 excess exactly zero — no continuation, no reversal on average
- Winners still rising (r1>+1): **-0.62% fwd12** — chasing strength has measured negative edge
- Extreme winners (r24>+10): -0.70%, win 42% — buying after big moves loses
- Quiet winners: flat; fading winners: slight positive +0.44

## Unified principle (core intuition layer)
**The market pays liquidity provision and punishes liquidity demand.** Buying forced selling (capitulation) earns +1.84%/12h cluster-mean; buying strength pays -0.6-0.7%/12h. Zero-mean at midpoint. This single principle explains: rejection-quality stats (chase/late 75% protective), reversal factor, winner penalty, acceptance-failure dynamics. Every entry decision reduces to one question: "am I providing or demanding liquidity here?"

## Timeframe-scaling validation — factor exists at 4h too, even stronger
| slice (4h bars) | n | fwd12 excess | t | win% |
|---|---|---|---|---|
| triple (ret24<-5, volz>1, red bar) | 116 | **+2.32%** | 4.46 | **78** |
| ret24<-5 alone | 628 | +0.90% | 4.23 | 60 |
| winners ret24>+5 | 437 | +0.17 | 0.63 | 44 |

The factor is NOT 1h microstructure noise — it scales across timeframes with consistent sign and strengthening magnitude. This is a behavioral liquidity-provision premium, not an artifact. (Caveat: 4h obs unthinned/overlapping, t inflated; but 78% win rate and consistency across both timeframes is strong evidence regardless. All bear-regime sample still.)

## SCOPE BOUNDARY — factor does NOT apply to BTC itself (critical negative)
BTC hourly study (n=4466, same 125d):
- BTC ret24<-3%: fwd12 **-0.46%, t=-2.92** — significant downward CONTINUATION (momentum!)
- Adding capitulation filters: flat at best (+0.34, n=47, t=0.68)
- BTC winners: flat

**Structural interpretation:** BTC trends (especially in bear regimes); alts mean-revert around BTC. The reversal factor is cross-sectional — alts overshoot BTC on forced retail flow and snap back. BTC's own flow is macro/institutional and does NOT snap back. R-REV applies to alts ONLY, never BTC. PT14 universe correctly excludes BTC.
Implication for regime detection: when alts bleed but BTC holds (like tonight: BTC +0.54%/24h, alts -1.6 to -2.6%), alt capitulation is idiosyncratic-distribution, the reversal candidate class. When BTC itself capitulates, alt reversal signals are probably beta-contaminated — the cluster data already showed mixed results there.

## ANTI-OVERFITTING sensitivity grid (full-depth repaired data, 23:45 UTC)
fwd12 BTC-excess across parameter perturbations — (n, mean, win%):

| variation | n | mean | win% |
|---|---|---|---|
| baseline (vlb20, r24<-5, vz>1, r1<-1) | 86 | +3.53% | 79 |
| volz lookback 50 | 91 | +3.41% | 79 |
| volz threshold 0.5 (looser) | 121 | +2.76% | 72 |
| volz threshold 2 (stricter) | 45 | +3.08% | 80 |
| r24 -4 (looser) | 119 | +3.01% | 77 |
| r24 -7 (stricter) | 52 | **+4.78%** | **85** |
| r1 0 (looser) | 138 | +2.69% | 76 |
| r1 -2 (stricter) | 46 | +2.86% | 76 |

**Positive under EVERY perturbation; monotonic in capitulation depth (stricter r24 → stronger bounce); insensitive to auxiliary parameters.** This is the anti-overfitting gold-standard profile — the factor is not tuned to a lucky parameter point. (Means higher than the earlier cluster-adjusted +1.84 because repaired data spans deeper crash history; treat +1.8-3.5% as the honest range. Bear-regime caveat stands.)

## RAW (absolute) returns and BTC-path interaction — no BTC filter needed
n=86 signals: raw fwd12 mean +3.18%, win 64%.
- BTC fwd12 up: raw +3.84%, win 82%
- BTC fwd12 down: raw +2.00%, win only 32% (fat right tail — excess +5.83%)
- BTC fwd12 down >2%: raw mean +4.92%, win 40%, excess +11.72% — extreme divergence: crash-condition entries are high-variance lottery tickets with positive mean

Practical: factor is absolute-positive in all conditions in-sample; no BTC-direction filter needed for PT14. But in crash conditions expect 60-68% of positions to close red even though mean is positive — hard invalidation discipline is what makes the tail collectible. Sizing must not increase in crash conditions despite higher mean — the variance explodes.

## LAYER-1+2 COMBINATION — surprising result, hypothesis contradicted by measurement
Capitulation signals split by volume-profile position AT ENTRY (n=82):
- lands in LVN (vr<0.7, mid-vacuum): **+4.48% fwd12, win 86%** (n=51)
- lands mid-profile: +2.37%, win 71% (n=14)
- lands in HVN (at support): +2.79%, win 65% (n=17)

**The pre-hypothesis (capitulation-into-support = strongest) was WRONG.** Mid-vacuum capitulation bounces hardest and most reliably. Interpretation: vacuum-transit marks maximum displacement/exhaustion — fast deep drops through empty orderbooks are the forced-seller climax; grind-down-into-support marks slower distribution with less snap-back. MEASUREMENT beats narrative — documented as a lesson example.
Caution: overlapping obs, single regime, n splits smallish. Treat as strong directional evidence, forward-validate.
TAO implication: the committee's 170-172 shelf-entry plan may be too conservative — a capitulation flush into the mid-vacuum (174-178) with volume expansion already qualifies as a factor+vacuum entry. Update the committee framework: two-tier entries — aggressive tier on mid-vacuum capitulation signature, conservative tier at shelf.

## Session decomposition — positive in ALL sessions, strongest in Asia hours
- Asia 00-08 UTC: +5.76% mean, win 77% (n=30)
- EU 08-16 UTC: +1.21% mean, win 73% (n=33)
- US 16-24 UTC: +3.93% mean, win 91% (n=23)
Robust across sessions. Asia capitulation bounces hardest (thin liquidity displacement logic); US entries most reliable. Directly relevant to tonight's Asia window.

## STOP-CALIBRATION — hard stops destroy the edge (MFE/MAE analysis, n=86)
MAE distribution: mean -3.12%, median -2.04%, p25 -4.17% — deep drawdowns before bounce are the NORM, not the exception.
- Total fwd12 sum NO stop: +273.1 | with -3.5% stop: +183.4 | -5% stop: +222.8 | -2% stop: +145.4
- Stopped-out positions (-3.5%) would have averaged -0.3 — the stop saves little and kills recoveries
**The drawdown IS the premium**: liquidity provision means holding through adverse excursion. PT14 updated: hard invalidation REMOVED, 12h time-stop only, small fixed size as the sole risk control. This contradicts trading-instinct stop doctrine — documented because it's exactly the kind of evidence-over-instinct lesson the system exists for. Caveat: tail catastrophe protection absent in-sample; small size is the compensation.

## REGIME OVERLAY — dispersion configuration conditions the edge (n=494 events)
Cross-sectional dispersion regimes and mean alt fwd12 excess:
- BTC flat/up + alts bleeding (disp<-3): **-0.3%, win 47%** — isolated alt weakness CONTINUES, does not revert (n=17, small)
- all-bleed-together systemic: +0.97%, win 63% — systemic capitulation mean-reverts
- alts strong (disp>+2): +0.43%, win 55%

**Critical for tonight's config** (BTC holding + alts bleeding = exactly the negative-continuation regime): factor signals firing in isolated-alt-weakness regimes likely UNDERPERFORM the factor base rate — the weakness is informed distribution, not forced panic. The reversal edge needs systemic stress or asset-specific capitulation climax, not quiet dispersion bleed. PT14 implication: treat tonight's signals with extra scrutiny on the volume-climax requirement — without genuine capitulation volume, the signal is hollow in this regime. (n small, directional guidance not binding.)

## Exit-timing validation — 12h time-stop is optimal capital efficiency
Cumulative excess path: 12h +3.53 → 24h +3.97 → 36h +4.40 → 48h +4.58. Leg decomposition: 0-12h captures +3.53 (77% of 48h total); 12-24h adds only +0.45. No dead-cat reversal after the bounce (continuation mildly positive) — but capital efficiency strongly favors the 12h time-stop. PT14's design validated by measurement rather than intuition.

## Breadth-washout context (n=494): breadth-0% alone is weak edge (+0.4%/12h alt excess)
Confirms the factor design choice: broad washout breadth is mildly bullish, but the VOLATILITY-VOLUME capitulation signature is what concentrates the edge (+3.5%). Breadth without capitulation volume = noise-level. Current breadth hit 0% positive at 23:18 — necessary but not sufficient condition building.

## Day-of-week decomposition (overlapping events — directional only, not cluster-independent)
| Entry weekday | n | mean fwd12 BTC-xs | win |
|---|---|---|---|
| Mon | 41 | -0.58% | 32% |
| Tue | 78 | +0.76% | 62% |
| Wed | 42 | +1.60% | 48% |
| Thu | 138 | +3.21% | 81% |
| Fri | 78 | +1.60% | 73% |
| Sat | 89 | +0.47% | 58% |
| Sun | 26 | +2.36% | 88% |

CRITICAL: Saturday entries are the weakest weekend edge (+0.47/58%) and Monday entries are outright NEGATIVE — consistent with the Monday structural weakness finding. Weekend capitulation half as strong as weekday overall. SIZING OVERLAY (provisional, overlapping-sample caveat): Saturday-night/Sunday signals get 0.5-0.75x size multiplier; entries that would hold through Monday-forward get extra scrutiny since Monday is the weakest structural day. Thu/Fri entries are the premium window.

## Timezone nuance for tonight (Dec-27/28): entries 00:00-12:00 UTC Sunday are "Sunday" by UTC label (historically strong) and their 12h time-stops close before Monday-UTC begins — PT14's 12h exit naturally avoids Monday exposure. Entries late Sunday UTC (after 12:00) would carry into Monday — avoid or halve size. Saturday-evening entries (tonight pre-midnight) are the weakest bucket — extra selectivity warranted.

## Entry-timing robustness: delayed entries +1h/+2h/+3h after signal retain edge (mean 1.31/1.33/1.27/1.10, win stable 67-69%) — this is a structural liquidity-provision premium NOT a precise-timing scalp. Execution urgency is low; committee deliberation time is affordable; scan-timing imperfections cost little.

## Post-entry first-hour dynamics: immediate bouncers (+1% first hour) go on to best outcomes (+1.99/79%); entries that keep falling in hour 1 still positive but weaker (+1.18/67%) — NO pyramiding edge: averaging into continued decline adds exposure to the weaker cohort. Data-backed confirmation of no-averaging-down doctrine within factor entries.

## CRITICAL CAVEAT — temporal instability (overlapping events, monthly split):
| month | n | mean | win |
|---|---|---|---|
| 2026-07 | 8 | -0.45 | 25% |
| 2026-08 | 10 | +1.63 | 70% |
| 2026-09 | 40 | **-0.82** | 40% |
| 2026-10 | 85 | +1.86 | 85% |
| 2026-11 | 120 | +0.75 | 67% |
| 2026-12 | 70 | +2.99 | 69% |

The edge is NOT time-stable: Sep-2026 negative with meaningful n=40. The factor's positive expectancy is concentrated in bear/capitulation-heavy regime windows (Oct-Dec). Current regime (BTC 28d -16.4%) matches the favorable window — but this is regime-dependence, not universality. IMPLICATIONS: (1) regime gating is not optional refinement but core requirement; (2) if regime shifts to bull/chop (BTC 28d positive), factor exposure must shrink or stop — regime detector output is a binding input; (3) forward validation in the CURRENT regime is the decisive test. This is also a multiple-testing warning: the overall positive result partly reflects which months dominate the sample.

## Cluster-membership decomposition: idiosyncratic names (TAO/ZEC/STRK/VVV/NEAR/SUI/ALGO) n255 mean +2.12/63% vs major-cluster (ETH/SOL/XRP/DOGE/ADA/LINK/AVAX/DOT) n199 mean +1.27/72%. Idiosyncratic capitulation pays a larger premium with lower hit-rate (deeper forced-flow in thinner names); majors more consistent but thinner. Position-selection implication refined: idiosyncratic for expectancy, majors for consistency — mixed construction preferred over purity either way.

## Adjacent measurement — high-volume moderate declines (vz>2, -3<r1<-1, no depth requirement): n438 fwd4h BTC-xs +0.39/57% — mild reversion even without capitulation depth, consistent with volume being the core edge-carrier and depth amplifying it. Not independently tradeable (weak/overlapping) but directionally supportive of the volume-primacy interpretation.

## 4h timeframe session decomposition: ASIA (00-08 UTC) n15 mean **+6.09% / 93% win** vs europe +0.76/70 vs US +1.42/81. The Asia capitulation premium confirmed at BOTH timeframes (1h: +5.76/77). Asian-session forced-flow is the deepest liquidity-provision premium in the dataset — consistent with thinner books + leveraged retail concentration + margin-call cascades in Asian hours. OPERATIONAL: tonight's Asia window (00:00-08:00 UTC) is the premium signal window; any capitulation signals firing there get full size allowance within framework, other sessions get scrutiny. Caveat: n15 small, overlapping; but cross-timeframe consistency strengthens.

## CORRECTION — dispersion overlay weakened by cleaner sampling (23:55)
Non-overlapping 24h-spaced events: isolated-bleed entries (BTC flat) n51 mean **+0.78%/63%** vs systemic n117 +0.90/56 — BOTH positive, minimal difference. The earlier "isolated bleeds continue -0.3%" finding does NOT replicate under non-overlap correction — it was inflated by overlapping cluster correlation. REVISED STATUS: dispersion overlay is NOT a validated veto. Isolated-alt-bleed capitulation entries are acceptable when volume+depth confirm. The overlay remains a hypothesis under test, not a binding rule. Tonight's synthesis note classifying the tape as "AVOID" was premature on this evidence — corrected here. What remains true: volume+depth conjunctive requirement is the core filter; regime (BTC 28d) gating is validated; everything else is provisional.

## Day-of-week CONFIRMED under non-overlap resampling (n201): Mon -0.72/32% and **Sat -0.46/29%** both NEGATIVE; Sun +2.50/92% strongest (small n13); Thu +1.50/71 best weekday. Weekend-entry-negative pattern sharpens with cleaner sampling — consistent with positions suffering through the structurally-weak Monday window. OPERATIONAL BOUNDARY: tonight's midnight is the Sat→Sun transition — pre-midnight entries worst-bucket, post-midnight best-bucket. PT1 committee: Saturday entries 0.5x or avoided entirely; Sunday entries standard. PT14 unaffected (measurement purity).

## CORRECTION — cluster decomposition under non-overlap: major +0.87/69% (n90) vs idiosyncratic +0.81/54% (n111) — expectancies IDENTICAL; overlapping-sample idiosyncratic premium was artifact. What survives: variance profile difference (majors consistent 69% win, idiosyncratic higher variance 54% win same mean). Position-selection revised: no expectancy premium either way — select on diversification and variance preference. META-LESSON reinforced: virtually every overlapping-sample decomposition shrinks toward the aggregate mean under non-overlap correction; treat all overlapping decompositions as hypothesis-generating only.

## Session decomposition SURVIVES non-overlap correction (strongest actionable finding): **Asia (00-08 UTC) +1.93%/74% (n46)** vs US +1.22/60 (n63) vs **Europe +0.02/54 (n92) ≈ ZERO**. Asia premium real but smaller than overlapping suggested (+1.93 not +5.76). EUROPEAN-SESSION ENTRIES ARE WORTHLESS — a complete filter. OPERATIONAL RULE (high confidence): reversal entries only in Asia/US windows; European-window signals skipped or quarter-sized. Tonight's Asia window 00:00-08:00 UTC is the premium window — sizing overlay: Asia full, US 0.75x, Europe 0-0.25x.

## Entry-delay robustness CONFIRMED non-overlap: +2h delayed entry mean +1.01/65% vs immediate +0.83/61 — delay slightly IMPROVES outcomes (continued initial decline = better fills). No execution urgency; patient entries within 2h of signal are at least as good. Committee deliberation time fully affordable.

## Regime-gate mechanism confirmed by monthly forensics: Sep-01 BTC28d +23.5% (bull) → factor negative; Nov-01 -8.6% → positive; Dec-01 -22.9% → strongest. The temporal instability IS the regime dependence — mechanical rule: factor exposure only when BTC 28d return negative. Current -16.4% deep favorable. AUTO-PAUSE trigger for all factor-based trading: BTC 28d crossing above 0% — implement as hard committee gate.

## STRONGEST CONFIRMED FINDING — non-overlap 4h session decomposition: **Asia 00-08 UTC n11 mean +7.14%/91% win** vs other sessions +0.62/70 (n50). The Asia 4h capitulation signal survives the strictest sampling and slightly strengthens. Small-n caveat (n11) but consistent across 1h (+1.93/74 n46) and 4h timeframes and both sampling methods — the single highest-quality edge in the system. HIERARCHY OF SIGNAL QUALITY: (1) Asia 4h capitulation — premium full-size, (2) Asia 1h — standard, (3) US — reduced, (4) Europe — skip.

## Capitulation anatomy (non-overlap n201): volume leads depth in 70% of signal events, depth-first only 3% — the canonical sequence is INFORMED DISTRIBUTION (volume expansion at shallow depth) → PANIC COMPLETION (depth catches up). Tonight's tape (majors volume vz 2-3 at shallow depth) matches the early stage of the typical sequence. Watch implication: volume-expansion-without-depth is the EARLY WARNING, not the all-clear; depth often follows within hours. PT14's conjunctive filter correctly waits for completion.

## Early-entry vs full-capitulation test (24h-spaced non-overlap): volume-leads-shallow-depth entries fwd12h excess +0.11/52% (n279) = NOISE; canonical full capitulation +1.05/61% (n137). PT14's patience design quantitatively validated — waiting for depth completion is worth ~1pp/trade vs early entry. Practical rule for tonight: the broad volume expansion (LINK x4.4, ADA x2.6, STRK x2.5) is NOT yet actionable; entries only when r24 crosses -5 with volume sustained.

## Completion base-rate (12h-spaced): only 11% of volume-leads states (vz>1.5, moderate depth) complete to full capitulation within 6h (29/264). 89% of distribution bursts resolve without panic. Practical implication: volume expansion alone should NOT raise signal expectations much — most nights with exciting volume end quiet. Recalibrated tonight's prior: base-rate probability of any signal in next 6h is low (~11% per asset, somewhat higher across 13 assets jointly but with correlated outcomes).

## Support-position refinement (non-overlap, same n201 sampling frame): capitulation entries AT/BELOW the prior 24-90h base shelf +0.92/61% (n184) vs mid-vacuum entries (>8% above base) -0.1/53% (n17). Caveat: vacuum n small, but directionally consistent with microstructure logic — the edge is providing liquidity WHERE buyers historically exist. Sizing implication: support-position entries merit full session-size; mid-vacuum entries half-size at most. NOT yet in PT14 rules — queued as R-REV-v1.2 candidate for the NEXT version window (no mid-run tweaks; versioned changes restart validation counter per immovable criteria).

## EXIT GEOMETRY STUDY (non-overlap n201, hard-stop counterfactual) — DECISIVE:
- pure time-stop exits: 4h +0.49/60 (worst -5.9) | 12h +0.83/61 (worst -8.8) | 24h +1.42/67 (worst -11.2)
- with -3.5% hard stop: 4h +0.14/52 | 12h +0.10/51 | 24h +0.27/51
The hard stop alters 35% of outcomes and destroys 70-80% of expectancy at every horizon. The edge REQUIRES riding wicks — capitulation entries dip further before recovering (median MAE -2.5% consistent). Additionally the edge GROWS with hold time: 24h roughly triples 4h expectancy. PT14 configuration validated as correct: 12h pure time-stop, no hard stop, size-as-risk-control. The 4h hold would sacrifice half the edge; a 24h-hold variant is the leading v1.2 candidate (capital-recycling cost to be weighed). After-cost note: 4h+stop config would have been NEGATIVE expectancy net — the naive design would have silently bled.

## Profit-taking counterfactual (n201, 93 hit +2% MFE within 8h): holding to 12h beats exiting at +2% in 59% of cases, mean excess 2.02 vs 1.62. No early-profit-taking edge — the edge is TIME IN POSITION. Validated: pure time-stop design, no scaling out. (v1.2 candidate remains extending to 24h, not profit-taking.)

## MAJOR CORRECTION — Asia premium is cluster-confounded (00:40 deep-check): the 4h Asia +8.42/100% figure decomposes into ONE episode — Dec-03 04:00 UTC broad-market crash (9 of 11 events same bar, excess +5.7 to +33.8). Independent episodes n=2, not 11. The 1h Asia premium similarly concentrates: Dec-03 (+10.29 n6) and Nov-13 (+3.44 n6) dominate; single independent Asia capitulations are mixed/weak (+0.25 to +1.79 best, several negative). HONEST REVISION: the Asia "session premium" cannot be separated from cluster-width in this sample — big bounce episodes happened to occur in Asia hours. What actually carries edge: BROAD-MARKET CAPITULATION EPISODES (multi-asset simultaneous), regardless of session. Sizing hierarchy REVISED: (1) cluster-width is the premium-sizing variable, not session; (2) session effects downgraded to weak/unproven; (3) PT14's uniform sizing is closer to correct than the Asia-premium rule would have been. This is the measurement system catching its own artifact before it sized real positions — second self-correction of the night.

## CLUSTER-WIDTH — the actual premium-sizing variable (24h-spaced non-overlap): cluster-wide episodes (4+ assets in capitulation simultaneously) fwd12h excess +2.37 mean/+1.22 median/74% win (n53) vs isolated capitulations +0.72/60% (n82). Cluster-width triples expectancy. Mechanism: broad forced selling = deeper cross-market discounts + coordinated recovery. This REPLACES the session-premium sizing rule (cluster-confounded). Caveat: cluster events internally correlated — position-count risk management (max concurrent) is the correct mitigation, not size discounting. v1.2 sizing candidate: scale by simultaneous-signal count.

## Significance caveat on cluster-width: cluster-vs-isolated t=1.98 (uncorrected p~0.05). After Benjamini-Hochberg across tonight's test battery this does NOT clear strict significance. Classification: MEDIUM-CONFIDENCE directional finding with strong mechanism, NOT yet validated sizing input. Forward validation path: PT14 cohort will contain natural variation in cluster-width — score outcomes conditional on simultaneous-signal count. Do not hard-code size multipliers yet. Same discipline applied retroactively: NONE of tonight's decompositions would survive strict BH — they are hypothesis-generating measurements; the validated core remains the canonical +0.83/61 aggregate factor itself.

## Day-of-week cross-episode robustness check: SUNDAY positive effect survives — 6 of 7 distinct Sundays positive (+0.1 to +5.0) — broadest evidence of any decomposition, upgraded to ACTIONABLE-MEDIUM confidence. SATURDAY-negative does NOT survive — per-Saturday means +0.6/+0.3/-1.0/+0.6 mostly positive; the aggregate -0.46 was driven by win-rate noise — SATURDAY-AVOID RULE RETRACTED (was artifact). Thursday positive but cluster-inflated (11-26 +9.1, 12-03 +7.4 are the big cluster episodes). REVISED day-of-week guidance: Sunday entries standard-to-full size; all other days neutral; no Saturday penalty.

## VOLUME-PRIMACY CHALLENGED (00:35 sensitivity analysis, non-overlap 24h-spaced, n294 deep-decline events r24<-5 & r1<-1 partitioned by volume-z): vz<0 no-volume +1.11/60 (n65) — BEST bucket; vz 1-1.5 canonical zone -0.59/40 (n15) — WORST bucket; vz>=2.5 climax +0.63/61 (n105); intermediate buckets +0.76-0.96. NO monotonic volume effect; volume-primacy thesis NOT replicated in this sampling. Reconciliation problem: canonical factor sampled WITH vz>1 showed +0.83/61 (n201) — but this partition suggests the edge is carried by the DEPTH+falling structure itself, with volume neutral-to-noise. Methodological warning: bucket-boundary and spacing interactions make all these decompositions fragile. HONEST STATUS: the only robust claim is the aggregate deep-capitulation reversal tendency; EVERY decomposition (volume, session, cluster, day) shows sampling sensitivity. This is the third artifact-correction of the night and the most important: it demotes a "core" belief. Forward implication: PT14's conjunctive vz>1 filter is not validated as edge-positive vs depth-alone; the forward cohort IS the decisive test — track outcomes partitioned by entry-vz.

## DEPTH is the robust edge-carrier (sensitivity analysis n579, non-overlap, BTC-excess fwd12h): r24 -2..-4 shallow +0.26/50 noise → -4..-6 +0.51/59 → -6..-8 +1.20/62 → deeper-than-8 +0.99/68. MONOTONIC in depth — the signature of a real effect, unlike every other decomposition tonight. Plateau beyond -8. REVISED CANONICAL UNDERSTANDING: the reversal edge is carried by decline DEPTH (with still-falling r1<-1), not volume, not session, not weekday. Optimal entry depth -6%+ rather than -5%. PT14's -5 threshold captures the edge but the -6..-8 zone is the heart. v1.2 candidates now ranked: (1) depth-tiered sizing -6/-8, (2) 24h holds, (3) drop or re-test vz condition in forward cohort. This is what real validation looks like — most structure is noise; depth is signal.

## r1 sensitivity (n382 deep-decline events): r1<-2 still-crashing +1.27/69 BEST → r1 -1..-2 +0.47/57 (canonical zone, mediocre) → r1 -1..0 -0.29/46 negative → r1 0..+1 stabilizing +0.49/66. UNIFIED PICTURE: violence is the edge — deeper 24h decline AND harder final-hour selling both monotonically improve expectancy. The canonical r1<-1 threshold is too loose; the heart is r1<-2. Alternative entry-at-stabilization (r1 0..+1) shows similar expectancy with high win rate — a legitimate second entry style (buy the first green hour after deep capitulation). v1.2 spec forming: entries require r24<=-6 AND r1<=-2 for the violence-premium cohort, expected fwd12h ~+1.2-1.5/65-70 vs canonical +0.83/61. NOTE: these sub-buckets shrink n — forward validation remains the arbiter, but the MONOTONICITY across both depth and violence dimensions is the robust qualitative fact.

## Violence-spec unified test (non-overlap): r24<-6 & r1<-2 cohort n81 +0.95/62 worst -8.4 vs canonical-rest (r24<-5&r1<-1, no volume condition) n213 +0.57/62 worst -8.8. Improvement +0.38pp/trade — real but attenuated vs single-variable buckets (interactions don't compound linearly). Canonical-without-volume still positive +0.57/62 = depth-factor standalone exists but thin after costs (+0.27 net). Violence-spec ~+0.65 net expectancy. FINAL HONEST SYNTHESIS of the night's correction cascade: edge = depth+violence, moderate magnitude, everything else noise. The margin is thin enough that execution quality and cost control are decisive — consistent with the user's cost-drag warning from hour one.

## REGIME×DEPTH interaction (non-overlap, n507): BEAR regime — even shallow -2..-4 declines carry +0.67/52 edge, monotonic to -6..-8 +1.44/62, falling off beyond -8 (continuation risk). BULL regime — shallow negative -0.05/47, only deep zones positive. REGIME IS THE FIRST-ORDER FILTER confirmed from the third independent angle: in bear, moderate depth suffices; in bull, nothing reliably works. Current regime BTC28d ~-16 to -18% = deep favorable. FINAL FACTOR SPEC (v1.2 candidate, all evidence-weighted): regime BTC28d<0 (gate) + r24<=-6 depth + violence amplification + time-stop 12-24h + no hard stops + size as sole risk control.

## TEMPORAL STABILITY — the decisive robustness evidence (regime-gated canonical, non-overlap, by month): Oct +2.0/75 (n24), Nov +0.39/60 (n73), Dec +1.26/64 (n66). POSITIVE IN EVERY MONTH with n>1 — no negative month. Magnitude varies but sign consistent. Contrast with every decomposition that failed tonight: they broke down under re-sampling; the core depth-reversal factor does not break down across time. This is what separates the real effect from artifacts. Nov's thin +0.39 (net ~+0.1 after costs) warns the edge is regime-magnitude-dependent even when sign-consistent — some months are barely tradeable. December currently running stronger.

## Asymmetry confirmed from the mirror side: euphoria (r24>+6, r1>+2) fwd12h excess mean -0.03/median -0.69/only-40%-outperform (n144) — pumped assets usually fade vs BTC but unreliable mean (fat moon tail). Short-side edge weak/unstable; long-capitulation edge stronger and more consistent. FACTOR IS LONG-ONLY confirmed — no shorting infrastructure warranted. One-sided liquidity-provision premium.

## Execution-cost reality check (live spreads): ETH 0.1bp vs ADA 8.1bp vs NEAR 4.6bp vs STRK 3.5bp vs TAO 3.3bp per side. Round-trip cost drag: ETH ~0.21%, ADA/NEAR/STRK ~0.28-0.35%. Thin-margin edge months (Nov +0.39 gross) are barely breakeven on wide-spread alts after true costs — asset selection by spread matters. v1.3 candidate: spread-aware cost accounting + prefer tight-spread assets when signals tie. (PT14/15 currently assume uniform 0.1%/side — slightly understates alt costs; acceptable for shadow comparison since both specs share the assumption.)

## PER-ASSET consistency (regime-gated canonical, non-overlap): POSITIVE in 10 of 11 assets — TAO +1.67/69, SUI +1.56/69, ZEC +1.51/54, LINK +1.49/82, SOL +1.3/73, ETH +1.11/73 strongest; XRP -0.27/45 the sole negative, ALGO weak +0.38/50. Cross-asset breadth = signature of real effect vs concentrated artifact. With 11 assets one negative expected by chance — no asset exclusions without forward evidence. TAO ranking first is notable for the focus book. COMBINED VALIDATION PICTURE: temporally consistent (every month positive), cross-sectionally broad (10/11 assets positive), monotonic in depth+violence, regime-gated. The factor is REAL. The margin is moderate (net ~+0.5/trade in good regime) — execution and discipline determine whether it compounds.

## 4h-timeframe cross-episode check: 13 distinct signal days, overall +1.89/75 but Dec-03/04 cluster days (+8.5/+2.1, n18 combined) inflate the mean; Nov-20 (-0.09 n10) and Dec-21 (-2.52 n1) negative episodes exist. 4h signals remain positive-biased across distinct days but magnitude is cluster-inflated like everything else tonight. PT14's 4h lane is acceptable but not proven superior — forward arbitration.

## Simultaneity structure: 135 signal-hours, mean 2.5 assets, max 11 simultaneous, 28 hours with 4+. During cluster episodes PT14's max-3 cap binds hard — and selection among simultaneous signals is currently ARBITRARY (universe list order). v1.3 candidate: rank simultaneous signals by depth (deepest r24 first — consistent with depth-carrier validation), possibly by spread-cost tiebreak. Max-3 cap itself validated as sane risk control: correlated cluster entries are effectively one bet; 27% max exposure appropriate for shadow sizing.

## Entry-delay curve complete (non-overlap n201, BTC-excess fwd12h from entry): immediate +0.83/61 → +1h +0.97/62 → +2h +1.01/65 PEAK → +4h +0.54/61 halved → +8h +0.53/52 dead. The edge peaks 1-2h after signal close (initial wick provides better fills) and decays beyond 4h. Operational rules: (1) no urgency at signal close — deliberate patience is free-to-positive; (2) never enter 4h+ late — half the edge gone, win-rate collapsing; (3) PT14's immediate entries are fine but suboptimal by ~0.2pp vs +2h — v1.3 candidate: delay entries 1-2h post-signal with limit orders at signal-close price.

## December-only decomposition (current regime, n66): all-events +1.26/64; violent r1<-2 +2.45/65 (n26) — VIOLENCE is December's carrier; deep r24<-6 alone +0.47/56 (attenuated); violence-spec both +1.0/59. Interpretation: violence (final-hour selling intensity) is the most robust single amplifier — positive in pooled AND current-regime cuts. Depth-monotonicity weakens in December-only (interaction caveat) — depth is necessary as entry condition but amplification comes from violence. PT15's spec accidentally well-positioned (requires both), though interaction attenuation means real expectation ~+1.0-1.5 not +2.45. As always: forward arbitration.

## 4h-timeframe INDEPENDENT replication of depth-carrier (non-overlap, no volume condition): -2..-4 noise -0.03/44 → -4..-6 +0.57/65 → -6..-8 +1.65/67 → deeper +1.38/76. SAME monotonic structure on a different timeframe — the depth effect is not a 1h-sampling artifact; it replicates in independent bar construction. Cross-timeframe replication is the strongest form of robustness evidence short of forward data. PT14's 4h lane justified; 4h -2..-4 entries are noise and correctly filtered by the -5 threshold.

## SOBERING ABSOLUTE-RETURN REALITY CHECK (regime-gated canonical, non-overlap n164): BTC-EXCESS +1.02/64 looks strong — but ABSOLUTE fwd12h mean 0.0/median -0.04/50% win, worst -14.5%. The excess edge is real but it is a RELATIVE edge: in bear regime the alt bounce mostly offsets beta drag. For long-only unlevered portfolios (PT14/PT15/PT1), the monetizable edge is absolute, not excess. Implications: (1) the factor as-is is NOT yet proven tradeable long-only — the forward cohorts measure absolute outcomes and are the decisive test; (2) refinement paths: enter at market-wide stabilization signals (BTC exhausted) rather than asset-level capitulation alone, or pair with BTC hedge (not in mandate), or restrict to episodes where BTC itself is capitulating-completed (the cluster-episode structure — possibly WHY cluster-wide episodes outperformed: they coincide with market-wide selling exhaustion). This is the night's most important economic finding: relative edge ≠ absolute edge, and confusing them is how backtests lie.

## Absolute-return decomposition addendum: cluster-wide episodes (4+ simultaneous) ABSOLUTE fwd12h +1.67/66 vs isolated +0.94/62 (unthinned, all-regime). Interpretation caution: ungated/unthinned sample mixes regimes. Refined understanding: in BEAR regime, asset-level capitulation entries fight beta drag (absolute ~0); cluster-wide episodes mark MARKET-WIDE selling exhaustion — the moments when beta drag itself reverses — converting relative edge into absolute. TRADING SYNTHESIS forming: the monetizable signal is not "asset X capitulated" but "the market is capitulating broadly and exhausting" — enter the deepest/violent names WHEN cluster-width is high. This also explains the original cluster decomposition finding from a second angle. PT14/PT15 as configured will capture both episode types in forward test — outcome partitioning by cluster-width-at-entry is pre-registered analysis. If isolated entries prove absolute-negative forward, the v1.4 spec adds cluster-width as entry requirement (not just sizing).

## THE NIGHT'S FINAL AND MOST IMPORTANT MEASUREMENT — absolute monetization reality (01:20):
Violent entries (r24<-5, r1<-2, bear regime) EXCESS +2.45/65 in December — but ABSOLUTE fwd12h December mean **-0.92/39% win** (n38). All-months absolute +0.07/54. Across all windows (2/4/8/12/24h) absolute means are zero-to-negative in bear regime. The math: alts beat BTC by ~1-2.5% during post-capitulation windows, but BTC itself falls 2-4% in those windows — the excess edge is real yet insufficient to overcome beta drag for a long-only book.
CONCLUSIONS:
1. Long-only capitulation-reversal in bear regime is NOT a positive-absolute-edge strategy in backward data, full stop. Cash is the correct bear-regime posture absent further refinement.
2. The excess edge would monetize via market-neutral construction (long alt spot + short BTC perp) — outside current unlevered/no-short mandate, noted for future expansion discussion with owner.
3. PT14/PT15 forward cohorts now have a pre-registered EXPECTATION: backward predicts flat-to-negative absolute in bear regime despite positive excess. If forward shows positive absolute, backward measurement itself is indicted (regime-shift or sampling issues); if negative, the factor family is confirmed research-only until hedging becomes permissible.
4. The remaining long-only hope: cluster-wide-exhaustion episodes (absolute +1.67/66 unthinned) — the one configuration showing positive absolute. v1.4 candidate: entries ONLY when 3+ assets signal within the same hours (market-wide capitulation), all other entries skipped. This narrows frequency drastically but targets the one profitable-in-absolute structure.
5. Meta: this is why the owner demanded measurement reliability from hour one. Without tonight's cascade, weeks of forward-testing would have gone into structurally unprofitable specs. The measurement system paid for itself tonight.

## FINAL VERDICT on v1.4 cluster-only spec (day-thinned bear-regime n20): ABSOLUTE fwd12h +0.25/55, fwd24h +0.08/55 — after ~0.3% costs essentially BREAKEVEN. The unthinned +1.67 was intra-episode overlap inflation. FINAL HONEST STATE OF THE FACTOR FAMILY: no long-only bear-regime configuration beats cash after costs in backward measurement. The excess edge is real but is a market-neutral edge trapped inside a long-only mandate.
WHAT REMAINS VALUABLE: (1) PT14/PT15 forward cohorts continue as pre-registered arbitrations — backward null results can be wrong too; (2) the infrastructure + measurement discipline is the durable asset; (3) bull-regime deep-decline reversal showed +2.89/83 (n6 tiny) — the factor family may be a BULL-regime strategy misapplied to bear; when BTC28d flips positive, a NEW pre-registration for bull-regime reversal testing is warranted; (4) the regime-conditional knowledge base now knows what NOT to trade — avoiding negative-expectancy bear-regime longs is itself alpha vs the counterfactual of trading them. PT1's flat posture tonight is, per this measurement, the correct position.

## REGIME-DEPTH TIMING TEST — no contrarian edge at depth: when BTC28d < -15%, forward-7d mean -5.4/26% win (n878 overlapping); < -20: -5.2/26%. Deeply negative momentum CONTINUES negative — depth of decline is NOT a bottom signal. Caveat: sample dominated by the current sustained bear episode (late-2026), so partly tautological; but operational conclusion stands: bottom-fishing at deep-negative momentum is historically wrong, bears bleed longer than feels possible. CURRENT REGIME -16 to -18% sits exactly in the historically-still-falling zone. Strategic implications: (1) flat/cash posture further validated; (2) tonight's mild stabilization is probably NOT a bottom — no evidence supports treating it as one; (3) regime-flip detection requires structural evidence (not price depth) — research thread opened: what actually marked past regime transitions (funding normalization, volume-pattern change, correlation breakdown, news-cycle shift)?

## Bear-regime relief-rally anatomy: within BTC28d-negative windows, 7d max-bounce mean +5.0% but end-of-7d mean -3.0%; 16% of windows show 4%+ bounces fading to under half. Bear rallies are violent but fade — they are selling opportunities not entries. COMPLETE STRATEGIC PICTURE (end of night-one measurement program): bear regime = cash primary posture, rip-selling not dip-buying, capitulation-reversal excess edge real but non-monetizable long-only, bottom-timing by depth impossible, regime-flip detection is the only high-value timing research and requires structural not price evidence. When the flip comes, the prepared bull-regime playbook activates. Until then: measure, watch, preserve.

## BULL-REGIME PLAYBOOK pre-measurement (for regime-flip readiness): dip-buy in bull (r24<-4,r1<-1) excess +0.22/55 ABSOLUTE +0.54/58 — the reversal edge monetizes in bull via beta tailwind. Momentum-chasing in bull (r24>+6,r1>+1) excess -0.07/39, absolute +0.39/46 — chasing underperforms even in favorable regime. UNIFIED FACTOR IDENTITY: the reversal-capitulation factor is regime-agnostic in direction but regime-dependent in monetization — bear: positive excess/no absolute; bull: positive excess AND positive absolute. It is ONE factor with a beta overlay, not two strategies. When regime flips: same entries, profitable outcomes. This validates keeping PT14/PT15 running through the flip — their cohorts will span both regimes and the comparison periods will separate naturally.

## MECHANISTIC SYNTHESIS — why volume-primacy failed (01:35)
The night's measurements fit one coherent mechanism: (1) volume expansion LEADS price decline in 70% of capitulations, but (2) 89% of volume-expansion nights never complete into full capitulation — most resolve quiet. Therefore conditioning entries on volume confirmation means either (a) entering after the reversal already started (late confirmation, edge already harvested by price) or (b) filtering for the minority of episodes while the factor works across the full depth distribution. Volume is a TIMING artifact of the violence process, not an independent causal factor. Depth+violence+regime is the irreducible core; everything else was measuring the same episodes through different keyholes. PT15's volume-free spec embodies this synthesis — if PT15 forward-outperforms PT14, the mechanism is confirmed out-of-sample.
