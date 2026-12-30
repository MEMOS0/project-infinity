# 1-minute MFE/MAE reconstruction — Dec-27

Method: reconstructed excursion geometry from OKX 1m candles between actual open and close timestamps. This is more accurate than daemon-seeded partial tracking, but n=6 and all observations come from one regime/day. Hypothesis generation only.

|trade|hold minutes|final|MFE|MAE|capture|time to MFE|time to MAE|
|---|---:|---:|---:|---:|---:|---:|---:|
|STRK PT1-005|74.8|+3.04%|+6.63%|-0.50%|45.8%|36.3m|2.3m|
|ZEC PT1-004|107.4|+0.25%|+0.49%|-0.42%|49.9%|58.3m|43.3m|
|VVV PT1-003|401.9|+0.09%|+2.55%|-0.31%|3.6%|260.0m|35.0m|
|SUI PT1-006|298.6|-0.63%|+0.54%|-1.63%|negative|170.9m|269.9m|
|PEPE PT1-007|142.3|-0.51%|+0.78%|-1.87%|negative|28.5m|113.5m|
|ETH PT1-008|6.1|-0.02%|+0.14%|-0.03%|negative|3.9m|3.9m|

## Exploratory observations
1. The large winner (STRK) reached meaningful MFE relatively early and never threatened much adverse excursion.
2. The losers did not completely fail immediately, but their favorable excursion stayed small while adverse excursion eventually expanded.
3. VVV is the clearest profit-protection failure: +2.55% MFE decayed to +0.09% final.
4. ZEC's small final win was actually reasonable capture of a small move, not a major exit failure.

## Hypotheses only — not rules
- Profit-protection hypothesis: after MFE exceeds +2%, some form of time/volatility-aware protection may improve expectancy. Must be tested forward, not fitted from VVV alone.
- No-progress hypothesis: if a probe cannot generate meaningful favorable excursion within a pre-defined window, time-stop may reduce decay losses. Must account for severe-crash strategies where adverse excursion is structurally part of the edge.
- Strategy-specific geometry is essential: momentum/probe trades and crash-reversion trades cannot share the same MFE/MAE management logic.
