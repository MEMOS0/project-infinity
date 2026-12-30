# SETUP-17 — SUI NEGATIVE-FUNDING + PQ IMPLEMENTATION PROBE — machine-generated 2026-12-27

## thesis
SUI combines real post-quantum implementation progress with persistent negative funding while price has been grinding upward for several hours. Unlike STRK, short-sample asset-specific funding history supports the negative-funding long hypothesis rather than contradicting it.

## evidence
- ML-DSA-65 user signatures are live on Sui mainnet since Dec-9; accounts can rotate keys without changing address.
- Slush public/default PQ wallet rollout is targeted for January 2027.
- Current/forecast funding around -0.7bp with negative premium, while price is rising.
- OKX short-sample funding study: negative-funding settlements forward24 mean about +1.94%/win67% vs positive-funding mean -0.23%/win48%.
- BTC printed acceptance above 49.75k at 09:00 UTC, improving beta regime.

## risks / alternatives
- price is still below 0.585 resistance; this is an anticipatory probe, not confirmed breakout
- Jan-3 unlock/supply overhang
- negative funding can reflect correct bearish information, not just squeeze fuel
- correlation with BTC/majors remains meaningful
- funding sample is short and overlapping

## execution
- size: $20 paper probe
- entry: market around 0.576
- invalidation: 0.565, below recent hourly higher-low structure
- T1: 0.598
- T2: 0.640
- no add unless 0.585 breakout accepts with volume/depth

## measurement value
This tests whether asset-specific negative funding + verified implementation catalyst can be traded before breakout confirmation, rather than only after acceptance.

## committee score snapshot
liquidity/execution 4/5, catalyst reality 4/5, positioning 4/5, technical confirmation 2/5, regime 4/5, supply risk 1/5, measurement value 4/5. Overall: small probe justified, not full conviction. The weak technical score is why size is only $20 and why no add is allowed before 0.585 acceptance.

## BTC-adjusted validation
After subtracting BTC forward returns, SUI negative funding still showed positive excess: all negative prints mean +0.92pp/win58%, extreme negative prints mean +2.49pp/win75%, while positive funding was negative excess. Sample is small/overlapping, but this is real asset-specific support rather than pooled funding narrative.

## unlock-date uncertainty
Aggregators disagree on exact SUI release timing: CoinGlass labels Jan-3 for ~20.47M SUI, while a source checking Sui Foundation supply feed frames releases as month-end amounts. Size is small (~0.2% supply / ~0.5% mcap) and outside the 72h probe horizon, but exact-date supply risk is not as clean as the calendar suggests.

## priced-in gate

At first measurement SUI was unpriced-or-contrarian: rel vs BTC 7d about -10.03pp with negative funding. This supports the thesis that PQ implementation is not yet priced, but does not remove unlock/technical risk.

## statistical validation correction

Validation with explicit n/window/t-stats weakened the funding evidence. Broad negative funding is not significant; only extreme negative funding remains marginal-to-useful. Therefore this position is correctly classified as a small measurement probe, not a validated standard trade. No adds may be justified by funding alone.

## thesis-loss action pre-commitment — written before trigger
If the 1h close is below 0.572 while BTC is below49.75k, exit the full probe unless depth50 is strongly positive AND price has already reclaimed0.572 by execution time. Reason: the measurement thesis requires downside absorption/contrarian strength; simultaneous SUI weakness and BTC acceptance failure means the probe is no longer testing the intended setup. Do not wait for0.565 merely because the hard stop is farther away.

## holding-period clarification
The negative-funding component is a forward-24h measurement. Under the owner mandate, residual SUI must be closed by roughly Dec-28 09:03 UTC unless t1/t2/invalidation resolves earlier or a separately written exceptional-catalyst hold is justified before the deadline.

## funding-decay review pre-commitment
If SUI funding normalizes above roughly -0.25bp per8h while price remains below t1 and there is no independent acceptance breakout, the funding component of the thesis must be considered decayed; manual exit review required rather than silent conversion into a long-term PQ hold.

## BTC-regime measurement addendum
Exploratory interaction split strongly supports the pre-written exit overlay: SUI negative-funding cases had raw mean about -2.03% when BTC forward returns were negative versus +3.61% when BTC forward returns were positive. The funding edge may represent relative strength, but the unhedged spot probe needs constructive BTC. Therefore the 0.572 + BTC49.75k thesis-loss review is not arbitrary; it is aligned with the measured regime dependence.
