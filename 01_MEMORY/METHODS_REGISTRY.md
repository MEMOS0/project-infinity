# METHODS REGISTRY — compounding learning system (owner directive: day-1 methods must combine with day-40 research)

## Method M1: narrative-rotation trading
- Discovered: 2026-12-26 night. Evidence: PQ rotation selective, stacked narratives outperform (TAO/ZEC vs SUI/ALGO).
- Regime tags: post-catalyst thematic markets, bear-market rallies, thin liquidity.
- Status: TESTING (positions PT1-001/002 are live experiments).
- Combination candidates: sentiment extremes (fear/greed), funding-rate positioning, information-asymmetry detection.

## Method M2: information-asymmetry / recognition-lag
- Discovered: 2026-12-27 (NEAR case). Public-but-unconnected information → second-order plays.
- Regime tags: quiet news weeks, holiday tape, narrative-driven markets.
- Status: TESTING (PT1-002). Key uncertainty: recognition timing unpredictable → time-stop required.

## Method M3: positioning-fuel detection
- Negative funding + washed-out price + valid narrative = squeeze fuel. (NEAR -0.0097% funding observation)
- Status: hypothesis only, untested in isolation.

## Method M4: post-crash statistics discipline
- Glassnode base rates: post-crash ranges ~2 months, 6/7 make lower close within 3 months. USE as prior for ALL bounce trades — caps holding period, demands fast validation.
- Status: active constraint on all current positions.

## Data-source quality log (regime-tagged, per owner directive)
- OKX tickers/candles: reliable, real-time. USE: everything.
- OKX funding rates: USE for positioning-fuel detection. Regime: works best in retail-heavy alts.
- Orderbook depth measurement: USE for realistic cost modeling. Caveat: weekend books thinner than weekday.
- Fear/greed (alternative.me): USE as contrarian backdrop only — never as entry timing. Regime: most useful at extremes after flushes.
- ETF flow data (Farside via news): USE for institutional inflection. Lag: T+1. Regime: works in headline-driven institutional eras.
- Glassnode weekly analysis: USE for base-rate discipline. Regime: post-crash windows.

## Method M5: leverage-vs-spot rally discrimination
- Discovered: 2026-12-27 via ZEC case. ZEC futures volume $12B/day vs spot $852M (14:1), OI +35% into rally = leverage-driven, fragile, reversal-prone. Compare NEAR/TAO: prices recovering WITHOUT OI increase = spot-led, durable.
- Rule: before entering any momentum trade, check futures/spot volume ratio + OI delta. Leverage-led rallies need tighter timing or avoidance; spot-led rallies can be held.
- Status: ACTIVE constraint — reason ZEC is watch-only despite strongest narrative.

## Anti-pattern AP1: Korean weekend pumps (DO NOT TRADE — documented 2026-12-27)
- Pattern: no-news pump starting ~00:00 UTC Sat/Sun (09:00 KST), Upbit KRW volume leads (sometimes >BTC volume), small caps <$50M mcap, futures OI explodes toward 100% of mcap, funding at floor -2%/hourly, spot volume a fraction of perp.
- Instances observed: MOVE +43% Dec 26 (mcap $26M, OI $25.8M, funding -0.66%, longs ratio collapsed 64%→46%), SUPER perp pump Dec 25 ($48.8M perp in 2h vs $8.8M spot all day).
- Verdict: manipulation/momentum game = gambling not calculated risk. EXCLUDED from trading universe. Value: regime indicator — bear-market thin weekends are pump-and-dump season; serious money absent.
- Discriminator note: if a real announcement accompanies the move, it's a different beast — always check news first. MOVE had zero news (newest post September).

## Evidence base E1: momentum vs reversal cross-section (academic, verified 2026-12-27)
- [EconLetters 2019] Crypto momentum highly significant SHORT-term (J/K daily), disappears long-term. Supports short holding periods for momentum trades.
- [IRFA 2021, 3600 coins] CRITICAL NUANCE: daily REVERSAL for illiquid small caps vs daily MOMENTUM for the handful of largest/most-tradeable coins. Effect driven by illiquidity.
- [LUT 2022, BTC 1-min 2016-21] Beating buy-hold is hard but momentum strategies can do it even with fees; mean reversion less consistent.
- OPERATIONAL RULE: momentum approach valid ONLY in liquid large caps (my specialist universe qualifies). Small-cap pumps follow reversal — additional reason AP1 exclusion is correct. Never apply momentum logic to illiquid small caps.

