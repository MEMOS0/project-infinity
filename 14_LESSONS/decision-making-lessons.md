
## Operational candle-confirmation lesson — Dec-27
Never treat the newest OKX hourly candle as closed unless `confirm=1`. A premature “close” was briefly labeled final while the candle was still live. All acceptance/failure decisions must explicitly filter confirmed candles or wait one minute after the hour boundary.

## Orderbook flicker lesson — Dec-27
PEPE multi-venue depth flipped between negative and positive within minutes around the probe entry. Single-snapshot orderbook imbalance is noisy in high-frequency books; use rolling multi-snapshot means for decisions and treat one-off depth prints as weak evidence only.

## 2026-12-27 rejection-discipline first measured batch
First labeled rejected-opportunity outcomes:
- 1h batch n12: mean follow-through -0.66%, median -0.39%; 58% of no-trade decisions were immediately protective. 4h batch n4: mean -0.83%, 75% protective.
- Strong protective examples: BIGTIME -4.47% 1h after rejection; ALGO -3.10% 1h after funding-invalidation rejection; STRK -3.46% 4h after failed-acceptance rejection; VVV -0.92% 1h after midrange-reentry rejection.
- Main cost: TAO positive-funding momentum rejection missed +1.61% in 1h. This is the clearest rejection error so far.
Interpretation: discipline is currently protecting more than it costs, but positive-funding momentum may be mis-modeled as uniformly weak. Do not reverse the rule yet; measure more TAO-like cases. Small sample, overlapping market regime.

## 2026-12-27 prediction/execution horizon mismatch lesson
Important structural issue found: P-019 (SUI) and P-021 (PEPE) are 72h barrier predictions, but the actual trades also had short-horizon BTC-regime exit overlays. Therefore if SUI/PEPE later hit the upside barrier, the prediction may be marked correct even though the executed trade already lost small money. Both can be true because they measure different objects.

Permanent rule going forward:
- Every traded setup must register a prediction whose barriers, invalidation, time-stop, and regime-exit assumptions match the actual execution plan.
- Separate “signal quality” predictions from “execution quality” outcomes. Do not use a later barrier hit to claim the exit was wrong if the trade had a precommitted regime invalidation.
- Counterfactuals still measure what would have happened without the overlay, but that is execution research, not proof that the original prediction framework was identical.

## 2026-12-27 — one-close acceptance failure caused small whipsaw regret
SUI/PEPE exits were disciplined under the precommit, but the 15:00 recovery shows the cost: post-exit 1h hold returns are about +0.35/+0.38%, with max-up since exit about +1.05/+0.99%. This does not prove the exits wrong; it shows binary one-close regime exits are noisy. R-013 now shadow-tests one-close vs two-close vs retest-failure exits. No live rewrite yet.

## 2026-12-27 — regime detector needed structural context
The original regime detector labeled the market “bull” because BTC is above short-term hourly moving averages and up over 7d. But 50d data shows BTC is still down ~34% over the available span and ~17% over 28d. The detector now separates structural regime from short-term trend: current label is `structural_bear_rebound:bull_highvol_highliq_mixed`. This matters because rebound-in-bear tactics should be quicker, smaller, and more acceptance-sensitive than bull-regime tactics.

## Regime-performance first structural read
All closed PT1 trades so far occurred inside `structural_bear_rebound` substates. Results remain negative in every substate bucket, though sample is tiny and overlapping. This is not enough to ban trading, but it is enough to require stronger evidence for longs in this regime: structural bear rebounds punish weak entries and reward rejection discipline. Position size should remain probe-grade until forward performance proves otherwise.

## Automation governance lesson — stale rule versions are a real trading risk
The ETH incident shows why rule versioning is not cosmetic. A trigger can be valid under an old document and invalid under the current cost/regime framework. Permanent fix: trigger detection may be automated, but entries must bind to the latest rule version and require current-cycle review. This is now enforced by disabling setup_watcher auto-entry entirely.

## Execution registry gate now enforced
After the stale ETH auto-entry incident, `exec_open` now checks `10_DECISIONS/setup-registry.json`. Any setup marked stale/disabled/shadow/closed is refused even if a human or daemon accidentally passes the old setup id. This turns rule versioning into executable enforcement rather than documentation.

