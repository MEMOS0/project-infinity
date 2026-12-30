# Intuition-shadow early validation — exploratory warning

Purpose: measure whether shadow scores have any forward predictive value instead of assuming model quality.

## Method
Matched shadow score rows to subsequent OKX hourly closes and computed Pearson correlation with forward returns. Window is only the first ~1-2 days of shadow data. Observations overlap heavily across time and assets, so effective independent n is much lower than nominal n. This is weak exploratory evidence only.

## Results
|model|nominal pairs|corr with fwd1h|corr with fwd4h|
|---|---:|---:|---:|
|v0.2|49|-0.321|-0.650|
|v0.3|36|-0.394|insufficient forward window|
|v0.4|9|-0.144|insufficient forward window|
|v0.5|0|not yet|not yet|

## Interpretation
Early shadow scores are negatively correlated with short-horizon forward returns in the initial regime. This may reflect real overextension/leadership reversal, or it may be small-sample/regime noise. It is not yet evidence that inversion would be profitable, because inversion would inherit the same overfitting risk.

## Consequences
1. Shadow scores must not influence sizing or entries.
2. Continue collecting forward outcomes before trusting or discarding the models.
3. v0.5 remains a challenger, not an improvement by assumption.
4. Future validation must use non-overlapping forward windows and BTC-adjusted returns.

## Confidence
Very weak but important as a negative early warning.
