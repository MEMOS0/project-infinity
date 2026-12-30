# BTC PORTFOLIO DEFENSE RULE — 2026-12-27 05:24 UTC

Pre-committed automatic risk rule now implemented in PT1 guardian:

- Trigger: BTC **4h close below 48,000**.
- Action: reduce open correlated alt positions (NEAR/VVV/TAO/ZEC/ALGO/STRK/CC) by **50%** once when the trigger activates.
- Rationale: measured 1h correlations show NEAR is highly coupled to BTC (0.69), ZEC (0.71), TAO (0.63); VVV also retains BTC beta (0.41). Cash is the only true diversifier in the current portfolio.
- Reset/re-evaluation: if BTC reclaims 48,500 on a 4h close, defense is considered reset; re-entry is discretionary and must satisfy setup-specific confirmation.

This is a beta-risk control, not a bearish long-term BTC call. It is deliberately 50%, not 100%, to reduce whipsaw cost while still cutting correlated exposure.