## Volume expansion is not directional confirmation
The stale ETH entry exposed a second trigger-design flaw: positive volume z measured expansion magnitude, not direction. The 15:00 rejection candle had high volume but was red/distribution-like. Setup watcher now requires breakout candles to be bullish and close in the upper portion of their range before a volume breakout trigger can even be logged. High sell volume is not breakout confirmation.

## Restart-state bug caused false “fresh breakout” classification
Root cause of the stale ETH entry was deeper than stale parameters: after watcher restart, state was empty and price was already above 1591.5, so the watcher initialized the current candle as the breakout candle. That made an hours-later retest look like a fresh break. Fixed with restart-safe transition detection: only a candle whose previous confirmed close was <=trigger and current close is >trigger counts as fresh; if already above at startup, no fresh-break classification. This is exactly why live-state transitions must be reconstructible after daemon restarts.

## 2026-12-27 — measurement reliability: cost double-count corrected
The learning dashboard and daily cost gate were double-counting entry costs for non-legacy positions: once as `fees_usd` on the open row and again as `entry_cost_alloc` on the close row. Corrected measured cost drag is **$0.8116 / 0.412% of equity**, not $0.9944 / 0.505%. This does not make overtrading acceptable — cost is still high — but measurement reliability requires correcting the accounting before drawing conclusions.

## 2026-12-27 — unknown setup loophole closed
`exec_open.py` previously refused only setups explicitly marked stale/disabled in the registry, which meant an unknown `SETUP-xx` label could bypass governance. Now any setup not present in `10_DECISIONS/setup-registry.json` is refused. Governance default is deny, not allow.

## 2026-12-27 — daemon restart requirement
Editing a running Python daemon does not change the already-loaded process. After patching daemon logic, the process must be restarted and the artifact verified; otherwise the dashboard can keep publishing stale measurements while appearing healthy.

## 2026-12-27 — last-100-trade aggression is time-length biased
OKX `last100` trade aggression is not comparable across assets or time because 100 BTC trades can span ~12 seconds while altcoin trades can span minutes. A high buy share over a few seconds is not equivalent to sustained absorption. `flow_collector` now records `last100_span_sec`, notional/sec, and `aggression_reliable` (span >=30s); unreliable prints must not be treated as orderflow proof.

## 2026-12-27 — executable setup statuses must be allowlisted
After closing the unknown-setup loophole, a second loophole remained: statuses like `pre-research-inactive` were not explicitly blocked. `exec_open` now uses an allowlist: only `active-executable*` or `conditional-executable*` statuses may trade. Everything else — inactive, shadow, stale, closed, research — is denied by default.
- Timestamp-unit bugs can silently invalidate daemons: OKX history-candles timestamps are milliseconds while internal epoch math often uses seconds. Verify row emission immediately after launching any new collector.
- Overlapping event windows create pseudoreplication: STRK negative-funding/OI results looked strong with n94 overlapping rows but became unstable/opposite-sign after thinning to n16 nonoverlap. Always report overlap structure and validate with nonoverlap thinning before trusting event studies.
- Daily cost budgets alone can be gamed by calendar reset; use rolling 7d cost drag budgets for overtrading control.
- Manual-score predictions must be explicitly excluded from automatic scoring. P-022 initially was not in the scorer's manual set, risking invalid auto-closure of an event+72h prediction.
- Funding sign must not be used as a hard veto. TAO thinned validation did not support “positive funding means no edge”; strict-BH failure means funding is context only, not a decisive gate.
- Time-stop research probes cannot be governed by fixed-stop reward/risk formulas. They need a separate small research-cost budget, with strict size/count caps and full cost accounting. [source: devin-2b0227a369e74f79a1500c493f613765; added: 2026-12-27]
- Raw high-volume dump forward returns are mostly beta; forward shadow outcomes must always include BTC-adjusted labels, not just raw bounce. [source: devin-2b0227a369e74f79a1500c493f613765; added: 2026-12-27]
- Cost accounting must propagate setup_id from open to close rows; otherwise probe research-cost budgets undercount exit-side costs. [source: devin-2b0227a369e74f79a1500c493f613765; added: 2026-12-27]
