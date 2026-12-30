

## 2026-12-27 04:05 UTC — watchdog active
`tools/watchdog.py` now checks every 5 minutes whether all 14 trading/data daemons are alive and restarts missing ones. First cycle verified zero missing. This closes a major operational fragility: silent collector death during unattended overnight operation.
