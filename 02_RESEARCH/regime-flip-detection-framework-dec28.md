# REGIME-FLIP DETECTION — the highest-value timing research (pre-registered Dec-28)
Backward truth: bear-regime longs negative-expectancy, bull-regime dip-buy +0.54/58. The flip is worth more than every entry refinement combined. Detection must be STRUCTURAL not price-based (price is the thing being predicted; using price to predict price circularly inflates backward fit).

## Pre-registered structural flip signals (check weekly, no retro-fitting):
1. FUNDING NORMALIZATION: sustained (5+ days) neutral-to-positive funding across majors after chronic negative — bear markets end when shorts stop being paid to exist. Track: funding-freshness.jsonl + feature store.
2. VOLUME-PATTERN CHANGE: up-hour volume persistently exceeding down-hour volume (ratio < 0.85 inverted from bear-normal ~1.14) — accumulation replaces distribution. Measured nightly on BTC 1h.
3. CORRELATION BREAKDOWN: alts stop bleeding MORE than BTC on down-days (dispersion inversion) — idiosyncratic strength precedes regime change. Track: nightly BTC-excess basket performance on red days.
4. BEAR-RALLY ANATOMY SHIFT: rallies stop fading to new lows — the +13-23% bear rallies all faded; when one HOLDS above its pre-rally base for 7+ days, flip probability rises. Measured: every +8% BTC rally gets tracked forward.
5. NEWS-CYCLE SHIFT: bad news stops producing new lows (priced-in exhaustion) — measured via catalyst-outcome tracker: negative-headline events with positive 24h outcomes cluster at bottoms.
6. BTC28d SLOPE: not the level but the second derivative — decline decelerating (28d return rising from -18% toward -8%) over 2+ weeks.
7. STABLECOIN/FIAT FLOW: not currently measured — infrastructure gap, noted for later.

## Anti-circularity rules:
- No signal uses the price level being predicted as its input (BTC28d slope uses returns-of-returns, acceptable).
- Flip declaration requires 4+ of 7 signals simultaneously AND persistence 7+ days.
- Pre-committed: on flip declaration, the bull playbook activates (dip-buy +0.54/58 measured) with first entries at HALF size until forward confirmation.
- False-flip cost asymmetric: re-entering bear posture is free (cash), so flip threshold biased conservative.
## Status: 0/7 signals currently engaged (Dec-28 01:40) — deep bear confirmed, BTC28d -18.2%, FNG 13, rallies feeble and fading.

## BUILD-LOG — first run self-caught artifacts (01:45, do NOT trust current outputs)
First detector run reported 3/7 signals engaged — INVESTIGATED AND REJECTED as artifacts:
1. sig2 "accumulation" (72h vol-ratio 0.61) is contaminated by the single violent bounce off the 48.8k low — one short-squeeze rally's up-volume dominates any 72h window containing it. 24h window shows 1.14 distribution. Window-choice artifact, not accumulation. FIX NEEDED: signal must require PERSISTENCE (ratio < 0.85 in 3+ consecutive non-overlapping 72h windows) — a single bounce cannot fake sustained accumulation.
2. sig4 "rally holding" 7-day hold window too short — Dec-05 rally faded over ~2 weeks; a 7d check passes before the fade completes. FIX: extend hold-verification window to 14d.
3. Volume units unvalidated (hourly vol means of 0.2-0.4k look wrong for BTC) — units bug possible. FIX: validate units before any volume-based signal counts.
LESSON (recursive): the measurement-cascade discipline applies to measurement tools themselves. Detector marked UNVALIDATED — no output counts until fixes land and outputs are sanity-checked against manual measurement. This catch took <10 minutes because tonight's cascade trained the reflex.

## LIVE STATE CORRECTION (02:10) — the detector caught what the narrative missed
The macro-anatomy claim "all bear rallies faded to new lows" is stale for the CURRENT rally: Dec-23 rally base 46,674 → peak 50,422 (+8.0%), now 5 days old and price 49.0k still holds above base+2% (47,608). This rally has NOT faded. Tonight's grind to 48.8k is a pullback WITHIN the rally structure, not a new low. The tape is at a measured decision point: if 47.6k holds through day-7 (Dec-30), sig4 engages as the first genuine flip signal; if it breaks, the faded-rally pattern extends to 4/4 and continuation confirmed. n_signals interpretation must use non-overlapping rally detection (117 detections = overlapping windows of few distinct rallies — detector dedupe needed, but the most-recent-rally verdict is sound). This is the regime-flip framework working as designed: structural evidence correcting narrative drift in real time.
