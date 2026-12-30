# Initial intuition-feature information coefficients — hypothesis generation only, Dec-27 14:55 UTC

Dataset: 551 same-day feature rows with forward 1h/4h labels. This is tiny, overlapping, same-regime data. Nothing here is a trading rule yet.

Raw cross-sectional correlations with fwd4:
- funding_bp +0.396, but this falls to about +0.10 after within-asset demeaning, meaning most raw correlation is cross-asset/narrative artifact.
- volatility_24h -0.202 raw and about -0.615 within-asset demeaned; strong but likely crash-regime/mechanical artifact.
- ret_4h -0.194 raw / -0.139 within-asset: short-term mean reversion tendency.
- depth25 imbalance +0.162 raw / +0.179 within-asset.
- depth10 significant multi-venue mean +0.158 raw / +0.151 within-asset for fwd4 and +0.211 for fwd1.
- wide spread negative raw but not stable within-asset.

Early meaning:
1. Multi-venue significant depth imbalance is one of the more plausible microstructure features because it remains positive after within-asset demeaning.
2. Funding is not a clean universal directional feature in this short dataset; asset/regime conditioning remains mandatory.
3. Short-term momentum appears more mean-reverting than continuation-like in current chop.
4. Volatility is currently a risk-off marker, not an opportunity by itself.

Use: feed these priors into the intuition shadow models, but do not hard-code sizing rules until out-of-sample forward labels accumulate across multiple regimes.
