# TAO POST-EXIT MULTI-DIMENSIONAL POSTMORTEM — 2026-12-27 04:07 UTC

## outcome
TAO long closed in two pieces after entry 185.9:
- first half closed earlier at 183.46, pnl about -$0.80
- remaining half closed at 181.13 after 1m low 180.98 breached invalidation 181, pnl about -$1.43
Total TAO realized loss roughly -$2.23 before rounding. Position fully closed.

## measured excursion
From entry zone data: MFE approximately +2.7% (high 190.91); immediate stop-relevant drawdown was about -2.6%. The trade did have a real profit window.

## counterfactuals
1. Hold full position to invalidation: weighted loss worse than actual because first half exit slightly reduced damage.
2. Take half profit near 190 and stop rest at 181: approximately breakeven gross before costs. This was the best simple improvement.
3. Trailing stop after +2% move: would likely have preserved part of the move and avoided full invalidation loss.
4. Tighter initial stop near 183.5: smaller loss, but vulnerable to noise because TAO wicked repeatedly around 183-184.
5. Re-enter immediately: not justified yet. Price is still below reclaim threshold 186.9 and momentum remains weak.

## dimension scores (0-10, higher better)
- thesis quality: 6/10 — TAO burn + validator migration real, but not strongest quantum beta
- entry timing: 3/10 — bought local strength after vertical weekend move, insufficient pullback/confirmation
- entry sizing: 4/10 — $100 single position too concentrated for unproven discretionary edge
- stop logic: 7/10 — 181 invalidation was structurally reasonable and loss contained
- exit execution: 5/10 — first partial reduced damage, but no profit-taking during +2.7% MFE
- instrument selection: 4/10 — ZEC/STRK stronger expressions of same narrative
- regime fit: 4/10 — weekend breakout long contradicted Monday-fade risk
- operational execution: 3/10 initially, 8/10 after correction — guardian missed wick due sampling design, fixed to use 1m candle lows

## lessons
1. Do not let a position round-trip from +2-3% to full stop without evaluating partial profit or trailing logic.
2. Weekend/narrative momentum entries need either smaller size or faster profit-taking.
3. Stop integrity requires candle extremes, not only sampled ticker prices.
4. Asset quality within a theme matters: leader selection should be re-evaluated as data changes.
5. A real catalyst does not guarantee strongest price expression; market chooses relative winners.

## pre-committed improvements to test
- Any discretionary momentum position with >2% unrealized gain must be evaluated for partial profit or stop-to-breakeven before it can round-trip.
- Re-entry only above 186.9 with volume confirmation, or 178-180 absorption with clear higher low.


Correction 2026-12-27 04:55 UTC: extended replication invalidated the generalized Monday-fade rule; see 02_RESEARCH/weekend-monday-replication.md. Any earlier references are historical context, not active trading rules.

## interim replay distinction

TAO's 181 breakdown was not a single-wick stop-run: after the 04:12 1m wick to ~179.94, price spent roughly 40 minutes below/near the invalidation zone before recovering. Unlike STRK's one-candle wick, the TAO exit had genuine short-term acceptance below support. Current rebound makes the exit costly, but not mechanically faulty.
