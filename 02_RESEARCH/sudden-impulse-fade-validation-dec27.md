# Sudden one-minute impulse validation — exploratory Dec27

Method: scanned ~200h of OKX 1m candles for one-minute returns >=0.45% with volume z>=4, deduped within30m. Tiny sample, hypothesis-grade only.

Results:
- BTC n4: fwd15m mean -0.207%/median -0.263%/win25%; fwd1h mean -0.070%/win25%; fwd4h mean -0.646%/win25%.
- ETH n6: fwd15m mean -0.155%/median -0.309%/win16.7%; fwd1h mean -0.031%/win33%; fwd4h mean +0.501% but median -0.234%/win50%.

Interpretation: sudden vertical impulses are usually poor chase entries in the first15-60m. Occasional continuation cases exist, so this is not a fade rule, but it strongly supports waiting for retest/acceptance instead of market-ordering the spike. This directly supports the current BTC/ETH no-chase rejection.

## Live impulse context — 18:05 UTC
During the broad impulse, Coinbase BTC traded at roughly an8bp discount to OKX rather than a premium. That means US spot is not visibly leading the move; the impulse is more consistent with offshore/perp short-covering or thin-liquidity beta than confirmed fund demand. This further weakens chase quality.

## Live impulse orderflow quality — 18:07 UTC
Post-impulse orderflow is weak/mixed rather than confirmation-quality: Coinbase still discounts OKX by ~8bp, visible BTC books show much larger ask than bid depth, NEAR aggressive flow is overwhelmingly sell-side despite price strength, and ZEC aggressive flow is also sell-dominant after the initial squeeze. TAO has high buy-share but tiny notional and price is not responding, so it is not meaningful confirmation. This is not a high-quality accepted breakout yet.

## Coinbase premium microstructure — first-pass
Multi-venue data show BTC Coinbase-vs-OKX premium has been persistently negative all afternoon (mean about -6.9bp). During the impulse it did not improve; it worsened from roughly -6/-7bp to about -8.2bp. In a tiny same-day sample, discount observations were not automatically bearish (fwd15 mean +0.056%), so do not use premium sign as a standalone short signal. The actionable point is narrower: the impulse lacked improving US-spot confirmation, so it fails the high-quality breakout confirmation checklist.

## Post-impulse derivatives confirmation — 18:08 UTC snapshot
OI fell while price rose in BTC (-0.17%/1h), ETH (-1.54%/1h), and ZEC (-1.32%/1h), consistent with short-covering rather than new leveraged long sponsorship. BTC 24h volume z was deeply negative (-1.79), so the minute-level impulse did not represent broad participation. NEAR is different: OI rose +2.47% while aggressive flow remained heavily sell-side, suggesting shorts may be adding into strength rather than a clean squeeze. Overall confirmation quality remains poor.

## Correction/nuance on Coinbase discount
News reports say the Coinbase Bitcoin Premium Index has been negative for95 consecutive days and is around -0.08% (-8bp). Therefore the current discount is a structural regime feature, not fresh evidence by itself. The correct use is relative change: a high-quality breakout should still show the discount compressing or flipping. It did not. But the raw negative sign alone must not be treated as a bearish signal.

## Event-context inspection
The historical impulses cluster into two types. Weekend/holiday impulses (Sun Dec20, Fri Dec25) faded over15m-4h. A Tuesday Dec22 cluster had mixed behavior: early impulses faded, but later evening impulses around19:53-20:28 continued strongly (+2-4% over1-4h). This supports a threshold/cascade interpretation: most vertical impulses are poor chase entries, but if a liquidation/acceptance threshold breaks, continuation can be large. That is why SETUP-28 is conditional on 50,625 acceptance plus spot/depth confirmation rather than simple momentum chasing.

## Blockmetric liquidation map — Dec27 10:30 UTC reference
At BTC $49,815, Blockmetric data cited by NewsBTC/PrimeXBT showed:
- $38m shorts at risk on a2% rise versus about$16m longs on a2% fall;
- only $5m shorts within the first1% above price;
- the dominant nearby cluster was $25m shorts at $50,625;
- deeper downside was more dangerous in aggregate: $92m longs at risk 2-5% below versus $44m shorts in the equivalent band above.

