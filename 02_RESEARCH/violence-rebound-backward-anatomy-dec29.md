# Violence-rebound backward anatomy — hypothesis-generating scan (Dec-29 06:25 UTC)
## Status: BACKWARD, exploratory — inadmissible as validation. Forward protocol already registered (exit-window-forward-protocol.md) and running.

## Population
16 alts x 500h (21 days, bear tape). Independent episodes deduped at 6h/12h.

## Result 1: raw violence hours (r1<=-2, vz>=2), n=25
- end6h xs median -0.85pp, only 32% positive
- max6h xs median -0.07pp — typically NEVER beats BTC even at best intraperiod point
- Raw violence in mid-decline = continued weakness signal, NOT rebound signal
- Continuation rate: 40% fall another 2%+ within 6h

## Result 2: PT14 full-stack (r24<=-5 AND r1<=-1 AND vz>=1), n=22
- end12h xs: median **-0.97pp** / mean +0.14pp / 45% positive — mean/median divergence: few big winners, typical episode loses to BTC
- end6h xs median +0.04pp — flat at 6h
- max12h xs median **+1.23pp** — rebound EXISTS intraperiod but FADES by 12h in median episode

## Interpretations (hypotheses, not findings)
H-A: The capitulation rebound is real but short-lived; 12h time-stop is structurally too long for the median episode. Supports shorter-window exit (consistent with NEAR/DOT episode-1 counterfactual — now 2 independent hints).
H-B: Entry timing within the violence hour matters — entering AT the violence print absorbs the final bleed (min6h xs -1.62 in raw sample). A delayed-confirmation entry (e.g., 1-2h after print, if price holds) might capture the same rebound with less negative skew.
H-C: Mean-positive/median-negative skew means episode selection is everything — the violence+volume stack is necessary but not sufficient; need additional quality filter (funding? depth? cross-asset breadth?).

## Guards
- 21 days of bear tape only, regime-skewed. No bull/horizontal data.
- Episodes cluster in time (same market-wide dumps hit many alts at once) — effective independence lower than n=22.
- Absolute PriorShift: mild negative on 12h holds, neutral-to-positive on the rebound existing at all.

## What MUST happen next
1. NOTHING changes in live daemons — forward protocols registered first, they decide.
2. Exit-window forward protocol (registered 06:25) directly tests H-A across future episodes.
3. H-B (delayed entry) is a candidate shadow variant — register separately IF forward data supports the rebound-exists-but-fades pattern.

## Addendum 06:30 — breadth interaction (H-C first test), n=21
- SYSTEMIC violence (5+ alts dumping same hour): end12h xs median -1.54pp (n=11)
- IDIOSYNCRATIC (<=2 alts): end12h xs median +1.08pp (n=8)
- INVERTS the naive expectation. But: (a) xs is BTC-adjusted — systemic dumps are alt-complex-wide bleeds vs BTC mechanically; (b) systemic episodes cluster into ~2-3 market events, effective independence tiny; (c) breadth distribution bimodal (0-1 or 9-13).
- Hypothesis H-C-breadth registered for forward measurement: single-coin violence in quiet tape mean-reverts better than violence during market-wide dumps. Testable reconstruction: breadth at entry is deterministic from candles — no daemon change needed; score with the entry-window marks.
- TENSION with R-017 (systemic stress + deep capitulation was strongest backward signal at 24h absolute): different horizon/measure. Resolution must come from forward data.

## Addendum-2 06:55 — time-of-day interaction (backward, hypothesis-gen, n=21)
- Asia hours 0-8 UTC: end12h xs med -1.86pp, positive share 22% (n=9)
- EU hours 8-16: med -2.08pp, 20% (n=5)
- US hours 16-24: med +0.4pp, positive share **86%** (n=7)
Violence during US hours mean-reverts; Asia/EU violence continues bleeding. Candidate mechanism: US session dip-buying depth. MULTIPLE-TESTING WARNING: breadth+hour both tested on same 21 episodes — family-wise error inflated. H-D-session registered as hypothesis only; deterministic reconstruction at scoring (entry hour is in the timestamp), zero daemon changes needed. NOTE: NEAR/DOT entries were 08:00 UTC (EU bucket, the WORST backward class) yet NEAR hit +1.71pp xs — single forward episode already contradicts the backward pattern, reinforcing that these are hypotheses not rules.

## Addendum-3 06:55 — depth interactions + MULTIPLE-TESTING FREEZE on this dataset
- r24<=-8 deep capitulation: n=3, end12h xs med +3.76pp. r24 -8..-5: n=18, med -1.24pp
- r1<=-2 most-violent hours: n=3, med -2.52pp (WORSE — deepest single-hour violence continues bleeding)
- top winners all had deep prior decline (-5.5..-9.4)
- H-E-deepcap registered: capitulation edge concentrates at r24<-8 depth; PT14's -5 threshold may be too shallow. INVERSE interaction on r1: extreme single-hour violence is continuation not exhaustion.
- FREEZE DECLARED: breadth/session/depth/r1 now all mined on the same 21 episodes — multiple-comparison inflation severe. No further backward slicing of this dataset. All four interactions become forward-measurement dimensions only; entry-window marks auto-record class+hour+breadth; depth dimensions are deterministic in the sig data. Forward episodes accumulate; nothing changes live until the pre-registered decision rules trigger.
