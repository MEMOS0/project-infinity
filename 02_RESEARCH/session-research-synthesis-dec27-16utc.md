# Research synthesis — Dec-27 16:00 UTC hour

## Major measured updates
1. **Cost accounting corrected.** Dashboard had double-counted entry costs for non-legacy positions. True explicit cost drag is ~$0.8116 / 0.412% of equity, still above the owner's 0.35% warning level. Daily elevated-cost gate tightened from 0.50% to 0.35%.
2. **Execution governance hardened twice.** Unknown setups are denied, and only `active-executable*`/`conditional-executable*` registry statuses can trade. Inactive/shadow/stale/research statuses are denied by default.
3. **High-volume mild-dump hypothesis downgraded.** Raw bounce looked strong, but BTC-adjusted excess was near zero: all mild +0.03pp, negative-body +0.10pp. Added to graveyard as alpha-refuted; shadow may continue only as research.
4. **Severe-crash hypothesis upgraded but constrained.** <=-10% 24h crashes showed BTC-adjusted forward24h excess mean +3.74pp/win71.8% (n71, p~0.011), robust to leave-one-out. But all events occurred in structural-bear regime, asset dispersion is large, liquidity matters, and fixed TP/SL destroys the edge.
5. **Severe-crash execution geometry discovered.** MFE mean +7.9%, MAE mean -5.9%; moderate stops are structurally wrong. Edge is patient 8-24h, and delayed entry +2h/+4h preserves most excess. Shadow logger now tracks delayed-entry forward outcomes.
6. **Relative-strength leadership remains a prior, not a rule.** Non-overlap n32 top-2 forward3d excess mean +3.52pp/win62.5%, stable halves, but p~0.15. Useful for asset selection, not normal sizing.
7. **Intuition shadow negative warning.** v0.2/v0.3 scores were anti-predictive versus BTC-adjusted forward returns; v0.4/v0.5 neutral in tiny samples. No inversion, no sizing influence. Component diagnosis suggests leadership/funding crowding was overweighted in this regime.
8. **ETH Hegotá primary-source detail improved.** ACDE Dec-29 specifics now include linear-vs-SSZ signing-hash choice, Frame base-charge uncertainty, leanSPHINCS gas/signature details, registration-fee removal, and devnet-2 scope.

## Current posture
Flat. No active executable setup. This is not inactivity: several candidates were evaluated and rejected with forward outcome tracking. The strongest forward research pipelines are now severe-crash delayed mean reversion (R-016), relative-strength leadership validation, and microstructure/intuition feature validation.

## Preliminary ML-shadow validation experiment
A deliberately simple ridge model was fit to microstructure features with a chronological 65/35 split. Raw cross-sectional test correlations looked strong (1h +0.409, 4h +0.543), but asset-demeaning exposed most 1h signal as cross-sectional liquidity/asset identity artifact: asset-demeaned 1h correlation fell to -0.069 (p0.53). The 4h asset-demeaned correlation remained high (+0.614), but the sample is only one regime/day, overlapping outcomes, n86 test rows across few unique timestamps. This is a pipeline validation result, **not evidence of tradable alpha**. No execution rule may be derived until multi-day forward data accumulates.

## Rejection discipline measured net of round-trip cost
As of 16:05 UTC:
- 1h rejection outcomes: n21 gross mean -0.29%; after estimated round-trip cost mean -0.56%; 61.9% protective, 38.1% net-expensive.
- 4h rejection outcomes: n7 gross mean -2.31%; after cost mean -2.57%; 85.7% protective, 14.3% net-expensive.

Interpretation: flatness/rejection discipline is currently protecting capital, especially at 4h. Some 1h positives exist, but most are too small to overcome realistic costs. This is direct evidence for the owner's overtrading warning.


## Closed-trade attribution checkpoint
Net closed PnL by asset: TAO -2.233 USD, NEAR -0.703 USD, SUI -0.185 USD, PEPE -0.096 USD, ETH -0.080 USD, VVV -0.052 USD, ZEC -0.011 USD, STRK +0.265 USD. Almost all damage came from the earliest discretionary TAO/NEAR narrative entries. Later probes were small and controlled. This supports the shift toward evidence-gated probe sizing and deny-by-default execution.

