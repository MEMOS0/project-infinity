# TRAILING/PARTIAL EXIT BACKTEST — 2026-12-27 06:33 UTC

The TAO postmortem suggested that >2% unrealized gains should not be allowed to round-trip. I tested that lesson rather than treating it as truth.

Universe: TAO/ZEC/NEAR/ALGO/STRK/VVV/SUI/SOL. Events: high-volume +3%/4h momentum breakouts, forward simulated up to 24h using hourly candles. Small recent sample, n=31.

| exit rule | mean | winrate | median | notes |
|---|---:|---:|---:|---|
| fixed +8/-4/24h | -0.73% | 32% | -4.0% | 5 targets, 17 stops |
| trail stop to breakeven after +2% | -0.99% | 16% | 0.0% | fewer big losses but upside suffocated |
| sell half at +2%, rest breakeven/+8 | -0.86% | 52% | +1.0% | better winrate/variance, still negative mean |

## correction to the simple lesson
"Never let +2% round-trip" is too simplistic. Breakeven trailing reduces variance but can destroy expectancy because crypto noise retraces through entry often. Partial profit improves winrate/psychological quality but does not fix a negative-edge entry.

## refined rule
- The real fix is entry quality, not mechanical trailing alone.
- After +2%, use structure-aware trailing below retest/higher-low zones rather than exact breakeven.
- Partial profit is reasonable for high-volatility narrative trades, but only when the underlying setup has positive expectancy.
- STRK stop trail to 0.0618 was structure-aware, not exact breakeven; it remains consistent with this refined rule.

Caveat: small recent sample, hourly approximation, same-candle ambiguity, and breakout entries already known negative. Forward live outcomes matter more.
