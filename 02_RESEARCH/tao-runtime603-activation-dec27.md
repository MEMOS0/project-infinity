# TAO runtime v603 activation — Dec 27 20:05 UTC primary-chain read

## Verified facts
- GitHub release `v603` appeared at ~19:56 UTC and describes a proposed runtime upgrade from spec602 to spec603.
- Primary-chain RPC (`state_getRuntimeVersion` at block hashes) shows first spec603 block at **9816432**; block9816431 was still602.
- At ~20:04 UTC the chain was around block9816449, so activation timestamp was exactly **2026-12-27 20:00:36 UTC**, decoded from the timestamp inherent of first spec603 block9816432.
- Release text says the upgrade:
  1. restores credited flow when subnet-alpha shorts close/default;
  2. clamps cover credit to at most 100% of remaining opening debit;
  3. closes a circular gamma loophole that could mint credited flow through emission-funded cross-subnet gamma purchases;
  4. adds dormant root-settable `FlowPriceLiquidityK`, a pool-depth emission ramp scaling effective subnet price by `SubnetTAO/(SubnetTAO+K)`;
  5. keeps `FlowGateEnabled` and `FlowPriceLiquidityK` off until governance enables them.

## Economic interpretation
This is real implementation progress in TAO/subnet value-accrual infrastructure, but it is **not an immediate TAO burn, fee switch, or direct TAO-demand shock**. The affected objects are subnet-alpha emissions/credited flow/incentive accounting. The most important features are dormant pending governance. Therefore the correct market interpretation is positive implementation/anti-manipulation credibility, not instant monetary tightening.

## Market state check
TAO did not show a strong immediate reaction in the first minutes after activation: after the confirmed19:00 close of187.52, price traded around186.8-187.3 while BTC remained >50k. This is consistent with either slow diffusion or the market correctly treating the upgrade as indirect/dormant. It does **not** justify a chase. The pre-committed acceptance framework remains binding: only a confirmed reclaim/acceptance above189 with liquidity/funding/BTC gates would justify even a small probe.

## Trading consequence
- No automatic trade.
- SETUP-31 context improves slightly because the “real narrative/implementation support” leg is now stronger and fresher.
- Confidence remains low because direct TAO value accrual is weak/dormant and implementation-release analogues often sell the news.
- Key forward measurement: whether TAO can outperform BTC over the next4-24h despite no immediate mechanical effect. This tests narrative diffusion rather than mechanical repricing.

## Watch items
1. Governance activation of `FlowGateEnabled` / `FlowPriceLiquidityK`.
2. Whether subnet lending collateral/interest metrics rise after v603.
3. Whether subnets with large pending short covers outperform after accounting restoration.
4. TAO acceptance above189 versus continued rejection.

## Immediate post-activation subnet telemetry — 20:10 UTC
Three small subnet-alpha short openings appeared in netuid136 (Livedreams) at20:02-20:05. Context argues against reading them as a v603 reaction: Livedreams was already the top24h subnet mover (+~36%24h, +~55%7d), so small shorts are consistent with mean-reversion/arb flow. Ecosystem breadth is weak: only ~26% of subnets positive over1h and ~38% positive over24h, median24h slightly negative. This weakens any “v603 is broadly re-rating the subnet ecosystem” claim for now.

New continuous collector `tao-subnets.jsonl` now snapshots compact Taoswap subnet-market metrics every10m for ecosystem breadth, liquidity, emissions, burn, and alpha-lifted collateral analysis.

## First-minute orderflow after activation
At20:01:29 UTC, immediately after the20:00:36 activation, TAO's last-100-trade buy share was only ~46% (sell-aggressive) and per-trade notional pace low (~$17/sec). This is not smart-money chase/acceptance. Combined with thin minute volume and weak subnet breadth, v603 is currently a slow/fundamental implementation input, not an executable momentum catalyst.

