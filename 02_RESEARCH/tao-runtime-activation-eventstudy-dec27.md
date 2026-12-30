# TAO exact runtime-activation event study — Dec27 21:00 UTC

## Data quality upgrade
Used exact onchain activation blocks/times from the Bittensor.ai runtime upgrade history rather than GitHub release timestamps. Examples: v508 activated Dec16 20:41 UTC, v601 Dec21 22:12 UTC, v602 Dec22 22:23 UTC, v603 Dec27 20:00 UTC. This avoids the release/publication timing error.

## Naive exact-activation result
Across v498-v602 plus immature v603 rows, TAO/BTC excess returns after activation were superficially positive:
- post1h mean -0.16pp
- post4h mean -0.24pp
- post24h mean +2.22pp, 9/12 positive
- post72h mean +2.94pp, 8/12 positive

But events overlap heavily and occurred during a strong TAO/narrative period.

## Proper thinning/time control
72h-thinned exact-activation events excluding the immature current v603 case leave only about5 mature independent-ish events. Their post24 mean is roughly +1.1pp and post72 mean roughly +2.3pp. A 72h-thinned time baseline over the same broad period was about +0.5pp at24h and **+2.3pp at72h**. In other words, the apparent activation effect is fully explained by period drift.

## Conclusion
There is **no validated TAO outperformance edge after runtime activations** once exact activation timing, overlap, and time baseline are controlled. Runtime upgrades may matter fundamentally, but the market does not reliably reward them as standalone short-term trading catalysts. This strengthens the decision not to buy v603 merely because it activated. It also slightly weakens the strong version of P-027: underperformance is plausible but not a proven statistical rule; the forward prediction remains a live calibration test.
