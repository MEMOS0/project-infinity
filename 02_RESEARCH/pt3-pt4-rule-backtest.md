# PT3/PT4 RULE BACKTEST — 2026-12-27 04:40 UTC

Method: last ~300 confirmed 4h candles per asset across TAO/ZEC/NEAR/SUI/ALGO/SOL/STRK/VVV/CC. Event-study approximation, overlapping events included, so not production-grade but useful directional evidence.

## mean-reversion rule proxy: 24h return <= -4%
Across 545 events: forward 24h mean +1.83%, winrate 59%; forward 48h mean +2.54%.
Notable dispersion: STRK +4.55%/24h, VVV +3.73%, CC +3.43%; SOL nearly flat. TAO +1.03% with 65% winrate.

## breakout rule proxy: 4h close >= +3%, volume >=1.5x, 24h already <+5%
Across 45 events: next4h mean -0.39%, 12h +0.17%, 24h **-1.93%**, 24h winrate only **31%**. Negative across TAO/NEAR/SUI/SOL/CC and mixed elsewhere.

## interpretation
The current PT4 breakout robot is likely negative expectancy in this universe/regime. Momentum spikes tend to mean-revert rather than continue after 24h. PT3 mean-reversion has better evidence but overlapping samples inflate confidence.

## decision consequence
PT4 should be suspended/redesigned rather than treated as a valid strategy. Future breakout entries require additional confirmation (multi-venue depth, catalyst reality, acceptance/hold) rather than candle+volume alone.


## exact-rule simulation and PT3v2 redesign — 2026-12-27 04:43 UTC
Exact original PT3 simulation (+3/-3/48h, 30bp roundtrip cost) was negative: net mean -0.66%, winrate 44%, median -3.3% across 545 overlapping events. Tight stops were the main destroyer.

Grid/condition exploration:
- raw 48h mean-reversion after <=-4% was positive (+2.24% net), so the edge exists but tight barriers destroy it
- crashes <=-8% had stronger raw reversion (+4.04% net, 66% winrate)
- crash <=-8% with symmetric +/-8% barriers produced net mean +1.51%, winrate 63% despite conservative same-candle stop-first ambiguity
- smaller stops remained negative even in crash subset

Action: PT3 redesigned to v2 — only <=-8% 24h crash entries, $25 size, +/-8% or 48h exits. PT4 remains suspended. This is a forward experiment, not validated proof, because events overlap and sample is small.
