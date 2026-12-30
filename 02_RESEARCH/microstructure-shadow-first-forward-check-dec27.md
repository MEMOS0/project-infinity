# Microstructure shadow v0.2 — first forward check, Dec-27 15:30 UTC

Sample status: v0.2 normalized-funding shadow only began around 12:37 UTC, so this is a very early look. No 4h outcomes are mature yet.

1h forward outcomes, n80 asset-events:
- score >0.5: n28 mean +0.14%, median +0.20%, winrate 57%
- score 0 to0.5: n26 mean +0.13%, winrate 62%
- score <0: n26 mean +0.22%, winrate 62%

Interpretation: so far there is **no score discrimination**; the market-wide rebound dominates individual microstructure scores. This is not yet a refutation because the sample is tiny and the regime window is short, but it is a warning against treating the shadow score as an entry signal. Continue forward collection; do not promote.

## First rough 4h cohort check — 16:42 UTC
Only the first small cohort has matured (n13 asset-observations, current-price approximation, not final exact labels): high score >0.5 mean -2.91%/win0%; mid 0-0.5 mean -0.53%/win60%; negative score mean -0.25%/win40%. This is far too small for inference, but it reinforces the existing warning: the score may be selecting crowded/weak assets rather than predicting forward strength. No promotion and no inversion.

## v0.3 shadow launched
A new non-executable variant `microstructure-shadow-v0.3` now uses within-asset funding z-score instead of raw negative funding, plus a stronger liquidity penalty. Rationale: v0.2's first high scores were dominated by chronic negative funding/illiquid names such as BIGTIME, which then performed terribly. v0.3 is not a rules change or inversion; it is a controlled forward-validation variant.
