# H-MOMPERSIST: relative momentum persistence at 4h horizon — registered Dec-29 06:25 UTC
## Observation (exploratory, 7,984 forward-collected feature rows, overlapping windows)
Feature correlations with forward-4h BTC-adjusted returns, live-collected data:
- low_24h_dist +0.21, high_24h_dist +0.149 (range-position momentum)
- rel_btc_24h +0.117, ret_4h +0.069, rel_btc_1h +0.061 (momentum family, coherent direction)
- depth10_imbalance -0.078 (bid-heavy slightly negative — weak, unexplained)
## Hypothesis
Cross-sectional relative momentum persists over 4h in current regime: coins in upper part of their 24h range with positive rel_btc continue to outperform over next 4h, modestly.
## CRITICAL caveats before any belief
1. Rows overlap heavily (minutes apart, 4h labels) — effective independent samples maybe 50-100 clusters, not 7,984. Significance overstated.
2. Regime-conditional risk: this is a bear-rally tape; momentum persistence may invert in distribution tape.
3. Correlation is not tradeable edge after costs: cross-sectional long/short turnover at 4h costs 20bp/leg minimum per rebalance; 0.21 corr with small effect size may not clear it.
## Forward validation protocol (pre-registered)
- From registration forward, collect feature rows and labels as they arrive (ongoing collector).
- Weekly check: split data collected AFTER this date only. Require: same-sign correlations on momentum family in non-overlapping clusters, and a simulated long-top-quintile/short-bottom-quintile xs positive net of 20bp/leg costs.
- Decision gate: implement as shadow portfolio only after 2 independent weeks confirm. No capital before.
## Anti-overfitting note
The exploratory correlations above are hypothesis-GENERATING, not evidence. They are inadmissible as validation because selection happened after seeing them.
