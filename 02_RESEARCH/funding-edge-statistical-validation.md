
## 21:55 UTC direct funding-print event study — fresh edge weakened again
After reconstructing normalized funding-print history directly from OKX (551 rows,19 assets,~10 days), fresh transitions into <=-1bp/8h were compared with same-timestamp neutral prints using BTC-adjusted forward returns:

|horizon|fresh mean/median|chronic mean/median|same-time fresh-minus-neutral mean/median|
|---|---:|---:|---:|
|24h|-0.49pp / -0.67pp|-1.92pp / -1.27pp|-1.21pp / -0.72pp|
|48h|-0.34pp / -0.91pp|-1.67pp / -1.78pp|+0.21pp / -0.04pp|
|72h|-0.13pp / -1.17pp|-1.77pp / -2.15pp|+1.15pp / -0.34pp|

Interpretation: no reliable fresh-funding squeeze edge. The apparent long-horizon mean improvement is not median-supported and may be driven by a few fat-tail rebounds. Chronic extreme negative funding is clearly worse than fresh/neutral, so chronic funding is more a warning/structural-carry state than a buy signal. PT11/PT12 remain useful forward measurements, but this strengthens the prior decision not to deploy PT1 capital on funding alone.
