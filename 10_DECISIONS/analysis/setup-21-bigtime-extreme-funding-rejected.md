# SETUP-21 — BIGTIME extreme-negative-funding squeeze candidate (REJECTED)

Written Dec-27 ~11:50 UTC after broad top-volume scan.

## Surface signal
- BIGTIME +37% 24h after an unexplained violent pump; OKX 4h high ~0.00994, current ~0.0056, roughly 40%+ off the high.
- Funding extremely negative: recent hourly prints about -33bp to -45bp, with earlier capped prints at -100bp.
- Perp mark initially about 2.4% below spot; cross-venue spot prices are broadly consistent but order books are extremely thin.

## Why it looked interesting
Deeply negative funding means shorts are paying longs heavily. If spot stabilizes, a short squeeze can be violent. Open interest reportedly rose while shorts were liquidated, implying new short interest.

## Measurement / rejection evidence
- BIGTIME funding is chronically negative: 941/991 recent funding rows negative; 200 rows below -10bp. Negative funding is structural for this asset, not a clean unusual contrarian signal.
- Historical conditional test on BIGTIME:
  - all negative funding, overlapping n95: fwd4h mean +0.45%, t1.35 — weak/no significance
  - extreme negative (<-20bp), overlapping n11: fwd4h mean -0.64%, win45%, t-0.78 — not bullish
  - very extreme (<-35bp), overlapping n8: mean +0.04%, t0.04 — noise
  - crude nonoverlap extreme cases: -4.09%, -0.32%, -2.47%, +1.43% — mostly negative before the current event
- Order book within ±0.5% was only hundreds of dollars; execution/exit liquidity is poor.
- No confirmed catalyst or information edge. This would be pure positioning/microstructure gambling.

## Decision
**NO TRADE.** Track post-rejection outcome. This is exactly the kind of high-funding-cost small-cap squeeze story that looks compelling narratively but fails measurement and liquidity gates.
