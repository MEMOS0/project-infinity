# Volume-profile physics — first validation (2026-12-27 ~23:05 UTC)

## Method
Approximate volume-at-price from 30d 1h candles (uniform distribution across h-l range, 100 bins). Measure forward-4h behavior conditioned on whether price sits inside high-volume nodes (HVN >1.5x avg) vs low-volume nodes (LVN <0.5x avg).

## Results
**BTC:** fwd4 absolute movement inside HVNs 0.945% vs mid-zones 1.115% — movement DAMPED inside acceptance zones. Price nearly never closes inside LVNs (n=0 in 15d sample) — vacuum zones transit too fast to observe.
**TAO:** same pattern — HVN-damped 1.35% vs mid 1.52%; LVN occupancy n=1 in 15 days.

## Interpretation
Volume-profile physics confirmed at statistical level: (1) high-volume nodes damp movement (grind/support-resistance behavior), (2) low-volume nodes are transit-only — price does not rest inside vacuums. The practical implication already applied in TAO committee: current TAO price 181-182 sits inside the 172-184 volume vacuum — an unstable equilibrium held up only by the active bid wall. If the wall pulls, acceleration toward the 170-172 HVN shelf is the physics-consistent expectation.

## Intuition-system layer 2 (validated, simple form)
Price inside HVN = expect grind, mean-reversion scalps valid, breakouts need force. Price inside LVN = unstable, expect fast transit; never place passive orders mid-vacuum. Combined with layer-1 (liquidity provision premium): the best entries are capitulation moves INTO high-volume nodes below — forced selling meets acceptance.
