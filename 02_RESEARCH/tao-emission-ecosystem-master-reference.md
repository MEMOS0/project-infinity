# TAO emission ecosystem — master reference (compiled Dec-28 00:00 UTC)

## Emission architecture (measured, verified on-chain Dec-27)
- Gross issuance: exactly 3600 TAO/day constant (post-halving deterministic), independent of all flow-gate settings. Verified across 718 hourly network-metrics points.
- Pool-side TAO injection (`SubnetTaoInEmission`): pre-K 1625/day, K3000 1105/day, K1000 1299/day. This is the alpha-bidding component — TAO injected into subnet pools.
- The gap between 3600 gross and pool-side injection goes to root stakers/validators/alpha-side emission. Reduction in pool injection is redistribution within recipients, never a supply cut.
- Burn: ~3.2%/year equivalent; net existence growth ~7.9%/year gross-issuance-adjusted. Lending interest burn negligible (~28 TAO/day).

## The 3-stage emission gate (spec 603, live since Dec-27 20:07 UTC)
1. Stage-1 maturity+liquidity discount: `p_eff = p × (1 − λ·min(U,τ)/τ) × (τ/(τ+K))` — currently λ=1.0, K=1000 TAO (changed from K=3000 after 1h49m). Shallow pools penalized hard: pool of 500 TAO keeps only 33% of price weight; pool of 10k keeps 91%.
2. Stage-2 price gate (508 Hill): active since before, exponent 3, bar rank 32.
3. Stage-3 flow gate: DISABLED but ranks computed. One-way root switch can enable anytime. Ranking score = credited TAO / sqrt(pool TAO).

## Credited flow accounting
- R = N − U where N=decayed net flow, U=unmatured withheld. Stake buys mature over 30d half-life-ish (τm=216k blocks); sells debit immediately. Shorts/longs debit on open, credit on close.
- Exact projected values available only via runtime API `state_call SubnetInfoRuntimeApi_get_all_credited_flow` — raw storage is stale at last touch.
- Current state: aggregate credited -52.7k TAO, only 20/145 subnets positive. Heavy extraction since tracking began.
- Flow leaders: engy SN53 (+565), bitts.io SN114 (+374), TensorArx SN141 (+202). Worst: Targon SN4 (-7237), Affine SN120 (-6827), iota SN9 (-3954).

## Key structural tensions (the edge map)
1. Top emission recipients have worst flows: lium.io gets 120/day with -1425 credited flow. If gate activates, biggest loser complex = 51/120/4/64/107.
2. Flow-rank leaders get crushed by K anyway because they're shallow (TensorArx rank1 lost 67% of emission). K penalizes shallowness, not flow. The two mechanisms target different properties.
3. Taoswap leverage is positioned opposite flow ranks: biggest longs (120/64/3) have worst/mediocre flows; biggest shorts (5/95/77) zero-emission weak names already correct.
4. Governance is actively tuning live (K halved within 2h of activation) — expect further changes; each is a repricing event.
5. Alpha/TAO divergence: alphas flat while TAO bled post-activation — ecosystem capital sticky, CEX narrative-driven.

## Measurement infrastructure (all live)
- `tao-credited-flow.jsonl` every5min exact projected (state_call)
- `tao-flow-state.jsonl` every5min raw storage + emission rates
- `tao-flowk-regime-impact.jsonl` segmented K3000/K1000 price impact
- `tao-lending-open-interest.jsonl` accurate leverage positioning
- `tao-alpha-index.jsonl` pool-weighted basket for P-028
- governance watcher scanning all blocks for AdminUtils extrinsics
- chain alerts on parameter changes

## What would change the picture
- FlowGateEnabled=true: immediate violent emission redistribution by flow rank. Watch chain alerts.
- FlowPriceMaturityLambda or K further changes: governance instability continues.
- Media coverage of redistribution (none as of activation+4h): narrative amplification window.
- Halving schedule: 3600/day is post-first-halving; next halving far out.

## K1000 redistribution map (measured 23:20 UTC)
GAINERS (deep pools): SN33 +53% (11.6k pool), SN10 +50%, SN63 +44%, SN77 +42%, SN25 +40%, SN30 +33% — all pools >7.7k TAO.
LOSERS (shallow): SN136 -95%, SN86 -96%, SN129/132 -99%, SN57/134 -100% — pools <500 TAO now receive ~zero emission.
Daily redistribution quantum: ~326 TAO/day shifted away from shallow pools vs pre-K regime. Compounding structural flow. Alpha-level impact not directly tradeable on CEX but ecosystem-capital rotation affects TAO demand indirectly; deep-subnet alphas gain sustained injection support. Forward measurement: alpha-index constituent performance segmented by emission-change cohort — needs 5-7 days of data.

## Continuous verification (23:20 UTC): issuance 3597.6/day over 2.19h spanning K transitions — confirmed EXACTLY constant at 3600 within noise. Burn 1048.8/day. Net existence growth +2548.7/day. The K3000/K1000 transitions had ZERO supply effect — pure redistribution, as designed. Any media/analyst framing v603 as supply-cut is factually wrong — counter-narrative edge documented.