## Direct monetary magnitude check
Taoswap network metrics at ~20:22 UTC: total TAO issuance ~11.877m, market cap ~$2.22b, 24h TAO volume ~$126.3m, `flow_gate_enabled=false`, spec603 live. Lending open collateral was only ~3.8k TAO and all-time interest burn ~289.7 TAO. Even if ~20 TAO/day interest burn persisted, annualized burn would be only ~7.3k TAO, roughly0.06% of current issuance per year before considering ongoing emissions. This quantitatively confirms that lending/v603 is ecosystem-structure important but **not yet a material direct TAO monetary catalyst**.

## Subnet-breadth reaction, first ~30 minutes
Taoswap subnet snapshots after activation showed only weak/mixed breadth: positive-1h subnet share rose from about26% to31%, but positive-24h share stayed around38-39% and median24h change remained slightly negative (~-0.17pp). Top 1h movers were mostly small/illiquid subnets and generally single-digit percentage moves, not broad high-volume acceptance. This supports treating v603 as structural credibility rather than immediate ecosystem-wide repricing.

## Lending/MEV first ~30 minutes post-activation
Visible rolling-sample same-block closed share was still substantial: about25/63 = 40% at20:33 UTC versus29/58 = 50% in the first post-activation collector snapshot. The samples are rolling and not directly comparable, so this is not yet evidence of improvement. Open positions fell132→129 and open collateral fell about3,812→3,742 TAO. All-time interest burn rose only about0.025 TAO over~10 minutes (~3.6 TAO/day naive run-rate), reinforcing that direct monetary effect remains small. Continue measuring whether atomic intra-block MEV share persistently declines over hours/days.

## Direct lending-flow evidence: atomic MEV persists after v603
Position-level shadow data around activation shows the same dominant atomic holder still opening and closing same-block subnet-alpha short positions after20:00:36 UTC. In the first ~45 minutes post-activation, 4/22 newly observed positions were already classified `atomic_same_block` (about18% by count, ~313/1,066 TAO lifted in observed notional), all from the same recurring holder. Pre-activation observed records were15% atomic by count, though rolling/closed-sample shares were much higher. Samples are not directly comparable and many post positions remain open/unknown, but the direct block-level fact is clear: **v603 did not stop atomic intra-block lending/MEV behavior**. This is consistent with v603 being accounting/circular-gamma hardening rather than a MEV-Shield activation or encrypted-mempool mandate.

## First full hour outcome — 20:00:36-21:00 UTC
TAO fell from187.52 to184.94 (-1.38%) while BTC fell -0.87%, so TAO underperformed by about -0.50pp. Minute volume was not dead (average minute volume at the66th percentile of prior72h), but there was no acceptance: high remained only187.52 and the confirmed20:00 hourly close was184.94, far below the189 SETUP-31 trigger. This is direct forward evidence against treating activation itself as a buy catalyst.

## CRITICAL CORRECTION — pool-depth ramp is already active
The earlier interpretation that `FlowPriceLiquidityK` remained dormant was wrong. Direct chain-state verification shows:

- `FlowGateEnabled = false` still, so the flow-rank gate is off;
- but `FlowPriceMaturityLambda = 1.0` (U64F64 bits `2^64`) is active;
- and `FlowPriceLiquidityK = 3,000 TAO` is active.

Exact activation evidence: block **9,816,466**, extrinsic53 at **2026-12-27 20:07:24 UTC**, a successful `Multisig.as_multi` wrapping `Sudo.sudo` → `AdminUtils.sudo_set_flow_price_liquidity_k(value=3000000000000 rao)`.

This is economically meaningful immediately because Stage-1 is independent of `FlowGateEnabled`. With lambda=1 and K=3000 TAO, effective subnet EMA price is discounted roughly by `SubnetTAO/(SubnetTAO+3000)` even before unmatured-flow penalties. Using the20:29 subnet snapshot:
- emission-weighted average depth factor ~0.885, meaning roughly11.5% of raw emission price weight is suppressed/redistributed;
- 53/146 subnets have depth factor below0.5;
- large/deep pools are barely penalized: SN51 factor~0.985, SN64~0.984, SN4~0.977;
- shallow higher-emission pools are penalized hard: SN135 factor~0.451 with1.95% emission, SN35~0.357 with0.96% emission.

