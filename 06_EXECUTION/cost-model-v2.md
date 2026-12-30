# Execution cost model v2 — Dec-27

Observed median multi-venue spreads in collected data:
- BTC ~0.02bp, ETH ~0.06bp
- SOL ~1.66bp, ZEC ~1.87bp, TAO ~2.72bp, PEPE ~2.63bp
- SUI ~3.47bp, NEAR ~4.48bp
- VVV ~6.22bp, ALGO ~8.78bp, STRK ~9.73bp

A flat 5bp slippage floor was too punitive for BTC/ETH and too generous for some thin/chaotic assets. v2 uses asset-tier minimum slippage per side plus max of half live spread and half recent typical spread:
- BTC/ETH 1bp per side
- SOL/ZEC 2bp, TAO/PEPE 2.5bp, SUI/NEAR 3bp, STRK/ALGO/VVV 5bp, default 4bp
- plus fixed 10bp taker fee per side

This remains conservative because paper positions are tiny but fast-market latency is real. Entry-cost allocation on close now uses actual recorded entry fees rather than a fixed legacy rate.

## Daily cost-budget tightening
Owner explicitly flagged ~0.35% capital cost drag over ~10 actions as a serious burden. After correcting double-counting, current cost drag is ~0.41% of equity. `exec_open` now treats **0.35% projected daily cost** as the elevated-budget threshold (previously 0.50%). Above it only exceptional net RR >=2.5 trades are allowed. This makes overtrading control executable rather than rhetorical.

## Rolling cost budgets
- Daily elevated-cost threshold: 0.35% projected cost including committed exit estimates; above it only net RR>=2.5 candidates may trade.
- Rolling-7d elevated-cost threshold: 1.0% projected cost including committed exit estimates; above it only exceptional net RR>=3.0 candidates may trade.

The 7d rule prevents daily-reset arbitrage: otherwise a system could overtrade every day while technically respecting each daily budget.
