# BROAD CRASH MEAN-REVERSION VALIDATION — 2026-12-27 05:35 UTC

Broadened the crash study beyond the specialized universe to 35 currently liquid OKX USDT assets. 4h candles, overlapping events, n=1,151 crash observations. Results are directional, not production-grade, because events overlap and asset mix changes across time.

## pooled results

| 24h crash threshold | horizon | n | mean forward return | winrate | median |
|---|---|---:|---:|---:|---:|
| <=-8% | 24h | 1151 | +0.52% | 54% | +0.60% |
| <=-8% | 48h | 1151 | +0.29% | 52% | +0.51% |
| <=-10% | 24h | 657 | +1.07% | 56% | +0.94% |
| <=-10% | 48h | 657 | +1.06% | 54% | +1.36% |
| <=-15% | 24h | 191 | +3.19% | 66% | +2.78% |
| <=-15% | 48h | 191 | +4.33% | 66% | +5.59% |

## asset-specific dispersion is decisive

Positive crash-reversion assets include ZEC (+4.40%/24h, 67%), TAO (+2.98%, 83%), ETH (+3.37%, 82%), DOGE (+3.53%, 79%), SUI (+2.74%, 76%), NEAR (+1.15%, 62%).

Negative or weak crash-reversion assets include STRN (-5.42%, 21%), CORE (-3.24%, 28%), CHIP (-1.92%, 43%), XDP (-0.80%, 40%), BIGTIME (-0.58%, 40%), PONS (+0.16%, 49%), MOVE (+0.49%, 52%).

## live candidate consequence

Current broad scanner candidates MOVE/XDP/PONS are exactly weak-or-negative historical crash-reversion assets. Therefore no discretionary mean-reversion entry despite large 24h drops:

- MOVE: no clear news but high spread (~19bp), sell-heavy tape, weak historical crash reversion
- XDP: manipulated spike/retrace behavior, weak historical crash reversion
- PONS: fundamental negative catalyst (platform fee collapse/buyback uncertainty), weak historical crash reversion

## operating rule upgrade

Crash scanning is useful, but only as a candidate generator. Entry requires asset-specific crash-reversion evidence plus liquidity/catalyst review. Severity matters: <=-15% crashes have much better pooled expectancy than <=-8%, but asset selection remains decisive.
