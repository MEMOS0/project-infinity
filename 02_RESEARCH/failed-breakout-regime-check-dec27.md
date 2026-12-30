# Failed-breakout regime check — exploratory validation

Owner standard: this is weak exploratory evidence, not a promoted rule.

## Method
Rolling 24h-high breakout: confirmed 1h close > prior 24h high by >0.05%, followed by next confirmed 1h close back below that level. Measure forward returns from failure candle. Window roughly latest 30d hourly OKX history. Small n; no independent holdout yet.

## Results
|asset|n|fwd4 mean/median/win|fwd24 mean/median/win|
|---|---:|---|---|
|BTC|6|-0.742% / -0.233% / 50%|-1.001% / -0.851% / 16.7%|
|ETH|5|-0.035% / +0.166% / 60%|-0.891% / -1.529% / 20%|
|SUI|10|+0.302% / +0.142% / 50%|-0.647% / -1.284% / 40%|
|ALGO|15|-0.522% / -0.550% / 40%|-1.265% / +0.410% / 53.3%|

## Interpretation
Failed breakouts look weakly bearish for BTC/ETH over 24h, but sample sizes are tiny and asset-specific dispersion large. This supports treating the current BTC acceptance failure as a risk downgrade, not as an automatic exit rule. It does not override the forward-written SUI rule: exit only if SUI confirms below ~0.572 while BTC remains below 49.75k, or if original invalidation is hit.

## Confidence
Weak. Requires broader window, more assets, and out-of-sample tracking before becoming executable.
