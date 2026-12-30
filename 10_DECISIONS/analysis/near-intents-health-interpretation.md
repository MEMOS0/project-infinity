# NEAR INTENTS STUCK-COUNT INTERPRETATION — 2026-12-27 05:00 UTC

Stuck count rose from 9 to ~25-36, which initially looked like operational degradation. Direct endpoint inspection shows all currently listed stuck swaps have usd_in = 0; aggregate stuck USD is zero and overdue cases remain zero. These are likely zero-value/spam/test artifacts rather than economically meaningful user losses.

Lesson: even denominator-aware operational metrics need value-weighting. Raw count can false-positive. Collector should eventually track stuck_usd and nonzero-count, not just count/oldest.

Current interpretation: no additional NEAR thesis damage from stuck-count increase. Existing risk driver remains revenue momentum/price acceptance, not operational failure.
