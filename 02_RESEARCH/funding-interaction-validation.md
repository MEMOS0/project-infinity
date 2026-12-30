# FUNDING INTERACTION VALIDATION — 2026-12-27 05:15 UTC

Historical OKX realized funding rates were merged with 1h candles across TAO/NEAR/ZEC/ALGO/STRK/VVV/CC. n=670 overlapping 8h funding observations over roughly the last month.

## core result

| conditioning | n | fwd24 mean | winrate | median |
|---|---:|---:|---:|---:|
| all | 670 | +1.12% | 56% | +0.65% |
| realized funding <0 | 312 | +1.34% | 59% | +1.02% |
| funding <0 and prior24 down | 148 | +2.65% | 67% | +1.70% |
| funding <0 and prior24 up | 164 | +0.16% | 51% | +0.16% |
| funding positive | 358 | +0.92% | 54% | +0.25% |

## baseline correction

OKX funding includes a baseline/interest component around +1bp. Median realized funding is +0.14bp; 90th percentile is +1.0bp. Therefore positive-but-baseline funding is not proof of crowded longs.

Using rate <1bp as 'below baseline':

| conditioning | n | fwd24 mean | winrate | median |
|---|---:|---:|---:|---:|
| below baseline | 520 | +1.25% | 58% | +0.88% |
| below baseline + prior24 down | 245 | +1.84% | 61% | +1.09% |
| below baseline + prior24 up | 274 | +0.65% | 54% | +0.50% |
| at/above baseline | 150 | +0.64% | 51% | +0.09% |
| at/above baseline + prior24 up | 91 | +0.48% | 51% | +0.01% |

## interpretation

The interaction is real in this sample: negative/below-baseline funding is bullish mainly after prior weakness, not after strength. This validates the earlier funding×prior interaction rule with much larger n.

Caveats: observations overlap heavily across time and assets; crypto beta regime dominates; this is not yet a tradable standalone edge. It is a positioning modifier, especially relevant for NEAR when price is down and realized funding is negative.

## collector upgrade

Derivatives collector now records current forecast funding, settled realized funding, and premium separately. Feature rows now carry `settled_funding_bp` and `premium_bp`, avoiding the earlier ambiguity between forecast funding and realized positioning.

## BTC-regime addendum

Further conditioning shows the negative-funding-after-weakness effect is mostly broad-market beta recovery:

- negative funding + asset down, BTC prior down: fwd24 mean +3.36%, winrate 73%
- same but BTC prior up >0.5%: fwd24 mean -0.30%, winrate 50%

Therefore funding is not a standalone asset-specific squeeze signal. It is regime-dependent and much less useful when BTC is already strong. This directly motivated closing the NEAR long rather than treating negative funding as sufficient support.
