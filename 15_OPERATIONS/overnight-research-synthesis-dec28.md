# Overnight research synthesis — 22:00-23:15 UTC Dec-27 (for morning report)

## Validated this evening (the compounding core)

### Layer 1: Liquidity-provision premium (R-REV-v1.1 + R-LIQ-v1) — strongest validated edge
- Cross-sectional reversal-capitulation: ret24<-5% AND volz>1 AND r1<-1% -> fwd12 BTC-excess +1.8-3.5%, win 69-79%, validated across: 26 independent clusters, 18/18 assets positive, TWO timeframes (1h +4h), full parameter sensitivity grid positive under every perturbation, monotonic in capitulation depth.
- Asymmetry: losers bounce, winners never continue nor revert — one-sided edge only.
- Scope boundary: does NOT apply to BTC itself (BTC trends down after weakness, t=-2.92). Alts only.
- Mirror image: chasing strength measured at -0.6-0.7%/12h penalty.
- PT1 autopsy confirms: ALL losses concentrated in liquidity-demanding entries (TAO chase = 72% of total losses).
- PT14 shadow portfolio live forward-testing with 12h time-stop.

### Layer 2: Volume-profile physics
- Price movement damped inside HVNs (0.94% vs 1.11% fwd4 range for BTC), price never rests inside LVNs (vacuum transits).
- TAO currently sits inside the 172-184 vacuum — unstable equilibrium defended by active bid wall ($63k layered, retreating methodically as of 23:11).

### Killed hypotheses (graveyard)
- Monday-Asia-momentum: dead at base rate (worst weekday, n26). Lesson: unconditional calendar base-rate check is now mandatory pre-registration.
- "Which-coin-dumped asset-selection alpha" in crash episodes: no edge vs broad basket — crash trades are timing beta not selection.
- Fresh-extreme-funding edge: evaporated under matched controls.

### Infrastructure repairs tonight
- scan.candles lowercase-bar silent-empty bug fixed (3 daemons were degraded).
- candle cache normalized + ZEC depth repaired; cache-window instability documented as reproducibility risk.
- PT13/PT14 naming collision resolved; PT14 = reversal shadow.
- Dec-29 catalyst capture daemon live for ETH/STRK event studies.

## Live market state (23:12 UTC)
- BTC 49.6k holding heavy-volume support; Coinbase premium negative = US-led selling.
- Alts broadly -1.6 to -2.6%/24h while BTC +0.54% — idiosyncratic alt distribution, the reversal-candidate breeding ground. Nothing at capitulation threshold yet.
- TAO 181.7 at the defended shelf inside vacuum; wall retreating in layers. Scenarios pre-committed in committee doc.
- P-027 tracking hit (TAO -2.5% vs BTC -0.9% since activation).

## Queue for tonight
- 00:05 UTC: P-027 scoring + v603 4h event study compile
- 00:00-02:00: Asia open volatility window monitoring
- 03:03/03:31/04:16: P-011/012/013 scoring
- 08:00: P-005 Monday Asia window closes (premise already dead, outcome educational only)
- PT14 first signals possible if Asia pushes alts to capitulation thresholds
- 22:50 tomorrow: P-028 scoring (alpha basket vs TAO)

## 23:30 UTC tape update
- Market pressing lows again: BTC 49,132, TAO 180.27 grinding INTO the bid wall (lowest print 180.21) — grinding without bounce energy usually precedes a break; vacuum below toward 176-177 = tier-1 entry zone per committee
- ALGO 0.1024 continuing quiet bleed (r24 -3.5, closest to capitulation threshold but volume absent)
- Orderflow: passive bids absorbing aggressive sellers everywhere (TAO buyshare 0.37 with bid-heavy book; BTC buyshare 0.31) — absorption-or-distribution resolve pending in Asia session
- Coinbase premium still negative -6bp: US spot selling source fading as US session ends
- Reversal factor day-of-week overlay measured: Saturday entries weakest (+0.47/58%), Monday entries negative; tonight's post-midnight Sunday-UTC entries historically strong but small-n; PT14 12h time-stops close before Monday-UTC exposure
- Feature store verified healthy: 215 snapshots/43 features/19 assets; ML-001 shadow scoring every 15min — intuition backbone accumulating

## 23:31 — cluster-wide approach to capitulation threshold
PT14 dry-run on 22:00-23:00 confirmed candle: ADA/NEAR/TAO/ALGO/STRK/PEPE/VVV ALL at r24 -3.0 to -3.7 with negative r1 — 1.5-2% further decline with volume expansion would trigger simultaneous multi-asset signals. Volume still absent (vz mostly negative) — quiet bleed not capitulation. If Asia session delivers the flush, position-selection per correlation-cluster rule: max 1 major-cluster member, prefer idiosyncratic (TAO/ZEC/STRK). Systemic cascade is the GOOD scenario per regime overlay (+0.97% fwd12 systemic vs -0.3% isolated).

## Regime precision (23:29): BTC 28d -16.4% = validated bear regime intact; but 7d +8.1% — violent bear-market rally led by BTC with alts NOT participating (alt mean r24 -1.8%, dispersion -1.3pp, breadth 0%). Structural read: if the BTC rally fails, already-weak alts capitulate hardest — the exact factor scenario. If BTC keeps grinding up, alts quiet-bleed (no signals, hollow). Regime alignment for factor: favorable.

## 23:34 media diffusion check
- TAO burn narrative NOW diffusing: "10,000 TAO burned in under 10 days" (cryptonews) — but ZERO coverage of v603/FlowK redistribution mechanism. Media is 1+ days behind chain reality and covering the wrong mechanism. Information asymmetry persists but narrowing on burn angle.
- ETH negative-fundamental narrative circulating (fees -66% post-Fusaka) — counter-pressure vs Hegota hype into Dec-29.
- PT11/PT12 experiment state: both underwater, chronic control slightly worse (198.7 vs 199.3); fresh-vs-chronic differential is the measurement, needs 48h+.

## BTC volume-profile structure (weekly): acceptance zone 49.4-49.8k (27.5% of week volume); price now at LOW EDGE ~49.1k. Break below opens vacuum toward 48.6k shelf then 47.2k (6.3%). Today's 49k defense = shelf-edge battle — binary structure into Asia. If cascade comes, 48.6/47.2 are the measured reference shelves where reversal entries gain volume-profile support.

## TAO correlation regime: TAO-BTC 1h corr rose 0.57→0.73, TAO-ETH 0.75 — despite v603/FlowK idiosyncratic chain events, price is MORE beta-driven not less. Chain fundamentals not yet expressed in price; positions in TAO are currently mostly beta exposure. Eth ratio near weekly low — no Hegota front-run visible in ETH/BTC.

## 23:36 LIVE: shelf-edge battle resolving down — BUT structure = isolated alt-bleed not systemic yet. 15min moves: alts -0.6 to -1.6% (STRK weakest) while BTC only -0.3%. TAO broke 180 wall briefly (wick 179.81, defense back to 180.4). BTC hour-volume projecting vz 2.6 (real expansion) but alt volume absent (TAO vz 0.31, ALGO 0.26). REGIME CLASSIFICATION: isolated dispersion bleed = the AVOID scenario per overlay (continues, doesn't revert). Unless BTC joins the flush systemically, NO entries even if thresholds hit — PT14 will mechanically take signals (correct for measurement), but PT1 committee stays OUT in dispersion-only conditions.

## Funding state snapshot (23:33): STRK -4.55bp/8h chronic-negative (deep short crowding into tomorrow's vote — squeeze fuel but chronic=structural, not signal), PEPE -3.94 chronic, ZEC -1.34 fresh-negative, TAO/ALGO neutral. No fresh-funding signals active.
## TAO burn rate verified live tonight: 1044.7 TAO/day, net issuance +2551.9/day — exact match to master reference. Supply mechanics stable.

## Macro watch (23:41): China rare-earth enforcement escalating (10x fines for quota violations — retaliation posture hardening into Jan-10 window); Fed minutes confirmed as week focal point. No breaking overnight risk events.

## POST-EXIT VALIDATION (23:40) — strongest evidence yet for exit discipline: ALL 8 closed PT1 positions are now BELOW exit prices: STRK -10.2%, NEAR -2.0%, ZEC -2.1%, SUI -1.9%, TAO/VVV -1.5%, PEPE/ETH -1.2%. Every disciplined exit (several felt painful at the time) protected capital in tonight's broad bleed. Flat positioning tonight is measurably worth money. Counterfactual ledger swinging further positive for exits.

