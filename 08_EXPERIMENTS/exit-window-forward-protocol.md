# Exit-window forward protocol — pre-registered Dec-29 07:05 UTC
## Question
For PT14/PT15 capitulation entries, does exit-at-6h beat exit-at-12h on NET excess return vs BTC?

## Motivation (honest priors)
- First forward episode (Dec-28 NEAR/DOT): 6h counterfactual beat 12h by +0.68pp. n=1, same-episode correlated — NO evidence yet.
- Post-exit exact marks: NEAR continued +2.77% in first 4h AFTER 12h exit — suggests the opposite for VQ entries. Contradiction within n=1 episode.

## Measurement (mechanical, no discretion)
Every PT14/PT15 closed trade gets exact candle-reconstructed marks at +2h/+4h/+6h/+8h/+12h/+24h/+48h from ENTRY (not just exit).
Compare per-episode: net-of-cost return at hypothetical 6h exit vs actual 12h exit, both vs BTC same window.
Classification confound check: separately for V, Q, VQ entries (violence entries may need longer windows than volume-only).

## Decision rule
After n>=6 independent episodes per class (independent = no overlapping 12h windows, different days):
- If 6h beats 12h in >=65% of episodes AND median advantage >=0.5pp net → shorten time-stop for that class
- If within ±0.5pp median → keep 12h (simpler, less turnover cost)
- No retro-fitting: this spec frozen at registration. Any amendment requires version bump + reason logged BEFORE new data is scored.

## Anti-overfitting guard
The n=1 NEAR/DOT observation that motivated this MUST NOT count as evidence either way. Forward episodes only.
