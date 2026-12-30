# Rejection-quality first cut — Dec27 evening

## Aggregate
63 labeled rejection outcomes so far. Positive return means the rejected asset rose after our decision (missed gain); negative means rejection protected capital.

By horizon:
- 1h n41: mean -0.15%, median +0.10%, only39% protective
- 4h n22: mean -0.76%, median +0.01%, 50% protective

By family:
- chase/impulse 1h n9: mean +0.40%, 33% protective
- funding-related 1h n14: mean -0.28%, 36% protective; 4h n11 mean -0.83%, 36% protective
- other/misc 4h n9: mean -0.67%, 67% protective

## Interpretation and measurement caveat
No-trade decisions are not automatically good. Especially funding-related rejections have often been expensive or noisy. However impulse rows require care: the rejection tracker measures return from executable price at decision time, while the impulse-shadow measures return from impulse-close. These answer different questions. A vertical spike can fade from impulse-close while still remaining above the pre-spike decision price.

## Rule consequence
Do not use aggregate protective rate as self-congratulation. Separate:
1. decision-time opportunity cost,
2. impulse-close chase quality,
3. thesis-specific rejection quality,
4. whether the rejection reason was correct even if price later rose.

The goal is not maximizing protective rate; it is maximizing risk-adjusted expectancy after cost.
