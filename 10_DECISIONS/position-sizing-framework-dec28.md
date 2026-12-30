# Position sizing framework (evidence-based, 23:30 UTC)

## Measured inputs
- Capitulation depth monotonicity: r24 -5% → +3.0%/77%; r24 -7% → +4.8%/85% (sensitivity grid)
- Crash-condition variance explosion: BTC-down entries win only 32-40% despite positive mean
- MAE distribution: median -2.04%, p25 -4.17% — deep drawdowns normal
- Cost floor: ~0.2% round trip; entries need >1% expected move

## Sizing rules (binding for PT1, reference for PT14)
1. Base unit: 5% of equity ($10) — applies to any single validated-factor entry
2. Depth scaling: r24 -5% to -7% → 1x base; beyond -7% → 1.5x base max (never 2x — variance tail)
3. Volume-climax requirement is binary: no volz>1, no entry (not a sizing input)
4. Crash-regime discount: when BTC itself is in active breakdown (24h <-3%), size at 0.5x — mean is higher but variance explodes and win rate halves; the edge is the same but the path is worse
5. Concurrent exposure cap: max 3 positions / 20% of equity total in factor entries
6. Catalyst-family entries: separate risk budget, max 7.5% equity, hard invalidation mandatory (different family — stops correct there)
7. Never size up after losses (no martingale); never size up after wins either — fixed fractions only

## Explicit non-goals
No Kelly sizing — edge estimates too unstable. No volatility-targeting yet — insufficient forward data. Revisit after 20+ PT14 forward trades.

## Correlation clustering (measured 1h returns, 125d)
- Major-alt cluster correlations 0.83-0.88 (ETH/SOL/DOGE/XRP/ADA/LINK/SUI/AVAX/DOT) — effectively ONE position; holding multiple = same bet with multiplied costs
- Idiosyncratic names: STRK 0.23-0.27 vs everything, TAO/ZEC/VVV lower-beta independents
- POSITION SELECTION RULE: when simultaneous reversal signals fire, at most ONE major-cluster member + prefer idiosyncratic names for slots 2-3. Never stack three cluster-correlated positions — the variance is the same but the illusion of diversification costs extra fees.

## MAE tail calibration for factor entries (n~300, 12h window)
- Median drawdown -2.5%, p25 -4.0%, p10 -7.6%; 20% of entries see worse than -5% intratrade, 8% worse than -8%
- At 5% base unit: tail impact per position ≈ -0.4% portfolio; 3 concurrent worst-case cluster ≈ -1.2% — acceptable
- Psychological/operational requirement: positions WILL go -4 to -5% against in 1 of 5 entries and still work. No manual intervention on drawdown within time-stop window — intervention is the edge-killer.

## Session-of-entry sizing hierarchy (non-overlap validated, strongest decomposition)
- Asia 00-08 UTC: FULL size allowance within framework — 4h signals premium (+7.14/91 n11), 1h standard (+1.93/74 n46)
- US 16-24 UTC: 0.75x — positive but thinner edge
- Europe 08-16 UTC: SKIP or 0.25x maximum — non-overlap edge ≈ zero (+0.02/54)
- Weekend overlay: Saturday entries 0.5x or avoid (negative bucket), Sunday entries standard
Combined tonight: post-midnight = Sunday + Asia premium window = maximum-quality signal environment; pre-midnight = Saturday worst bucket.

## OVERNIGHT CORRECTION ADDENDUM (00:45, supersedes earlier session/day sizing rules):
- Asia-premium sizing rule RETRACTED — cluster-confounded artifact (single Dec-03 episode)
- Saturday-avoid RETRACTED — artifact; Sunday positive survives cross-episode (6/7)
- Volume-conditional sizing RETRACTED — volume unvalidated as edge-carrier in sensitivity partitioning
- WHAT SURVIVES for sizing: (1) decline DEPTH — deeper = bigger, monotonic; (2) violence of final hour r1<-2; (3) regime gate BTC28d<0 first-order; (4) spread-cost differences across assets; (5) support-position proximity (medium confidence); (6) cluster-width (medium confidence, t=1.98 uncorrected)
- PT14/PT15 forward horse-race is the arbitration mechanism — no sizing changes until forward evidence

## FINAL BEAR-REGIME DOCTRINE (01:15 measurement-driven): backward measurement across all configurations shows long-only capitulation-reversal in bear regime is breakeven-to-negative ABSOLUTE after costs, despite real positive BTC-excess. OPERATIONAL RULE for PT1 discretionary: in BTC28d-negative regime, long entries require MORE than capitulation structure — they need idiosyncratic catalysts, regime-transition evidence, or market-neutral logic. Pure capitulation-reversal longs are suspended as backward-negative-expectancy. Cash is a position. This rule itself is pre-registered and will be re-evaluated against PT14/PT15 forward data — if forward contradicts backward, the rule softens. Meanwhile: the deep-discount hunting impulse must be channeled into watching, measuring, and waiting for regime flip.

## MARKET-NEUTRAL OPTION — numbers for the user decision (04:15)
If approved, construction: long capitulation-reversal entries + short BTC perp notional-matched, paper-only initially.
Backward economics per measured data: excess edge +1.02pp/12h per trade (64% win); costs: 0.1% x4 sides (long open/close + short open/close) = 0.4% + funding on short leg (BTC funding currently slightly negative — shorts RECEIVE, small positive carry). Net per-trade expectancy ~+0.6pp before funding. Frequency: 2-4 signal-hours/week across 16 assets in bear regime, max-3 concurrent. Monthly expectancy estimate: 8-12 trades x $18 x 0.6% = roughly $1.1-1.3/month on $200 capital (~0.6%/month). HONEST SCALE: this is small — the edge is real but thin. The value is not the return itself but PROOF the excess is forward-real, which then scales with capital. Alternative without leverage: since paper-only, no real leverage risk — but user mandate says no leverage even paper? Clarify: the short BTC leg in PAPER is measurement infrastructure, zero real exposure. The decision is really "should the system measure market-neutral forward" — cost nothing, informs everything.
