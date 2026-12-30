# Validation checklist v1 — mandatory before promoting any pattern

1. **Exact event definition** written before analysis.
2. **Timestamp alignment audit** — confirm candle/funding timestamps and candle close vs open.
3. **Non-overlapping events** — overlapping event counts can only generate hypotheses.
4. **Cost-inclusive outcome** — use current execution cost model and realistic barrier/time exits.
5. **Reward/risk geometry** — endpoint edge is insufficient if stops/targets destroy it.
6. **Regime label** — trend, volatility, liquidity, structural multi-week state.
7. **Asset dispersion / leave-one-out** — effect cannot depend on one outlier asset.
8. **Multiple-testing correction** — BH/FDR or clear hypothesis-family penalty when slicing.
9. **Priced-in check** — measure prior move/headline timing before crediting catalyst edge.
10. **Forward shadow** — no promotion until forward non-overlapping outcomes accrue.
11. **Graveyard comparison** — check whether a similar idea already failed.
12. **Rule version registry** — exact active/inactive status must be executable, not just written.

Failure at any gate means research-only or tiny measurement probe with explicit label; never normal sizing.
