# ACTIVE MONITORING QUEUE — what to watch in order of priority

## IMMEDIATE (next 2h):
1. TAO inv $181 — currently $182.79, 1.0% buffer. Recovery volume expanding. Defense holding.
2. Any breaking news/catalysts — scanner running continuously

## SHORT-TERM (next 20h):
3. Asia session open 00:00 UTC Monday — P-005 mechanical scoring; Monday-fade general rule invalidated by extended replication
4. CME futures reopen 23:00 UTC Sunday — institutional direction signal
5. ZEC entry triggers — zone-A/breakout/absorption all active

## MEDIUM-TERM (next 48h):
6. Monday equity open 14:30 UTC — cyber stocks signal
7. ZEC retrofunding vote results Monday 20:00 UTC
8. ZEC 48h absorption rule resolution Monday close
9. NEAR pivot $2.31 test — breakout validation

## STANDING:
10. Fed minutes Wednesday 19:00 UTC — scenario matrix ready
11. KuCoin XMR deadline Dec-31 — rotation clean test
12. Prediction scoring as they expire
13. Counterfactual tracking checkpoints

## automation upgrade 2026-12-27 02:59 UTC
- `tools/guardian.py` is live as singleton background process. It checks PT1 positions every 60s, AUTO-EXECUTES explicit invalidation breaches in the paper ledger, and logs discretionary setup triggers (ZEC zone/breakout, TAO re-entry/absorption, NEAR pivot, BTC <48k defense).
- `tools/exec_close.py` now uses OKX execution prices consistently and supports guardian-passed price to avoid race/source mismatch.
- `tools/monitor.py` missing `get` import fixed.

## automation hardening 2026-12-27 03:02 UTC
- Guardian alert spam fixed: setup triggers are edge-triggered and log only once per activation/reset.
- Singleton lock race fixed in collector+guardian: second instances now exit cleanly when lock file is held; duplicate-launch test passed with exactly one collector and one guardian alive.
- Morning-report compiler fixed and generated `13_REPORTS/Daily/2026-12-27-morning-AUTOGEN.md`; quantitative sections now refresh consistently from ledger/OKX prices.

## data automation expansion 2026-12-27 03:12 UTC
- `flow_collector.py` live: orderbook spread/depth + last100 trade aggression every 15min for TAO/NEAR/ZEC/BTC/ETH.
- `intents_health_collector.py` live: NEAR Intents stuck/overdue/refund/incident denominator metrics every 30min.
- `catalyst_watch.py` expanded to TheBlock/Decrypt/Ethereum blog/Zcash forum/NEAR gov with keyword filtering.

- 2026-12-27 03:28 UTC: derivatives_collector.py live  funding/open-interest snapshots every 15min for TAO/NEAR/ZEC/ALGO/BTC/ETH. Enables positioning measurement instead of narrative.

- 2026-12-27 03:34 UTC: zec_shielded_collector.py live — Ironwood/shielded supply + 24h net flow every 6h. Current +5,061 ZEC/24h, 28.7% shielded.

- 2026-12-27 03:36 UTC: tao_burn_collector.py live — realized burn currently 1,055 TAO/day, 29.3% of issuance, net supply +2,545/day.

- 2026-12-27 03:41 UTC: near_revenue_collector.py live — DefiLlama NEAR Intents gross fees vs retained revenue + capture rate every 6h. Critical because valuation depends on capture, not volume.

- 2026-12-27 03:43 UTC: feature_builder.py + outcome_labeler.py live — unified intuition dataset now accumulating every 15min.

- 2026-12-27 03:52 UTC: quantum universe scan formalized. Liquid active universe: ZEC/STRK/ALGO/TAO/NEAR; SUI watch; illiquid smallcaps excluded unless liquidity emerges. Repeat daily.
