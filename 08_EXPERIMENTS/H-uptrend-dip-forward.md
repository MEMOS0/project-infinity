# H-UPDIP: violence-in-uptrend dip-buying — candidate hypothesis registered 2026-12-29 18:20 UTC

## Trigger observation (NOT evidence)
ALGO Dec-29: violence-approach to -1.2% hourly while r24 +10% strong uptrend → reversed +6% in 2h. Buying the violence dip in a strong coin would have been very profitable.

## Hypothesis (forward-testable)
When a coin with r24 > +5% prints r1 <= -1.5% violence on elevated volume, buying the candle close beats BTC over +4h/+12h by a positive median margin.

## Guards
- n=1 trigger excluded from validation sample (ALGO Dec-29)
- Needs >= 8 forward instances before sizing consideration
- Must compare against violence-in-DOWNTREND (the PT14/15 target zone) — which performs better?
- Interaction with quantum-rotation: currently all strong-r24 coins are quantum — is this a quantum-beta effect in disguise? Control by measuring non-quantum strong coins separately.
- Graveyard check: this is NOT breakout-chasing (buying strength high); it's buying weakness WITHIN strength. Different pattern, but related failure modes possible.

## Measurement
violence-prints logger already captures r24 context per print. Outcomes auto-reconstruct at +4/12/24h. Zero additional infrastructure needed — the prints with r24>+5 ARE the sample, qualifying or not.

## Pre-measurement interpretive caveat — registered BEFORE the 03:00 h8 mark (02:48 UTC)

The STRK 19:00-print h8 measurement will very likely print strongly positive (+6-9% raw). CAUTION on attribution: this instance is triply confounded — (1) squeeze dynamics (funding -4.8bp/8h extreme, positioning-driven not dip-driven), (2) quantum rotation beta, (3) vote-catalyst aftermath. A positive h8 does NOT cleanly validate the uptrend-violence-dip mechanism because the recovery driver is unambiguously the squeeze, not generic dip-buying. Per the guards: this instance counts in the tally but must be flagged `confounded: squeeze` in analysis. Clean instances needed: violence-in-uptrend prints in coins WITHOUT concurrent squeeze/catalyst mechanics. Conversely if h8 had printed negative it would have been strong evidence AGAINST — asymmetric evidentiary weight acknowledged honestly.
