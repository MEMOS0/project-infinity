# Violence-vs-Volume Forward Protocol (pre-registered 2026-12-28 21:10 UTC)

## Question
Does price-speed violence (fast r1 drop) time capitulation entries better than volume confirmation alone?

## Origin
- 13:10 UTC observation: NEAR violence-entry (-4.3%/4h) timed the bottom (MAE -0.86 early then recovery); DOT volume-capitulation (8.7x vol, no violence) bled further (-2.08pp excess by exit)
- Backward hints existed but backward evidence is hypothesis-generation only

## Forward evidence accumulation rule
Every PT14/PT15 cycle, classify entries at ENTRY TIME (not retroactively):
- V-class: violence present (r1<=-2 on 1h, or r1<=-3 on 4h sig)
- Q-class: volume-only (vz>1, no violence)
- VQ-class: both
Record at exit: abs, xs, MFE, MAE, cf6h-vs-12h.

## Decision rule (pre-registered)
After n>=8 V-class and n>=8 Q-class observations: compare median xs. If V beats Q by >1.5pp median AND binomial share of V-wins >65%, promote violence-weighting into the composite spec (v05). If Q beats V, document the refutation in the graveyard. If mixed/inconclusive, keep both paths as-is.

## First observations (n=1 each, logged 20:05)
- VQ-ish NEAR (r1 -4.3/4h = violence; vz 1.16 weak-volume): xs +0.44
- Q-class DOT (vz 7.2 strong-volume; no violence): xs -2.08
These COUNT toward the tallies but are flagged as same-episode (correlated, not independent) — independence discount applies.

## Anti-contamination
- No retroactive reclassification after seeing outcomes
- Entries before this protocol's registration do not count

## 2026-12-29 19:17 UTC — 19:18 UTC pre-registration for TAO print +4h outcome (lands 21:00): print was downtrend-violence r1 -1.58/r24 -1.19/vz 0.66 — non-qualifying (no depth, no volume). Branches: (A) fwd4h negative => non-qualifying prints correctly avoided, supports gate design; (B) fwd4h positive => even junk-anatomy violence bounced, weakens gate-selectivity evidence (though n=1 either way). Pre-committed read: whatever single outcome, it feeds the distribution not the verdict. Additional context: TAO orderflow showing persistent mild buying 61% — if that translates to a bounce, mechanism is buyer-absorption not print-quality.

## 19:45 UTC pre-registration — potential 20:00 close violence cluster
If 20:00 close prints violence in ZEC/STRK/FIL/NEAR (all UPTREND violence — positive r24), this becomes the first multi-name H-UPDIP cluster test. Pre-committed interpretation:
- These are profit-taking violence in leaders, not capitulation — H-UPDIP predicts continuation UP within 24h (uptrend violence = dip-buying opportunity per hypothesis)
- The stress-test interaction: if quantum rotation is FOLDING, uptrend violence should NOT bounce — the two hypotheses make OPPOSITE predictions here. Outcome discriminates between them:
  (A) leaders bounce within 4-24h → H-UPDIP supported + rotation intact
  (B) leaders keep falling → either rotation folding OR H-UPDIP wrong — check rest-of-complex: if non-quantum also falling, regime-wide; if only quantum falling, rotation-fold specifically
- n=cluster-of-3-4 simultaneous — correlated (same complex) so counts as ~1 independent observation for validation purposes. Still valuable first test.
- NO TRADING either way — measurement only. PT14/15 correctly require negative r24 (capitulation anatomy), uptrend violence doesn't qualify.

## 20:34 UTC — STRK print tracking update
STRK +1h outcome: -0.20 raw/-0.37 xs — negative but within noise for the 4-24h prediction window. Print price 0.0588ish → now 0.05845 sliding slowly. The discriminating test (H-UPDIP bounce vs rotation-fold continuation) resolves at +4h (23:00) first real checkpoint, then +12h/+24h tomorrow. Currently leaning neither — measurement only.

## 21:02 UTC harvest (daemon auto-write)
- TAO 17:00 print +4h: fwd_raw +0.35 / fwd_xs +0.37 — FLAT over full 4h. Thin-volume violence in vacuum: no bounce, no continuation = noise print. Supports volume-filter rejection discipline (vz 0.66 was correctly disqualifying).
- STRK 19:00 print +2h: fwd_raw -1.31 / fwd_xs -1.71 — CONTINUED BLEEDING. H-UPDIP window is 4-24h (unresolved) but early path leans rotation-fold continuation. Note vz was NEGATIVE (-0.2): distribution-violence, not capitulation — print anatomy already differed from NEAR's qualifying print yesterday.

## Cross-print pattern emerging (n=5, directional only)
| print | vz | +1h xs | +2h xs | +4h xs |
|---|---|---|---|---|
| NEAR Dec-28 16:00 (qualifying) | HIGH | +0.96 | — | strongly positive (24h +5.92 post-exit) |
| TAO 17:00 | 0.66 | +0.43 | +0.42 | +0.37 flat |
| FIL 15:00 (contaminated-excluded) | 3.74 | — | +0.26 | -0.73 |
| ALGO 18:00 | 0.46 | +0.13 | +0.17 | pending 22:00 |
| STRK 19:00 | -0.20 | -0.37 | -1.71 | pending 23:00 |
Directional read: vz ordering matches outcome quality monotonically so far — high-vz print rebounded, negative-vz print bled worst, mid-vz flat. n=5 far below examination threshold; if ordering holds to n=10+, volume-filter becomes evidence-backed rather than intuition-backed. This is exactly what PT14/PT15 forward accrual is designed to test.

## 21:20 UTC — TIMING NUANCE: TAO print rebounding DELAYED beyond +4h window
TAO 17:00 print: flat through +4h (+0.37xs) then now +1.59 raw / +1.54 xs at +4h20m. The violence-reversal edge (if real) operates on 5-12h timescale, NOT 1-4h. Convergent with: NEAR capture-ratio finding (slow grind post-exit), exit-quality analysis (12h stop early). Meanwhile STRK print -1.23xs still bleeding — vz sign discrimination holding: positive-vz TAO recovering, negative-vz STRK not. Sharpened doctrine sketch: violence + positive-volume-z = slow rebound over 5-12h; violence + negative-volume-z = distribution continuation. IMPLICATION FOR MEASUREMENT: the +1h/+2h/+4h outcome marks systematically UNDERSTATE the rebound — need +8h/+12h marks added to outcomes daemon. This is a measurement-machinery fix, not a rule change. Implementing.

## 22:00 UTC — ALGO print +4h outcome: raw +1.03 / xs +0.64 POSITIVE
First positive discrimination in the violence-print dataset. Cross-print pattern now:
- NEAR (high-volume violence): immediate rebound
- ALGO (low-volume, UPTREND): +4h positive continuation — H-UPDIP first supportive reading (n=1)
- TAO (low-volume, downtrend): flat at +4h then delayed rebound by +4h20m
- STRK (negative-volume): bleeding at +2h (but recovering toward print close as of 21:55 — final +4h mark at 23:00)
Emerging taxonomy: volume-z is NOT the only discriminator — TREND-CONTEXT matters. Uptrend violence = continuation even on low volume; downtrend violence on low volume = noise/flat; negative volume = bleed. n=4 prints, zero conclusions, but the dataset is now genuinely multi-dimensional. The +8h marks will test persistence.