Interpretation: v603 plus the20:07 parameter activation is not direct TAO burn/value accrual, but it is a **live emission-distribution regime change** favoring deep liquidity subnets and penalizing shallow/manipulable pools. This is materially stronger than the initial "all gates dormant" read. It still did not produce first-hour TAO acceptance, but the ecosystem/subnet implications must now be tracked seriously. P-027's premise was partly wrong even if its underperformance outcome proves correct; record that as a mechanism error.

## Initial K=3000 market reaction, 20:09→20:59 UTC
Using subnet snapshots starting just after parameter activation, depth-penalty buckets did **not** yet show a clean winner: shallow factor<0.5 mean +0.10%/median0.00 (n52), mid0.5-0.8 mean -0.04%, deep>0.8 mean +0.14%/median0.00 (n32). This is weak/inconclusive and price granularity/noise dominate. It is an early monitoring baseline, not evidence of an immediate rotation.

## Supply vs redistribution clarification
Reviewing the implementation path, effective prices are normalized into emission shares. Therefore K=3000 does **not** reduce total TAO emission by itself; it redistributes a fixed emission pie away from shallow/unmatured-flow subnets toward deeper/mature subnets. Any net supply effect is indirect (behavioral, alpha-inflation distribution, pool-tax/burn interactions), not automatic monetary tightening. The correct framing is a live emission-allocation regime change, not a supply cut.

## Measurement caution — exact emission-share reconstruction is not yet reliable
A first direct-chain reconstruction using `SubnetMovingPrice`, `SubnetTAO`, and `SubnetTaoInEmission` did not reproduce Taoswap's current emission-percent distribution. Likely confounds: mechanism-0/stable subnets missing `SubnetMovingPrice`, per-mechanism emission vectors, lambda/unmatured-flow adjustments, price-gate state, and unclear exact semantics/update timing of `SubnetTaoInEmission`. Therefore direct depth factors are reliable, but exact pre/post-K emission redistribution is **not** yet quantitatively validated. Do not trade on the preliminary share reconstruction.

## Governance centralization detail
The v603 runtime upgrade extrinsic and the K=3000 activation extrinsic were both executed through the same outer multisig signer `5HcuLWBV21NWSzsWzibB9WRSpMeLcw1bVGGZfNdyz3PbuJ9H`, with the same two other signatories (`5CweuM5S4hqGMNqNbj6yb53iz7jMNNVMxHnGA8tghyybe5wF`, `5DhzkYDacTG9JdM5x9D4XUd4UTxyCVFfwdQQiUnhd35yeALR`) and threshold2. Thus the economically meaningful emission-ramp parameter was activated by the same root/sudo governance cohort minutes after the upgrade. This is credible execution, but also evidence that key emission economics remain highly governance-centralized and can change with little public warning.

## Post-activation lending mix, first ~90 minutes
Comparing the90 minutes before activation (18:30-20:00 UTC) with the first90 minutes after activation (20:00-21:30 UTC), detected atomic same-block lending positions fell from22/79 (27.8%) to6/49 (12.2%), while total detected lifted TAO rose from ~2,515 to ~2,909. This is directionally consistent with reduced atomic MEV/churn, but it is only one short post-upgrade window and classification of still-open positions can evolve. It is not yet proof that v603 fixed MEV; direct atomic cases still exist. Continue forward monitoring before changing ecosystem conclusions.

