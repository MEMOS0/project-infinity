# Daemon audit — 2026-12-27 ~15:00 UTC
Process audit shows exactly one live Python process for each major collector/monitor: market scanner, opportunity scan, crash scanner, derivatives/orderflow/multi-venue collectors, feature/intuition stack, guardian, excursion/MFE trackers, rejection/counterfactual trackers, reentry monitor, roundlevel shadow, and data health. No duplicate daemon processes detected by command-line audit.

## 15:25 UTC addendum — health monitor self-audit
Data-health initially reported stale `microstructure-shadow-v01`, but the live daemon had already migrated to v02 output. Fixed health thresholds to v02. Also found two data-health processes because its lock file was opened but never byte-locked. Killed duplicates, added real `msvcrt.locking`, restarted one instance. Lesson: process count matching is not enough; locks must be enforced and health checks must track current artifact versions.

## 21:30 UTC addendum — TAO chain/K3000 collectors
Post-v603 verification added two persistent collectors: `tao_chain_state_collector.py` (direct Substrate storage every5m) and `tao_k3000_impact_monitor.py` (forward subnet depth-bucket reaction every5m). Process audit shows exactly one instance of each. Total live tool processes ~82, with no obvious duplicate command lines. Key lesson reinforced: process existence is not enough — direct source correctness matters; the K=3000 activation was initially missed because release notes were trusted over chain state.

## 21:50 operational correction — stale daemon module version
The running catalyst daemon had been started before the DeepMind RSS source was added, so it continued scanning the old source list even though the file on disk was patched. Restarted `catalyst_daemon.py`; DeepMind feed is now in the live source list and the safeguards post was ingested. Operational rule: any daemon-source/config patch is incomplete until the long-running process is restarted; file edit alone does not change already-loaded Python module state.

## 21:50 funding-freshness repair
Found three data-quality problems in `funding_freshness_shadow.py`: duplicate rows on every 30-minute wake, a fragile age-based lock that could block legitimate restarts, and an initially sparse funding history. During cleanup some duplicated history was over-deduplicated, but the full series was immediately reconstructed from OKX funding-rate-history (30 prints/asset) into551 unique rows across19 assets. The daemon now uses a real nonblocking singleton lock and appends only new funding prints. Lesson: destructive dedupe/rewrite operations require a backup file first, even for derived data.

## 22:30 UTC catalyst-outcome measurement bug fixed before Dec29 events
`tools/catalyst_outcome_tracker.py` was using the asset candle map (`cm`) for both asset and BTC baselines (`b0/b1/bp`), which would have made BTC-adjusted catalyst outcomes structurally zero. No matured output rows existed yet, so no contaminated results need cleanup. Fixed to use `bm` for BTC baselines and restarted the daemon before the Dec29 ETH/STRK catalysts. This is another instance of the standing rule: BTC-adjusted labels must use the actual forward BTC series, not a copied asset/trailing series.

## 22:40 UTC performance audit stale module restarted
`performance_audit.py` on disk already included PT13, but the long-running process was still using the older in-memory module and therefore omitted PT13 from `portfolio-performance.jsonl`. Restarted. This is another instance of the standing daemon rule: file edits do not affect already-running Python processes.
