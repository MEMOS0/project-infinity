
## Live post-exit evidence — Dec27 17:20 UTC (preliminary, unmatured)
Counterfactual tracker currently shows stop/exit heterogeneity: NEAR/STRK/VVV exits protected against further losses, while TAO invalidation and BTC-acceptance-failure exits are modestly costly so far. TAO's hard invalidation was triggered by a marginal wick (180.98 vs 181 stop) before rebounding; SUI/PEPE acceptance-failure exits are slightly underwater in hindsight but not yet 24h-mature. Do not rewrite rules yet. This supports the existing shadow hypothesis that wick-level or single-close exits may be too fragile in noisy crypto, but requires forward validation.

## TAO post-stop context
The TAO wick-stop exit now looks more costly partly because a public narrative catalyst (Musk reply amplified by Opentensor Foundation) was still propagating. Lesson is not "never stop out"; it is that stop placement near a recent narrative impulse needs either close confirmation or explicit catalyst-decay assessment. This remains hypothesis-grade until R-018 forward validation.

## Correction on TAO wick-stop interpretation
The first confirmed hourly close after the wick was 180.83, below the181 stop and only ~0.17% worse than the actual wick exit. Therefore a simple close-confirmed invalidation rule would **not** have saved the TAO trade. The costly part was not wick-vs-close mechanics; it was the stop location/thesis-decay assessment around an active narrative impulse. R-018 remains useful, but the initial TAO case does not support close confirmation as a sufficient fix.

## ATR context for TAO stop
TAO's stop distance was ~2.71% while trailing24h mean hourly ATR was ~1.83% (p75 ~2.24%), so the stop was only ~1.48x mean hourly ATR. For a multi-hour/narrative trade, that may be inside ordinary noise even if technically at a structural level. Hypothesis for forward validation: multi-hour discretionary trades need either >=2x hourly ATR distance, smaller sizing to afford the wider stop, or explicit evidence that the structural level is sharper than volatility noise.

## Post-exit tracker — Dec27 4h snapshot
Across first7 exits with mature4h labels, mean post-exit hold return was -1.05% and5/7 were protective. This supports disciplined exits in the current fragile regime. Exception: second TAO exit rebounded +1.29% by4h/+2.48% max-up, consistent with the stop-location/noise concern. Net interpretation: exits are currently protective overall, but individual hard stops can still be poorly placed in high-ATR names. Do not loosen all stops; use asset-specific ATR/structural logic.

## Flatness opportunity-cost hypothesis — Dec27 impulse
The 17:58 broad impulse occurred while sentiment/positioning were bearish: many alts had negative funding, derivatives were at a discount, and price was stabilizing near BTC 50k in thin weekend liquidity. Passive BTC benchmark PT2 benefited immediately while flat PT1 did not. This does **not** prove the flat decision was wrong ex ante, and impulse-chase base-rate remains poor. The forward hypothesis to test is narrower: extreme fear + broad negative funding + price stabilization can create sudden upside liquidation squeezes, so cash is not risk-free — it carries squeeze opportunity cost. No rule yet; measure impulse-shadow outcomes with funding/OI/context tags.

## BTC acceptance-failure exit review — preliminary adverse drift
As of ~18:00 UTC, the disciplined exits after the 14:00 BTC acceptance failure are adverse in hindsight: SUI about +0.5%, PEPE about +1.1%, and ETH about +0.55% since exit. This does not yet prove the exits were wrong because 4h/24h outcomes are incomplete and the later impulse may be a low-liquidity squeeze. Hypothesis to test: binary one-close acceptance failure may be too noise-sensitive in thin weekend conditions; a persistence filter (e.g. failure still true after15-30m or no rapid reclaim) may reduce whipsaw. Do not change the rule yet; measure counterfactuals and impulse outcomes first.

## Impulse no-chase immediate validation
15m after the17:58 impulse, BTC was -0.26% and ETH -0.38% from impulse-close prices. The no-chase rejection was therefore immediately protective even though the market remained above pre-impulse levels. Distinguish avoiding the vertical entry from predicting a full reversal.