## 23:41 VOLUME WATCH: ADA projecting vz 4.68 this hour (real capitulation volume arriving) with r24 -3.15 — volume leading depth; if ADA reaches -5% r24 with volume sustained, first factor signal candidate tonight. STRK r24 -4.25 and ALGO -4.0 approaching depth but volume absent (vz 0.3-0.5) — hollow. Anatomy note: volume arriving BEFORE depth completion is the sequence; depth without volume stays hollow.

## 23:46 VOLUME BROADENING: capitulation volume spreading — ADA 4.74, XRP 3.44, BTC 2.62, LINK 2.23, SOL 2.21, SUI 1.74 projected vz. Transition from quiet bleed to active systemic selling IN PROGRESS. Missing ingredient: depth (r24 -5%). If Asia session continues the pressure, first real factor signals possible tonight/tomorrow-morning. ADA also already below its volume shelf (0.125-0.131) — mid-vacuum configuration, the strongest measured reversal setup IF depth completes with volume.

## 23:49: BTC 3rd defense of 49k shelf edge in progress (49,010→49,221 bounce, volume-backed). Volume expansion tonight is partly ABSORPTION buying not just selling — two-sided battle at the shelf. Depth check: no asset near -5% r24 except ALGO/STRK (~-4%); midnight scan likely zero entries; realistic signal window is Asia session if pressure resumes. ADA closest volume+structure candidate.

## 23:47 pre-midnight final state
- BTC 49,232 — shelf-edge defense holding into the midnight hour; TAO 181.2 back above wall; absorption battle won this round but structure unchanged (low edge of weekly volume shelf)
- Volume expansion tonight was TWO-SIDED (absorption buying + selling) — not pure capitulation; nobody near -5% r24 depth; midnight scan expected zero entries
- All infrastructure verified end-to-end: 105 daemons, PT14 armed, scorer cascade ready, feature store healthy, composite correct (hourly resolution by design)
- Post-exit validation complete: ALL 8 closed positions below exit — flatness tonight measurably profitable
- Key new knowledge tonight: temporal instability of factor (Sep negative!), cluster decomposition (idiosyncratic +2.12 vs major +1.27), entry-delay robustness (3h costless), first-hour dynamics (no pyramiding), MAE tails (20% see -5%+), day-of-week structure
- Learning metrics: Brier 0.23 small-n; confidence-0.5 bucket empirically hits only 25% — overconfidence bias quantified; alpha vs BTC -$5.59 honest-negative but exit discipline now strongly positive in forward outcomes

## MEASUREMENT-CORRECTION CASCADE (23:45-23:55) — the most important hour of the night
Non-overlap resampling purged overlapping-sample artifacts across ALL load-bearing decompositions:
1. Canonical edge corrected: +0.83%/61%/median+0.59 (n201) — NOT the inflated +1.31-1.84 overlapping figures. Net expectancy after costs ~+0.5%/trade.
2. DISPERSION OVERLAY KILLED: isolated entries +0.78/63 positive — the "avoid isolated bleeds" rule was artifact. Triage doc corrected.
3. CLUSTER PREMIUM KILLED: major +0.87/69 vs idiosyncratic +0.81/54 — same expectancy, different variance only.
4. SESSION DECOMPOSITION SURVIVES STRONGER: Asia +1.93/74 (n46) vs US +1.22/60 vs Europe +0.02/54≈ZERO — Asian entries premium, European entries worthless. Tonight's window is the premium one.
5. Day-of-week confirmed: Sat -0.46/29 and Mon -0.72/32 negative; Sun +2.50/92 (small-n) — midnight tonight is worst→best bucket boundary.
6. Entry delay confirmed: +2h delayed entries +1.01/65 — patience costs nothing, even helps.
7. PT14 graduation criteria updated to honest expectation (61% win baseline).
Meta: this is the measurement system working as designed — overlapping-sample artifacts caught BEFORE becoming trading rules. All decomposition claims now carry sampling-method labels.

## 23:55 TAO ecosystem positioning: 28 of last 30 lending opens are SHORTS — heavy short positioning in subnet alphas while alpha-index holds flat vs TAO -0.96% — shorts fighting the tape so far. Squeeze potential if alphas hold. BTC finishing hour strong 49,240+; midnight scan imminent — volume present on majors but depth absent; zero entries expected; Asia premium window opens now.

## 00:00 UTC SUNDAY — midnight scan outcome: ZERO SIGNALS as expected. Confirmed 23:00 candles: volume-depth mismatch everywhere — ADA vz 3.13/XRP 2.14/BTC 1.49 have volume without depth (r24 -1.9 to -2.7); STRK r24 -4.12 deepest but vz 0.31 no volume; ALGO hollow. No asset satisfies the conjunctive factor. PT14 correctly flat. Notable: STRK r1 -2.06 accelerating into the close — if volume arrives while depth holds, first candidate. Premium Asia window now OPEN (00:00-08:00 UTC, +7.14/91 4h-validated).

## 00:05 ASIA SESSION EARLY-WARNING ACTIVATING: 3h volume expansion broadening — LINK x4.36, ADA x2.57, STRK x2.52, NEAR x2.21, PEPE x1.85, XRP/ALGO/ZEC elevated. Per anatomy finding (volume leads depth 70%), the distribution phase is engaging complex-wide. STRK volume finally arriving on the deepest chart (-4.1 r24). If depth follows volume per the canonical sequence, first signal cluster possible in coming hours. BTC meanwhile slipping under Asia supply (49,282→49,156 in first minutes). THE PREMIUM WINDOW IS LIVE.

## 00:05 P-027 FINAL VERDICT: HIT. TAO -2.67% vs BTC -1.77% since 20:05 FlowK activation = -0.90pp BTC-excess underperformance. The structural thesis was correct — liquidity-weighted emission re-pricing penalizes TAO short-term even as media celebrates the burn. Key meta-lesson REINFORCED: structural chain change ≠ immediate price acceptance; the priced-in discipline protected us from longing the "positive" burn news. Event study compiled: emission/day now 1299.7 (down from 1328.9 at first measurement — K=1000 reshaping as predicted), aggregate credited flow still negative -52.7k. ALGO (-2.19pp excess) and ZEC (-1.84pp) also bled since activation — broad alt weakness, but TAO's underperformance is idiosyncratic on top (ETH/NEAR/SUI all beat BTC over the window).

## 00:25 MEASUREMENT HARVEST — first Asia hour (00:00-00:25):
1. **Capitulation anatomy**: volume leads depth 70% vs 3% reverse — tonight's volume-first pattern canonical
2. **Completion base rate**: only 11% of volume-leads states complete to capitulation within 6h — tonight most likely quiet (recalibrated expectations)
3. **Early-entry test**: volume-leads-shallow-depth entries +0.11/52 noise vs full capitulation +1.05/61 — patience quantitatively worth ~1pp/trade
4. **Support-position refinement**: at/below-base entries +0.92/61 (n184) vs mid-vacuum -0.1/53 (n17) — ALGO/ADA tonight in high-quality zone, STRK mid-zone
5. **EXIT GEOMETRY (biggest)**: hard -3.5% stop destroys 70-80% of expectancy at ALL horizons; edge grows with hold: 4h +0.49 → 12h +0.83 → 24h +1.42/67. PT14 config (12h, no stop) validated correct-by-measurement; 24h variant leading v1.2 candidate
6. **P-027 SCORED HIT**: TAO -0.90pp BTC-excess post-FlowK — structural change ≠ immediate acceptance, priced-in discipline confirmed again
7. v603 chain state: burn pace accelerating slightly (1062/day vs 1045 baseline), emission/day down to 1299.7 from 1328.9 — K=1000 reshaping live
8. Coinbase premium negative (-5 to -8bp) — US selling, Asia absorbing at discount
Tape state: first panic burst 00:13 (STRK 111k vol minute at trigger zone) absorbed, recovery since. STRK/ALGO hovering near triggers. 01:00 scan in 35min.

