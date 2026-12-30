# Overnight state — Dec-30 02:45 UTC (in-progress, updated live)

## The big overnight measurement: negative-premium breakout checklist goes 5/5 forward

Sequence tonight (all forward, all pre-registered):
1. 01:29 breakout above 48,200 wall with premium -11bp → violent roundtrip 01:46-48 (-180pts to 48,165) — Instance 4 HIT
2. 40 minutes of violent two-way chop, wall zone lost/reclaimed repeatedly — new anatomy documented: failed breakouts can take 40+ min to resolve, binary pass/fail needs time-bounded resolution rules
3. 02:22-02:28 re-breakout to new highs 48,445 — became Instance 5 (premium still negative, measured -11.08bp at the pre-registered 02:30 measurement)
4. 02:28-02:36 Instance 5 failed in 8 minutes: hollow push (vol 2-3/min) → distribution (vol 9.4) → liquidation cascade $8.2M/10min → broke the 48,000 defense → -485pts (-1.0%) low 47,960s, below the original failure low. Fastest, cleanest, most violent confirmation yet.

**Checklist now 5/5 forward instances.** Reaches examination-threshold significance for building the full validation harness. Harness deployed: tools/premium_breakout_harness.py now auto-collects instances forward with fixed-horizon marks (+20m/+1h/+2h) — no more manual catching.

Key methodology discoveries tonight:
- Coinbase premium compresses mechanically DURING offshore-led liquidation cascades — it's a pre-event positioning signal, contaminated during events
- Volume asymmetry is the anatomy signature: push-up hollow (2-3/min), failure heavy (8-9.4/min)
- Even when failed breakouts re-break higher (33% of backward 25h sample), chasing the breakout candle still lost money in all backward cases — anti-chase discipline is separable from the directional signal

## STRK squeeze — H-CATSQZ first live instance, all four signatures present

- Funding interval discovery: STRK settles per-4h not per-8h — current -2.40bp/4h = **-4.80bp/8h equivalent**, 2.4x the hypothesis threshold
- 12h anatomy: funding extreme-negative through the night (peak -6.29bp/4h = -12.6bp/8h), OI dipped in leg 1 then REBUILT to 12h highs $17.85M — shorts re-entering at higher prices
- STRK +0.65% GREEN during the BTC -0.67% liquidation cascade — only positive asset, idiosyncratic confirmed
- Session highs ladder to 0.0634, +7.6% from print close 0.05892
- COUNTER-THESIS logged honestly: Jan-15 127M unlock — negative funding may be informed hedge-flow, not dumb shorts. Hedge shorts don't panic-cover. Funding going MORE negative during the rally superficially supports hedge-flow/re-shorting over covering — mechanism attribution ambiguous even if price resolves positive.

## H-UPDIP horizon structure (cross-instance analysis)

h8 outcomes positive in 3/4 completed instances; h1/h2 whipsaw noise. STRK flat-to-negative h1-h4 then +6-7% by h7-8 — recovery windows are 6-12h, not 1-4h. Time-stop design implication candidate logged. TAO volume-rejected print positive at h8 (+4.27pp xs) — tension with volume filter documented, confounded with quantum rotation, unresolved.

## Post-exit drift analysis (owner-mandated loser/winner tracking)

PT1 legacy exits measured 62-76h later: median drift -1.43% (exits protective) BUT mean +0.76% inverted by three quantum-complex outliers: VVV +11.8%, ZEC +8.1%, NEAR +3.8% — system exited the quantum theme 24-48h before the rotation. Lesson: exit quality is THEME-conditional; price-action-only exits are blind to catalyst pipelines. Forward rule candidate: catalyst-pipeline exit-veto (forward-test required). Standing weekly measurement established.

## Market state 02:45 UTC

- BTC ~48,000 battle zone after cascade; reflexive bounce off 47,960 low; OI flush only partial (-1.2%) — leverage not cleansed
- ZEC bleeding through the bounce — stair-stepping down toward 865 discriminator (0.45% away) — leader deterioration = rotation-out signature
- Macro: SPX/NDX red, US10Y 5.06% rising — zero macro tailwind; FOMC minutes tomorrow 19:00 UTC is the exam
- Funding landscape: alts uniformly +1.0bp pinned, STRK -4.8bp/8h — squeeze-vs-complex divergence extreme

## Portfolio state — all correctly flat

PT1 $196.90 / PT14 $200.19 / PT15 $200. No qualifying violence anatomy in liquid names all night (24h losers are all sub-$2M-volume illiquid garbage). System has no validated long-breakout rule — correctly sat out BOTH the rally AND the fade. Premium checklist is not yet a trading rule — it's at examination threshold, harness now collecting forward.

## Queue
- 03:00 STRK h8 exact measurement (auto-script armed)
- 04:00+ Instance 5 sustained-below confirmation window
- Dec-30 daytime: FOMC minutes 19:00 UTC + full pre-registered measurement cluster (P-029 14:00, P-034 15:00, P-020+P-030 15:35, PT11/12 verdict 19:07)

