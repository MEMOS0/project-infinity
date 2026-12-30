# Regime playbook v1 — evidence-gated

Purpose: prevent regime-blind strategy reuse. This is not a trading permission slip; it maps what is validated, refuted, or unknown by regime.

## Current observed regime family: `structural_bear_rebound`
BTC trailing 28d negative, trailing 7d rebounding/mixed; high volatility; episodic broad risk-on.

### Supported / promising but not executable yet
- **Severe-crash delayed mean reversion (R-016):** positive BTC-adjusted rebound evidence, but only n18 cross-asset market-crash clusters after overlap adjustment, same structural-bear window. Shadow only. Risk geometry: delayed entry, small size, liquidity whitelist, time stop; avoid tight TP/SL.

### Refuted or downgraded in this regime
- **Simple candle+volume breakout chase:** negative expectancy; do not use.
- **Round-level BTC breakout momentum:** forward negative/weak; close above round level alone insufficient.
- **High-volume mild-dump mean reversion:** raw bounce mostly beta; BTC-adjusted excess near zero. Shadow/research only.
- **Standalone negative funding squeeze:** strict validation failed; asset-specific and regime-dependent at best.
- **Weekend-pump Monday automatic fade:** broad historical test refuted.

### Priors, not rules
- **Cross-sectional 5d leadership:** economically interesting but statistically unvalidated; use for research ranking, not sizing.
- **Liquidity/depth quality:** necessary execution filter, not alpha by itself.

## Other regimes
No validated strategy mapping yet. Bull trend, bear capitulation, sideways low-volatility, low-liquidity holiday tape, and post-major-catalyst regimes require separate forward evidence. Do not transplant structural-bear crash-reversion conclusions into those regimes.
