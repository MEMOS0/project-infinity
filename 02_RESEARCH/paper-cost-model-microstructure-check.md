# PAPER COST MODEL MICROSTRUCTURE CHECK — 2026-12-27 07:08 UTC

Open positions are small enough that the fixed 15bp/side cost assumption is conservative under normal liquidity.

Observed OKX depth snapshot:
- STRK: roughly $52k bid / $52k ask within 50bp; a $20 order is negligible.
- VVV: roughly $30k bid / $7k ask within 50bp; still far above position size but asymmetric.
- ZEC: roughly $208k bid / $101k ask within 50bp.

Conclusion: market impact for current paper position sizes is effectively zero; dominant costs are spread plus taker fee. The 15bp assumption remains appropriately conservative because spreads can widen during fast moves. However, for VVV the shallow ask side means entries/exits can become meaningfully worse in stress; size must remain small.

Methodology upgrade linked to this check: 50bp/100bp depth collection has been added because 10bp alone understated actionable liquidity for multi-hour holds.
