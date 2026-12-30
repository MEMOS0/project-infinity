# R-016 Probe Runbook

Trigger source: `03_MARKET_INTELLIGENCE/timeseries/r016-probe-alerts.jsonl` or severe-crash shadow row with `r016_candidate=true`.

Mandatory sequence:
1. Confirm candle is closed (`confirm=1`) and crash threshold was `prior24h <= -10%`.
2. Confirm event age is 2h-4.5h after the crash candle open.
3. Confirm BTC trailing28d return is negative.
4. Run `python tools/open_r016_probe.py SYM --dry-run`.
5. Reject if spread >8bp or bid10 depth <$5k.
6. Committee checks: cost budget, overlapping open risk, current market regime, priced-in headline state, liquidity shift since alert.
7. If approved: execute `python tools/open_r016_probe.py SYM` once. Never average down.
8. Position geometry: $12 max probe, invalidation approximately -12%, informational distant targets only, no mechanical targets, dynamic 22h time-stop from actual entry.
9. After entry: hourly record of price, BTC-adjusted return, spread/depth, funding, news, MFE/MAE.
10. At exit: archive MFE/MAE, counterfactual hold curves, entry delay quality, liquidity quality, whether regime gate was correct.

No automatic trading. Alert does not equal approval.
