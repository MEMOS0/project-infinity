# BTC–alt divergence in structural-bear rebounds — exploratory validation

A quick 147-day hourly validation was deliberately thinned to approximately non-overlapping 24h rows after fixing a milliseconds/seconds thinning bug. In BTC-28d-negative regimes:

|state at measurement|thin n|fwd24 BTC mean/median|fwd24 altEW mean/median|interpretation|
|---|---:|---:|---:|---|
|BTC 24h outperforms equal-weight alts by >2pp|13|+0.12% / +0.10%|+0.71% / +1.43%|possible alt catch-up after risk-off divergence|
|BTC underperforms alts by >2pp|13|-1.42% / -1.41%|-1.96% / -2.54%|possible late risk-on exhaustion/continuation bear|
|low divergence|57|-0.30% / +0.33%|-0.07% / +0.55%|mixed/no clear signal|

Current 21:00 UTC state: BTC24 +0.89%, altEW -0.41%, divergence +1.30pp, BTC28d -16.5%. Not extreme enough for the >2pp shadow trigger.

Status: exploratory only, n13 per tail and asset-list survivorship/availability caveats. No execution. If divergence exceeds2pp while BTC28d remains negative, open a shadow measurement of altEW catch-up; do not infer immediate long edge yet.

## Sunday-eve to Monday-Asia timing null result (23:00 UTC)
26 Sunday cases (125d): weak Sunday evenings (<-0.5%, n6) → Monday Asia mean +0.53/median -0.31/3-of-6 positive; strong evenings (n4) → -0.29 mean. No reliable time-based edge. Conclusion: Asia sessions must be read from live structure, not calendar patterns. Null results like this protect against astrology-style rules.
