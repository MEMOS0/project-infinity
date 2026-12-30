# Broad impulse lead/lag catch-up validation — exploratory Dec27

Question: when BTC has a broad risk-on impulse hour, should we buy laggards expecting catch-up?

Universe: ETH/SOL/TAO/ZEC/NEAR/SUI/VVV/XRP/DOGE/ADA vs BTC, ~125d hourly candles. Trigger: BTC 1h return >=+0.8%.

Naive overlapping/12h-deduped results looked promising for laggards: laggards (<-0.5pp relative in impulse hour) had fwd24 BTC-adjusted mean +1.11pp/t2.37. But this was pseudoreplicated because both BTC episodes and assets overlap.

72h-thinned validation weakens it substantially:
- laggards n28: fwd4 excess +0.24pp/t0.68; fwd24 excess +0.61pp/t0.71; win53.6%.
- leaders n116: fwd4 excess +0.44pp/t2.14; fwd24 excess only +0.14pp/t0.46.
- episode-level lag-minus-lead n7: mean +0.03pp, median +0.59pp, positive4/7.

Interpretation: leaders often keep short-term strength for a few hours, but there is no reliable 24h laggard catch-up edge after thinning. Therefore TAO's initial underperformance in the current impulse is not a valid standalone catch-up long. This is another example of naive cross-sectional evidence collapsing after pseudoreplication controls.
