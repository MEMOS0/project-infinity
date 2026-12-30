# PT14 forward-evaluation criteria (pre-committed, immovable)

## Decision points
- After 20 closed trades OR 14 days (whichever first): first evaluation
- After 40 closed trades OR 28 days: graduation decision

## Graduation gate (PT1 capital allocation)
- Net expectancy after costs > 0 (mean per-trade pnl positive)
- Win rate within 15pp of NON-OVERLAP validation expectation (61% → accept >=46%); mean expectancy reference +0.83% not the inflated overlapping figure
- No single-trade loss worse than -12% of position (tail control sanity)
- Max concurrent drawdown of PT14 equity < 8%

## Kill criteria (stop shadow, re-examine)
- Net expectancy negative after 20+ trades AND win rate < 50%
- OR regime shift: BTC 28d turns positive — in that case PAUSE (not kill) since factor is regime-gated; resume when bear regime returns
- OR discovery of measurement artifact in validation (e.g. cache corruption, survivor bias)

## What counts as confirmation vs luck
- 20 trades at true edge +1.8%/69%: noise dominates small samples — a losing first-20 does NOT falsify (variance high); only systematic deviation + regime check is evidence. Conversely a winning first-20 does NOT confirm at full size — graduation is to SMALL size (half-unit), scaling only after 40+.
- Multiple-testing discipline: PT14 is ONE hypothesis — no silent tweaking of parameters mid-run. Any parameter change restarts the sample counter and is logged as versioned change (R-REV-v1.2 etc).

## Comparison benchmarks
- Same-period BTC buy-hold return
- Same-period broad alt basket (the PT9-style control)
- PT14 trades vs simultaneous rejected-opportunity outcomes (are entries better than the coin-flip alternative entries?)
