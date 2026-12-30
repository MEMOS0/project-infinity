# Early-hours-distinguisher — forward measurement protocol (Dec-29)
## Generating observation (excluded from validation)
PT14 Dec-29 cycle: NEAR (violence+volume) positive from minute one, never dipped entry, ran +4.65 post-exit. DOT (volume-only) chopped flat. Hypothesis: the FIRST HOUR's path after a capitulation print distinguishes continuation quality better than the entry anatomy itself.

## Hypothesis (informal — quota full, CANNOT register formally until Jan-5)
After a violence/capitulation print, the sign and magnitude of the first 1-2h return predicts the +12h/+24h outcome better than anatomy features at print time.

## Why this matters
If true, the PT14 time-stop design is improvable: instead of fixed 12h, exit early when the first hours show no bounce, hold when they do. The capture-ratio problem (we keep 25.7% of MFE) is partly a fixed-time-stop artifact.

## Forward measurement (no capital, quota-respecting)
violence-print-outcomes pipeline ALREADY records outcomes at +4/12/24h. Extend reconstruction to also store the +1h and +2h intermediate returns per print. Then per print we have the path-shape → outcome mapping. No trading rule changes until n>=10 prints and the ranking is monotone-ish.

## Guard
This is backward-free by construction (all prints postdate the pipeline). But beware: choosing which path-feature (sign? magnitude? MAE?) AFTER seeing data = overfitting. Pre-commit NOW: feature = sign of +1h return AND magnitude bucket (<0.5%, 0.5-1.5%, >1.5%). No other features admitted later.
