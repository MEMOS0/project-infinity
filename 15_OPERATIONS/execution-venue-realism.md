# EXECUTION VENUE REALISM — machine-generated 2026-12-27 07:39 UTC

VVV is not listed on Binance spot; Binance offers only a USD-M perpetual and Alpha-wallet access. Since leverage/derivatives are prohibited and the mandate is spot-like trading, the realistic execution venue for VVV paper trades is OKX/Coinbase/Kraken/KuCoin spot, not Binance spot.

Current accounting uses Binance-like 0.1% taker + 0.05% slippage per side. That is a reasonable proxy for OKX spot but not evidence of exact executable cost. VVV liquidity is venue-concentrated: recent orderbook scan showed Coinbase dominating depth, KuCoin very thin, and cross-venue dispersion around 23bp. Therefore VVV execution risk is higher than majors even if headline multi-venue depth appears adequate.

Rule: asset inclusion must include venue feasibility. If a coin is unavailable on the reference spot venue, either model the best realistic spot venue explicitly or reject the trade. No implicit assumption that every OKX-priced asset is Binance-spot executable.
