# Post-exit drift analysis — PT1 legacy exits measured 02:50 UTC Dec-30

Owner instruction (durable): track losers AND winners after exit — what would have happened.

## Method
All 10 close events in PT1 ledger, current OKX price vs exit price, 62-76h after exit.

## Results (sorted by age)

| sym | age h | exit px | now | drift % | realized pnl |
|---|---|---|---|---|---|
| ETH | 62.4 | 1592.83 | 1546.64 | -2.90 | -0.080 |
| SUI | 63.5 | 0.57 | 0.55 | -3.71 | -0.185 |
| PEPE | 63.5 | — | — | +0.15 | -0.096 |
| VVV | 66.3 | 32.64 | 36.50 | **+11.83** | -0.052 |
| STRK | 69.5 | 0.06 | 0.06 | -1.86 | -0.008 |
| ZEC | 70.1 | 811.00 | 876.64 | **+8.09** | -0.011 |
| STRK(2) | 70.2 | — | — | -4.54 | +0.273 |
| NEAR | 72.1 | 2.23 | 2.31 | **+3.82** | -0.703 |
| TAO | 73.5 | 181.13 | 179.31 | -1.00 | -1.429 |
| TAO(2) | 75.8 | 183.46 | 179.31 | -2.26 | -0.804 |

Mean drift +0.76%, median **-1.43%**. 4/10 drifted up.

## The finding

Median exit was GOOD (positions bled further -1.43% after exit). But the mean is inverted by three outliers — and all three are the SAME THEME: **VVV +11.8%, ZEC +8.1%, NEAR +3.8% — all quantum-complex**. The system exited quantum coins 24-48h before the quantum rotation exploded (DeepMind safeguard news + Coinbase deadline + STRK vote). 

Non-quantum exits (ETH, SUI, TAO, STRK at the time) were protective — those coins kept bleeding.

## Lesson (hypothesis-level, n=1 thematic episode)

Exit quality is not uniform across positions — it is THEME-conditional. Price-action-only exit logic is blind to catalyst pipelines. The three biggest upside-misses share one property: a live, dated, public catalyst pipeline existed at exit time (PQ implementation deadlines, votes, DeepMind/cryptanalysis news flow). 

Forward rule candidate — CATALYST-Pipeline Exit-Veto: do not exit (or exit half-size) a thematic position within the window of a dated upcoming catalyst for its theme, UNLESS the position violates its own invalidation. Must be forward-tested, not adopted backward. Rebuild cadence: re-run this drift analysis weekly — post-exit drift by theme is now a standing measurement.
