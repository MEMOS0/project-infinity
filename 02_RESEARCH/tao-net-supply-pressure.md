# TAO NET SUPPLY PRESSURE MODEL — 2026-12-27 05:22 UTC

The TAO burn catalyst is real, but net supply pressure remains substantial.

## measured inputs

- circulating/market supply: ~11.733M TAO; market cap ~$2.12B
- current burn: ~1,055 TAO/day (29.3% of new issuance)
- net added supply after burn: ~2,545 TAO/day
- at $180.33: net new supply is ~$459k/day or ~$168M/year
- net annual supply value / current market cap: ~7.9%
- burn value at current price: ~$69M/year, but this only offsets part of issuance

## interpretation

Burn reduces inflation materially but does not make TAO scarce in the short run. Net issuance remains high. Therefore TAO longs are primarily momentum/catalyst/positioning trades, not clean supply-deflation investments. This weakens medium-term conviction and reinforces strict invalidation.

Counterpoint: emissions may be partly locked/staked or allocated to productive subnet participants rather than immediately sold. Effective liquid sell-pressure is lower than gross net issuance, but it is not zero.

## trading consequence

Any TAO re-entry should remain small and tactical. Do not hold through invalidation merely because 'burn is bullish'; burn is only a partial offset to a still-large issuance stream. The governance-controllable nature of the burn/tax mechanism adds further uncertainty.

## Supply-accounting correction/clarification — Dec27 evening
Taoswap network-metrics `total_issuance_tao` continues rising about3,600/day even after the V508 burn. This does **not** refute the burn: runtime documentation says `SubtensorModule.TotalIssuance` does not fall in burn mode, while `Balances.TotalIssuance` does. Current independent burn trackers show roughly1,050-1,080 TAO/day burned and net existence growth around2,520-2,545/day. Therefore the prior net-supply model remains broadly correct, but future analysis must distinguish gross minted issuance from actual existence/circulating supply.

## Current burn verification and pool concentration — Dec27 ~20:50 UTC
Two independent chain-storage trackers agree closely: TaoBurn showed about11,569 TAO burned and actual existence about11,865,691 TAO at block ~9,816,661; Shizzy showed about11,528 TAO burned at block9,816,370. Recent24h burn was about1,080 TAO, roughly30% of new issuance, leaving net supply change around+2,521 TAO/day. This verifies the net-supply model using chain-storage-derived secondary trackers.

Important structure: the burn is pool-tax-driven and concentrated in the largest subnet pools. In the sampled block, SN51 and SN64 each contributed about10% of the burn, with SN4 another7%. The tax burns both sides of pools proportionally, so it reduces subnet pool depth as well as supply. At18%/yr this is economically meaningful over time, though only ~0.05% of pool reserves per day before compounding. This creates a direct linkage to v603's dormant liquidity-depth/flow-ramp mechanisms: future governance activation could matter because it offsets some liquidity damage, but it is not active now.

## Direct post-v603 chain measurement — 21:07→21:25 UTC Dec27
Direct storage rows now confirm the accounting model without relying on secondary trackers. Over an18.3-minute sample, `TotalTaoBurned` increased at ~43.0 TAO/hour (~1,033/day), while actual `Balances.TotalIssuance` increased at ~106.9 TAO/hour (~2,565/day). Implied gross issuance ~3,598/day, so burn is roughly28.7% of gross issuance. This is consistent with the earlier tracker-based estimate but now primary-chain verified. K=3000 does not itself alter total issuance; any effect on net supply must be indirect.

## Valuation-scale translation at ~$185 TAO
At actual existence ~11.866m TAO and price ~$185, market cap is roughly$2.20b. Direct measured rates imply gross issuance ~11.1%/year, burn ~3.2%/year of current existence, and net existence growth ~7.9%/year. In dollar terms at this price, burn is only ~$191k/day versus ~$475k/day of net new supply. Therefore burn is a meaningful offset but not a deflationary monetary tightness signal. Any bullish TAO thesis must rely on demand growth/emission-allocation quality exceeding persistent net issuance, not on burn alone.