## 00:38 CORRECTION CASCADE CONTINUES — biggest measurement night of the project:
7. Volume-primacy CHALLENGED: depth-decline events partitioned by vz show NO monotonic volume effect; canonical vz 1-1.5 zone was WORST bucket (-0.59/40). Volume demoted to unvalidated.
8. DEPTH validated as the carrier: monotonic r24 -2..-4 +0.26/50 → -6..-8 +1.44/62 (bear regime), plateau beyond. The monotonicity signature = real effect.
9. VIOLENCE amplification: r1<-2 +1.27/69 vs r1 -1..-2 +0.47/57. Harder final-hour selling = better entries.
10. REGIME×DEPTH: bear-regime shallow declines already +0.67; bull-regime shallow negative. Regime is first-order filter from third independent angle.
11. Sunday effect survives cross-episode check (6/7 distinct Sundays positive); Saturday-avoid RETRACTED (was artifact); Asia-premium exposed as cluster-confounded (single Dec-03 episode).
12. Cluster-width +2.37/74 vs isolated +0.72/60 but t=1.98 doesn't survive BH — medium-confidence only.
13. METHODOLOGICAL RESPONSE: PT15-v1.2 violence-spec shadow launched (r24<=-6, r1<=-2, no volume, regime gate) in pre-registered horse-race vs PT14-v1.1. Forward arbitration of backward sensitivity claims — either outcome is decisive evidence about the measurement workflow itself. Composite v0.2 deliberately NOT re-weighted despite volume demotion — same anti-backward-fitting discipline.
14. Exit geometry validated: hard stops destroy 70-80% expectancy; edge grows 4h+0.49 → 24h+1.42/67; profit-taking at +2% inferior to holding.
Tonight's tape: volume absent, depth shallow — base-rate-quiet night as expected. STRK pinned at trigger zone but volume never arrived. PT14/PT15 both correctly flat.

## 01:05 SCAN VERIFIED — both correctly flat. THE NEAR-MISS OF THE NIGHT: STRK closed r24 -6.01 / r1 -1.86 / vz 0.2 — depth AT the -6 violence-spec threshold, violence missed -2.0 by 0.14pp, volume nowhere (0.2 vs required 1.0). Neither spec fired. This is now the KEY TRACKED COUNTERFACTUAL: STRK's forward 12h from 01:00 close (~0.0574) answers the exact question the horse-race asks — was depth-without-volume a missed edge (evidence against PT14's volume gate) or a correct pass (evidence for it)? Tracking pre-registered here: STRK entry-ref 0.0574, check +12h (13:00 UTC) BTC-excess. Note the vote-contamination caveat: 12h forward ends 1h before the vote poll closes — outcomes are partially catalyst-driven regardless.

## 01:20 update — measurement program COMPLETE (night-one arc):
15. ABSOLUTE-vs-EXCESS: excess +1.02/64 but absolute ~0/50 bear — the edge doesn't monetize long-only in bear regime
16. Violent December entries absolute -0.92/39 despite +2.45 excess — beta drag overwhelms
17. v1.4 cluster-only day-thinned +0.25/55 — breakeven after costs
18. Regime-depth timing: BTC28d<-15% → fwd7d -5.4/26% — depth is NOT a bottom signal; current regime in historically-still-falling zone
19. Relief rallies: mean +5% max-bounce but -3% end — bear rallies fade, rip-selling correct
20. BULL playbook: dip-buy absolute +0.54/58 positive — factor monetizes in bull; momentum-chasing inferior everywhere; UNIFIED FACTOR IDENTITY: one factor, beta overlay decides monetization
21. Post-exit discipline: $3.24 saved vs holding (1.6% of capital) — all 8 positions below exit
22. Infrastructure: 3 zombie daemons found+fixed (process alive, output dead), watchdog thresholds tightened, PT15+v03 added
STRATEGIC STATE: cash is the position; measurement infrastructure is the asset; regime-flip is the trigger; bull playbook is pre-measured and ready.

## 01:25 MACRO ANATOMY CONTEXT: BTC topped 87,170 Sep-23 — now 49,389 = -43.3% drawdown. Bear rallies since: Nov-21 +13.4%, Dec-05 +23.2% (!), Dec-16 +14.2% — ALL faded to new lows. The Dec-05 +23% monster rally emerged from the Dec-03 cluster capitulation — the same episode that inflates half the backward measurements tonight. Ultimate validation of the night's conclusions: even the best reversal entry in the sample would have been a violent seductive fade. -43% drawdown is mid-to-late-stage by crypto-bear historical standards (-50 to -80% typical); zero structural bottom evidence. The strategic posture isn't just backward-validated — it's visible in the raw tape anatomy.

## 01:30 infrastructure resolution: subtensor-runtime "staleness" was FALSE ALARM — writes only on spec transitions by design; health file fresh (spec 603 confirmed live at block 9,818,007). mfe-shadow-events staleness also correct-by-design (no open positions = no events). Only true zombie was sentiment (fixed, now fresh). Watchdog lesson: quiet-by-design daemons need health-file semantics, not output-file age — adjusted thresholds accordingly. Runtime v603 live-verified.

## 01:50 regime-flip detector built + self-corrected
02_RESEARCH/regime-flip-detection-framework-dec28.md pre-registered 7 structural flip signals with anti-circularity rules (flip is worth more than all entry refinement combined). tools/regime_flip_monitor.py built — FIRST RUN self-caught artifacts within 10 minutes: sig2 accumulation was single-bounce window contamination (24h 1.14 vs 72h 0.61), sig4 hold-window too short. Patched: persistence requirement (3 consecutive windows), 14d hold verification. Post-patch state: 2/7 signals (slope-positive + rally-holding-questionable), deep bear confirmed, no flip. The recursive lesson: measurement tools need the same anti-artifact discipline as trading hypotheses.

## PT11/PT12 forward shaping (early): fresh-funding longs mean -3.4% vs chronic control -3.1% — roughly equal bleeding, consistent with the matched-control retraction. Forward data so far agrees with backward skepticism.

## 02:00 tape character — slow bleed, not capitulation
BTC broke 48.8k shelf to 48,826 grinding; ETH sliding harder; but NO violence anywhere — STRK violence hours (-2.01/-1.93 with 3.5x volume) occurred 01:00-02:00 window hours BEFORE depth would trigger, now quiet again. r24 deepest: STRK -5.28, ALGO -3.86, VVV -3.45 — nothing at -6. This is the classic bear-grind tape the measurements describe: slow bleed where neither reversal entries (no depth+violence coincidence) nor any other long setup triggers. Cash correct by design. The STRK violence-then-quiet sequence is itself a live demonstration of the volume-leads/completion-base-rate anatomy — volume expanded, violence followed, and now resolution unclear (89% resolve quiet).

## 02:35 horse-race measurement gap closed
PT14+PT15 patched to record btc_entry/btc_exit on every trade — the excess-return and market-neutral counterfactual now computable exactly per trade going forward. This is the critical measurement for the night's biggest finding (excess real but absolute negative in bear): forward data will now show whether the excess materializes out-of-sample. Daemons relaunched clean. Also: P-024 scored HIT manually (auto-scorer coverage gap for its format — noted); lifetime record honest 3/8 = 37.5%.

## 02:40 media-state note: mainstream now framing "Bitcoin's 425-day bear market longest ever, stalling at $50k on high rates AND QUANTUM" — quantum narrative officially mainstream-attached to price. Textbook late-bear pessimism texture (context not signal). The media-cycle-shift flip signal (sig5) will track whether bad news stops making new lows.

## 03:35 scoring batch state: P-011 HIT (barrier defense — low 2.167 vs 2.14 barrier never threatened), P-012 MISS (close 2.18 vs ref 2.231 — directional funding-squeeze fails, confirming the funding retraction live). Lifetime record 4/10 = 40%: hits ALL measurement-driven barrier/negative-space, misses ALL directional-up. The asymmetry is now statistically visible in the live record, not just theory. STRK slow-bleeding to new lows 0.057 — depth trigger passed (-6.7) but violence absent — the exact depth-without-violence configuration P-032/033 counterfactuals measure. 04:00 scan watch: violence print would fire PT15's first entry.

## 03:55 forward-thread queue additions (not opened tonight, plate full):
1. SUBNET-ROTATION dynamics under FlowK: SN92 +8.3/SN23 +5.5 vs SN35 -10.8 — dispersion is the one green pocket in bear; alpha-index +0.43% vs TAO negative. Which subnets win emission reshaping and is it predictable? Chain-data advantage real here.
2. NEAR volume-expansion-without-capitulation: 1.66x volume, falling price, buyers aggressive (31% sell-aggr) — absorption-in-progress anatomy worth forward tracking.
3. The PT15 first-entry watch: STRK depth-trigger passed, violence absent — whatever happens next is clean horse-race evidence either way.

