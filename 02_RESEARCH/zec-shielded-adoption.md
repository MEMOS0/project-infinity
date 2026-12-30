# ZEC SHIELDED-SUPPLY ADOPTION — 2026-12-27 03:34 UTC

## measured facts
- 4.914M ZEC shielded, 28.7% of supply (block ~3,719,559).
- Ironwood dominates: 4.430M ZEC, ~25.9% of total supply. Sapling 241k, Orchard 230k, Sprout 12k.
- Last 24h net shielded inflow: about +5,061 ZEC (~$4.1M at $804).
- 30d change reported by independent trackers: about +30.5k ZEC (+0.6% shielded share), while 7d change roughly flat/slightly negative.
- Two years ago shielded share was about 11.7%; now 28.7%.

## interpretation dimensions
1. Structural adoption is real: shielded share more than doubled in two years and Ironwood migration has been rapid.
2. Current marginal flow is positive but not explosive: +5k/day is meaningful for a low-float privacy asset, but 7d change is flat, so this is not yet a runaway adoption spike.
3. XMR→ZEC rotation hypothesis gains a measurable denominator: if delisting-driven migration is real, Ironwood net inflows should remain persistently positive into/after the Dec-31 KuCoin deadline.
4. This is a slow-moving fundamental confirmation signal, not an intraday entry trigger.
5. Risk: pool balance rises can reflect dormant migration rather than active usage; need transaction count/fully-shielded share later for quality-of-use validation.

## automation
`tools/zec_shielded_collector.py` now samples AtlasZEC every 6h into `03_MARKET_INTELLIGENCE/timeseries/zec-shielded.jsonl`.

## decision consequence
This strengthens the ZEC medium-term thesis but does not override the entry discipline. For SETUP-2/3, onchain confirmation is a positive filter: prefer entries when 24h shielded inflow remains positive and ideally >3k ZEC/day for multiple snapshots.
