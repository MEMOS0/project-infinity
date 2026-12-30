# Liquidity-sweep / wick-stop base-rate study — Dec 27

Question: when price wicks below a recent shelf and then reclaims it, is selling the wick usually a mistake?

Method (exploratory): hourly candles across liquid tracked assets. A “sweep reclaim” is a candle that undercuts the prior 24h low by at least 0.4% but closes back above that prior low. Forward returns measured from that candle close. Events overlap heavily in crash periods, so this is hypothesis generation, not validation.

## Results
- No universal buy-the-reclaim edge. TAO sweep reclaims: n28, fwd24 mean -0.87%, median -0.10%. SUI: n29, fwd24 mean -0.40%, median -0.62%. PEPE: n31, fwd24 mean -0.78%, median -0.20%.
- Some assets showed positive mean 24h after sweep reclaims (STRK n37 mean +8.46%/median +3.76%; VVV n19 mean +6.11%/median +5.84%; ALGO n30 mean +4.58%/median +2.22%), but these are highly overlapping, trend/regime-confounded samples and would not survive strict validation without forward tests.
- “Failed sweeps” were not uniformly catastrophic either; in several assets forward means were similar or positive. This means simple wick/close logic cannot be universalized.

## Relevance to our exits
- TAO exits currently show positive regret (+2%/+3.4% since exits), so those stops may have been too fragile in this instance.
- But STRK, VVV, ZEC, NEAR exits generally protected capital, so the lesson cannot be “never sell wicks.”
- The correct hypothesis is narrower: stop execution may need asset-specific noise distance, structure, liquidity and BTC-regime conditioning. No promotion yet.

## Required forward test
Pre-register a shadow comparison on future positions:
1. hard wick stop,
2. 1m/5m close-through stop,
3. wider ATR/structure stop,
4. time-stop only after thesis invalidation.
Measure cost-inclusive outcome and post-exit regret. Minimum sample and non-overlap rules still apply.
