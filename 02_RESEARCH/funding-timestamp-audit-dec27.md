# Funding timestamp alignment audit — Dec 27

Concern: prior funding validation used the close of the candle one hour before `fundingTime`, which could have been lookahead bias if it included pre-funding information.

Audit result: this is **not** a material lookahead error for OKX hourly candles. The previous-hour close is approximately the executable price at the funding timestamp/open of the funding-hour candle. A corrected validation using the open of the funding timestamp candle produced essentially the same results.

Corrected/open-at-event results of note:
- SUI funding <-1bp: n6, raw24 mean +3.27%, median +3.53%, excess-vs-BTC mean +3.28%, winrate 100%. Tiny sample, overlapping/clustered; hypothesis only.
- PEPE funding <-1bp: n43, raw24 mean +1.76%, median +0.32%; excess-vs-BTC mean +2.40%, median +1.17%, winrate 69.8%. Directionally meaningful but still overlapping and multiple-testing constrained.
- TAO funding <-1bp: n15, raw24 mean +2.61%, median +2.05%, winrate 80%; excess mean weaker (+0.64%), meaning part is beta/regime.
- ALGO funding <-1bp remains negative (raw24 mean -1.08%); broad ALGO funding hypothesis stays in graveyard.
- NEAR funding <-1bp remains negative (raw24 mean -1.06%); no funding-only re-entry.
- VVV negative funding positive but small n and uptrend-confounded.

Discipline: even when t-stats look large, events overlap heavily within the same market regimes. Strict multiple-testing and forward non-overlapping evidence remain mandatory. This audit increases confidence in measurement alignment, not in promotion of the edge.