## 21:40 UTC robust K-impact update
After adding trimmed/emission-weighted statistics, the first90 minutes are directionally consistent with the intended rotation but still far from proof: deep pools (>80% depth factor) show mean +0.26%, trimmed mean +0.15%, median +0.006%, 20-21/31-32 positive; shallow pools show mean negative, near-zero trimmed/median, only13/52 positive. Liquid/eligible deep pools show similar positive trimmed results. This is the first mildly supportive evidence for K=3000 rotation, but the window is short, subnet-alpha prices are sticky, and emission-weighted shallow results are distorted by a few names. No TAO execution implication yet.

## Lending-position duration correction — 21:52 UTC
The subnet104 TAOstatus shorts initially looked potentially non-atomic because they were not same-block closes. Subsequent classification shows they lasted only48-96 seconds and closed with small positive PnL. They are therefore better interpreted as short-horizon MEV/churn or scalping, not persistent directional subnet-alpha positioning. This weakens the earlier "post-v603 atomic share fell" evidence: moving from same-block to one-minute duration is not the same as genuine adoption. Future adoption metrics should use duration buckets (same-block, <5min, 5-60min, >1h) and only treat >1h persistent positions/open interest as positioning evidence.

## Scale constraint on K=3000 impact
Current bucket emission shares in the monitor are approximately: shallow/penalized4.5%, mid9.5%, deep85.9%. Even before exact emission reconstruction is solved, this suggests the immediate redistribution surface is bounded: most emissions already sit in deep pools, so K=3000 is not automatically a large aggregate tokenomic shock. Its importance may be marginal/forward-looking — changing incentives for new subnet liquidity and penalizing future shallow emissions — rather than an instant large supply reallocation. This helps explain why first-hour TAO acceptance was weak.

## Accurate open-interest tracker launched — with unit correction
At22:07 UTC an accurate `status=open` lending open-interest tracker launched. This is better evidence than raw openings because atomic/closed churn disappears. First snapshot before unit correction showed90 open shorts with ~3,039 TAO lifted and only32 open buy-longs with ~24,843 TAO lifted, mostly older than24h. However review caught a unit error: **buy-long collateral is alpha-denominated, not TAO**, so summing it as TAO produced nonsensical millions-of-TAO collateral. Future rows do not aggregate buy-long collateral as TAO. The correct initial interpretation is therefore: persistent buy-long leverage/notional dwarfs short notional by roughly8x on lifted-TAO terms, but collateral comparisons require subnet-specific alpha conversion and cannot yet be summarized in one TAO number.

## Lending mechanics correction/context from primary docs
Taoswap documentation confirms the correct interpretation of open lending positions:
- shorts borrow subnet alpha, sell it immediately into the subnet pool, and lock TAO collateral; they gain if alpha falls;
- longs lock subnet-alpha collateral, borrow TAO from the pool, and immediately buy subnet alpha; they gain if alpha rises;
- both sides burn interest in TAO, but **there is no liquidation cascade**: positions run until user close/end window/default, so high leverage does not create ordinary liquidation-driven forced selling;
- therefore buy-long collateral must be measured in alpha units and converted with each subnet's alpha price; it is not TAO collateral.

Accurate open-interest tracking is therefore a measure of persistent leveraged subnet-alpha positioning and potential future close pressure, not a liquidation heatmap. Current first corrected snapshot: open short lifted TAO ~3.04k vs open long borrowed TAO ~24.84k; most long notional is older than24h. This is leveraged-long dominance, but concentration/end-window timing matter more than a simplistic bullish ratio.

## K reduced to1000 after only ~1h49m — regime instability verified
At block9817013 / 21:56:48 UTC, root multisig extrinsic `0xb0517f0f958d33a9aeeac8266020411fefce7ae6bea62bf0b8a9eaf43cfde829` executed `AdminUtils.sudo_set_flow_price_liquidity_k(value=1000000000000)`, reducing `FlowPriceLiquidityK` from3000 TAO to1000 TAO. This was verified both by exact nested extrinsic evidence and direct storage transition: block9817012=3000, block9817013=1000.

