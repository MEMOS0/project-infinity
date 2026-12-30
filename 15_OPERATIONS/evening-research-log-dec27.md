# Evening research log — Dec27

## Portfolio state
PT1 remains flat by deliberate active decision. No systemic severe-crash trigger and no cost/liquidity-validated acceptance entry. Rejected opportunities remain strongly protective at4h (n14 mean -1.784%, 78.6% negative after rejection).

## New permanent infrastructure
- ATR features added to feature builder (`atr1h_mean24_pct`, `atr1h_p75_pct`) for stop/noise geometry.
- Generic catalyst outcome tracker created: scores post1h/4h/24h/72h/7d raw and BTC-excess returns for calendar events.
- GitHub release feeds added for go-algorand, nearcore, sui, subtensor; release sources are treated as inherently relevant.
- Taoswap lending collector created: tracks TAO lending/buy-long principal, concentration, latent pnl, locked collateral, interest burn.
- Cash-posture universe expanded to include ALGO/VVV/XRP/DOGE/ADA.

## Major research outputs
1. PQ implementation matrix upgraded from binary checklist to market-reward framework.
   - TAO: strong consensus/emergency implementation, market rewarded, but causality confounded by lending/burn/AI narrative.
   - ALGO: strong user-account implementation plus clean supply, but prior upgrade was sell-the-news short-term; current liquidity is very thin.
   - SUI: strong user implementation but heavy ongoing supply pressure; market not rewarding.
   - NEAR: real ML-DSA account support since July, but market strongly not rewarding; current Intents privacy-flow momentum weak.
   - ETH: implementation progress real but narrow, value accrual weak.
2. ALGO deep dive created. Decision: no chase. Early-Jan release is high-priority watch, but direct v5.0 analogue argues for post-release pullback/acceptance, not pre-event market-order entry.
3. TAO lending deep dive created. V601/V602 are live. Initial aggregate usage looked small/arbitrage-like, but position-level data shows persistent buy-long principal ~24.9k TAO. Correction: this is meaningful but extremely whale-concentrated (top holder ~75.5%).
4. TAO causal attribution tightened: post-Dec17 outperformance cannot be cleanly assigned to PQ because lending activation, burn, and AI/Musk narrative overlapped.

## Forward measurements now active
- P-023: ALGO early-Jan release will be lower vs BTC 24h after confirmed release than 6h before (confidence0.57).
- TAO lending collector will test whether buy-long principal broadens or remains whale-dominated.
- Catalyst outcome tracker will score ETH/STRK/FOMC/ALGO/SUI/VVV events mechanically.
- Highvol shadow rows were backfilled with systemic breadth/BTC28 metadata; current rows are non-systemic, so no PT8 execution implication.

## Current execution posture
No trade. BTC near50k but volume z negative; ETH close to trigger but depth mixed/negative and Hegota is public. ALGO has the best implementation+supply combination but direct orderbook depth is too thin. Flatness remains evidence-based, not inactivity.

## PT10 implementation-quality benchmark
PT10 created as passive forward benchmark: equal $40 buy-and-hold TAO/ALGO/ETH/SUI/NEAR. It will test whether implementation quality itself produces alpha versus BTC, independent of discretionary timing. Because it includes different supply/liquidity profiles, it is a broad benchmark rather than a clean factor test.

## Late-evening session (20:00-24:00 UTC) — measured output summary
1. v603/FlowK: direct chain measurement of emission redistribution; K3000→K1000 governance instability documented; total pool-side injection not constant (1525→1105→1329/1299) — not monetary tightening.
2. Methodology breakthrough: state_call runtime API decode for exact projected credited flow (raw storage was stale-at-touch — measurement reliability fix). Daemon live.
3. Flow-gate pre-positioning map: top emitters carry deeply negative credited flow (lium.io -1434, Affine -6827, Targon -7237); leveraged Taoswap longs positioned opposite their flow ranks — collision risk if gate enables.
4. Alpha/TAO divergence measured: alphas flat while TAO -2.2% post-activation → P-028 registered as forward test.
5. Information diffusion: zero media coverage of emission regime change 3h post-activation — edge window measured.
6. Rejection quality dimensionalized: depth/liquidity (73% protective) and chase/late (75%) are the good filters; funding vetoes harmful (31%) → R-REJ-v1 deprecated funding hard-vetoes.
7. Acceptance-failure exits validated at 9h counterfactual (SUI -1.07%, PEPE -0.70% below exits).
8. TAO volume vacuum mapped: real base 163-171, vacuum 172-184 — re-entry committee pre-committed with 5 scenarios.
9. Monday Asia retrace base-rate kills P-005 premise (strong weekends → 0-20% retrace frequency).
10. BTC difficulty-drop news measured as lagging indicator, non-tradeable.
11. STRK squeeze fuel weakening pre-vote (funding normalized -4/-5 → -0.98bp/8h).
12. BTC volatility map: Asia 00-02 UTC active window confirmed (0.6-0.7% mean hourly range).
13. BTC volume structure: 49.4-49.8k is genuine high-volume support zone (unlike TAO vacuum).
