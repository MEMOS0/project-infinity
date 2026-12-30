# BTC-leadership regime test — Dec-27

Question: when BTC leads alts over the prior 4h, should we prefer BTC over alt probes forward?

Method: aligned hourly OKX history, roughly 1200 timestamps. BTC-lead defined as BTC past-4h return above median alt past-4h return across available majors/alts. Forward outcome measured as median alt return minus BTC return over next 4h/24h.

|state|forward measure|n|mean|median|alt-winrate|t|
|---|---|---:|---:|---:|---:|---:|
|BTC-lead|4h median-alt minus BTC|596|-0.017pp|+0.021pp|51%|-0.45|
|BTC-lead|24h median-alt minus BTC|596|+0.084pp|+0.077pp|52%|+0.93|
|alt-lead|4h median-alt minus BTC|576|+0.001pp|-0.041pp|47%|+0.03|
|alt-lead|24h median-alt minus BTC|576|+0.055pp|-0.035pp|49%|+0.58|

Result: no meaningful forward difference. Past BTC-leadership alone does **not** justify preferring BTC over alts. Current active underperformance vs BTC cannot be explained away by a simple BTC-lead regime rule.

Confidence: moderate for refuting this simple rule over the tested window; does not test volatility/liquidity interactions.
