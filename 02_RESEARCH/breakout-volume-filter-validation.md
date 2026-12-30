# BREAKOUT VOLUME-FILTER VALIDATION — 2026-12-27 05:32 UTC

Expanded 4h breakout study across TAO/NEAR/ZEC/ALGO/STRK/VVV/CC using longer OKX history. Events are filtered with a 24h per-asset cooldown, but still not perfectly independent.

## independent-ish event results (n=314)

| subset | n | fwd24 mean | winrate | median |
|---|---:|---:|---:|---:|
| all +3%/4h breakouts | 314 | +0.55% | 47% | -0.48% |
| volume >=1.5x | 165 | -0.02% | 41% | -1.20% |
| volume <1.5x | 149 | +1.18% | 53% | +0.44% |
| volume >=1.5x, not already +5%/24h | 84 | -0.78% | 37% | -1.44% |
| volume <1.5x, not already +5%/24h | 109 | +1.42% | 58% | +0.82% |

## asset-specific nuance

High-volume breakouts are not universally bad:
- ZEC high-volume subset: +1.34%, 56% winrate (n=27) vs low-volume -0.07%
- STRK high-volume mean positive but winrate only 41% (fat-tail driven)
- VVV/CC high-volume breakout performance is sharply negative
- TAO high-volume subset negative

## interpretation

The generic rule 'breakout must have high volume' is not validated. In this universe high volume often marks exhaustion/attention peaks. However asset-specific behavior differs, and ZEC is the notable exception where volume confirmation has historically helped.

## decision consequence

- Do not use a universal high-volume requirement.
- ZEC may retain volume confirmation because asset-specific evidence supports it, though sample is small.
- TAO must not add a high-volume requirement; depth/acceptance matters more.
- Future breakout evaluation should prioritize post-breakout acceptance/hold rather than candle volume alone.

## post-breakout acceptance addendum

Testing next-candle acceptance after the breakout did not materially rescue performance:

| subset | n | fwd24 mean | winrate | median |
|---|---:|---:|---:|---:|
| all next-close entries | 313 | +0.53% | 49% | -0.36% |
| wick holds within 1.5% of breakout close | 140 | +0.56% | 50% | +0.02% |
| wick breaks 1.5% | 173 | +0.50% | 47% | -0.50% |
| next close within 1% or above | 201 | +0.63% | 48% | -0.41% |
| close-hold high-volume | 105 | -0.05% | 45% | -0.51% |
| close-hold low-volume | 96 | +1.38% | 51% | +0.05% |

Conclusion: simple acceptance/hold rules also do not create a robust breakout edge. Breakout trades in this universe are fat-tail/lottery-like: positive mean in some subsets but negative median and low winrate. They require catalyst/structural evidence and small sizing, not mechanical confidence.
