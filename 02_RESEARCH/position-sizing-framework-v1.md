# Position sizing framework v1 — measured short-term paper trading

## Why
Position size cannot be arbitrary. The mandate removes fixed allocation caps, but calculated risk still requires a repeatable method. Size should grow with measured edge quality, liquidity, and asymmetry — not excitement.

## Inputs
1. Expected net edge after costs, not gross directional conviction.
2. Stop distance in percent and ATR units.
3. Visible liquidity near entry and near invalidation.
4. Crowding/funding and correlation to existing positions.
5. Measurement uncertainty: whether the edge is direct, indirect, or only narrative.
6. Opportunity cost: alternative concurrent setups.

## Working rules
- Round-trip cost hurdle starts at ~0.30%; target reward must be meaningfully above that or the trade is noise.
- If stop distance is below ~1x 1h ATR, treat the stop as noise-sensitive and reduce size or use close-through confirmation.
- If visible 50bp depth is thin relative to intended size, cut size; paper trading should model real fills, not infinite liquidity.
- If the position is highly correlated with an existing open beta position, treat it as adding to one combined beta bet unless it has a distinct catalyst.
- Probes are allowed when the goal is measurement, but they must be labeled as probes and cannot be rationalized as high-conviction trades.

## Size ladder for PT1 experiments
- Measurement probe: $10-20 — edge is plausible but not yet validated.
- Standard calculated-risk trade: $25-50 — direct measured edge + acceptable liquidity + clear invalidation.
- High-conviction trade: $50-100 — repeated forward evidence, strong asymmetry, and no portfolio duplication.
- Near-full allocation is reserved for exceptional cases with validated edge, deep liquidity, and event/catalyst alignment; none have qualified yet.

## Application so far
- SUI $20: measurement probe; asset-specific funding evidence exists but technical confirmation was weak and unlock supply risk nonzero.
- VVV $25: small standard probe; real usage/burn improvement but weak token capture, ATH proximity, and thin liquidity capped size.
- ETH proposed $25: correct size class, but late-breakout chase was correctly rejected because execution quality collapsed.

## Forward measurement
Every trade should record intended size class. After enough outcomes, compare realized expectancy by class. If measurement probes lose but standard/high-conviction trades win, sizing discipline is working. If larger trades do not outperform probes, conviction scoring is not measuring real edge.
