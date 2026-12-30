# Orderflow aggression first test — Dec27

Question: does high last-100-trade buy share predict continuation?

Tiny exploratory same-day test, 2h-thinned:
- TAO buy>=70%: n2, fwd4 raw mean +1.24%, BTC-adjusted +0.86pp
- TAO buy<=40%: n2, fwd4 raw mean +0.92%, BTC-adjusted +0.86pp
- NEAR buy>=70%: n2, fwd4 BTC-adjusted +1.14pp
- NEAR buy<=40%: n2, fwd4 BTC-adjusted +1.00pp
- ZEC/VVV similarly show no meaningful separation

Interpretation: aggressive buy share is endogenous/noisy at hourly horizons and does **not** currently justify increasing conviction. TAO's live 80.6% buy share is interesting telemetry but not an entry signal. Treat as context only until a larger forward sample separates regimes and liquidity states.

## Live reinforcement — 19:43 UTC
TAO's last-100 buy share jumped to80.6% with bid/ask depth ratio ~3.6, yet price slipped back below188 within minutes. This is exactly why the tiny backtest separation was treated as nonpredictive: aggressive market buys can be absorbed into thin liquidity and do not equal durable acceptance. Orderflow remains context, not trigger.
