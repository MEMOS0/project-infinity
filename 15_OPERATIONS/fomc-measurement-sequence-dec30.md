# FOMC minutes measurement sequence — pre-committed 18:45 UTC Dec-30
## Exact sequence (UTC)
- 18:55 snapshot T-5min (fomc_snapshot.py)
- 19:00:00 minutes release — snapshot T0 immediately
- 19:00:46 PT14/PT15 TAO exits execute mechanically — verify + log final pnl both
- 19:01-19:05 first reaction anatomy: 1m candles direction, volume spike multiple, which assets lead
- 19:07 PT11/PT12 verdict script — official
- 19:15 T+15min measurement: BTC move %, breadth, quantum relative performance, TAO post-exit mark
- 19:30 T+30min state: continuation vs fade, correlation behavior, funding shift if any
- 20:00 T+1h: violence prints check (19-20h candle), STRK h2 final, premium response
- 21:00 P-031 scoring: |BTC 19:00->21:00 move| vs 1.133% threshold. STRK print h4.
## Branching (all measurement-only)
- Hawkish break 47.6k: cascade playbook measurement, quantum stress-test answer
- Dovish reclaim 49k+: rotation continuation measurement, temptation extension
- Neutral chop: baseline
## Forbidden
No discretionary trades any branch. No PT1 entries. No chasing initial spike either direction.
