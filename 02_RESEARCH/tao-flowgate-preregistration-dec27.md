# TAO flow-gate pre-activation positioning map — Dec-27 22:55 UTC

## Breakthrough measurement method
`SubnetInfoRuntimeApi_get_all_credited_flow` via raw `state_call` JSON-RPC works on the public finney endpoint and returns projected (lazy-evaluated) credited flow for all 145 subnets in ONE call. This is far superior to raw storage queries: raw `FlowNet`/`FlowUnmatured` are stale at last touch, while the runtime view projects decay/maturity to the current block. Decode: compact vec len; per tuple u16 netuid, i128 net RAO, u128 U64F64 unmatured bits, i128 I96F32 credited bits, u16 flow_rank.

## Key facts
- `FlowGateEnabled` is still FALSE, but flow ranks are computed live as read-only previews. Root can enable the gate any time via `AdminUtils.sudo_enable_flow_gate` — no timer, one-way switch.
- Governance is actively tuning this system right now (K 3000→1000 within 1h49m of activation). Activation of the flow gate or maturity lambda is a plausible near-term governance move.
- Ranking score = credited TAO / sqrt(pool TAO). Positive flow ranks above zero ranks above negative.

## The pre-gate mismatch (the edge)
Top current emission recipients mostly have deeply NEGATIVE credited flow:

|netuid|name|emission TAO/day|flow rank|credited TAO|
|---|---|---|---|---|
|51|lium.io|119.95|105|-1433.8|
|135|Layer1|99.23|88|-90.5|
|35|TTedu|58.89|128|-330.4|
|64|Chutes|54.72|103|-1328.3|
|120|Affine|45.77|136|-6826.8|
|4|Targon|42.40|135|-7236.5|
|116|Carbon|42.28|111|-226.3|
|107|Minos|32.39|134|-2320.1|

Positive-flow subnets that would gain:

|netuid|name|credited TAO|rank|current emission/day|
|---|---|---|---|---|
|53|engy|+565.2|4|31.54|
|114|bitts.io|+374.2|3|30.15|
|141|TensorArx|+202.7|1|24.12|
|43|Graphite|+145.6|5|0.71|
|140|Honmono|+145.3|2|5.09|
|92|REAX|+30.0|11|58.9 (already large AND positive)|

## Leverage positioning collision
Taoswap open interest shows the market is positioned the OPPOSITE way in key names:
- subnet120 Affine: largest single leveraged buy-long (~3526 TAO lifted) but WORST credited flow (-6826, rank136)
- subnet64 Chutes: ~4280 TAO leveraged long, rank103, credited -1328
- subnet3 Teutonic: ~5051 TAO leveraged long but only +17.5 credited (its +3343 net flow is 99.5% unmatured)

If the gate enables, these leveraged longs sit on the wrong side. No liquidation cascade exists on Taoswap, but close-pressure/default losses would be severe and the alpha price impact large.

## Interpretation caution
- Negative aggregate flow may partly reflect pre-gate harvesting: rational actors sell alpha now because they know retained-flow rules are coming.
- Credited flow is not revenue or quality. It measures retained TAO demand vs selling, gameable in principle.
- Enabling is uncertain: governance may tune K/lambda further first, or never enable.
- Subnet alphas are not directly tradeable in our CEX universe; this is primarily TAO-ecosystem context and a specialization edge, not an executable PT1 signal.
- Forward measurement: snapshot ranks+credited flow every 5min; if gate activates, measure whether pre-activation ranks predicted post-activation emission and alpha price outcomes. Pre-registration: if gate enables, rank1-10 subnets should gain emission share and ranks 130+ should lose it; failure of that ordering would falsify the mechanism understanding itself.

## Addendum 22:50 UTC — lium.io paradox and capital-flight confirmation
- lium.io (SN51), the largest emission recipient (15.2% share, ~120 TAO/day, FDV $470M), is UP +31.2% in 7d while carrying credited flow of -1433 TAO (rank105). Price up + flow negative = classic distribution into strength. It is the single most exposed asset if the flow gate activates.
- Early capital-flight evidence (20min window, small but directional): kitani SN132 — the most K-penalized shallow pool (factor0.21) — lost -3.9% of pool TAO reserve; Livedreams SN136 -2.5%. Meanwhile SN3 Teutonic gained +112 TAO (heavy leveraged-long positioning aligning with inflows).
- Total pool-side TAO injection drifting down under K1000: 1328.9 → 1299.1 TAO/day over 20min of snapshots. Not yet established as trend; the flow-state collector now measures it every5min. If sustained, K-redistribution is also marginally reducing total pool-side emission growth — second-order TAO-dilution context.
- Hypothesis (unvalidated, registered): flow-gate activation would trigger a violent rotation OUT of the current ecosystem leader complex (51/120/4/64) into small positive-flow subnets, with net-negative short-term TAO sentiment (leader correction dominates) but positive long-term emission-quality. No trade — ecosystem context only.

## Addendum 23:00 UTC — information diffusion gap
Media scan: only 2 TAO news items all day (both ~17:34 UTC): the pool-burn/net-supply narrative and a Musk-reply/subnet3 attention piece. **Zero media coverage of the v603 FlowK emission redistribution as of 23:00 UTC — 2.9h after activation.** We measured the regime change directly on-chain within minutes; the public narrative lag is hours-to-days. This is a measured information-diffusion edge window, though it cuts both ways: the change has no direct TAO value-accrual (P-027 thesis), so delayed coverage may not be TAO-bullish. The subnet3/Musk attention explains SN3's +112 TAO pool inflow and heavy leveraged-long positioning — attention-driven, not flow-driven (SN3 credited flow only +17.5 TAO).
