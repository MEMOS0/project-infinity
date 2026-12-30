# EXECUTION MICROSTRUCTURE — measured 02:55 UTC

Top-of-book and visible depth probe, OKX spot, top 50 levels. Depth is lower-bound visible liquidity, not full book.

| asset | spread bp | visible bid depth ≤10bp | visible ask depth ≤10bp |
|---|---:|---:|---:|
| BTC | 0.0 | $171k+ | $205k+ |
| ETH | 0.1 | $798k+ | $477k+ |
| TAO | 2.7 | $5.0k | $3.4k |
| ZEC | 1.0 | $34k | $33k |
| NEAR | 4.5 | $12k | $20k |
| SUI | 1.8 | $9k | $7k |
| ALGO | 5.6 | $0.6k | $0.5k |
| SOL | 1.7 | $277k+ | $153k+ |

## implication for $50-$100 paper orders
Market impact beyond half-spread is negligible because order size is small versus visible depth. Effective slippage is approximately half-spread plus latency noise:

- TAO half-spread ~1.35bp
- ZEC ~0.5bp
- NEAR ~2.25bp
- ALGO ~2.8bp
- BTC/ETH effectively <0.1bp

The standing 5bp slippage assumption is therefore conservative for current small order sizes. Total per-side cost model remains 15bp (10bp fee + 5bp slippage), which slightly penalizes strategies and is acceptable for research conservatism. For larger future orders, dynamic depth-aware slippage becomes mandatory.

## collector upgrade
`tools/collector.py` now records bid, ask, and spread_bp every 5 minutes. This creates a time series for regime-dependent execution-cost learning rather than assuming one fixed spread forever.

## operational incident fixed
Three duplicate collector processes were running, causing overlapping writes (median tick spacing ~31s rather than 300s). Killed duplicates and restarted a singleton-protected collector using `collector.lock`; second-instance launch test exits cleanly. This preserves API budget and keeps the time series interpretable.
