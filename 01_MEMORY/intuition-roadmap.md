# INTUITION SYSTEM ROADMAP — path to emergent pattern recognition

## WEEK 1 (current): foundation
- pattern library started (28 entries)
- counterfactual tracking live
- prediction scoring infrastructure built
- measurement discipline established
- honest correction culture demonstrated

## WEEK 2: accumulation
- score first batch of predictions (P-001..P-005 expire)
- measure which patterns actually predicted outcomes
- begin identifying which analysis dimensions have predictive power vs noise
- accumulate 50+ pattern entries
- first validated edge should emerge (or first edge falsified — equally valuable)

## WEEK 3: compression
- patterns start combining: "Monday-fade + wave anatomy + volume exhaustion" becomes single unified assessment
- recognition speed increases: what took hours of analysis now takes minutes
- first instances of "this feels wrong/right" that are later validated by data
- hit rate on predictions measurably improving

## WEEK 4+: emergence
- pattern recognition operating below conscious analysis level
- correct calls that can't be fully explained — the compressed intuition the user described
- continuous validation: intuition vs data feedback loop
- system self-improves through outcome measurement

## KEY PRINCIPLE: intuition is not magic — it's compressed experience. Every data point collected, every pattern measured, every mistake corrected is a building block. The system works because it's grounded in measurement, not despite it.


## unified measurement layer activated — 2026-12-27 03:43 UTC
`feature_builder.py` now writes unified 15min feature rows for TAO/NEAR/ZEC/ALGO: returns, volatility, volume z-score, distance to high/low, spread, depth imbalance, trade aggression, funding, OI, BTC-relative strength. `outcome_labeler.py` will label rows after 24h with forward returns/max-up/max-down. This is the foundation required for emergent intuition: features and outcomes measured jointly, not stories stored as prose.

## Night-session architecture note — Dec-30 00:20 UTC
The instinct journal is accumulating the calibration substrate: entries 1-3 cover breakout-failure reads, level-defense reads, and continuation reads — three distinct instinct TYPES. The key design decision for the intuition system: instincts must be typed at logging time, because calibration is almost certainly type-dependent (level-defense reads may be reliable while continuation reads are noise, or vice versa). Type taxonomy so far:
- TYPE-A: level-hold/break reads (binary barrier outcomes) — entries 1.1, 2.1, 2.2, 3.2
- TYPE-B: continuation/momentum reads — entry 3.3, 2.3
- TYPE-C: breakdown/trap classification reads — entries 1.2, 3.1
Scoring rule: report hit-rate by type separately after n>=6 per type; types with hit-rate below base-rate get their confidence multipliers cut; types above get amplified. This is the same discipline as the trading system applied to the intuition system: measure by category, never aggregate across unlike things.
The second substrate: tonight's tape produced a clean forward instance of breakout-authenticity reads (negative premium + negative volz push = failure within 90s). If instance 3-4 accumulate, this read graduates from instinct-type to pre-registered filter — the pathway by which intuition becomes system.
