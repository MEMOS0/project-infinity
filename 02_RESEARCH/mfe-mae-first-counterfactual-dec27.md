# First MFE/MAE counterfactual — Dec-27

High-resolution 1m backfill now exists for closed trades with exact ledger open times. Sample is tiny and same-regime; hypothesis generation only.

|episode|actual final|MFE|MAE|MFE-50 hypothetical|improvement|
|---|---:|---:|---:|---:|---:|
|VVV full|+0.09%|+2.55%|-0.31%|+1.27%|**+1.18pp**|
|ZEC full|+0.25%|+0.49%|-0.42%|no trigger|—|
|STRK partial|+3.04%|+6.63%|-0.50%|+3.32%|+0.28pp|
|STRK runner|+0.22%|+6.63%|-0.50%|+3.32%|**+3.10pp**|

## Interpretation
- The profit-giveback problem is real and measurable, not just narrative.
- VVV and the STRK runner round-tripped large favorable excursions; MFE-50 trailing would have materially improved both.
- The STRK manual partial was already good (+3.04%), but the runner still gave back nearly all remaining profit.
- This strengthens the R-007 shadow hypothesis, but does **not** promote it: only 3 triggered episodes, same day, same broad market regime, and possible selection bias.

## Required next step
Continue shadow-only MFE-50 logging on every open position. Promote only after forward non-overlapping outcomes show improved net expectancy after costs across multiple regimes.