## Data-source addition: DeFiLlama Quantum Readiness tracker
- Canonical industry reference (60 chains): 10 mainnet opt-in, 9 testnet, 13 proposal, 22 research, 6 NO PLAN, ZERO at mainnet-default.
- KEY FACT: entire industry is opt-in stage — the PQ premium is narrative not reality everywhere. Theme = trade not investment.
- TAO PQ caveat discovered: rollout OPTIONAL, browser wallets don't support yet (Dec 3 docs) — less complete than narrative implies. ALGO's "1M PQ transactions" inflated by NFT campaign. Skepticism warranted on all PQ completion claims.
- Grayscale Research pushing the theme in December analysis — they talk their book (AI fund holds TAO/NEAR) but are also narrative distribution channel.
- USE: verify any future PQ-narrative claim against the tracker before trading it.

## Evidence base E2: TAO volume-breakout forward returns (measured 2026-12-27, n=7, 6 months OKX daily)
- TAO days with close +5% AND volume >2x prior-10d-avg: forward returns avg +1d -1.2%, +3d -1.5%, +5d +0.9%. Win-rate +1d only 29%.
- TAO volume breakouts FADE on average — no positive momentum follow-through in base rate.
- Latest analog Dec 18: +12.7% breakout → -6.3% next day, -6.2% in 5d (then recovered later — fades in this theme have been buying opportunities so far).
- Sample small (n=7), bear-market dominated — not decisive but UNFAVORABLE prior for breakout-chasing in TAO specifically.
- CONSEQUENCE for PT1-001: entry was partially momentum-continuation — base rate says that component is weak evidence. Position retains narrative/positioning rationale but must be watched tightly; failure to hold $183-185 breakout shelf = early-warning before invalidation.

