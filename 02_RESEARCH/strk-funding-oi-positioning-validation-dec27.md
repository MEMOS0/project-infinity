# STRK funding/OI positioning validation — Dec-27 16:20 UTC

Question: does negative funding plus rising open interest create reliable squeeze fuel for STRK?

Data: OKX STRK-USDT-SWAP funding history n100 (STRK uses ~4h funding prints in this window), hourly candles, hourly OI. Forward windows overlap heavily; this is exploratory, not executable evidence.

## Overlapping event-study result (94 rows)
- Negative funding alone: fwd24 mean +1.78%, win57% (n75)
- Negative funding + OI up: fwd24 mean -0.98%, win40% (n42)
- Negative funding + OI down: fwd24 mean +5.30%, win79% (n33)
- Negative funding + OI up + price down: fwd24 mean +2.00%, win44% (n9)
- Within negative-funding rows, fwd24 correlation with 4h OI change was -0.27 (p0.017)

Naive interpretation would be “rising OI during negative funding is bearish, not squeeze fuel.”

## Non-overlap thinning exposes instability
Taking every sixth funding print (~24h spacing) leaves only n16:
- negative funding + OI up: n6 mean +2.57%, win67%
- negative funding + OI down: n6 mean +3.95%, win50%
- positive funding: n4 mean +2.61%, win75%

The apparent strong overlapping result largely disappears once overlap is reduced. This is a textbook measurement-reliability failure: overlapping event windows create pseudoreplication.

## Decision
Do not derive any STRK rule. Do not treat negative funding + rising OI as either bearish or bullish. For the Dec-29 vote, positioning is context only; execution requires post-event acceptance/flow and a pre-registered independent setup.
