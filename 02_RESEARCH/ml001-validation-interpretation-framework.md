# ML-001 validation interpretation framework (pre-registered before first rows, Dec-28 02:40)
The first validation rows land ~03:00 tonight. PRE-REGISTERED interpretation discipline:
1. Rows 1-5: plumbing verification only — confirm the pipeline computes correlations correctly, values in [-1,1], timestamps sane. NO edge inference whatsoever.
2. Rows 6-20: weak signal zone — mean correlation sign noted but no conclusions.
3. Rows 20+: inference permitted. Thresholds pre-registered: mean row-correlation >+0.15 = genuine cross-sectional ranking edge worth shadow-capital; 0 to +0.15 = noise zone, keep measuring; negative = model anti-predicts, kill or invert-test.
4. CRITICAL anti-overfitting: no model parameter changes based on validation rows until n>=30. The temptation to tune after 10 rows is the exact artifact cascade mechanism.
5. Comparison baseline: ML-001 mean row-corr must exceed the v03 composite's forward row-corr on the same rows to justify its complexity. Simple-model priority otherwise.
