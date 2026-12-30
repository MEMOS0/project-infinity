# PT4 BREAKOUT ROBOT — rules fix needed (05:35 UTC)

## BUG: double-entry at 186.09 and 186.49 — positions opened minutes apart without dedup check
## FLAW: entered during wave-4 impulse — bought near local top. Classic momentum-chase.

## RULE FIXES NEEDED:
1. Deduplication: no second entry in same asset within 24h of first entry
2. Wave-anatomy filter: no breakout entries if asset already +5% in 24h (chase-filter)
3. Volume confirmation: breakout requires volume >1.5x average — entries without volume are fake breakouts
4. Time-based stop: if no follow-through within 12h, exit (momentum trades that don't continue are wrong)

## STATUS: rules fix documented but not implemented — robot is experimental, not production. Fix when time permits. Current underwater positions will be evaluated at Monday close.

## IMPLEMENTED 02:55 UTC — tools/portfolios.py v2
- dedup now includes open AND closed entries within trailing 24h
- chase filter blocks entries when asset already +5%/24h
- momentum uses last CLOSED 4h candle body (close/open), not malformed mixed-candle formula
- volume threshold 1.5x average of prior closed 4h candles
- 12h no-follow-through exit applies only to new `rules_version=pt4-v2` entries; legacy positions still exit under original 24h rule
- experimental portfolios now use Binance-realistic per-side execution cost 0.15% (0.1% fee + 0.05% slippage)
Smoke test passed: py_compile + live run; no unintended entries/exits.
