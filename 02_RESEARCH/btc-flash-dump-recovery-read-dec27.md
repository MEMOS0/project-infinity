# BTC flash-dump recovery study — Dec-27 exploratory

Method: scanned OKX 1m history for BTC candles with <=-0.6% intraminute open-to-low drop and close recovering at least 35% of the candle range. Only **2** events in the available window, one of which is today's live event. This is far too small for a tradable base rate.

The single prior comparable event did **not** produce a clean reversal:
- BTC fwd15m -0.86%, fwd1h -0.33%, fwd4h -0.77%
- SUI fwd15m -0.83%, fwd4h -1.48%
- STRK fwd15m -2.12%, fwd4h -3.36%
- TAO fwd15m -0.64%, fwd4h -0.58%

Interpretation: a leverage-flush wick is not automatically a buyable reversal. Today's decision should remain governed by pre-committed BTC acceptance and position invalidations, not by the hope that the wick must mean reversion.

## Alt-specific flash-dump check
Alt-specific >=1% one-minute flush events are too rare in the available 1m window for SUI/PEPE/TAO/ALGO (the detected event is today's live one). STRK has n8 prior events: small positive mean after 15m but negative drift by 4h (mean -0.55%, winrate 20%). Again, flush wicks are not automatically buyable reversals.