Interpretation: the first move toward50k may have liquidated only the small near cluster. The larger acceleration fuel is50,625, but downside reversal also has substantial long-liquidation fuel. This is a binary squeeze map, not a directional edge. It reinforces conditional rather than anticipatory execution.

## Live 15m forward outcome — 17:58 impulse
The first live forward labels are in: BTC -0.26%, ETH -0.38%, SOL -0.08%, XRP -0.06%, DOGE -0.18%, ADA +0.08% 15m after the impulse close. Buying the vertical impulse candle would therefore have been immediately negative in most majors, despite prices remaining elevated. The earlier preemptive privacy impulse behaved differently: ZEC +0.27%, NEAR +1.53%, suggesting narrative/rotation leadership can persist even when broad beta impulses fade. Still small-n; continue forward scoring.

## Two-stage impulse decomposition — Dec27 17:48 vs17:58 UTC
Minute-candle review shows two distinct stages. At17:48, ZEC +1.21%, SOL +0.30%, NEAR +0.45%, XRP +0.26%, and VVV +0.34% moved while BTC did not. At17:58, BTC +0.66%, ETH +0.89%, SOL +0.79%, ZEC +1.42%, NEAR +0.72%, SUI +0.59%, VVV +1.02%, XRP +0.52%, DOGE +0.78%, ADA +0.63% moved together. TAO did not produce a qualifying impulse in either minute, but later drifted upward. Interpretation: the first stage was alt/privacy-led, the second was a broad BTC/ETH impulse, and TAO's later strength was slower narrative/positioning continuation rather than vertical impulse participation. These are different phenomena and must not be merged into one “breakout” bucket.

## First live forward labels — 17:58 broad impulse
At +1h, the broad 17:58 impulse participants were mostly negative from impulse-close entries: BTC -0.296%, ETH -0.491%, SOL -0.131%, XRP -0.371%, DOGE -0.426%, ADA -0.472%. This matches the tiny backtest expectation that first-hour chasing is poor. In contrast, the earlier 17:48 alt-led stage showed NEAR +0.721% and ZEC +0.008% at +1h. Interpretation: broad vertical impulses are poor chase entries, while selective pre-impulse leadership can behave differently; they must remain separate hypotheses. 4h labels still pending.

## Post-impulse leadership decomposition — live preliminary, not matured
As of ~19:45 UTC, returns since the 17:58 broad-impulse close were approximately: BTC -0.14%, ETH -0.27%, XRP -0.10%, DOGE -0.16%, ADA -0.24%, ZEC -0.55%, while TAO +1.55%, NEAR +0.49%, SOL +0.21%. This strengthens the two-stage distinction: broad beta chase entries faded, but selective narrative/usage leaders continued. It does **not** yet justify entries because TAO has thin depth/positive funding and NEAR has not yet met the pre-specified acceptance criteria. Forward labels will decide whether this pattern deserves promotion.

## Coinbase-premium context — 19:30 UTC
BTC's Coinbase-vs-OKX premium stayed persistently negative through the post-impulse rise: mean ~-7.1bp in both the18:00 and19:00 hours, with no compression/flip. Given the premium has reportedly been negative for many weeks, the negative sign alone is not a bearish signal. But the absence of compression while price rose means the move is still not confirmed as US spot-led acceptance.

## Volume-profile measurement correction — 19:40 UTC
The first hourly-candle volume profile was too coarse. Exact 1-minute 72h profile shows high-volume nodes at186 (~$1.17m quote),187 (~$0.82m), and188 (~$0.73m), with reduced but nonzero volume at189 (~$0.19m) and190 (~$0.12m). Thus188 is still inside the value area, not open air. P-026 remains a measurement of the weaker188 trigger, but SETUP-31 execution was tightened pre-close to require confirmed acceptance at189+ rather than curve-fitting after the outcome.