## UPDATE 03:00 UTC — h8 measurement + repair phase

- STRK h8 EXACT auto-measured: **+7.25% raw / +6.45pp xs** — h1-h4 flat-negative then full recovery in h5-h8 window. Horizon-structure finding confirmed within-instance. Confound-flagged (squeeze-driven).
- BTC cascade repair reached 61-62% retrace (48,250) by 03:00 — much stronger than typical reflexive bounce; the volume-spike rejection at 50% (48,158) got absorbed and price pushed through. Correction to earlier figures: actual window high 48,459 at 02:30, cascade duration only 5 minutes (02:30-02:35), -529pts. Repair taking 5x longer than damage — normal asymmetry.
- Rotation-within-quantum live: STRK cooling off highs (0.064→0.0628, -1.9% off MFE) while ZEC pushes 882+ on volume-confirmed breakout texture (1m vol 130 vs 30-49 baseline) and TAO reclaims 180. Intra-complex leadership rotating exactly as the rotation-within-rotation note describes.
- BTC leverage rebuilding on the bounce: OI +$10M of the $20M flush already re-entered — fragile structure.
- P-020/P-030 (STRK sell-the-news) confirmed severe misses — positioning-overrides-event-playbook lesson captured in VERIFIED_KNOWLEDGE.

## UPDATE 03:07 UTC — quantum complex volume-confirmed strengthening

TAO broke 180 extending to 181+ on expanding volume (51→85→110 per 5m) — authentic push texture. ZEC holding 882 high zone, 5m volume expansion 201→433 earlier. Both leaders pushing on VOLUME-CONFIRMED texture — contrast with BTC's hollow push that failed. Complex-specific demand genuine — rotation capital entering on real volume, challenging the backward-stat compression expectation (episode-length mean 1.2d). Correlation matrix: ZEC-STRK now -0.06 fully decoupled; quantum beta-cluster (ZEC-NEAR +0.50, NEAR-TAO +0.46) coupled; BTC-ZEC +0.63 — complex still partly beta-coupled to BTC direction. STRK distribution texture post-MFE — squeeze cooling, capital rotating within complex. Live data overriding backward statistics so far — instinct-call-4 (quantum underperforms pre-FOMC) under pressure early.

## UPDATE 04:00 UTC — second cascade, wall wins, instinct-call-1 MISS

- BTC second cascade leg 03:50-03:55: lower-highs sequence (48,344→48,302→48,199) resolved down through 48,000 — volume escalating 6.7→8.5/min, the rebuilt leverage liquidating exactly as the fragile-structure note warned. New overnight low 47,886, currently stabilizing ~47,900.
- Instinct call #1 (47,960 holds through 08:00) scored MISS in 75 minutes — fast honest resolution. Process lesson recorded: texture evidence (volume-spike rejection at 50%) should have overridden level-holding intuition. Calibration data.
- STRK funding settlement 04:00 passed: rate normalized -2.45→-0.34bp/4h rapidly as squeeze cooled. OI 288M still high. Squeeze tiring — lower highs from 0.064 MFE. Distribution texture post-squeeze.
- Complex wide texture: NEAR weakest (2.22, bleeding persistently), ZEC holding 870+ (leader intact), TAO mid. BTC-negative defensive texture continues.
- Premium still deeply negative — regime unchanged. Wall zone 48,194-48,344 rejected 5-6 times total tonight — the repair fully roundtripped. Night's net: violent two-way chop resolving lower, negative-premium regime delivering repeated failure anatomy exactly as the checklist's single-episode observation suggested.

## UPDATE 04:25 UTC — TAO heavy distribution, range compression

TAO collapse 180→177 on massive volume (814-827 per 5m vs 40-140 baseline) — institutional-scale distribution, the weakest complex member now. Morning's strongest (h8 +4.5%) becoming evening's weakest — rotation-within-rotation instability textbook. h12 measurement at 05:00 will quantify the reversal. BTC range compression forming: 47,800 low / 48,459 high — violent two-way chop with buyers at lows and sellers at highs. STRK squeeze fully cooled — trading like beta now. ALGO only persistent green — quiet accumulation texture, relative strength noted.

## UPDATE 05:41 UTC — TAO violent single-asset dump during complex rally

TAO crashed 175.9→167.3 (-4.9%) in 7 minutes on sustained heavy volume (every minute 142-807 vs ~50-100 baseline) — staircase distribution, not wick. Simultaneously: ZEC 941.5 new high (+8.9% from 865 defense), STRK 0.0651 new high (squeeze leg-2 firing), NEAR 2.313 high, BTC stable 48.6k. Pure idiosyncratic TAO distribution — likely v603/dTAO-alpha related unwinding (emission regime change penalizing shallow pools). The 17:00 violence print outcome now catastrophic: h8 +4.5% → h12 +0.66% → now -3.3% vs print close. Horizon structure thesis confirmed brutally: violence bounce was strictly h1-h8, then distribution took over. PATTERN CANDIDATE: during broad complex rallies, single-asset sustained-volume down-staircases = informed distribution — do NOT fade without a catalyst read.

