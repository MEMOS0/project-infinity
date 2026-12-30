# Nightly verification checklist — run once per night shift
## Data freshness (post Dec-29 audit)
- [ ] python tools/output_growth_audit.py — all expected-active outputs fresh
- [ ] watchdog-status.json — no dead watched processes
- [ ] powershell python count ~100 (fleet alive)
## Measurement integrity
- [ ] violence-prints.jsonl growing when tape violent; outcomes landing on schedule
- [ ] predictions resolving on time (check overdue open predictions)
- [ ] instinct journal entries scored at +24h
## Portfolio states
- [ ] PT1/PT14/PT15 cash values sane, positions consistent
- [ ] PT11/PT12 time-stops scheduled correctly
- [ ] PT6 momentum rebalance calendar aware
## Forward queue
- [ ] write tomorrow's measurement schedule update
- [ ] pre-register interpretations for next day's verdicts BEFORE seeing data
