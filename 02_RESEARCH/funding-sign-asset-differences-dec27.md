# Funding-sign forward returns — exploratory asset differences, Dec 27

Question: was rejecting TAO positive-funding momentum actually supported, or was it an over-generalized rule?

Method: historical funding prints and forward returns within each asset. Raw funding units are not compared cross-asset; only within-asset sign/bucket comparisons are used. Events overlap and are not strict validation.

## Findings
- TAO: positive funding n66 had fwd24 mean -0.38%, median -0.29%, winrate 47%; negative funding n31 had fwd24 mean +1.14%, median +0.49%, winrate 65%; funding below -1bp n15 had fwd24 mean +2.60%, median +1.91%, winrate 80%. This supports the TAO rejection rule despite the latest 1h miss.
- SUI: positive funding n61 fwd24 mean -1.06%; negative funding n36 +0.95%; below -1bp n6 +3.26%. Directionally supportive but tiny extreme bucket.
- PEPE: positive funding n31 fwd24 mean -0.18%; negative n66 +0.82%; below -1bp n43 +1.77%. Directionally supportive but noisy and overlapping.
- ALGO negative-funding edge does **not** replicate in this simple unconditioned sign study: below -1bp n41 fwd24 mean -1.07%. This contradicts earlier narrower conditional readings and warns that ALGO edge is highly regime/condition dependent or nonexistent.
- STRK positive funding n19 fwd24 mean +8.24%, but this is almost certainly confounded by the strong uptrend/event windows; do not treat as long-positive-funding proof.
- VVV positive funding n77 fwd24 mean +2.49% and negative n17 +3.60%; both positive because of broader uptrend. Funding alone does not separate regimes here.

## Decision consequence
- The TAO no-chase rejection remains defensible; one 1h miss does not refute it.
- Funding remains asset-specific and regime-dependent. Strict BH result still stands: no promoted standalone funding edge.
- ALGO must be downgraded unless the exact conditional variant is revalidated separately; do not rely on broad negative-funding claims.

## Baseline-abnormality addendum (important)
A raw negative funding print is not enough; it must be abnormal versus the asset's own recent funding baseline.

Latest within-asset scan (raw units, within-asset only):
- VVV: latest -1.64bp vs mean +0.59bp, z -1.94, percentile 3% — genuinely abnormal negative positioning.
- SUI: latest -0.64bp vs mean +0.15bp, z -1.04, percentile 12% — moderately abnormal.
- PEPE: latest -3.92bp vs mean -1.43bp, z -1.05, percentile 14% — negative but not extremely abnormal because PEPE often trades negative.
- WLD: latest -2.30bp vs mean -2.00bp, z -0.18, percentile 37% — not abnormal at all; consistent with structural-unlock/carry confound.
- BIGTIME: latest -20.8bp vs mean -10.1bp, z -0.63 — large absolute number but not statistically extreme relative to its chronic baseline.
- NEAR: after the latest print, funding normalized near zero (+0.04bp), so the earlier extreme negative reading decayed quickly.

Decision consequence: future funding scans must rank funding by within-asset percentile/z-score, not raw bp alone. VVV is now the most interesting abnormal-funding watch, but liquidity/cooldown/ATH constraints still block entry without acceptance.