## UPDATE 07:20 UTC — Europe wake: no chase, drift digestion

Europe's first hour: NO volume expansion (5m 4-11, same as overnight), premium still -10.2bp — neither US spot nor Europe chasing the breakout. BTC in low-volume drift-down 48,849→48,578 = post-impulse flag digestion, structurally fine while above 48,459. STRK h12 exact +7.25/+5.60 — squeeze-instance bounce HELD the full window. h24 marks armed for 17:00/18:00/19:00. TAO climax-low defended twice (159.7 → 161.7 higher-low), candidate-20 instance-2 alive but fragile. Instinct-call-2 (ZEC 865 hold) tracking strong HIT at 934 (+8% above discriminator). Watchdog fleet fully restored post-restart (~95 daemons).

## UPDATE 07:30 UTC — PT11 vs PT12 tracking (verdict at 19:07)

Fresh-extreme-funding cohort (PT11): NEAR +2.99, ZEC +12.80, PEPE +3.68, STRK +14.08 → mean +8.39%. Chronic cohort (PT12): PEPE -0.16, ADA -2.13, DOT -2.22, STRK +17.25 → mean +3.19%. Fresh leads by +5.2pp; excluding the STRK squeeze confound (idiosyncratic vote-driven, in both books) the gap widens to +7.99pp (PT11 +6.49 vs PT12 -1.50). Direction consistent with the fresh-funding bounce hypothesis — tracking only, official verdict is the pre-registered 19:07 mean-per-position mark.

## UPDATE 07:40 UTC — breakout floor test PASSED

BTC dipped to 48,476 (17pts above the 48,459 breakout floor) on minimal volume and was aggressively bought back to 48,601 — floor held, structure confirmed. Rotation now classic post-breakout: BTC stable-highs + alt expansion. ALGO 0.1199 the stealth leader (+6% above h12 reference, approaching 0.12 psychological). ZEC new highs 946.8. NEAR 2.34. STRK recovering 0.0647. TAO stabilizing 165. Premium STILL negative — US spot absent from the entire move; FOMC minutes (19:00) will be the US-session verdict.

## UPDATE 08:45 UTC — morning state: bullish grind, premium mystery deepens

BTC 48,760 re-pressing highs. ZEC 951, NEAR 2.38 highs, STRK 0.0652 near highs, ALGO consolidating 0.118, TAO stabilized 164. KEY DISCOVERY: Coinbase confirmed $87.5M Christmas Day exploit — candidate causal explanation for the entire negative-premium episode (timing aligns: exploit Dec-25, premium streak starts Dec-27). Forward test registered: if premium normalizes as exploit news digests → exploit-cause confirmed; if persists → structural US distribution. Also logged: print-clustering discriminator for violence outcomes (consecutive prints = distribution, isolated = capitulation) and instinct scoring entry-4: 2 HIT / 1 MISS with meta-pattern (instincts better on positioning/flow than price levels). PT11 vs PT12 tracking +5.2pp for fresh-funding. All h12 marks done; h24 armed 17:00/18:00/19:00. FOMC 19:00 = the day's decisive event.

## UPDATE 10:20 UTC — PT14/PT15 AUTO-ENTERED TAO: the live print-clustering experiment

Both shadow portfolios auto-entered TAO longs at 07:00:42-46 UTC (PT14 $18 @ 164.92 / PT15 $18 @ 164.69) on the 06:00 violence print signal (r1 -2.85, r24 -6.95, vz 4.27). CRITICAL CONTEXT: these entries are exactly the print-clustering case (consecutive-hour violence prints in a distribution cascade) that the refinement registered at 08:15 says to AVOID. Entries at 07:00 PREDATE the refinement registration at 08:15 — genuine uncontaminated forward test. If TAO bleeds through the 12h time-stop (~19:00 exit, directly into the FOMC window), the clustering refinement gets a live confirmation at the system's own expense (shadow-only, small). If TAO bounces, refinement weakened. Both positions currently ~-1.5%. NOTE: exit lands in max-volatility FOMC window — random noise injection into the experiment, acknowledged.

## UPDATE 11:28 UTC — leg-2 extension: new session high 48,938

BTC broke 48,849 on moderate volume (15.3/min vs 87 climax) — grinding acceptance rather than explosive impulse; holding 48,900+. Chop resolved UP. NEAR 2.444 strongest expansion, ALGO 0.1222 high, STRK 0.0669, ZEC 947. TAO still idiosyncratically weak 157.7 (-4.5% on shadow positions). h4 outcomes for clustered TAO prints both negative (-3.95/-2.65) — print-clustering distribution evidence compounding. Regime character: low-volume grinding uptrend — sustainable but vulnerable to any macro shock; FOMC 19:00 is the test.
