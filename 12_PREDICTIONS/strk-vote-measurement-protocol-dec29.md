# STRK governance vote measurement protocol (pre-registered 2026-12-28 00:45 UTC, vote Dec-29 ~15:35 UTC)

## Setup facts at registration
- STRK bled -4%+ into the vote with volume finally arriving tonight; funding mildly positive (+1bp/8h); OI small ($15.5M); orderflow sell-aggression 77% at midnight
- Vote is binary-ish governance event with thin books — playbook says NO pre-positioning (standing discipline)

## Pre-registered measurements (not predictions — measurement design)
1. Baseline: STRK price/volume at 15:00 UTC Dec-29 (T-35min) captured by dec29_catalyst_capture daemon
2. Post-event windows: +1h, +4h, +12h, +24h price relative to baseline, BTC-excess
3. Volume-z profile around the event: does volume climax mark the local bottom (sell-the-rumor-buy-the-news) or accelerate the break?
4. Comparison set: STRK behavior vs ALGO/ADA (similar-cap alts without events) same windows
5. If PT14/PT15 happens to be long STRK through the event: flag position as catalyst-contaminated in evaluation (per trigger-map pre-registration)

## Pre-registered hypotheses (testable, will be scored)
- H-A: STRK mean-reverts +2% or more BTC-excess within 24h POST-vote regardless of outcome (selling-climax exhaustion) — confidence 0.55
- H-B: the vote outcome itself is NOT the driver of the 24h move (positioning wash dominates news) — testable only crudely via outcome-scenario comparison, confidence 0.5
- H-C: if STRK hits -6% r24 with violence before the vote, the reversal edge applies even into binary risk — NOT tradeable per discipline, but measure what would have happened (counterfactual tracking)

## Discipline locks
- No pre-positioning in either direction before/during the vote
- No post-hoc hypothesis editing — H-A/B/C frozen at registration
