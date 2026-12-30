# Direct TAO subnet flow state — first snapshot, Dec-27 22:23 UTC

A new daemon now queries primary-chain storage every5m: `SubnetTAO`, `FlowNet`, `FlowUnmatured`, `SubnetTaoFlow`, and `SubnetTaoInEmission`. This is direct chain state, not Taoswap reconstruction.

First stable snapshot:
- total subnet-pool TAO across tracked subnets: ~1.842m TAO;
- aggregate signed `FlowNet`: about **-10.97k TAO**, with34 subnets positive and109 negative;
- pool-side `SubnetTaoInEmission`: ~1,329 TAO/day;
- aggregate unmatured withheld flow: ~41.9k TAO; pending covers ~26.1k TAO.

Largest positive `FlowNet`: subnet51 +17.85k, subnet53 +3.95k, subnet3 +3.23k, subnet64 +3.04k. Largest negative: subnet4 -6.92k, subnet120 -6.48k, subnet9 -3.95k, subnet12 -3.38k.

Interpretation is deliberately limited: `FlowNet` is a decaying signed flow measure since forward-only accounting began, not a complete market-cap or ownership measure. Aggregate negative flow suggests broad net outflow from many subnets since accounting began, but it is not automatically TAO-bearish/bullish. The value is forward-looking: persistent changes in this direct flow state can now be measured rather than inferred from price or secondary dashboards.
