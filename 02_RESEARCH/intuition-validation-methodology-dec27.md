# Intuition validation methodology correction — Dec 27 21:30 UTC

The original intuition validator counted every 15-minute shadow row and every asset as if independent. That inflates effective sample size and can make noise look statistically significant. A row-thinned cross-sectional validation was added (`tools/intuition_validation_rigorous.py`): rows are spaced by the forward horizon, correlations are computed cross-sectionally within each row, and a top2-minus-bottom2 BTC-adjusted long/short spread is tracked.

First rigorous snapshot:

| model | 1h row_n | mean row corr | top2-bottom2 | 4h row_n | mean row corr | top2-bottom2 |
|---|---:|---:|---:|---:|---:|---:|
| v02 | 10 | -0.182 | -0.158pp | 3 | -0.260 | -1.110pp |
| v03 | 9 | -0.143 | -0.177pp | 2 | -0.219 | -0.638pp |
| v04 | 8 | +0.012 | -0.025pp | 2 | +0.008 | +0.665pp |
| v05 | 6 | -0.029 | +0.021pp | 2 | -0.043 | -0.467pp |
| v06 | 3 | -0.153 | -0.118pp | 0 | — | — |

Interpretation: v02/v03 look negative enough to warrant continued telemetry, but 4h evidence is only 2-3 independent rows — nowhere near validation. v04 is neutral but also tiny-n. No intuition model is executable or even confidently invertible. The negative overlapping p-values were not reliable evidence. This is exactly the multiple-testing/pseudoreplication control the system is supposed to enforce.
