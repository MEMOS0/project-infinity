# Rule forward-validation plan — persistent anti-overfitting protocol

No rule is considered learned until this file shows forward evidence. Backtests can motivate probes; only forward outcomes promote rules.

## R-002 close-through stops
- Hypothesis: close-through execution avoids wick-only stop-outs without materially increasing loss size.
- Forward measure: compare actual exits versus hypothetical wick exits and hypothetical hold outcomes at 1h/4h/24h/72h.
- Minimum before promotion: 10 stop events or 2 weeks, whichever later.
- Current n: 0 completed forward stop events after implementation.

## R-003 anti-chase trigger bands
- Hypothesis: skipping confirmed breakouts outside the precommitted entry band improves net expectancy versus chasing.
- Forward measure: rejected late-breakout returns at 1h/4h/24h; negative/flat forward returns validate protection, large positive returns count as opportunity cost.
- Minimum before promotion: 20 independent skipped/chased events across at least 2 market regimes.
- Current n: 1 pending (ETH late breakout skip).

## R-004 asset-specific funding weighting
- Hypothesis: funding sign has asset-specific predictive value only in certain buckets/regimes.
- Forward measure: forward 24h/72h excess vs BTC after extreme funding prints; compare SUI/ALGO/STRK separately; pre-register bucket before outcome.
- Minimum before promotion: 20 non-overlapping events per asset or clear forward probe expectancy.
- Current n: historical validation only, forward n=0.

## R-005 validation/cost/priced-in gates
- Process rule mandated by owner; not alpha. Compliance is mandatory regardless of outcome.
- Forward measure: cost drag, net expectancy, alpha vs BTC, counterfactual PnL, Brier/calibration.

## Promotion rule
Until these thresholds are met, rules may guide small probes but cannot justify normal/high-conviction sizing.

## Forward result update — 1h labels, Dec-27 10:12 UTC
- R-003 / ETH late-breakout skip: forward1h -0.535%, max-up only -0.235%. First forward observation supports anti-chase discipline. n=1, hypothesis only.
- STRK no-reentry after failed acceptance: forward1h -1.55%. Supports acceptance discipline but is not directly a promotion of R-003 because entry was signal-failure rather than late-chase.
- ALGO no-probe midrange: forward1h +0.314%. Small opportunity cost so far; 4h/24h pending.