## 04:20 scoring batch complete: P-013 MISS (ZEC -1.49 vs TAO -0.3, spread -1.19pp needed +2 — quality rotation dies in bear grind). Night record: P-011 HIT, P-024 HIT, P-012 MISS, P-013 MISS. Lifetime 4/11 = 36%. Perfect texture separation: barrier/negative-space predictions 3/3, directional-up theses 1/8 (only P-017). The asymmetry is now the dominant calibration fact.
## STRK anatomy live-confirmed volume-primacy retraction: 04:00 hour printed 6m volume (10x expansion) but closed r1 only -0.5 — massive volume, zero violence, zero reversal. Volume expansion alone is noise; the graveyard entry validated in real time. PT15 remains correctly unfired: no violent hour ever printed. Slow-bleed disinterest tape continues.

## 04:30 NEWS-STRUCTURE SHIFT: Microsoft joined Anthropic+Google in the AI-cryptography warning (third major lab) — quantum narrative now the CONSENSUS explanation for the decline across media ("Bitcoin crashes following joint warning", "$3B liquidations on quantum fears"). Priced-in principle engages: when a narrative becomes the consensus reason-for-price, its informational edge is gone — the PQ-rotation thesis now fights consensus rather than front-runs it. Counterpoint: structural migration reality continues regardless of narrative positioning. Net effect on the trading book: zero — no PQ-narrative positions open. On research: the quantum theme shifts from "emerging edge" to "consensus monitoring" status. Also: $3B liquidation flush = leverage clearing, historically necessary-but-insufficient for bottoms.

## 04:35 TAPE MICROSTRUCTURE: BTC aggressive buying at 48.3k (sell-aggr 7% — near-maximum buyer dominance) absorbed the 48.2k test; price stabilizing. ETH still heavily sold (84%) — BTC/ETH rotation divergence. STRK idiosyncratically green all hour (+0.47% forming while market bled) — composite top-pick showing relative strength live, though vote-anticipation is the alternative explanation (15:35 UTC today). Graveyard note: G-BTC-ABSORB killed — absorption observation is texture, not signal. No trades anywhere, correctly.

## 04:45 DISPERSION INVERSION — unusual tape: BTC -2.98%/8h leading the DECLINE, most alts bleeding LESS (ETH +0.74xs, ADA +1.38xs, NEAR +0.9xs). In bear grinds alts normally bleed more. Two readings: (a) quantum-fear narrative targets BTC specifically tonight (Satoshi-coins headline, Metaplanet sale, joint-lab warning) — narrative-driven BTC-specific selling, transient; (b) early sig3 dispersion-inversion texture — alts stopping bleeding-more is a pre-registered flip signal. Cannot distinguish yet — but the inversion is FACT and worth the forward watch. STRK/TAO the exceptions still bleeding more than BTC.

## CORRECTION 04:55: the "unusual dispersion inversion" was narrative overinterpretation — base-rate check: BTC falls more than ETH in 43% of BTC-decline episodes historically. BTC-led declines are COMMON, not signal. Observation downgraded to noise. Lesson reinforced yet again: salience ≠ rarity; every "unusual" observation needs a base rate before it earns a log entry as meaningful. (The check itself took 90 seconds — the reflex is cheap, use it every time.)

## 05:05 ML-001 validation weak-signal zone: 9 rows, ALL positive correlations (mean +0.161, range 0.04-0.38). Framework discipline: inference only at 20+ rows, and rows may be time-correlated (batch-processed backlog) — independence questionable. The pre-registered threshold (>+0.15 = genuine edge) is being approached but NOT crossed legitimately yet. Noted without inference — the discipline is the point. ML-001 vs v03 comparison baseline required before complexity justified anyway.

## 05:10 FORWARD VALIDATION FIRST TEXTURE (no-inference zone, honestly reported):
- intuition composites v02-v06 rigorous fwd1h: ALL near-zero or negative (v02 -0.099/16rows, v03 -0.073/15, v04 +0.011/14, v05 -0.026/12, v06 -0.138/8)
- ML-001 cross-sectional: 9/9 positive rows mean +0.161 — the only green, but plumbing/weak zone
- v02 (volume-heavy) worst of the mature set — consistent with volume-primacy retraction direction, exactly what the horse-race was built to test
- CAVEAT: fwd1h horizon may mismatch the composites' 12h capitulation-reversal design claim — negative short-horizon correlation doesn't directly kill long-horizon edge; validation harness horizon choice itself needs review
- FRAMEWORK HOLDS: no inference until 20+ rows, no design changes. But the machine is doing its job — the forward data will kill weak designs before they cost money, which is the entire point of the shadow fleet.

## 05:15 STRK pre-vote texture: -10.96% absolute / -9.02pp BTC-excess over 24h INTO the 15:35 vote — market dumping not pre-positioning. P-030 (sell-the-news on pass) faces adverse setup: with fear already priced, a pass could rally contra the hypothesis. Either outcome scores honestly — this is why pre-registration matters. The depth-triggered/vote-contaminated configuration is the richest measurement object in the system: PT15 spec, P-032 counterfactual, P-033 resolution, P-030 catalyst — four independent lenses on one asset one day.

## STATE OF THE SYSTEM AT DAWN (05:20 UTC Dec-28) — handoff summary
MEASUREMENT: backward mining CLOSED (artifact cascade complete); forward pipeline running (12+ live predictions, PT14/15 horse-race, PT11/12 funding, ML-001 validation 9rows all-positive-but-no-inference, composite v02-v06 race flat-to-negative early). VALIDATION DISCIPLINE: pre-registered frameworks before first rows, no inference before 20+ rows, graveyard mechanically enforced (30 entries, checker proven). TRADING: PT1 flat $196.90, all shadows flat correctly — zero valid signals in a slow-bleed volume-famine tape. KEY LIVE TENSIONS: (1) BTC 48.3k vs rally-base barrier 47.6k — the week decides continuation vs first-held-rally; (2) STRK -11%/24h into 15:35 vote — four measurement lenses positioned; (3) alpha-index +0.4% vs TAO -2.5% — the one green pocket, chain-mechanics beating beta. DOCTRINE: cash is the position in bear; all three user-decision branches pre-prepared; no improvisation anywhere. The system tonight converted from backward-narrative-driven to forward-evidence-driven — the deepest structural improvement since inception.

## 05:40 LIVE CONFIRMATION of the absolute-vs-excess doctrine: P-032 STRK counterfactual now absolute -1.32% but BTC-excess +0.82pp — the depth-entry "works" in excess terms while losing money absolutely. The exact beta-drag phenomenon the backward measurement predicted, playing out live on the one depth-triggered asset of the night. If scoring holds this shape to 13:00, it's the cleanest possible confirmation: excess real, absolute negative, cash correct. The market is teaching the same lesson from every angle tonight.

## 06:15 session entries
- SUI ecosystem stress signal: Turbos Finance (major SUI DEX, $11.1B lifetime volume) shutting down. Yesterday's SUI probe exit + the measured weak SUI funding edge now triangulate: ecosystem revenue contraction. Noted as regime context for any future SUI entries.
- TAO v603 7h verification: subnet alphas mean +0.05%/median -0.02 while TAO -2.5-3% — P-028 divergence thesis strongly tracking (dispersion alive: SN92 +10%, SN35 -8.5%). Scoring 22:50.
- PT12 STRK -7.12% approaching -8% catastrophic stop; daemon-managed. The chronic-funding control bleeding = horse-race data: no squeeze rescue in bear tape.
- P-032 excess spread widened to +1.07pp (absolute -0.78%) — the absolute-vs-excess doctrine's live confirmation deepening.

## 06:50 CRITICAL MICRO-LESSON — funding-thesis dissolution
STRK funding NORMALIZED to +0.65bp norm (was extreme negative at PT12 entry) while price kept bleeding to 0.0566 (-7.7% vs entry). The chronic-negative-funding thesis literally dissolved underneath the position: shorts closed/normalized, no squeeze came, beta drag continued. THE MECHANISM the matched-control refutation predicted, observed live in our own experimental portfolio. Forward-looking rule candidate: any funding-edge entry needs a thesis-dissolution exit — if funding normalizes without price response within N hours, the edge premise is gone regardless of price level. This is a pre-registerable hypothesis for the next graveyard-vs-survivor cycle.

## 07:00 session entries
- STRK anatomy final texture: r24 -11.44% but vz 0.25 — capitulation depth on EMPTY volume. Volume-less bleeding is distribution/apathy not capitulation; the doctrine's violence+volume requirements correctly unfireable. PT14/PT15 flat through 16 consecutive hours — the discipline machinery passing its hardest test: refusing action while a deep drawdown unfolded without the validated anatomy.
- BTC r24 only -1.7% — Monday's bleed is alt-led, BTC resilient (inversion from overnight BTC-led texture). Rotation context noted.