## PROCESS LESSON L1 (first genuine lesson candidate)
- I checked the base rate AFTER entry, not before. Correct process: base-rate check is part of pre-trade checklist. Implemented in trade template from PT1-003 onward.
- Verification path: compare hit-rate of trades entered with vs without prior base-rate check over coming weeks — only then does this count as LEARNED (owner's rule).

## Evidence base E3: cross-asset breakout base rates (measured 2026-12-27, 300d OKX)
- NEAR: 12 breakout days → avg +5d +8.0%, winrate 67%. STRONG positive follow-through. NEAR momentum edge historically real.
- NEAR high-volume DROP days (n=5): +3d +3.5% mean-reversion positive. Dips recover.
- BTC: 4 breakout days → +5d +6.0% avg 75% winrate (but n tiny). BTC high-volume drops: negative follow-through (-2.4% +3d) — BTC break-era behavior: down-moves continue, up-moves continue = trend asset.
- TAO: fades (E2). ASYMMETRY: same setup has opposite base rates per asset — asset-specific behavior dominates generic technical patterns. ALWAYS measure per-asset base rates, never assume patterns transfer.
- CONSEQUENCE: PT1-002 NEAR momentum component has empirical support. PT1-001 TAO relies on narrative/positioning only — downgrade momentum contribution to zero in EV accounting.

## Universe completeness check (2026-12-27)
- Pure-PQ small caps (QRL etc): dead/illiquid — QRL volume $38k/day, untradeable. Market pays ZERO premium for pure quantum resistance without narrative stacking. Third confirmation of the stacking rule.
- Liquid tradable PQ universe is CLOSED: TAO, ZEC, SUI, ALGO, NEAR (all OKX). Nothing else qualifies on liquidity + PQ-story combined.

## Evidence base E4: quantum-theme wave structure (measured 2026-12-27 on Dec ZEC/TAO dailies)
- ZEC: quantum narrative started Dec 3-4, yet price FADED for 2.5 weeks ($895→$612 by Dec 14) before Anthropic catalyst (Dec 22) re-ignited: $611→$805 (+32%/4d).
- TAO: crash $183→$144, PQ-upgrade wave Dec 18 (+12%) faded -10%, second wave Dec 23-26 $164→$186.
- PATTERN: narrative themes move in catalyst-keyed WAVES (+15-30% over 2-4 days, then 30-50% retrace), not continuous drift. Narratives need continuous catalyst FUEL; true-but-stale stories fade.
- Sample caveat: 2 waves only — treat as working model not law.
- OPERATIONAL RULES: (1) entry near wave-top is marginal EV — prefer retrace entries at 30-50% of prior wave; (2) take profits fast at targets in theme trades because retraces are reliable; (3) re-entry after stop-out belongs in the retrace zone, not chasing; (4) fresh-catalyst pipeline monitoring is THE alpha for theme continuation — track upgrade dates, announcements, media coverage cadence.
- CONSEQUENCE for open positions: PT1-001 entered near wave-2 top — documented weakness. If stopped at $181, re-entry plan: TAO retrace zone $168-175 with fresh catalyst or basing confirmation. If T1 $200 hits, sell fast per wave-retrace reliability.

## Evidence base E5: correlation/beta structure (measured 2026-12-27, 90d daily OKX)
- TAO: beta 1.02, corr 0.75 — systemic coupling strong; narrative contributes 44% of variance.
- NEAR: beta 1.08, corr 0.62 — most idiosyncratic of held positions (62% independent variance).
- ZEC: corr 0.55 — most narrative-driven in universe.
- ETH/SOL corr 0.9+ — pure beta instruments, no point trading them for alpha in this regime.
- PORTFOLIO IMPLICATION: both positions ~1.0 beta — a sharp BTC leg-down stops both regardless of narrative. Combined worst-case stop-loss ≈ -$5 (-2.5%). Accepted per mandate. Diversification across narratives does NOT diversify beta.
- E6 narrative-lifecycle framework (4pillars + mydefitalks): hype phase weeks-to-months then collapse/rotation, only few reach adoption. Quantum theme day-24 of hype phase; UNUSUAL features: real ongoing AI-cryptanalysis fuel + dated migration deadlines + measurable onchain behavior. Expect peak hype late-Jan (catalyst cluster convergence), diminishing wave amplitudes by Feb. Trading window NOW; plan theme exposure reduction into late Jan. [verified-vs: framework generalizes from NFT/DePIN/AI cycles]
- M6 post-exit counterfactual tracking (user-mandated): every closed position analyzed 24/48/72h after exit — exit_was_top, exit_protected, regret_net metrics. Counterfactuals: what if stop tighter/wider, earlier/later exit. Both winners AND losers tracked. Feeds entry/exit calibration.
- M7 catalyst-mapping method: reconstruct wave causality by matching pump timestamps to primary-source events. Verified: waves are catalyst-driven. Practical rule: no catalyst in pipeline = no wave expectation; never anticipate rotation without an identified trigger.
- L2 (process lesson): information-asymmetry claims need pre-entry coverage search. NEAR thesis assumed quantum story unrecognized; press coverage existed 3 weeks prior. Facts-available ≠ capital-rotating. Rule: before claiming asymmetry edge, search "asset + thesis keywords" for prior coverage; if covered but price unmoved, the trigger must be something other than information — identify it explicitly.
- L3 (belief update, measured): "pure-PQ doesn't pump" rule scope was wrong — applies to FAST hype-pumps only, not sustained trends. MEASURED: ALGO +32%/30d = best performer in universe (ZEC +8.6%, BTC -18%, NEAR -25%). Market IS rewarding pure-PQ credibility slowly (Micali/Turing-founder + most advanced implementation + earliest catalyst). Refinement M5b: narrative-stacking rule predicts immediate momentum; pure-PQ with genuine implementation credibility can outperform on slow accumulation. Also: leaders keep leading in narrative regimes — laggard-rotation bets (my TAO/NEAR) are lower-probability than leader continuation (ZEC).
- NEW CONDITIONAL SETUP: ZEC breakout continuation — if ZEC breaks $825 with volume expansion, wave continuation confirmed; evaluate entry Monday (discipline: no Sunday thin-tape entries). Volume compression $800-810 48h = energy storing.
- measured down-betas (300h): TAO 0.80, NEAR 0.95 vs BTC in quiet tape — but beta spikes toward 1.5+ in real flushes (correlation convergence, documented universal pattern). Conservative flush estimate: positions -8-10% if BTC -5% = -$12-15 portfolio impact. Kill-switch levels remain the real protection.
- M8-candidate (funding-sign edge): negative funding predicts positive fwd-24h returns in universe (NEAR+1.75/TAO+2.11/ZEC+8.22 vs positive-funding baselines). Small-n — hypothesis supported not validated. Application: strengthens entries when funding flips negative during setups; weakens them when funding extreme positive.
- measured 4h correlations: NEAR-BTC 0.77, ZEC-BTC 0.74, NEAR-ZEC 0.79, TAO-NEAR 0.59, TAO-ZEC 0.38 — book is effectively one beta+narrative bet; diversification illusion documented. Position sizing already reflects; no leverage of the illusion.
- AP1 VALIDATED (measured outcome): MOVE Korean weekend pump -21.8% from peak within 48h of exclusion call. Chasers destroyed. Anti-pattern confirmed with outcome data — exclusion rule proven correct. first validated rejection.
- pre-wave forensics (wave2 ZEC): NO informed-flow footprint — price drifted -0.9% in 12h pre-catalyst, volume only 1.34x. Catalyst-driven waves are genuine surprises; edge belongs to fast REACTION not anticipation. Strategy implication: optimize catalyst-detection latency (RSS monitoring frequency, press-release sources) rather than predictive positioning. Wave-chasing after catalyst confirmation is legitimate not inferior.
- reaction-latency validation (M9): wave-4 impulse unfolded over hours (26/18:00 +2.4%, 19:00 +3.8%) — even 2-3h post-catalyst entry captures most of move. 15-30min scan cadence comfortably adequate for swing horizon. Agent-structure fit CONFIRMED for this strategy class.
- L6: small-n pattern studies in trending regimes = artifacts. M8 funding-edge falsified by 33-day rigorous test. Funding = context not signal.
- microstructure fingerprint observation (small-n, weak): high-volume up-hours CONTINUE in TAO (+0.33%/67% fwd-4h) but FADE in NEAR (-1.48%/20%) — NEAR rallies get distributed, TAO rallies continue. If replicated: NEAR exits should be faster on strength, TAO can hold through strength. Needs more data.
- L7 TIMELINE-DRIFT lesson: manually-written timestamps in logs drifted hours ahead of real time during long session (wrote "16:50/18:35/20:10 UTC" when real time was ~00:40-02:00 UTC) — compressed-event illusion. RULE: NEVER hand-write UTC timestamps from mental estimation — always run date -u first. ALL log entries now use script-generated timestamps only. Also: only ~5h elapsed since mandate start, not 24h+ — recalibrated: CME open ~21h away, Monday Asia test ~29h away, P-005 window not yet started. The 177.3 low was pre-pump Saturday, invalidation never threatened.
- L8: attention-asymmetry framing corrected — theme is ALREADY mainstream-covered (Reuters Dec-4/9, Bloomberg Dec-10/23). Coverage≠attention though: Google Trends retail attention LOW despite press — unusual configuration. Real asymmetry is RETAIL-specific: press-covered, retail-absent. Retail cascade (final parabolic wave fuel) still ahead BUT the "unknown secret" edge is dead — everyone in the market knows. Adjust: no more information-asymmetry claims in thesis docs; edge is timing/rotation/structure not secrecy.
- L12: verify event dates before analysis — old news re-reported as new is a trap. Cross-reference primary source timestamps. Same class as L7 (temporal verification).
- M10 execution-cost measurement (2026-12-27 02:55 UTC): top-of-book spread + visible depth must be measured before assuming slippage. Small $50-100 orders have negligible impact beyond half-spread in TAO/ZEC/NEAR/SUI; fixed 5bp slippage assumption is conservative. Collector now logs bid/ask/spread_bp every 5min for regime-dependent execution-cost learning. Operational rule: dynamic depth-aware model required only if order size becomes material versus visible 10bp depth.

- M11 prediction scoring automation (2026-12-27 03:05 UTC): `tools/score_predictions.py` now auto-scores price-scorable predictions at resolution/expiry using candles, writes immutable per-prediction score JSON, handles barrier ordering conservatively, and keeps external/manual predictions separate. Purpose: learning must be measured hit-rate change, not markdown narrative.

- M12 operational-risk denominator method (2026-12-27 03:11 UTC): never infer product failure frequency from complaints alone. Find denominator dashboards/APIs. NEAR Intents example: complaints looked severe until Intents Desk showed 24,271 swaps/24h, zero overdue public refunds, and refund incidents dominated by QUOTE_EXPIRED rather than stuck loss. Operational risk requires rate + severity + resolution latency, not anecdotes.

- L13 catalyst-evidence grading (2026-12-27 03:14 UTC): a real catalyst is not necessarily a true market interpretation. Anthropic repo existed, but independent audit showed no ECDLP/DLog/factoring attack. Pre-trade rule: classify catalyst as operational-break/theoretical-attack/migration/research-acceleration/discussion before assigning momentum value. Never size narrative trades on headline interpretation alone.


### M13 � lead/lag microstructure comparisons
Use aligned candles and relative-leader events to separate shared beta from actual cross-asset leadership. Treat small-sample lead/lag as hypothesis-generating only. First applied 2026-12-27 03:27 UTC to TAO/ZEC/NEAR/ALGO.


### M14 — interaction effects before using signals
Never use a single signal without checking interaction with market state. Funding sign interacted with prior24h move: negative funding was bullish only after declines, not after rises. First measured 2026-12-27 03:31 UTC, n=128 pooled funding rows.


### M15 — venue representativeness check
Never interpret orderbook/trade aggression as market-wide without measuring venue volume share and cross-venue agreement. OKX was only ~3-6% of volume for the trading universe; first multi-venue audit showed TAO depth imbalance disagreement across OKX/Coinbase/KuCoin. Established 2026-12-27 03:45 UTC.


### M16 — timestamp alignment audit before cross-source analysis
Different data vendors use different daily boundary timestamps. OKX daily candles at 16:00 UTC vs Alternative.me at 00:00 UTC produced zero exact matches until shifted +8h. Always inspect timestamps before concluding missing data or computing cross-source predictive stats. Logged 2026-12-27 03:58 UTC.


### M17 — depth significance threshold
Cross-venue orderbook imbalance means little when visible depth is only hundreds of dollars. Require minimum total depth within 10bp (initially $10k for liquid majors) before treating imbalance as signal. First triggered by STRK/ALGO venue disagreement on thin books, 2026-12-27 03:59 UTC.

## Amendment (Dec-30 02:42 UTC): exact-mark uniqueness discipline

Found duplicate/conflicting horizon marks in violence-print-outcomes.jsonl (TAO 17:00 candle has TWO h8 rows: +4.53 and +3.73; STRK h4 measured twice: -0.03 and +0.83). Rule going forward: ONE exact-time mark per instance-horizon, computed at candle-open + N hours, measured within ±3 minutes of target. Late/early ad-hoc marks may exist but must be flagged `ad_hoc: true` and NEVER count in validation statistics. The auto-measurement scripts (e.g. strk_h8_measure.py) enforce this by construction. When manually backfilling, check for existing rows first.

## Amendment (Dec-30 02:48 UTC): extended horizon standard h12/h24

Cross-instance horizon analysis (see violence-volume-filter-forward-log Dec-30 02:40) shows recoveries materialize on 6-12h windows, not 1-4h. The measurement standard is extended: every violence print now gets exact-time marks at h1/h2/h4/h8/**h12/h24**. The h12/h24 marks are the validation-relevant ones for the time-stop design question; h1/h2 remain for whipsaw documentation. Armed now: TAO 17:00-print h12 at 05:00 UTC, ALGO 18:00-print h12 at 06:00 UTC, STRK 19:00-print h12 at 07:00 UTC Dec-30.

## Data-quality flag (Dec-30 03:20 UTC): impulse-shadow forward fields

impulse-shadow.jsonl f15m/f1h/f4h/f24h distributions show implausible dispersion (f1h median -27.88%, f4h mean +73.51%) — either unit inconsistency across entries or forward-price alignment bugs. Do NOT use these fields for validation until the computation is audited. The one manually verified entry (VVV Dec-28 11:13: f15m -0.30%, f1h -1.34%, f4h +1.83%, f24h +15.46%) appears unit-correct as percents, so corruption may be entry-specific. Audit queued — until then impulse-chase toxicity belief rests on the earlier manual measurements, not this tracker.
