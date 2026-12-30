
## 2026-12-27 07:00 UTC — orderbook depth measurement widened

The original 10bp depth window was too narrow for low-cap assets and understated actionable liquidity. Example STRK at the time of inspection showed only a few thousand dollars within 10bp on some venues but roughly $70k within a wider ~75bp band on OKX. For multi-hour positions, 50bp/100bp depth is more relevant than top-of-book microstructure alone.

Upgrade: multi-venue collector now records bid/ask depth at 10/25/50/100bp; feature builder now includes 50bp/100bp total depth and multivenue imbalance fields. Existing v0.1/v0.2 scores remain frozen; new fields are for forward validation, not retroactive rewriting.

## 2026-12-27 07:05 UTC — universe expansion for measurement consistency

SUI and SOL were added to the primary data collectors, feature builder, outcome labelers, multi-venue flow, derivatives, and guardian watch universe. Reason: PT6/relative-momentum and crash-mean-reversion experiments already include them, so excluding them from the measurement layer would create inconsistent evidence. This is forward-looking data expansion; no historical scores are rewritten.

## Dec-28 ~07:05 UTC — session VM restart, full daemon fleet killed
All ~106 python processes died on system restart (~07:05-07:12 UTC). Data gaps ~7-10min across all timeseries. Watchdog relaunched fleet (95 procs at 07:14), regime_flip_monitor relaunched manually + added to watchdog SCRIPTS for future resilience. Ledgers intact, no positions corrupted. Gap tagged for any measurements spanning 07:05-07:15 UTC.

## Dec-28 23:13 UTC — FALSE zombie-kill: catalyst capture daemon restarted unnecessarily
Declared the dec29_catalyst_capture daemon stale (2h gap) because my session-time tracking drifted ~2h ahead of wall-clock (sleep-chain compression). Actual state: daemon healthy, rows fresh. Restart cost a ~2min coverage blip only. RULE: always check `date -u` before declaring any daemon stale or zombie — process-time intuition drifts badly across chained sleeps.

## Dec-29 00:40 UTC — REAL zombie found+fixed: tao_alpha_index collector dead ~17.6h (since 07:06 post-restart)
Not in watchdog SCRIPTS — added. P-028 scoring used 15h-stale index reading: caveat appended to score file; HIT direction robust given divergence magnitude but exact idx figure approximate. Verified clock first (no repeat of the false-kill).

## Dec-29 04:00 UTC — daemon patch incident: non-ASCII em-dash in patch comment crashed both daemons (SyntaxError)
Caught by process-count verification minutes later — no entries were live at risk (flat). Fixed by ASCII-fying both files, daemons restarted and confirmed (2 processes). RULE: patch comments ASCII-only; verify daemons actually RUN after every restart, not just 'started' — process-count check mandatory.

## Dec-29 06:15 UTC — VM restart #2: fleet killed again, PT15 ledger corrupted by mid-write kill
Watchdog relaunched fleet (~97 processes). PT15-ledger.json was null-bytes (daemon killed mid json.dump) — reconstructed atomically (was flat $200/0 pos/0 trades, no data loss). ROOT-CAUSE FIX NEEDED fleet-wide: non-atomic json.dump writes corrupt on kill. Daemons should write tmp+os.replace. PT14 ledger survived intact (cash 200.19 correct). Data gap ~30-60min in timeseries collectors during downtime — tag as restart gap in any analysis.
## Dec-29 07:00 — fleet-wide non-atomic-write exposure mapped: ~27 tools write state via direct json.dump. Critical ledgers (PT1/PT14/PT15) now atomic. Research outputs remain re-derivable — accepted risk, documented.
## Dec-29 06:30 — PT3.json + PT4.json both null-byte corrupted in same VM-restart write-kill. Reconstructed flat from documented evidence (PT3 $200 flat per morning report; PT4 suspended $196.97, realized -3.03). Trade history detail lost — summary-level records survive in reports. TOTAL exposed: any daemon writing non-atomic json state is one restart away from corruption. Critical ledgers now atomic; experimental portfolio writers still vulnerable.

## 2026-12-29 06:42 UTC — phantom-position measurement bug: PT12 positions array RETAINS closed positions with status field — earlier scan read STRK -10.4% as live when it was the already-catastrophic-closed first entry (exit 0.05648, -8.0% exact). Real open book: PEPE/ADA/DOT/STRK2(+2.9%). Measurement rule: ALWAYS filter status==open in position scans. Catastrophic-close machinery itself verified correct.

## 2026-12-29 06:44 UTC — learning_metrics zombie 32h root-caused: rule-registry.json schema drifted dict->list, compute() died every cycle, errors swallowed to void stdout. Fixed schema-tolerant parsing, dashboard live again. LESSON: daemons with try/except-pass loops + hidden stdout = silent death machines. Fleet-wide need: error output must go to a log FILE not stdout. Also: alpha-vs-BTC improved -5.59 -> -1.91 as flat-cash gained during BTC decline — the cash doctrine showing in the metrics.
