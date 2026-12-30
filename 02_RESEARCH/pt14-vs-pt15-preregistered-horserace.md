# PRE-REGISTERED HORSE-RACE: PT14-v1.1 vs PT15-v1.2 (registered 2026-12-28 00:36 UTC, before either has any trades)

## Exact specs
- **PT14 v1.1**: r24<-5 AND vz>1 AND r1<-1 (conjunctive volume condition). No regime gate in code. 12h time-stop, no hard stop. $18/pos 1h-signals, $22/pos 4h-signals, max 3 concurrent.
- **PT15 v1.2**: r24<=-6 AND r1<=-2, NO volume condition, regime gate BTC28d<0 required. 12h time-stop, no hard stop. $18/pos, max 3 concurrent.

## Pre-registered hypotheses (from tonight's non-overlap sensitivity measurements)
- H1: PT15 mean net expectancy > PT14 by +0.2 to +0.5pp/trade (attenuated interaction estimate; buckets suggested more but interactions attenuate)
- H2: PT15 win rate similar or slightly higher (62-70% zone)
- H3: PT15 trades LESS often (stricter thresholds) — signal frequency roughly half of PT14's
- H4: PT14's volume condition filters out some positive-expectancy entries (volume unvalidated as edge-carrier)

## Evaluation protocol (immovable)
- First comparison after BOTH have 20+ closed trades OR 21 days elapsed, whichever later
- Metrics: net expectancy/trade, win rate, max drawdown, profit factor, tail worst-5 mean
- Multiple-testing discipline: NO spec changes to either once trading begins; any further spec idea becomes PT16+ with its own pre-registration
- If both specs produce overlapping entries, they are still independent measurements of the spec differences (same-market conditioning)
- Kill criteria unchanged per pt14-forward-evaluation-criteria.md

## Meta-purpose
This horse-race is itself the test of tonight's measurement-cascade conclusion: if sensitivity-analysis-driven spec improvements do NOT beat the canonical in forward test, the entire decomposition workflow is proven noise-chasing and the lesson is "validate forward before believing ANY backward sensitivity analysis". Either outcome teaches something fundamental.

## Frequency/timeline expectations (added 00:55): bear-regime covers ~49% of sample days; complex-wide signal-hours ~2-3/week raw across 16 assets. Expected per-spec closed-trade accumulation: PT14 roughly 2-4/week in favorable regime (max-3 cap binding in clusters), PT15 roughly half that (stricter). 20-trade threshold estimate: PT14 ~5-8 weeks, PT15 ~8-14 weeks — first real comparison realistically late-January/February. Patience is the design. If regime flips positive (BTC28d>0), accumulation pauses — acceptable, the gate is the edge protection.
