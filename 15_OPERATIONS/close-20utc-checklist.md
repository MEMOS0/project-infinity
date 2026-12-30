# 20:00 UTC close measurement checklist (Dec-29)
## Immediately after close (~20:01-20:05)
1. python tools/hourly_close_brief.py — stress-test spread for the closed hour (second stress-test reading)
2. NEAR 4h close: above 2.31? → P-006 HIT chance-1; below → one chance left (00:00)
3. gatecheck — any violence prints? (entry window opens first 10min of 21:00 hour for PT14/15 — entries scan at top of hour)
4. post-exit-marks-exact.jsonl — NEAR/DOT 24h marks landed? Read + compare vs pre-registered branches in exit-quality-evidence.md
5. violence-print-outcomes.jsonl — ALGO +1h path mark lands (first clean forward path datapoint)
6. ls ratio fresh row (~19:30/20:00) — positioning shifts?
## Then
- log all outcomes to respective research files
- update instinct journal if anything resolves
