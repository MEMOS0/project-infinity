# SETUP-22 — PEPE negative-funding high-liquidity probe

Written before entry, Dec-27 ~11:55 UTC.

## Hypothesis
PEPE has an asset-specific negative-funding contrarian edge, and unlike BIGTIME it is liquid enough to test that edge without microcap execution noise.

## Measurement
- Negative funding overlapping excess vs BTC: n66 mean +1.25pp, t2.20.
- Extreme negative (<-0.5bp) overlapping excess vs BTC: n51 mean +1.78pp, win62.7%, t2.65.
- Daily nonoverlap extreme negative: n18 mean +1.879pp, win55.6%, t1.58.
- Strict interpretation: promising but not proven; overlapping samples inflate significance and the broader funding family fails strict BH correction. Therefore probe size only.
- Current funding about -3.9bp per 8h, clearly in extreme-negative bucket.

## Why PEPE rather than BIGTIME
- PEPE top-of-book spread about1bp and depth within ±0.5% about $332k on OKX at analysis time.
- BIGTIME books were only hundreds of dollars within ±0.5%, and negative funding was chronic/structural rather than unusual.
- PEPE negative funding is not being treated as universally bullish; this is an asset-specific forward measurement probe.

## Market state
- PEPE down about2.4% over24h and now below the 08:00 funding-reference close, so the negative-funding edge has not already been realized.
- Price has been basing around 3.75-3.80e-6 after decline.
- Correlation warning: 1h returns correlate moderately with BTC/SUI (~0.58-0.59), so this is not independent beta. Size must stay small.

## Exact entry conditions
Open only while all are true:
1. executable price <=3.81e-6,
2. depth50 positive,
3. spread <3bp,
4. BTC above49.75k,
5. funding remains in extreme-negative bucket.

## Trade
- size: **$12 probe only**
- invalidation: **3.70e-6** (below recent shelf low; ~2.9x 1h ATR away)
- t1: **3.98e-6** partial/profit zone
- t2: **4.20e-6**
- At entry ~3.798e-6: t1 net RR ~1.5, t2 net RR ~3.5 after ~0.30% roundtrip cost.

## Cancellation
Cancel if BTC loses49.75k acceptance, spread/depth deteriorates, or price runs above3.81e-6 before execution.

## Post-entry methodological addendum
After entry, threshold refinement showed current funding (~-3.8bp) belongs to a more meaningful <-3bp bucket than the broad <-0.5bp bucket. Exploratory historical results for <-3bp were strong but post hoc and tiny in the nonoverlap subset. This does **not** increase confidence retroactively; it makes the live position a forward test of that exact bucket.

## holding-period correction
The statistical edge being tested is explicitly forward-24h, and the owner mandate says normal holds should not exceed24h. Therefore any residual PEPE position must be closed by Dec-28 ~11:37 UTC unless t1/t2/invalidation resolved earlier. The 72h barrier prediction measures the thesis path, not permission to hold the probe for72h.

## funding-decay exit pre-commitment
The edge depends on funding staying meaningfully negative. At the next 16:00 UTC funding print or earlier forecast update, if PEPE funding normalizes above roughly -1bp per8h while price is still below t1, the position must be manually reviewed for exit. Do not silently convert a funding probe into a generic momentum hold. If funding remains below -2bp per8h, the positioning thesis is still active even if price is choppy.

## BTC-down regime measurement / acceptance-failure rule
Additional exploratory split after entry: in historical deep-negative-funding cases where BTC forward return was negative, PEPE raw forward mean was slightly negative (about -0.7% for <-3bp bucket, n11 overlapping) despite positive excess vs BTC. Thus the funding edge is partly relative-strength, not guaranteed raw long profit in BTC-down regimes.

However the BTC-down subset is small and statistically weak. Therefore BTC losing49.75k does **not** automatically invalidate the probe. Pre-commitment: if BTC prints a confirmed 1h close below49.75k, manually review PEPE at that close; exit only if PEPE is also below entry or its depth/liquidity has deteriorated. If PEPE remains above entry with strong spot bid/negative funding, the probe may continue to hard invalidation/time stop. No discretionary panic exit before the confirmed close.
