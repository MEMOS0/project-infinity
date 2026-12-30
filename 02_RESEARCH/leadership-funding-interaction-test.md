# LEADERSHIP x FUNDING INTERACTION TEST — 2026-12-27 06:51 UTC

A follow-up interaction test across STRK/NEAR/VVV/ZEC/TAO used historical realized funding streaks, prior-5d relative strength vs BTC, and forward 24h returns. n=474 overlapping observations; median prior-5d relative return was +2.7%.

| group | n | fwd24 mean | winrate | mean excess vs BTC |
|---|---:|---:|---:|---:|
| leader + negative streak 2+ | 62 | +1.43% | 53% | +0.84pp |
| laggard + negative streak 2+ | 41 | +2.91% | 61% | +3.08pp |
| leader, no negative streak | 148 | +2.72% | 67% | +2.96pp |
| laggard, no negative streak | 163 | -0.54% | 45% | -0.40pp |
| leader + negative streak 4+ | 41 | +2.85% | 61% | +1.31pp |

## interpretation
The edge is not a simple additive formula. Leadership without negative funding has the best hit rate; negative funding in laggards can still produce strong mean-reversion outcomes; leadership plus very persistent negative funding is positive but not obviously superior to leadership alone.

For the STRK pilot this is still supportive because STRK currently combines leadership, strong acceptance, and an unusually long negative-funding streak. But the interaction test warns against over-weighting funding persistence inside the shadow model. Funding is a mean-reversion/positioning modifier, not a substitute for leadership.

## caveats
Overlapping observations, recent regime only, small subgroup counts, and historical orderflow/absorption unavailable. v0.2 remains a shadow hypothesis and cannot justify trades alone.
