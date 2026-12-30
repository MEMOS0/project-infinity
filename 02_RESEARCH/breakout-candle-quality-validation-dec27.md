# Breakout candle-quality validation — exploratory, Dec-27

Question: does requiring a bullish candle closing in the upper part of its range fix breakout chasing?

Method: 20h close-breakout proxy across liquid universe; compare candles that are bullish with close-location >=0.55 versus weaker/rejection candles. Overlapping, not production validation.

Pooled results:
- good-quality breakouts n752: fwd4 mean -0.01%, fwd24 mean -0.28%, fwd24 winrate 39%
- poor-quality breakouts n246: fwd4 mean +0.19% but fwd24 mean -0.75%, fwd24 winrate 37%

Interpretation: candle quality appears to reduce damage by 24h, but it does **not** create a positive standalone breakout edge. Therefore the trigger fix is necessary for data quality but insufficient for entries. Breakout trades still need catalyst/acceptance/depth/regime confirmation and cost-adjusted targets.
