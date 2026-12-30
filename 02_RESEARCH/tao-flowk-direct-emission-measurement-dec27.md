# Direct FlowK emission measurement — v603 Dec-27

## Method
Queried `SubtensorModule.SubnetTaoInEmission` directly from the public archive endpoint at three sampled blocks per regime:
- pre-K: blocks9816455/9816460/9816465
- K3000: blocks9816600/9816800/9817000
- K1000: blocks9817020/9817060/9817100

Values were averaged per subnet and converted to an annualized/daily rate using7,200 blocks/day. Pool depth came from direct `SubnetTAO` storage. Data files:
- raw samples: `02_RESEARCH/tao-flow-archive-emission-samples.json`
- analyzed rows: `02_RESEARCH/tao-flow-emission-multiblock-analysis.json`

## Result
The direct mechanism confirmation is strong:

|regime comparison|n|corr(depth factor, emission ratio)|shallow mean/median ratio|deep mean/median ratio|
|---|---:|---:|---:|---:|
|K3000 vs pre-K|136|0.85|0.121 / 0.058|1.002 / 1.000|
|K1000 vs pre-K|136|0.786|0.068 / 0.009|1.312 / 1.040|

Interpretation:
- the pool-depth ramp is real and large, not cosmetic;
- shallow subnets lose nearly all pool-side TAO emission;
- K3000 mostly removed emission from shallow subnets without raising deep-subnet pool-side emission much;
- K1000 still removes shallow emission but produces clearer concentration gains in deep subnets;
- winners under K3000 included33/43/85/12/10/25/63/18; losers included47/78/137/134/133/139/70/103.

## Total pool-side injection changed materially
Sampled total `SubnetTaoInEmission`:
- pre-K: ~1,625 TAO/day
- K3000: ~1,105 TAO/day
- K1000: ~1,329 TAO/day

This is not total TAO issuance and not total subnet emission. It is specifically pool-side TAO injection. Therefore the mechanism is not a simple zero-sum redistribution inside pool-side emissions: shallow subnets can lose pool-side support without all of that value reappearing as pool-side TAO in deep subnets. Do not overinterpret this as monetary tightening; direct gross issuance remains governed separately.

## Trading significance
This is a real subnet-level redistribution regime, but not automatically bullish TAO price. Likely effects:
1. shallow subnet alpha loses emission-driven pool support;
2. deep subnet alpha gains relative share, especially under K1000;
3. rapid governance tuning (K3000→K1000 within ~1h49m) makes structural positioning fragile;
4. TAO itself only benefits indirectly if burn/flow/adoption effects dominate redistribution uncertainty.

No PT1 trade. This evidence is subnet-selection and governance-risk intelligence, not a direct TAO long signal.

## Early price reaction is mostly illiquidity noise
Minute-candle reaction analysis of the top8 K3000 emission winners and bottom8 losers is saved in `02_RESEARCH/tao-flowk-price-reaction.json`.

Summary:
- winners were essentially flat across all event windows (means within ±0.1%);
- losers had mean -0.77% during the K3000 window and mean -1.23% in the hour before the K1000 change, but median ~0%;
- the loser mean was driven by isolated illiquid prints. Example: subnet47 dropped ~-9.8% at21:05 on only ~4.86 TAO volume; subnet134 dropped ~-2.8% at21:06 on ~2.36 TAO volume; subnet137 pumped on ~6.4 TAO. Most minutes had zero volume.

Conclusion: subnet-alpha minute prices cannot yet validate or refute market pricing of the redistribution. The direct emission measurement is much stronger evidence than price reaction. The investable insight is mechanical emission/support redistribution plus severe liquidity risk, not a clean winner/loser momentum trade.

## CRITICAL UPDATE 23:00 UTC — the K-regime is a NET REDUCTION, not a redistribution
Definitive pre-K vs K1000 per-subnet comparison (archive samples vs live, 139 subnets):

**Pool-side TAO injection total: 1625.4 → 1299.0 TAO/day (-20.1%).**

Biggest absolute losers are dominated by SHALLOW pools regardless of flow rank:
- TensorArx SN141: 73.9 → 24.2 (-49.7/day) — note: TensorArx is flow-rank #1!
- Honmono SN140: 52.5 → 5.1 (-47.4/day) — flow-rank #2!
- Layer1 SN135: -27.7, TTedu SN35: -26.3, Atlas SN130: -25.0, Unidroid SN131: -21.4

Winners are marginal: lium.io +1.1, Liquidity SN77 +1.1, Synth +0.95, Autonomy +0.95 — nothing close to offsetting the losses. **This is not zero-sum redistribution; the pool-side injection simply shrank.** The flow-rank leaders get crushed anyway because they are shallow pools — the K-mechanism penalizes shallowness, NOT flow negativity (flow gate still off).

Open mechanical question (registered, unresolved): where does the missing ~326 TAO/day go? Candidates: (a) never issued — effective issuance reduction, TAO-bullish supply effect; (b) redirected to root stakers/validators — redistribution within TAO holders, neutral for supply but changes recipient mix; (c) alpha-side compensation. BlockEmission storage reads exactly 1 TAO/block (7200/day total budget); pool-side injection is only part of total emission. Next measurement: total issuance rate from network-metrics time series + alpha-side emission comparison pre/post. Until resolved, treat v603 as mechanically ambiguous for TAO macro — but clearly negative for shallow-pool alphas and negative for alpha ecosystem aggregate demand (less TAO injected into pools = less structural alpha bid).

## RESOLUTION of the open question (23:20 UTC): NOT a supply cut
Taoscan network-metrics hourly history (718 points): total issuance growth is a constant **exactly 3600 TAO/day** across every measured window — pre-K last12h, full day Dec-26, and the K3000 window itself. Post-halving gross emission is deterministic (0.5 TAO/block effective) and does not depend on the K pipeline.

**Therefore the pool-side injection reduction (1625→1299/day) is NOT reduced issuance — the missing ~326 TAO/day is redirected elsewhere in the emission split (root-staker/non-pool share or alpha-side), not burned.** Implications:
1. v603/FlowK is macro-neutral for TAO supply — kill any "emission cut" narrative. It is a redistribution of WHERE new TAO goes.
2. Mechanically negative for subnet alphas in aggregate: less TAO injected into pools = less structural alpha bid, especially shallow pools.
3. Potentially mildly negative for TAO itself at the margin: if the redirected share reaches root stakers/validators who sell, or simply removes pool-demand. Not quantified — direction only.
4. Post-K hourly confirmation pending (endpoint lags ~2h): if total issuance rate remains exactly 3600 tomorrow, interpretation confirmed finally; if it drops, revisit.

## Research backlog note — gamma emission mechanism
`SubnetGammaEmission` exists on only 9 subnets (33, 44, others); `PendingGammaEmission` total ~385k alpha units; `MechanismEmissionSplit` carries per-netuid fixed-point proportion pairs. Gamma appears to be a whitelisted emission-conversion mechanism possibly relevant to where redirected emission flows. Not yet decoded — flagged as backlog. Priority: medium (matters for subnet-level emission accounting, not for TAO macro which is already resolved as constant-issuance).
