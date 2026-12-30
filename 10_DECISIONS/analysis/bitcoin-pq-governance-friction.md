# BITCOIN PQ GOVERNANCE/IMPLEMENTATION FRICTION — 2026-12-27 03:13 UTC

## fresh primary-source observations from delvingbitcoin
1. Waystone vs Hashstone philosophical split is now explicit. Both propose P2MR + SHRINCS + secp521r1-style migration paths, but Waystone excludes standalone secp256k1 from new rules while Hashstone preserves cryptographic optionality. Neither is activated; neither forces existing holders to migrate.
2. PQ witness-data research shows implementation is not simple: ML-DSA-65 signatures are ~3.3KB, SLH-DSA-SHA2-128f ~17KB, SHRINCS stateless ~5.8KB, SHRINCS stateful ~548B but with different tradeoffs. Researchers are already measuring abuse capacity if PQ witness bytes receive discounts.
3. This is high-quality evidence that Bitcoin devs are in implementation-detail stage, but also evidence that migration will be slow and contested.

## market impact dimensions
- **BTC migration certainty:** lower than headline narrative implies. Debate is real and values/philosophy-driven, not just engineering.
- **BTC migration timing:** slow. Consensus around exact cryptography, witness discount, abuse resistance, and migration coercion will take time.
- **Rotation implication:** positive for ZEC/ALGO/TAO/NEAR quantum-readiness narrative because Bitcoin cannot quickly neutralize the vulnerability differential.
- **Theme maturity implication:** positive for durability — serious implementation work means theme is not pure marketing. Negative for quick BTC-specific catalyst because no consensus proposal is close.
- **Monitoring implication:** watch Waystone/Hashstone/SHRINCS/P2MR as high-signal keywords. A convergence or endorsement event would be a major catalyst; a public split/flameout would be a theme-negative but rotation-positive mixed signal.

## correct interpretation
Do not simplify to 'Bitcoin is migrating soon' or 'Bitcoin is doomed.' Reality: Bitcoin is entering a contested multi-year cryptographic transition debate. That ambiguity is exactly what keeps rotation/hedging demand alive.
