# VENUE REPRESENTATIVENESS AUDIT — 2026-12-27 03:45 UTC

## volume share measurement (CoinGecko converted 24h volume)
- TAO: OKX roughly 4.5-5.4% of tracked volume; Binance/KuCoin/Coinbase dominate
- NEAR: OKX roughly 3.4-3.9%
- ZEC: OKX roughly 5.6-6.4%
- ALGO: OKX roughly 1.4-1.7%; overall liquidity much thinner and venue concentration unusual

## consequence
Existing single-venue orderflow readings are not market-wide orderflow. They are OKX-local microstructure. This materially weakens naive interpretations of buy/sell aggression and visible depth.

## first multi-venue comparison
TAO near the 181 support:
- OKX: bid10 about $6.46k vs ask10 $3.53k — locally bid-heavy
- Coinbase: bid10 about $5.37k vs ask10 $6.53k — locally ask-heavy
- KuCoin: bid10 about $6.72k vs ask10 $5.57k — mildly bid-heavy
Interpretation: the apparent OKX bid support was NOT uniform across venues. P-010/orderflow hypothesis must use cross-venue agreement, not one venue.

ALGO:
- KuCoin spread ~18.7bp, Coinbase ~9.3bp, OKX ~4.7bp
- cross-venue mid dispersion ~18bp
- visible depth within 10bp often only hundreds/thousands of dollars
Interpretation: ALGO liquidity risk is high; small size only is correct.

## automation
`tools/multi_flow_collector.py` now records OKX+Coinbase+KuCoin spread/depth/mid dispersion every 15min.

## new rule
Orderflow signals are valid only when at least two major accessible venues agree on imbalance/aggression. Single-venue depth is noise/spoof risk.
