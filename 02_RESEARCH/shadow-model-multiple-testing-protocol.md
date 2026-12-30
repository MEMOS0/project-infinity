# Shadow-model multiple-testing protocol

We are running multiple intuition/challenger models simultaneously. This creates a severe multiple-comparison problem: if enough variants are tested, one will look good by chance.

Registered model family:
- intuition v0.2 baseline
- intuition v0.3 catalyst-aware
- intuition v0.4 asset-funding-adjusted
- intuition v0.5 / v0.5.1 validation-discounted funding
- microstructure shadow v0.1

Evaluation rules:
1. Treat these as one model family, not independent free shots.
2. Rank models on forward BTC-adjusted returns using non-overlapping outcomes.
3. Report all variants, including dead ones; no silent deletion.
4. Apply Benjamini-Hochberg correction across model-level p-values before any model is called predictive.
5. A model cannot influence sizing merely because it is the current best shadow ranker.
6. Negative early correlations are warnings, but inversion is also prohibited until independently validated.

This file is the pre-registration guardrail for the emergent-intuition program.