Implication: the emission-allocation regime is not just live; it is being actively tuned in near-real time. Any single-regime K3000 impact measurement is invalid after21:56. The correct segmentation is:
- pre-K baseline: before20:07:24 UTC;
- K3000 regime: 20:07:24–21:56:48 UTC (~1h49m);
- K1000 regime: after21:56:48 UTC.

This materially weakens confidence in durable redistribution conclusions and increases governance-parameter risk. It also means TAO exposure carries a fast-moving centralized/validator-governance variable that can invalidate structural theses intraday.

## Exact mechanism from merged release PR — important refinement
RaoFoundation/subtensor PR#3566 documents the precise design:
- `FlowPriceLiquidityK` is a sudo-settable rao-TAO hyperparameter, default `0 = dormant`.
- When `K>0`, Stage-1 effective price is scaled by `SubnetTAO/(SubnetTAO+K)` **alongside** `FlowPriceMaturityLambda`; it is not a standalone switch.
- `FlowPriceMaturityLambda` is the maturity-discount strength on EMA price: 0 dormant, 1 full strength. It discounts price by unmatured inflow share to resist flash-buy manipulation.
- `FlowGateEnabled` remains false; credited-flow fixes affect accounting, but the rank sigmoid flow gate is still off.
- Closing/defaulting shorts now restores credited flow immediately; pending covers remain visible in open interest but no longer subtract from reported unmatured/credited flow in the same way.

This means the live v603 state is more complex than “K redistribution”: full maturity discount + price gate + K pool-depth ramp are active together, while flow gate remains off. Direct chain storage exposes `SubnetTaoInEmission`, `FlowNet`, `FlowUnmatured`, and `SubnetTAO`; a direct flow-state collector has been launched to measure actual emission allocation rather than reconstructing it indirectly.

## First direct emission-allocation measurement — strong but single-block caveat
Using the public archive endpoint, direct `SubtensorModule.SubnetTaoInEmission` and `SubnetTAO` storage were compared at three historical blocks: pre-K block9816465, K3000-end block9817012, and K1000 block9817127. Output saved to `02_RESEARCH/tao-flow-emission-historical-blocks.json`.

Single-block findings:
- correlation between theoretical pool-depth factor and observed emission ratio was ~0.845 for K3000 and ~0.786 for K1000 among subnets with meaningful pre-emission;
- shallow subnets were heavily penalized: under K3000, shallow bucket mean emission ratio ~0.129 vs pre; deep bucket ~1.003;
- under K1000, shallow bucket mean ratio ~0.068 and deep bucket mean ratio ~1.312, suggesting stronger relative concentration even though the absolute threshold was lowered;
- largest K3000 winners included subnets33/43/85/12/10/25/63/18/30/77; largest losers were shallow pools including134/133/139/70/103/57/132/108/7/76.

Important reliability caveat: `SubnetTaoInEmission` is a per-block pool-side injection value, not total subnet emission and not necessarily stable within a single block. Total sampled pool-side injection changed across the three blocks (pre ~1625/day, K3000 ~1104/day, K1000 ~1329/day), so single-block comparisons may contain cadence/rounding artifacts. Multi-block averaging was attempted but the public archive rate limiter returned429. Direct live multi-sample collection is now running; conclusions about absolute totals remain provisional. The depth-vs-redistribution correlation itself is strong enough to treat as real mechanism confirmation, not yet as precise magnitude measurement.

## Multi-block archive confirmation supersedes single-block caveat
The multi-block archive sampling completed successfully. Results are in `02_RESEARCH/tao-flowk-direct-emission-measurement-dec27.md` and are materially the same as the single-block measurement: depth-factor/emission-ratio correlation ~0.85 under K3000, shallow pools lose nearly all pool-side emission, deep pools gain clearly under K1000. The per-block cadence concern is therefore much smaller for these samples, though `SubnetTaoInEmission` remains only pool-side injection, not total emission/issuance.

