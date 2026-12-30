# Rejection quality by category — measured Dec-27 23:20 UTC (n90 labels)

4h forward outcomes after no-trade decisions:

|category|n|mean fwd4h|protective %|mean missed upside|
|---|---|---|---|---|
|depth/liquidity|15|-1.22%|73%|0.66%|
|chase/late|8|-0.63%|75%|1.01%|
|acceptance-fail|3|-0.72%|67%|0.56%|
|funding-related|16|-0.09%|31%|2.02%|

## Lessons (forward-testable rule candidates)
1. **Depth/liquidity and chase/late rejections are the strongest protective filters** — keep them strict; they avoid mean -0.6 to -1.2% losses with high consistency.
2. **Funding-related rejections are NOT protective** (31%, coin-flip negative). Worse, they sacrifice mean 2.02% of upside. Rejecting entries because "the funding edge evidence is weak/overlapping/non-significant" has cost more than it saved. Funding concerns must not veto an otherwise valid setup; they can only reduce size.
3. Most expensive individual rejections: VVV +2.27% (bearish-capitulation rejection), ZEC +2.17%/+2.02% (funding-evidence rejections), NEAR +2.06% (same family).

## Rule patch (versioned)
- R-REJ-v1: funding-evidence weakness is a sizing input, never a hard veto. Hard vetoes allowed only for: depth/liquidity failure, chase/late entry beyond band, acceptance failure, cost-drag breach.
- Validation: forward-compare next 20 funding-veto candidates in shadow; if protective rate stays <40%, permanently deprecate funding vetoes.
