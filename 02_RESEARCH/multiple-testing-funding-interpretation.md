# Funding multiple-testing interpretation — Dec-27

Benjamini-Hochberg batch correction was applied to the asset-bucket funding hypothesis family (15 planned tests, conservative placeholders for untested/insufficient cells).

Result:
- TAO negative funding: raw p≈0.0096, rank1, but strict 10% FDR threshold is p≤0.00667 — fails.
- TAO extreme-negative funding: raw p≈0.0151, rank2, threshold p≤0.0133 — narrowly fails.
- All other funding cells are far weaker.

Interpretation: TAO negative funding is the best live hypothesis, not a proven edge. Multiple-testing control prevents us from cherry-picking the best asset/bucket after testing many combinations. Funding remains probe-weighting only until forward evidence accumulates.

Files: input `02_RESEARCH/multiple-testing-input.json`, output `02_RESEARCH/multiple-testing-funding-bh.json`.