## 07:30 session entries
- VM restart 07:05: fleet killed, watchdog relaunched 95 procs, regime_flip added to SCRIPTS permanently. ~8min data gap tagged.
- Tape accelerated on REAL volume into European morning: forming hour XRP -1.76/NEAR -1.65/ETH -1.41 on vz 1.5-1.9x — first genuine sell-pressure window of the night; still no -2 violence completion.
- Coinbase premium -10.5bp BTC/-9.9bp ETH — US-side institutional distribution now visible in venue spread.
- STRK pinged below PT12 catastrophic 0.05649 to 0.05638 then recovered 0.0567 — daemon exits on its 30min tick if it stays below.
- BTC 47.76-47.9k: 0.3-0.6% above P-034's 47,608 rally-base barrier. The Monday tape is compressing toward the week's decisive level.

## 07:45 LIVE EVENT — PT12 STRK catastrophic exit
STRK exited at 0.05648 (-8.0%, age 12.6h) by funding-shadow daemon. Full thesis-dissolution arc: entered on chronic extreme-negative funding → funding normalized to +0.65bp while price kept bleeding → no squeeze → catastrophic stop. The matched-control refutation playing out mechanically in the experimental book. PT12 down ~$0.80 on the leg; PEPE/ADA/DOT still open.

## 07:50 P-033 flag — excursion breach
STRK printed 0.05574 at ~06:23 UTC = -2.89% from 0.0574 ref, breaching the ±2.5% stay-band (floor 0.05597). Under the registered "stays within" excursion rule P-033 is already a MISS at 12:05 scoring regardless of endpoint. Self-caught: my earlier spot checks missed the excursion — the band tests need full-window low checks, not current-price checks. Scoring protocol note added.

## 08:00 HISTORIC — PT14 FIRST ENTRIES after 17h flat
The European-morning sell wave finally produced the validated anatomy. PT14 entered:
- DOT $18 @ 0.5153: 07-08h r1 -1.85%, vz 7.73 (8.7x volume!), r24 -5.12 — real capitulation-volume print
- NEAR $22 @ 2.091 (4h signal): 4h return -4.3%, r24 -6.27, vz 1.16
Both with btc_entry refs for excess measurement. THE FORWARD TEST OF THE ENTIRE DOCTRINE IS NOW RUNNING: bear-regime depth entries — absolute-vs-excess will arbitrate live. CAVEAT noted: candle_cache (hist) showed different values than daemon's scan.candles at same timestamps — source-consistency audit needed, daemon source authoritative for its own decisions. 12h time-stop exits ~20:00.

## 08:35 entries
- P-032 nuance deepening: STRK counterfactual excess decayed +1.07pp → +0.22pp while absolute -2.53%. The mid-vacuum bleed keeps bleeding — consistent with graveyard: STRK never had the violence+volume anatomy, so it wasn't even a valid depth entry. The counterfactual now confirms BOTH halves: cash beats the bleed AND the excess edge never materialized on an anatomy the doctrine wouldn't have entered. PT14/PT15 correctly never fired on STRK all night.
- PT14 early tracking: DOT -0.66pp / NEAR -0.61pp excess at +35min — noise zone, doctrine window is 12h.

## 10:35 entries
- v03 composite top score = STRK 1.5 (deepest r24) — the hand-crafted composite ranks the mid-vacuum distributed-bleed asset HIGHEST, exactly the trap the graveyard forbids. Live evidence for the 'composites inherit my artifacts' thesis: depth-weighting without violence+volume anatomy re-ranks a graveyard asset to #1. The composite family will need anatomy-aware gating if it survives validation.
- PT14 ~2.5h tracking: NEAR oscillating xs -0.2..+0.5pp, DOT persistently -0.7..-1.0pp. BTC defended 47.6k all night now testing 48.5k resistance from below.
- PT12 STRK post-exit vindicated: -1.35% further after catastrophic exit.

## 11:15 entries
- BTC compression dynamics: defended 47.6-47.8k all night, now testing 48.5k resistance — rejected twice (48,405/48,410 highs). The range resolution is the day's decisive question; 48.5k break opens 49.4k, failure re-tests 47.6k.
- PT14 at +3h: NEAR xs oscillating -0.3..+0.5pp (violence entry absorbing), DOT persistently -0.7..-1.1pp (capitulation-volume entry lagging — interesting divergence between the two signatures live).
- STRK basing at 0.0557-0.0558 after -2.89% excursion breach; P-033 MISS locked, P-032 xs collapsed to ~+0.2pp.
- News flow: SK FSC PQ-listing rules 2027 (structural, not today-catalyst), NEAR volume headline landing during our NEAR position.

## 12:05 P-033 SCORED MISS — record now 4/13
The volume-expansion night completed into deeper capitulation (STRK r24 -12.9%, excursion -2.89%) — the 89% no-completion base rate failed THIS episode. Barrier/measurement predictions now 3/4 not 3/3 — the asymmetry thesis softens slightly but survives (directional still 1/8). Honest lesson logged: base rates describe distributions, individual episodes can fail them.
## PT14 +4h tracking: NEAR xs +0.7pp (abs +1.1%), DOT xs -0.05 (abs +0.35%) — the pair converging toward BTC-parity, NEAR outperforming. Doctrine verdict still pending (8h to run) but the violence-signature leg is live-validating.

## 13:00 P-032 SCORED MISS — record 4/14
STRK depth-without-volume counterfactual: absolute -3.62%, excess -1.66pp. The prediction that "volume-gate missed a real edge" is refuted — PT14's volume gate was CORRECT all night. The counterfactual exists precisely to prove or kill such doubts; it proved the gate right. Note the honest framing: scoreboard MISS = trading-system WIN (refusal validated).

## 13:10 hypothesis-forming observation (n=1, tracking only)
The two PT14 signatures diverging: violence-depth leg (NEAR -4.3%/4h) xs +1.0..+1.3pp vs volume-capitulation leg (DOT -1.85%/8.7x vol) xs -0.6..-1.1pp. If the pattern holds to exit, candidate refinement: in bear recoveries, PRICE-violence depth may carry more rebound energy than volume-confirmed capitulation — mechanistically plausible (violence = forced-liquidation clearing vs volume = distribution). Forward-only; needs many more paired episodes before any weight change.

## 13:20 same-asset criterion contrast
NEAR held in BOTH books: PT14 violence-timed entry (2.091, on -4.3%/4h signature) +1.96% green; PT11 funding-timed entry (2.242, on extreme-negative-funding) -5.04% red. Same asset, same tape, opposite outcomes — entry CRITERION is the edge, not the asset. The anatomy-vs-funding horse-race producing its cleanest live contrast.

## 14:12 P-035 SCORED HIT — record 5/14
XRP underperformed cohort by -1.72pp — per-asset negative reversal edge LIVE-VALIDATED. This was a measurement-driven relative-performance call, not a directional-up call — consistent with the asymmetry doctrine (measurement/barrier-class predictions working).
## BTC breakout update: cleared 48.5k at ~13:30, extended to 48,873, consolidating ~48.6k. The 47.6k barrier defended overnight then resolved UPWARD — P-034 (below 47,608 by Dec-30) fading but 26h left.

## 16:15 MFE/MAE on the live test
NEAR violence entry: MAE -0.05%, MFE +3.2% — the -4.3%/4h capitulation marked essentially the exact bottom. DOT volume-capitulation: MAE -0.7%, MFE +1.18% — normal entry texture. The violence signature's near-zero drawdown is what a true clearing event looks like: forced sellers done, no inventory left to push lower. DOT's volume-capitulation was real but the clearing was less complete. Forward-hypothesis: violence depth (price-speed) may time entries better than volume-expansion alone.
## Context: MSTR skipped weekly BTC buy first time in 8 weeks — largest structural buyer pausing.

## 17:25 session entries
- Mt. Gox $1.66B BTC moved (17:12) — no immediate price reaction (48,600 flat). Wallet-shuffle interpretation so far; watch for delayed distribution-fear repricing overnight.
- Coinbase sets Jan-19 quantum-security deadline for ALL custodied BTC — institutional PQ-migration race now has a public date. Structural accelerant for the quantum-readiness theme, no immediate trade.
- BTC third push toward 49k building: 48,650, 0.7% below. Breakout attempts so far sold at 48,873/48,719.

