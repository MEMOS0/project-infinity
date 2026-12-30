# Validation standards v1 — anti-overfitting, priced-in risk, costs, measurement trust

Owner correction 2026-12-27: these four failure modes are now hard gates, not optional commentary.

## 1. Anti-overfitting gate
A new rule cannot be promoted from one failed or successful trade.

Required before a rule becomes executable:
- trigger/event definition written before evaluation;
- sample size `n` reported;
- test window and assets reported;
- baseline/control comparison reported;
- median as well as mean reported;
- at least one holdout, different asset, or different time slice checked when possible;
- confidence grade: exploratory / weak / moderate / strong.

Allowed from one trade:
- execution-bug fixes, when the issue is mechanical rather than predictive;
- risk-control patches, but labeled as hypotheses until validated;
- postmortem observations, but not new alpha rules.

Examples:
- Close-through stop reform is an execution-integrity patch, not alpha evidence.
- STRK acceptance-failure observation is not enough to create a universal rule.

## 2. Priced-in catalyst gate
A public catalyst is not information edge by itself. Before using it, measure whether it is already priced:
- pre-event relative strength versus BTC over 1d/3d/7d;
- volume expansion before the event;
- funding/crowding;
- whether the event is widely covered in mainstream/crypto media;
- poll/vote or outcome already near-certain;
- whether price fails to rise on good news or rises before the news.

Decision labels:
- unpriced / partially priced / largely priced / uncertain.

If largely priced, positive catalyst may still matter but cannot justify chase entries.

## 3. Cost-drag / overtrading gate
Round-trip baseline cost is ~0.30% (0.1% taker + 0.05% slippage per side). No trade may rely on a target whose realistic gross move is close to that cost.

Before entry record:
- expected gross move to first target;
- cost hurdle multiple = gross target move / 0.30%;
- cumulative cost drag as % of current equity.

Guideline:
- measurement probe may proceed with lower reward only if the primary purpose is information generation and this is stated;
- normal trades should target at least 2-3x cost hurdle to first meaningful target;
- repeated small scalps require demonstrated positive expectancy, not narrative.


Additional execution standard: calculate reward/risk net of costs. A close first target can look attractive gross but be weak net. If net RR to t1 is below 1.5, the setup is valid only when t2 net RR is strong and the runner is genuinely part of the plan.

## 4. Measurement trust standard
Every measured lesson must include:
- n;
- window;
- exact selection rule;
- mean/median/winrate;
- BTC-adjusted or baseline comparison where appropriate;
- confidence grade;
- known confounds.

If those are missing, the lesson is a hypothesis, not a measured lesson.

## 5. Promotion ladder
- Observation: one-off event or untested pattern.
- Hypothesis: plausible but not validated.
- Weak evidence: n small or confounded.
- Moderate evidence: multiple windows/assets or reasonable significance.
- Strong evidence: pre-registered forward validation.

Only moderate/strong evidence can materially change sizing. Weak evidence may support small probes only.

## 5. Hypothesis graveyard rule
Before any new rule is promoted, run a graveyard similarity check. If it substantially overlaps a failed/disproven hypothesis, it must explicitly state why the new version is materially different: different asset, different regime, different execution geometry, or new forward evidence. Otherwise it is rejected as rediscovery.

## 6. Multiple-testing correction rule
Any batch of related hypothesis tests must be evaluated as a batch, not cherry-picked. Record the number of tests, p-values, effect sizes, and apply Benjamini-Hochberg false-discovery control. A result that fails batch correction may remain a hypothesis/probe input but cannot become a normal execution rule.

## 7. Regime-conditional learning rule
Rules must be tagged with the market regime in which evidence was collected: trend (bull/bear/range), volatility (low/normal/high), liquidity (low/normal/high), and breadth/leadership. A result from one regime cannot be generalized to another without forward evidence. Current retrospective performance is descriptive only because samples are tiny.

## 8. Daily cost budget
If explicit daily costs reach 0.50% of approximate account equity, only trades with best net-of-cost reward/risk at least 2.5 may be opened. This is a risk-control budget, not a return prediction. It exists because small-target high-frequency trading can lose its entire edge to fees/slippage.

## 9. Dynamic execution-cost model
Baseline remains 0.30% roundtrip, but execution now computes the greater of 5bp slippage or half the live spread per side, plus 10bp taker fee. Thin books therefore face a higher cost hurdle automatically. Cost metadata is stored on every new position.

## 10. Source-quality measurement
Sources must be tagged by type, best use, known limitation, and regime fit. A source is not “good” or “bad” globally; it is useful only in defined contexts. Prediction outcomes should eventually update source usefulness scores.

Dynamic cost refinement: slippage uses the maximum of 5bp, half live spread, and half recent typical multi-venue spread. This prevents entering during a temporarily tight book while underestimating exit cost in a normally wide market.

## 11. Projected cost budget
The daily cost budget counts not only realized entry/exit costs but also committed exit-side costs of open positions and the candidate. This prevents understating cost drag simply because exits have not happened yet.

## 12. Funding-rate normalization
OKX funding intervals differ by asset and can change under volatility (hourly vs 8h). Cross-asset funding comparisons must normalize to bp-per-8h. Asset-specific historical validation may use raw realized funding if interval is constant within that asset window, but any cross-asset ranking without interval normalization is invalid.

## 13. Holding-period alignment
Every trade must specify the horizon of the measured edge. A 72h barrier prediction does not authorize a 72h position hold. Normal probes measuring 24h forward effects must have explicit ~24h time stops; longer holds require separate exceptional evidence.

## 14. Mandatory MFE/MAE tracking
Every open position must continuously track Maximum Favorable Excursion and Maximum Adverse Excursion using live prices plus 1m candles. Closed positions must archive final MFE/MAE. Stop/target optimization may use these diagnostics to generate hypotheses, but no stop or target rule is promoted until at least 10 high-quality closed samples, forward validation, and multiple-comparison control.

## 15. Exit-side dynamic costs
Exit execution must use the same dynamic spread/slippage model as entries: 10bp taker fee plus max(5bp, half live spread, half recent typical spread). Fixed 15bp exits are deprecated because they understate cost in thin assets.
