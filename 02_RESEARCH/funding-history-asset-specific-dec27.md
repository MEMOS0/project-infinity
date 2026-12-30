# ASSET-SPECIFIC FUNDING HISTORY CHECK — machine-generated 2026-12-27

Method: OKX funding-rate-history, up to 100 settlements (~4h cadence, short overlapping sample), aligned to spot hourly candles; forward 24h returns. This is a regime-sensitive check, not a full multi-year validation.

| asset | negative funding fwd24 | extreme negative (<-0.5bp) | positive funding fwd24 | interpretation |
|---|---:|---:|---:|---|
| STRK | n50 mean +1.85%, win54%, med +1.30% | n43 mean +1.39%, win51% | n19 mean +8.05%, win79% | negative funding is not a standalone STRK edge in the current rally regime; positive funding has marked stronger trend continuation |
| ETH | n5 mean +1.55%, win40% | n1 only | n30 mean +1.20%, win57% | too little negative-funding history; no strong inference |
| SUI | n12 mean +1.94%, win67% | n4 mean +2.84%, win50% | n23 mean -0.23%, win48% | supports negative-funding squeeze/mispricing hypothesis modestly |
| ALGO | n14 mean +2.69%, win71% | n10 mean +2.41%, win70% | n21 mean +0.24%, win52% | supports negative-funding long bias modestly |
| SOL | n4 mean -0.53%, win25% | none | n31 mean +0.89%, win48% | no support |

Key correction: funding persistence evidence must be asset/regime-specific. STRK's deeply negative funding is useful context, but not enough to justify re-entry without acceptance. SUI/ALGO currently have better asset-specific negative-funding evidence.

## BTC-adjusted follow-up

Forward24 excess vs BTC:
- STRK negative funding: mean +1.36pp, win52%; positive funding: +6.43pp, win74%. STRK negative funding remains non-edge in current rally regime.
- SUI negative funding: mean +0.92pp, win58%; extreme negative (<-0.5bp): +2.49pp, win75%; positive funding: -0.97pp, win22%. This strengthens the SUI probe because current funding is in the extreme-negative bucket.
- ALGO negative funding: mean +2.75pp, win71%; positive funding: -1.18pp, win33%. ALGO remains a valid watch candidate but lacks a fresh immediate catalyst/technical trigger.