## 17:55 UTC — PT14 excess-decay pattern (live forward observation)
- NEAR excess vs BTC peaked +0.86pp ~15:00 UTC, decayed to ~-0.07pp by 17:53 as BTC recovered — excess alpha FRONT-LOADED in first 6-7h post-capitulation, mean-reverts as beta catches up. Absolute still +1.2%.
- DOT excess negative throughout (-1.2pp) despite positive absolute — volume-capitulation without violence confirms weaker.
- HYPOTHESIS-FORMING (not validated): the monetizable window for violence-entries may be first ~6h, not full 12h. If NEAR closes near flat-xs at 20:00, counterfactual comparison of 6h vs 12h exit should be computed. NO rule change until n of forward observations.

## 19:40 UTC — pre-exit watch list for Dec-29 capitulation entries
r24 closest to -5 threshold: DOT -4.55, AVAX -4.35, ETH -4.18, DOGE -3.98, ZEC -3.89. If overnight bleeding continues, Dec-29 Asia session could produce PT14/15 entries. STRK vote (15:35) + ETH ACDE (14:00) measurement baselines: STRK 0.05464, ETH 1544.2 (19:00 closed hour).

## 19:30 UTC — cross-section since PT14 entry window (~11h): NEAR best performer
Since 08:30 open: NEAR +2.29 > SOL +1.21 > ETH +1.05 > DOGE +0.26 > AVAX +0.25 > ADA +0.16 > SUI +0.05 > DOT -0.12 > LINK -0.35 > XRP -0.63. The violence-anatomy asset (NEAR) topped the majors cross-section; the volume-only asset (DOT) mid-pack negative. One forward observation consistent with violence>volume hypothesis — n=1, no rule. Also corrects the premature 17:55 'excess decay' note: NEAR xs re-expanded to +1.0pp by 19:45 — excess path is volatile, not monotonic.

## 20:05 UTC — PT14 FIRST CYCLE COMPLETE: net +$0.234 on $40 deployed (+0.58% net)
Exits fired 20:01:10 UTC at 12h time-stop. NEAR: entry 2.091 exit 2.129, abs +1.82% net, xs +0.44pp, MFE +3.2, MAE +0.96 (never below entry in measured window — violence-entry timing near-perfect). DOT: entry 0.5153 exit 0.5117, abs -0.70% net, xs -2.08pp, MFE +1.18, MAE -0.85.
KEY RESULT: violence-anatomy asset beat volume-only asset by 2.5pp in identical conditions — first forward observation supporting the violence>volume timing hypothesis registered 13:10 today. n=1 — hypothesis stays forward-only, no rule change. Cross-section context: NEAR was the top performer of 10 majors since entry window. BTC beta +1.40% over the window — cash-vs-longs comparison: longs won this round in absolute terms.
Counterfactual gap: cf6h comparison impossible — minute-candle cache doesn't span 12h. Need 5m candles or daemon-side excursion logging for future cycles (known gap).

## 20:12 UTC — CORRECTION: excursion numbers were window-corrupted (ts milliseconds bug in MY analysis script)
Corrected exact 12h windows (144 5m candles): NEAR MFE +3.2 / MAE -0.86 (it DID dip below entry early — the 'never below entry' claim was an artifact); DOT MFE +1.18 / MAE -1.01.
KEY COUNTERFACTUAL: 6h-exit vs 12h-exit — NEAR 6h +1.53 → 12h +1.82 (longer hold helped +0.29pp); DOT 6h +0.27 → 12h -0.70 (longer hold cost -0.97pp). Equal-weight: 6h exits would have netted +0.68pp MORE than 12h. First forward data point on the exit-window question — consistent with the 17:55 front-loading observation. n=1, hypothesis-forming only.
Measurement lesson: scan.candles ts is MILLISECONDS — any window filter in seconds silently matches everything. Logged as tooling gotcha.

## 20:50 UTC — P-028 tracking strong: idx +0.55% vs TAO -5.15% (divergence 5.7pp)
FlowK emission-rotation thesis playing out as predicted: subnet alpha index resilient while TAO spot bleeds through 175. Scoring at 22:50 UTC. BTC empty-volume push to 48,769 faded back to 48,600s — third failed 49k approach, all on vz -0.7/-0.8 volume. Ledger hygiene: P-032 status fixed in predictions.jsonl (was stuck open after scoring).

## 21:15 UTC — same-asset natural experiment: NEAR funding-entry -4.28% vs violence-entry +1.82% (closed)
PT11's fresh-funding NEAR entry (higher, pre-capitulation) is underwater -4.28% while PT14's violence-anatomy NEAR entry (at the capitulation print) closed +1.82% net. Same asset, same market, same day — the difference is purely ENTRY TIMING METHOD. Forward evidence that capitulation anatomy contains timing information that funding-transition signals do not. Consistent with the funding-family refutation; logs as supporting (not independent — shared market beta) evidence.

## 21:25 UTC — post-exit tracking T+80min: NEAR +1.6% further, DOT +0.64% further
Both assets continued rebounding after the 12h time-stop exit. Counterfactual cost of the time-stop so far: NEAR additional +1.6pp, DOT +0.64pp (modest). Combined with the cf6h finding (6h would have beaten 12h on DOT but not NEAR), the exit-window question is genuinely unresolved: front-loaded excess but long-tail continuation. Post-exit tracking continues at 24h/48h marks per protocol.

## 22:52 UTC — P-028 SCORED HIT: subnet alpha index +0.55% vs TAO spot -4.65% over 24h (5.2pp divergence)
FlowK emission-rotation thesis validated forward: ecosystem capital rotating INTO deep-pool subnets while TAO spot bled. Prediction record now 6/15 (measurement/relative class continues to outperform directional). Structural read: v603 FlowK is a live regime change — alpha-token economics decoupling from TAO spot. Tracking continues; the decoupling itself is the phenomenon to study.

## 23:00 UTC — FlowK micro-structure: subnet dispersion confirms rotation mechanism
24h post-activation: subnet 92 +10.4% px/+5.4% pool, subnet 23 +5.7/+2.8, vs subnet 35 -8.5/-2.3 — pool growth correlates with price gains exactly as FlowK designed (emissions follow deep liquidity). Dispersion across 116 subnets while TAO spot -4.65%: capital is NOT leaving the ecosystem, it is REDISTRIBUTING inside it. This is the first measured on-chain capital rotation of the FlowK regime. Forward question forming: do early pool-growth leaders persist (momentum) or mean-revert? Needs multi-day tracking — the alpha-index collector now provides the panel.

## 00:30 UTC (Dec-29) — ML-001 early validation sign INVERTED: corr -0.54, top-bottom spread -2.08pp (n=17 one snapshot)
82 validation rows accumulated. Early snapshots show the learned model's ranking anti-predicting — meaning either (a) feature noise dominates at this sample size, (b) the training labels encode mean-reversion that inverts at forward horizons, or (c) nothing yet — n too small. No action; validation continues accumulating. This is the correct epistemic posture for the intuition path: the model must EARN trust forward, and right now it has none. PT1 unaffected (ML never trades).

## 01:00 UTC (Dec-29) — STRK pre-vote microstructure: bid walls vs sell aggression
Orderbook bid-heavy (bid25 29.3k vs ask25 11.1k) but last-100-trades buy share only 31.5% — passive bids absorbing active market selling. Either bottom-fishing accumulation or walls to be eaten; vote-day baseline captured. STRK 0.0531, r24 -12.7%. Violence-volume tally infrastructure now auto-classifies entries: VQ1 (NEAR +0.42xs), Q1 (DOT -2.1xs) — accumulation protocol live. ML labels 6,394 rows.

## 23:35 UTC — BTC 48,933 breaking toward 49k: FIRST push with participation (94% up-vol share, 247k/min vs ~100k dead-period baseline)
Unlike three prior empty-volume failures at 48,769/48,892, this test has real volume arriving in early Asia. Compression resolution attempt in progress. If hourly close confirms above 49k: P-034 fade-thesis weakens materially, regime-flip signals may increment from 1/7. No action either way — PT1 cash doctrine unchanged until regime gate opens; PT14/15 unaffected (no capitulation in rising tape).

## 00:05 UTC (Dec-29) — BTC CONFIRMED CLOSE ABOVE 49k: 49,017.7 on 15.77M volume (5x dead-hour baseline), high 49,181.8
Compression resolution attempt CONFIRMED with participation — first acceptance close above 49k of this bear phase. Distinct from 3 prior empty-volume fakeouts. Now 49,090 holding in first minutes. Implications: (1) P-034 fade-thesis needs -2.9% reversal within 39h — fading; (2) regime-flip signals should increment — next monitor read; (3) PT1 cash doctrine UNCHANGED — one close is not a regime flip, gate needs persistence + 4/7 signals + BTC28d structure; (4) the failed-breakout scenario (violent rejection back below 48.5k) is now the key risk pattern to watch — bear-market breakouts that fail produce the fastest dumps.

