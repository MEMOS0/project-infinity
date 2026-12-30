# Dec-29 late-evening synthesis — forward observations only, n small everywhere, zero rules
## 1. Wick-vs-fade discriminator gap (cascade playbook correction 22:55)
Pre-registered level triggers need sustained-presence criteria. Wick-and-reclaim happened twice tonight
(BTC 48,000 at 22:38, ZEC 865 at 22:55) — both reclaimed within ~1 minute, both would have been misclassified
by naive level-touch rules. Rule-writing lesson: two consecutive 5m closes OR 3+ minutes presence minimum.
## 2. Volume-z ranking monotone across all measured violence prints (n=3-5)
Highest vol-z prints produced the best forward outcomes at every measured horizon so far. PT14/15 volume filter
directionally validated in forward data — far below examination threshold.
## 3. Laggard-spike-chase is toxic; leader-grind continuation works (3 independent observations today)
PT6 pair divergence (ZEC +7.2 / STRK -8.3), temptation basket (STRK -4.07 worst), STRK post-squeeze bleed all evening
(0.0590→0.0582 while tape held). Same pattern three ways. Feeds ML-002 feature set: distance-from-catalyst-climax.
## 4. Measurement method matters: exact-time vs candle-close marks diverge on noisy tape
ALGO print: candle-close +1.03% vs exact-time -0.08%. Exact-time primary standard adopted.
## 5. Alt-led recovery = rotation character (23:08 measurement)
TAO +1.24 led the 22:38 recovery, BTC +0.37, ZEC lagged +0.17 — leader-exhaustion inside intact rotation.
Rotation stress reading #5: +7.8pp ex-BTC, +7.14pp ex-ZEC — INTACT.
## 6. Funding-vs-price divergence building pre-FOMC (positioning intel, weak-evidence family)
Complacent longs paying rising funding into weakness + negative Coinbase premium all day = flush-fuel tension.
Branches pre-committed in fomc-scenario-matrix-dec30.md — no discretionary trades in any branch.

## 7. Aggregating overlapping horizon-marks as independent evidence (self-caught Dec-30 00:10)
I claimed "6/6 prints consistent with volume-z monotone ranking" — wrong twice over: (a) h1/h2/h4 marks of the same print are ONE observation, not three; (b) FIL the highest-volume print had the worst outcome and even including it the spearman is ~0. Rule going forward: any rank-ordering/monotonicity claim requires independent-episode count stated explicitly, and n=3 independent episodes can never support a monotonicity claim. Corollary: horizon-mark flip-flops (STRK h2 -1.71xs vs h4 +0.31xs) mean outcome sign depends on horizon choice — report all horizons or none.

## 8. Failed-breakout volume autopsy template (Dec-30 00:09-00:14 live instance)
BTC box-ceiling breakout 48,216: push ran on negative volz (-0.45/-1.23 5m), rejection minute printed volz +2.37, then low-volume drift-bleed -0.08/-0.09/min for 4 minutes. Hollow-up/volume-spike-rejection/drift-bleed is the anatomy of inauthentic breakouts. Contrast inside the same window: STRK/NEAR pushes were volume-backed (volz +3.2/+3.1) and held their gains far better relative. Forward hypothesis material (parked, not registered): volume-backedness of the PUSH predicts survival better than the breakout level itself.

## 9. Close-based violence detection vs wick-recoveries — design tension quantified tonight (Dec-30 00:30)
The 22:38 violence flush to 47,985 followed by +0.48% V-recovery in 25 minutes was INVISIBLE to the violence-print system because hourly closes were positive (48,096 -> 48,155). The system's close-based design correctly avoids wick-noise but as a cost it cannot see intrahour capitulation-and-reclaim episodes — which tonight was the only real trading opportunity of the session. Not a registration (quota full) but a design-tension note for post-Jan-5: a wick-and-reclaim detector variant (intrahour low -X% from open AND close recovery above Y% of the range) would capture this class. Whether the class is profitable is unknown — tonight's single instance says nothing. The measurement infrastructure to answer it forward is cheap though: log intrahour wick-and-reclaim events passively, measure forward outcomes, decide with data.

### Calibration note on loose language (00:32 UTC): tonight's 22:38 'violence flush' was -0.23% depth in hourly-candle terms — NOT violence by any of the system's definitions. The minute-level drama was real but tiny in amplitude. Lesson: use 'violence' only for events meeting the print definitions; calling every sharp minute-move violence inflates the narrative sense of activity. Tonight was a noisy range tape with one small flush-and-reclaim, full stop.