## 16:45 UTC orderflow context
Latest reliable orderflow sample shows broad aggressive selling despite price holding near 50k: BTC last-100 buy share ~41%, ETH ~32%, SOL ~35%, ZEC ~28%, SUI ~6%. TAO is balanced with bid-heavy book; VVV buy share ~68% but tiny notional-per-second, so not comparable. This is not a risk-on confirmation tape. Current flat posture remains consistent with evidence.

## Rejection outcome update — 16:50 UTC
1h labels n22 mean -0.26%, protective only 41%; 4h labels n11 mean -2.00%, protective 73%. Interpretation: rejection discipline is much more clearly protective at the 4h decision horizon than at noisy 1h horizons. Do not over-celebrate flatness from short windows; evaluate no-trade decisions at the intended holding horizon.

## BTC round-number breakout validation — 125d cache
Meaningful first closes above round $1k levels after the prior 24h spent below them: n30 thinned events. Forward results: 1h mean -0.12%, 4h -0.06%, 24h -0.33%, 72h -1.55%/win33% (p≈0.042). In BTC-28d-negative regimes (n19), 72h mean -2.00%/win26%. This strengthens the existing refutation of round-level momentum chasing. BTC 50k acceptance can be a regime context signal, but it is not a standalone long edge.

## R-016 data coverage expansion
Feature/orderflow/derivatives/structure collectors were expanded beyond the original specialization basket to include XRP/DOGE/ADA/BCH/DOT/UNI. Reason: broad severe-crash validation showed that restricting research only to the original asset basket created selection bias. This does not weaken specialization; the specialization is now the crash-reversion strategy itself, with liquidity-filtered asset coverage.

## 16:55 UTC orderflow flip
The orderflow tape flipped violently from broad aggressive selling to concentrated aggressive buying: latest reliable sample BTC last-100 buy share ~99% with high notional/sec, ETH ~93%, SOL ~76%. This is a meaningful short-term demand shock, but it does not override the long-sample round-level breakout refutation. It is context for regime/acceptance monitoring, not a standalone entry signal.
Follow-up: the buy burst did not produce sustained acceptance. BTC slipped back below ~49.9k with 10bp asks still heavier than bids. Interpretation: the burst may have been a short-covering sweep absorbed by passive supply. This is exactly why raw buy-share spikes cannot be standalone signals.
Cost model v2.1: initial observed spread/depth snapshots were used to expand slippage floors for newly covered liquid assets. Floors remain conservative and will be revised only after repeated spread samples, not one print. Dynamic entry-time spread/depth still overrides static tiers.

## BTC positioning/liquidation context — public derivatives scan
Blockmetric at ~16:26 UTC: BTC high $50,102, price ~$49,896; daily liquidations ~$31.2m with shorts ~$22.4m vs longs ~$8.8m; open interest +$286.7m (+2.4%); funding positive (~10.95% APR annualized, longs paying); daily taker CVD positive but the 16:00 UTC hour flipped negative (~-$19.9m). This strongly supports the short-covering/absorbed-sweep interpretation rather than clean spot-led acceptance. A separate liquidation-map estimate shows nearby short liquidations around $50.76k/$51.07k/$51.5k and longs around $48.48k/$47.92k — magnet levels, not guaranteed outcomes.
Updated orderflow after collector expansion: BTC/ETH/SOL/XRP still show aggressive buying, but PEPE buying is not lifting price much, while ZEC (~15% buy share) and UNI (~6%) show heavy aggressive selling. This is not broad clean risk-on leadership; it looks like majors/selected-meme bid plus weakness in prior leaders. Supports continued flat discipline rather than chasing.

## Quantum basket since Anthropic notes/audit window
Since Dec23 00:00 UTC: TAO +13.2%, STRK +10.1%, ZEC +6.8%, BTC +5.1%, ETH +4.4%, SUI +0.7%, NEAR flat, ALGO -3.0%. The theme is not a uniform PQ beta trade: TAO/STRK leadership is rotational and may reflect other catalysts/crowding, while ALGO's strong implementation credibility has not protected it. This supports asset/regime-specific trading rather than a blanket quantum basket long.

## Cash-vs-BTC baseline validation in current regime
Current regime is local-bull but structural-bear rebound. Historical BTC rows with price above 24h/72h means while trailing28d remains negative are not passive-hold friendly: thinned n30 forward24h mean -0.63%/win40%, forward72h mean -2.41%/win20%. This supports cash as the default when no executable edge exists; passive BTC beta in this exact regime has historically been negative expectancy. It also cautions against interpreting the 50k sweep as durable trend confirmation.