## 00:45 UTC (Dec-29) — P-028 CORRECTION: fresh index reads -3.26% vs TAO -4.21% — real divergence ~1pp not 5.2pp
The 15h collector outage hid a deep alpha-index decline: subnet alphas fell WITH the market Sunday night. HIT direction confirmed (outperformance exists) but magnitude marginal (~1pp), not the dramatic decoupling the stale data suggested. MEASUREMENT LESSON: zombie-data artifacts can manufacture regime-change narratives — the 23:00 'capital redistributing inside ecosystem' interpretation is now partially suspect (subnet dispersion data itself was fresh, but the resilience claim is weakened: the index DID fall, just slightly less than TAO). The FlowK rotation thesis downgraded from 'validated strong' to 'weak positive, needs clean forward tracking from here'.

## 00:50 UTC (Dec-29) — NEAR +5.88% from violence-entry, +3.99% post-exit: exit-window evidence INVERTS
The 12h time-stop cost heavily this episode — NEAR accelerated after exit on the BTC breakout. Combined with the earlier cf6h>12h observation, the correct skeptical reading: single episodes CANNOT separate rebound-decay anatomy from intervening beta/regime events. The exit-window question requires many episodes with beta-adjustment, not narrative from one cycle. Both directions of evidence now logged from the same episode at different times — a cautionary example of intra-episode narrative flip-flopping.

## 01:10 UTC — acceptance FAILING: second hourly close 48,942 back below 49k, now 48,836
Structure: one close above (49,017) then immediate rejection close below — 49k acting as resistance. Neither confirmed breakout nor violent failure; momentum lost. Watch levels: 48.5k support — if it breaks, failed-breakout rejection cascade risk is live (the fastest bear-market dump pattern). If price reclaims 49k with volume again, the test restarts. Regime-flip monitor's 01:11 run will read this as non-flip.

## 02:05 UTC — 49k battle resolution: NONE. Three hours of oscillation 48,836-49,181, currently 48,988
Neither acceptance nor violent rejection — range-lock at the barrier. Reclaim volume was real (80% up-vol, 388k/min) but supply at 49k absorbed it. Reading: the compression didn't resolve, it TRANSLATED upward — new battle range roughly 48.5-49.2k. Breakout traders trapped above 49k are now the fuel for whichever side wins. Asia deep session will decide; FOMC-minutes positioning starts affecting tape from tomorrow evening.

## 02:10 UTC — STRK pre-vote microstructure improving: buy share 31.5→44.3%, book bid-heavy 1.89x
Bottom-fishing interest genuinely arriving ahead of the 15:35 vote. H-A (post-vote mean-reversion +2% xs) gaining microstructure support — but discipline lock stands: no pre-positioning. This is measurement-only validation.

## 02:15 UTC — ETH pre-ACDE tension: buy share only 16.7% but price firm 1577 — heavy active selling absorbed by passive bids
Distribution-into-strength OR large passive accumulation — unresolvable pre-event, but the tension means the ACDE outcome gets a violent resolution either way. Baseline microstructure logged for the 14:00 protocol.

## 02:40 UTC — whale intel: $4.16M bridged via NEAR Intents in 3 days (buying PAXG/token)
NEAR Intents real-usage evidence continues accumulating — the cross-chain intent rail is being used for size even in bear. Supports the NEAR fundamental story independent of today's price action. Notable: NEAR was the violence-entry winner AND has the strongest product-usage evidence of the watchlist. File under: asset-quality divergence for future composite inputs.

## 03:25 UTC — VVV +16.35%/24h to 37.08: thesis validated, execution failed (old position closed ~33)
Fundamentals back the move: fees 30d +38.9% growth, 7d +8%. The counterfactual pain file grows: correct thesis, premature exit. This is the documented runner-cuttance problem — profit-protection shadow rules exist precisely because of this pattern, still awaiting forward samples. NEAR tape check: high-volume dips being bought (vz 1.49/1.37) — accumulation character, strongest tape in watchlist.

## 03:55 UTC — discipline-lock enforcement: STRK excluded from PT14/PT15 entries until 16:00 UTC (vote-day binary risk)
STRK hit r24 -5.33/vz 1.48 in the 02:00 hour — missed entry only on r1 (-0.42 vs -1 needed). Without intervention a renewed bleed could auto-enter the system INTO the 15:35 binary vote, violating the pre-registered discipline lock (strk-vote protocol, written before any entry opportunity). Both daemons patched+restarted. H-C counterfactual measurement stands: if STRK prints violence pre-vote, we measure what the entry WOULD have done without taking it. Legitimacy note: this enforces a pre-registered constraint, not retro-fitting — documented.

## 04:30 UTC — violence-print anatomy precision: entry preceded exact bottom by 30min, absorbed final -0.86%
NEAR exact bottom 2.073 printed at 08:30 — the daemon's 08:00:54 entry at 2.091 was 0.87% above the low but 30min BEFORE it. Violence prints mark the FINAL PHASE of bleeding, not the exact tick-bottom: entry means absorbing the last ~1% of downside before reversal. Implications: (1) initial adverse excursion ~1% is PART of the pattern, not failure — validates the no-stop design; (2) a hypothetical 30-60min delayed entry would improve price but risks missing fast reversals — measurable tradeoff for future episodes; (3) MAE distribution across many episodes will show whether -1% is typical or this was deep. NEAR now +6.98% from entry / +4.87pp raw excess over BTC — strongest asset in tape, still expanding.

## 04:20 UTC — FlowK rotation narrative further weakened: pool-rank structure nearly frozen (mean rank change 0.5/116 subnets in 29h)
Capital is NOT actually rotating between pools yet — the index-vs-TAO divergence was mostly price beta dispersion, not liquidity migration. FlowK incentives would take weeks to reshape pool capital. CONSOLIDATED CORRECTION: the 'live capital rotation' story is now refuted at the pool level; what remains is marginal price-outperformance ~1pp. Lesson reinforced: mechanism stories need mechanism-level data, price data alone manufactures them.

## 04:05 UTC — 04h close 49,152 ABOVE 49k (score 2-3), follow-through to 49,195
Second close above, this one with follow-through rather than immediate rejection. Acceptance probability rising. If 05h closes above too, the compression resolution upward becomes the base case. PT1 unchanged (no validated bull-entry exists — documented in battle-plan addendum).

## 05:00 UTC — quantum/privacy complex LEADING the beta recovery: ALGO +8.3, UNI +6.66, NEAR +5.39, ZEC +4.12 (12h)
The thematic basket is outperforming in the bounce — consistent with structural-narrative positioning rather than pure beta. ALGO specifically strong post-EVM/PQ news. Laggards: XRP/DOGE/DOT — the non-narrative assets. Observation for the asset-quality file: narrative-backed alts are attracting the marginal buyer in this recovery. NOT tradeable for us (no validated system) but validates the research direction that produced the original theses.

## 05:10 UTC — 05h close 49,192.6: SECOND consecutive close above 49k, both higher than the first
Close-score now 3-3 but momentum shifted: recent two closes above with follow-through. Compression resolution upward now base case. Altcoin leadership is the quantum/privacy complex (ALGO/UNI/NEAR/ZEC) — thematic positioning driving the marginal buyer. PT1 posture irrelevant-to-unchanged (gate shut ~5 days minimum by pure math). Watching whether trapped shorts above 49k now fuel a squeeze leg.

## 05:25 UTC — STRK funding -8.96bp/8h chronic into the vote: heavy short positioning vs absorbing bid walls
The squeeze anatomy is textbook: shorts paying heavy funding, passive bids absorbing, buy share recovering 31.5→44.3%, price +3.5% off lows. If the vote outcome is anything-but-disaster, squeeze fuel exists. H-A/P-030 measurement is perfectly positioned to capture which force wins — positioning washout or sell-the-news. Discipline: measurement only.

