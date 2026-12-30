# Liquidity/cost universe snapshot — Dec-27

Approximate medians from the last ~hour of multi-venue feature rows:

|asset|median spread bp|median depth50 total|depth50 imbalance median|execution interpretation|
|---|---:|---:|---:|---|
|BTC|0.02|$3.33M|+0.09|excellent|
|ETH|0.06|$4.95M|-0.03|excellent|
|SOL|1.66|$5.79M|-0.01|very good|
|SUI|3.47|$1.05M|+0.19|acceptable for small probes|
|TAO|2.75|$0.47M|+0.31|acceptable but thinner|
|ZEC|2.09|$1.30M|+0.11|acceptable|
|NEAR|4.47|$1.16M|+0.09|acceptable but spread cost real|
|VVV|6.30|$0.22M|+0.24|thin; use small size only|
|ALGO|9.16|$0.18M|+0.14|thin/spread costly; probes only|
|STRK|10.43|$0.18M|+0.27|thin/spread costly; probes only|
|CC|41.17|$0.12M|+0.18|nearly untradable for this system|

## Consequences
1. ALGO/STRK may look attractive technically but execution cost and exit liquidity are structurally worse than majors.
2. Small $10-15 probes are appropriate partly because market impact is negligible, but the percentage cost still matters.
3. A live tight spread is not enough if typical spread is wide; exit may occur into worse liquidity.
4. CC should not be considered executable under the current cost discipline.
