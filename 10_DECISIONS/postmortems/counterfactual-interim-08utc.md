# INTERIM COUNTERFACTUAL SNAPSHOT — 08:00 UTC machine-generated

Latest post-exit tracking, not final scoring:

| exit | current hold-return since exit | interim read |
|---|---:|---|
| TAO half @183.46 | -0.30% | good de-risk so far |
| TAO full @181.13 | +0.98% | rebound makes full exit look costly so far, but it was a stop-integrity exit after invalidation; not optional under precommitment |
| NEAR full @2.226 | +0.31% | mildly costly so far; re-entry trigger correctly did not fire because 08:00 close was 2.233 <2.24 and depth turned negative |
| STRK half @0.06539 | -0.58% | good partial so far |
| ZEC full @811 | +0.09% | neutral |

Key distinction: an exit can be correct process and still lose to a rebound. Scoring must separate precommitment compliance from outcome. Final assessment waits for 24h/48h/72h windows.

## 08:16 UTC update

- TAO half exit at 183.46: current +0.19%, so still neutral/good so far.
- TAO full exit at 181.13: current +1.48%, so increasingly costly.
- NEAR exit at 2.226: current flat, neutral.
- STRK partial at 0.06539: current -2.20%, so partial was well-timed.
- ZEC exit at 811.0: current -0.27%, mildly good.
- STRK runner at 0.0636: current +0.60% and max +3.35%, so runner exit likely costly; 1m replay confirms wick-only breach and supports close-through rule.

Net lesson: exits are not uniformly bad. The stop mechanism failed specifically on the tight runner trail, while partial profit-taking and ZEC thesis exit look better.

## 09:46 UTC update
- TAO full exit at181.13 is currently costly: holding would be +1.67%, max-up +2.48%. Still early, but this weakens the quality of the final exit even though the original breakdown acceptance was real.
- TAO shelf-rule partial at183.46 is near flat (+0.38%), with max-down -2.05% first. Mixed/neutral so far.
- NEAR exit is mildly costly (+0.58%), not decisive.
- STRK manual partial at0.06539 remains good so far: price is -1.33% from exit.
- STRK runner stop at0.0636 remains costly: +1.45% now, max-up +3.35%; this further validates close-through stop reform.
- ZEC exit near flat (+0.13%), no clear cost yet.