## Cross-upgrade analog — sell-the-news duration (23:20 UTC)
ALGO's Aug-22 v5.0/native-Falcon PQ upgrade is the closest implementation-upgrade precedent: fwd1 -3.55%, fwd7 -10.81% (excess -10.54pp vs BTC), fwd14 -7.26%, but fwd30 +11.87% (excess +7.17pp). Pattern: implementation upgrades sell the news for 1-2 weeks before quality is re-rewarded. If TAO v603 rhymes, the current post-activation weakness (TAO -2.2% vs BTC -1.1% at 2.5h) is normal and could persist days; any TAO re-entry should wait for either multi-day absorption, a successful retest of the volume shelf ~181-182 holding through Asia, or acceptance reclaim >188. This temporally validates P-027 and argues patience beyond it.

## Volume-profile warning (23:30 UTC)
TAO 7d volume profile: the heavy base is 163-171 (node volumes 6.7k-16k per $1 bucket, peak at170). The 185-186 zone is moderate (6.8k-10.4k). Current price ~182.4 sits in a low-volume vacuum between the two. If 181-182 minor shelf fails, the volume structure shows thin support until ~171-172 (-6% air pocket). Implication for any re-entry: either (a) acceptance reclaim of 185-186 with confirmed close, or (b) deep pullback into the 170-172 high-volume base where real demand was proven. Buying the vacuum zone itself has no structural support — consistent with flat posture.

## Alpha/TAO divergence since activation (23:45 UTC, 2.5h window)
Since v603 activation (20:09→22:40 subnet snapshots): subnet alphas (n116, pool>1000 TAO) were FLAT — mean -0.05%, median 0%, pool-weighted +0.11% — while TAO spot fell -2.16% on CEX. Only 42/116 positive but the ecosystem did NOT follow TAO down.

Cross-checks:
- Worst alpha performers match the heavily-shorted/zero-emission names: TAOstatus -7.7% (zero emission, big short interest), Noah -5.0%, Layer1 -4.7%, Hone -3.0% (biggest short concentration). The Taoswap shorts are winning — consistent with informed positioning against emission losers.
- Best: Trajectory +6.3%, Cathedral +4.6%, Autonomy +3.9% — small caps, thin volume, low confidence.

Interpretations (unresolved, tracking forward): (a) CEX TAO selling is narrative exhaustion while on-chain capital stays in ecosystem — neutral-to-positive structural divergence; (b) alpha prices are illiquid/sticky and lag TAO; (c) emission redistribution reshuffles within ecosystem without net TAO demand change. The divergence itself is the measured fact; forward tracking: if alpha-weighted index holds positive while TAO bleeds another 24-48h, interpretation (a) strengthens and TAO spot weakness is the buyable divergence — but execution requires shelf support/volume confirmation per volume-profile warning.

## Volume signature of the post-activation decline (22:58 UTC)
TAO hourly volume last4h mean 731 vs 2992 same hours yesterday (-75%), slightly below 7d mean 897. Down-hours carry more volume than up-hours but small sample. Interpretation: the decline is low-participation drift, not high-volume distribution — the narrative crowd left rather than aggressive sellers arriving. Volume-collapsed drifts reverse fast if bids return, but have no strong hands defending shelves. Two-sided risk; consistent with scenario-based committee rather than directional conviction.

## Media diffusion scan (23:15 UTC, activation+3h) — gap PERSISTS
Google News latest TAO coverage: Musk/Grok-SN3 narrative recycled, 10k burn milestone pieces, "200% rally again" hype amplification. ZERO coverage of v603/FlowK/emission redistribution/K-parameter across all scanned outlets. The structural story remains undistributed. AMBCrypto frames 180-190.5 as the public bear-guard ceiling — the shelf defense aligns with widely-watched levels (self-fulfilling then violent when broken).
Implication: diffusion edge still open but unproven whether emission redistribution is a story media will ever amplify — highly technical, no simple headline. The burn narrative is the diffuseable one. If coverage picks up FlowK, expect attention repricing within hours.