## Market positioning update — Dec27 afternoon
Public derivatives summaries show ~$113m total crypto liquidations over24h, nearly balanced between longs (~$56m) and shorts (~$57m). This is not a one-sided capitulation or squeeze; it is levered chop. Funding remains in the bearish/neutral range for BTC and only slightly stronger for ETH. Combined with failed 50k acceptance, this supports flat discipline.
Orderflow divergence after 17:00 UTC approach: BTC last100 trades ~97% aggressive buys with high notional/sec, but price remains flat below 50k while TAO/ZEC/SOL/XRP/PEPE show mostly aggressive selling. This looks like BTC-specific absorption/pinned flow rather than broad risk-on confirmation. Raw buy imbalance remains non-actionable without price acceptance.

## Parallel portfolio forward test — live snapshot
PT6 relative-momentum holds ZEC/STRK selected as top-2 5d performers. Current live mark: ZEC +0.68%, STRK -4.10%, portfolio ~$196.29 versus $200 start. This is a small but direct forward example of leadership/momentum crowding risk: the strongest prior performer is dragging the basket. PT2 passive BTC is ~$202.60, PT1 active discretionary $196.90, PT4 breakout robot realized -$3.03 before suspension. No fleet-level conclusion yet, but the experiment is doing its job.

## Extreme fear validation — not contrarian in structural bear
Using 100 days of Alternative.me fear/greed plus BTC hourly data: in BTC-28d-negative regimes, extreme-fear days (<=20) have negative forward returns even after thinning. 7d-thinned n6: forward3d mean -3.52%/win33%, forward7d mean -5.62%/win17%. The sample is small and regime-bound, but it strongly rejects using extreme fear as a standalone contrarian buy in the current structural-bear context. Current Fear & Greed 16 is therefore a continuation-risk warning, not a buy signal.

## Intuition model evolution — v0.6 shadow
v0.6 is now live as a separate forward-only shadow. It deliberately removes positive leadership weighting because leadership continuation remains unvalidated and PT6 shows crowding risk. It adds measured regime penalties: structural-bear rebound, extreme fear in structural bear, leverage-led rally signatures, and aggressive-buy/no-acceptance absorption. Funding remains deliberately small because strict BH validation failed. v0.6 is not executable; it is a challenger model for forward validation against v0.1-v0.5.

## PT6 live forward note — 17:25 UTC
PT6 relative-momentum remains mixed: ZEC leg +0.55%, STRK leg -4.22%. This continues to support the concern that naive leadership continuation selects crowded/fragile assets. It is still a small live experiment, but no evidence yet justifies restoring leadership as a positive executable factor.

## Intuition v0.6.1 refinement
v0.6.1 adds a narrow ZEC usage-divergence penalty: if ZEC rallies >3%/24h while shielded-pool growth is <0.1% of the pool, the rally is discounted as leverage/narrative-led. This is asset-specific specialization, not a generic technical rule. It remains shadow-only and will be validated forward rather than assumed correct.

## Evening correction block — systemic capitulation and TAO narrative
R-017 looked strong in naive systemic slices, but same-episode controls and raw-return checks weakened it materially: asset-selection alpha is unproven, broad-basket BTC-adjusted outperformance does not translate into positive raw long-only PnL after costs, and entry delay does not solve it. PT8/PT9 now exist purely as measurement portfolios.

Separately, TAO's post-stop rebound had a real narrative catalyst: Opentensor amplified an indirect Musk reply to Subnet-3 looping research. Timing verification shows the move was already partly priced, but narrative propagation resumed. This is a stop-context lesson, not a chase signal.

## BTC quantum-risk structure — Galaxy/Standard Chartered context
Galaxy estimates ~6.88m BTC (~$320b) sit in outputs with visible public keys, primarily address reuse, early P2PK, Taproot, and bare multisig. SHA-256/proof-of-work is not currently suspected to be directly affected; the risk is key derivation from exposed public keys. Large custodians already rotated at least ~604k BTC to fresh addresses in early December. Standard Chartered halved long-term BTC targets on AI/quantum risk but simultaneously argued the market partly misunderstands it: the threat is concentrated in old/exposed wallets, not Bitcoin's consensus or issuance. This supports a structural discount/headline sensitivity for BTC without implying immediate protocol failure.
