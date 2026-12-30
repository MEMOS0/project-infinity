# Instinct journal scoring protocol — Dec-29
## Purpose
Train and measure the emergent intuition layer the owner wants. Gut calls logged BEFORE outcomes, scored after. Over weeks this reveals which instinct types carry signal vs noise.

## Entry format (instinct-journal.jsonl)
Each entry: timestamped window, list of calls with conf_raw (what I feel) and conf_calibrated (raw - 0.12 per calibration policy, floor 0.3), basis one-liner.

## Scoring (24h after entry, or at window end)
- Binary directional calls: hit/miss vs actual.
- Score BOTH conf_raw and conf_calibrated as separate forecasters — which calibration is better?
- Brier per instinct AND rolling BSS vs base rate.
- Tag by basis type: 'positioning' (funding/OI/premium), 'pattern' (tape anatomy), 'narrative' (news/theme), 'microstructure' (orderflow).
- After n>=20 scored instincts: breakdown hit-rate by basis tag — WHICH instinct type works. That breakdown becomes the intuition system's first validated component weighting.

## Rules
- Never edit or delete an instinct after logging — even embarrassing ones.
- No cherry-picking confident ones — log the murky ones too, they're data.
- Abstention is allowed and recorded as such (no forced calls).