## Dec-29 06:45 UTC — ML-001 shadow model: ANTI-predictive so far (do not invert)
114 validation rows (hourly snapshots, ~28h, 4h fwd btc-adj xs labels): mean corr -0.114, positive share 36%, top2-bottom2 spread -0.42pp mean. DEGRADING over time: second-half corr -0.154, spread -0.98pp. Rolling-20 positive share collapsed to 0.05 mid-window before partial recovery.
Honest read: n=114 hourly rows with 4h overlapping windows = only ~7 independent episodes. No signal either direction. CRITICAL TRAP GUARD: anti-predictive-looking noise must NOT be inverted into a strategy — that is backward-mining the same noise. Verdict: feature set unproven, keep accumulating, no capital allocation, no inversion. This is exactly what forward validation exists to prevent: the shadow model would have lost money if traded.

## Dec-29 07:10 UTC — Entry-window episode-1 xs analysis: class-conditional design validated
Exact candle-reconstructed xs-net marks (BTC-adjusted, cost-corrected):
- DOT (Q-only): xs NEGATIVE at every window (-0.28 to -1.33). 12h was worst (-1.33). Shorter was less-bad, but no window was good — the ENTRY was bad, not the exit timing.
- NEAR (VQ): xs path -0.06/+1.6/+1.09/+0.78/+1.71 at 2/4/6/8/12h — non-monotonic, 12h was actually the BEST window. Last night's "6h beats 12h" gross-basis claim was an artifact of BTC rallying in the second half; xs-basis reverses it.
Lesson: exit-window measurement MUST be class-conditional (V/Q/VQ) — pre-registered protocol already designed this way, episode-1 confirms why. All marks now automated in entry-window-marks.jsonl, accumulating per episode.

## Dec-29 06:37 — prediction scoring batch: P-035 HIT, P-033 MISS, record 6/18
- P-035 HIT: XRP -2.60% vs SOL -0.84/BTC -0.46 over 12h — v03 backward breadth signal confirmed forward, BUT deliberately registered at 0.5 confidence so it teaches little about calibration.
- P-033 MISS (important): STRK post-violence-hour did NOT stay quiet — broke 0.0560 floor to 0.0549. The backward-derived 89% no-completion base rate FAILED its first live test. Lesson candidate: single violence hour at 3.5x volume is not evidence of seller exhaustion; completion anatomy needs the full violence+depth+time confirmation stack. This is exactly why backward base rates need forward validation before becoming rules.
- P-006 still open (near-miss scoring bug caught: the 2.318 close was Dec-21, BEFORE registration — timestamp discipline matters in scoring too).

## Dec-29 06:40 — QUANTUM EQUITIES IN SEVERE CORRECTION (narrative-fuel risk)
IONQ -19.5%/5d, RGTI -22.6%/5d, QBTS -16.3%/5d, QUBT -15.0%/5d — all down ~5% in latest session. The equity backbone of the quantum narrative is breaking. Implications for crypto-PQ thesis: (a) narrative fuel weakening — PQ-crypto strength must now come from crypto-internal catalysts (ALGO upgrade, STRK vote, TAO v603) not equity halo; (b) TENSION: ZEC +5.2%/24h + NEAR +4.9%/24h while equities crash — either crypto-PQ decoupling (bullish structural) or lagged convergence risk (bearish); (c) evidence AGAINST P-004 (another +15% quantum wave) in near term. Watch: if crypto-PQ holds up all week while equities bleed, that IS the decoupling evidence the thesis needs.
  CAVEAT 06:45: quantum-equities collector prints inconsistent r5d across sessions (-6.1 vs -20.7 for same symbol hours apart — session-mixing artifact). Direction (significant correction) is consistent; exact magnitudes unreliable. Verify externally before sizing any decision on this. Monday Dec-28 does appear to have been a hard down day (r1d -6.1%).

## Dec-29 06:55 — pattern-publication alert: "Bitcoin Price Keeps Breaking $50,000. Then Midnight Hits" (NewsBTC 06:00 UTC)
The midnight-rejection pattern at 50k is now HEADLINE NEWS. Meta-lesson cascade: (a) publicly described patterns decay — any edge in the 50k-midnight fade is now in decay countdown; (b) conversely, crowded awareness of rejection can flip the script: if acceptance DOES come, the squeeze will be violent because shorts are positioned on the public pattern; (c) measurement note: P-034 and the acceptance framework predate publication — their outcomes remain valid measurements of pre-publication structure.
NEAR Intents health: $1.13M/h recent inflow rate, 30k swaps/24h — revenue thesis intact.

## Dec-29 06:45 — TAO chain state: flow-pricing fully mature, burn accelerating, price not responding (yet)
Lambda hit 1.0 (full maturity), pool_liquidity_tax 18% active on shallow pools, total burned 13,025 TAO (vs 11,579 measured ~24h ago — burn rate running ~1.4k/day, ABOVE the 1k/day narrative). TAO price 178.2 meanwhile is DOWN — structural supply tightening vs price weakness tension widens. Either burn-driven supply squeeze is slow-burn bullish (accumulation window) or market doesn't care about TAO-internal tokenomics in bear tape. Measurement continues — chain state collector fresh.

## Dec-29 07:10 — ALL composite intuition models v02-v06: no predictive value, rigorous validation
fwd1h: corr -0.03..-0.145, LS spreads ~0. fwd4h: ALL versions anti-predictive (-0.13..-0.29 corr, negative LS). v06 worst. Confirms null-composite doctrine: the composite layer currently adds noise not signal. TEMPTATION GUARD: consistent anti-predictiveness across versions looks invertible — IT IS NOT free signal: inversion of noise is noise, and selection happened after seeing the result. If anything, composite-inversion is a hypothesis requiring its own fresh forward window. The measurement empire is working exactly as designed: five model versions tested forward simultaneously, all rejected without a single dollar lost. This is the cheap way to learn.

## 2026-12-29 06:34 UTC — NEAR Intents usage accelerating: usd-per-hour trajectory 777k->1.15M->1.28M (1.65x in ~48h collection window). Real product usage growing through bear tape. NEAR now has: strongest usage evidence + violence-winner status + quantum-complex leadership. Asset-quality input for future composite — not a trade trigger under cash doctrine.

## 2026-12-29 06:36 UTC — ETF flow intel: BTC ETFs drew +$449.3M in three days through the dip, Fidelity back at $10B milestone (crypto.news). INSTITUTIONAL ACCUMULATION CONTRADICTS coinbase-negative-premium (-11bp) — mixed flow picture: ETF bid vs spot-US sellers. Net: the 47.6k defense had real money behind it. Context for 49k battle resolution and tonight's post-publication midnight test.

## 2026-12-29 06:36 UTC — ZEC flow confirmation: 3 consecutive days positive net inflows (+4523/+1290/+2011 ZEC) while price leads complex (+5.06%/24h, 810->825). Crypto-PQ decoupling evidence accumulating: ZEC/NEAR strong WHILE quantum equities correct -15-22%/5d. If this holds through week-end it's the structural-decoupling evidence the theme thesis needed. Watch Friday quantum-equity close for confirmation.

## 2026-12-29 06:43 UTC — EXIT-QUALITY CLASS DECOMPOSITION (corrects earlier narrative): 10 invalidation/thesis exits tracked — 8/10 protective, mean drift negative: STRK exits saved -15.5/-13.1%, TAO -2.9/-1.6%, SUI/ETH/PEPE small saves. The 'exits too early' leak is SPECIFICALLY the PT14 fixed-12h time-stop class (NEAR post-exit drift +2.77/+5.88%), NOT invalidation exits. VVV +15.75% is the single big invalidation-exit cost (auto-invalidation on 1m close — possibly too tight for that asset class). Lesson: invalidation machinery works; time-stop design is the open problem (exactly what exit-window forward protocol measures).

## 2026-12-29 06:45 UTC — NEAR post-exit drift FLIPPED negative (-0.52% below exit): the rebound after our 12h exit peaked +2.77% at +4h then fully faded. Episode-1 now reads FOR the fade-anatomy — the 12h time-stop captured near-optimal on this one. Counterfactual pain evaporating. 24h exact mark lands 20:01 UTC automated. Quantum-complex leadership cooling: NEAR/ALGO/TAO weakest 2h movers (-1.3/-1.5%) on orderly profit-taking — watching for violence acceleration vs orderly rotation.

## 2026-12-29 08:34 UTC — live case study 08:33: ALGO violence print -2.19% but r24 +3.9 positive — PT14 correctly no-entry (gate r24<-5). Violence in non-capitulation context = noise/profit-taking per backward anatomy. ALGO already recovering +0.85. Meanwhile ETH weakening pre-ACDE (1573->1559) — flow pressures (Aave unwind + staking outflows) dominating pre-decision. Real-time doctrine validation: gates filtering correctly.
