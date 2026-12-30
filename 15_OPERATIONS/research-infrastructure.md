- Added local candle cache (`tools/candle_cache.py`) so long-window validations stop refetching identical multi-page OKX history. Cache is for research validation only; execution always uses live market data.

## Cache-window instability (23:10 UTC)
candle_cache per-asset depth varies over time (ZEC 300 bars vs ETH 3605 same pages param) — intersection windows for cross-asset studies shrink unpredictably (3006 → 299 within hours). Sensitivity analyses must record the actual window used; reproducibility requires snapshotting the dataset hash/span in every study. The reversal-factor core studies ran with common=3006 (125d) — valid. Pending: volz-lookback/threshold sensitivity grid needs re-run after cache rebuild.

## Intuition composite backbone live (23:25 UTC)
`intuition-composite.jsonl` every 10min: per-asset composite score from validated factor inputs (capitulation depth, volume climax, still-falling alignment), weights v0.1 from measured effect sizes. This is the seed of the emergent intuition system: composite state × forward outcomes accumulates the learning dataset. Weight updates ONLY from forward-validation evidence — never narrative. Interaction terms added when data justifies. The composite is deliberately simple now; complexity is earned by measured performance, not designed.
