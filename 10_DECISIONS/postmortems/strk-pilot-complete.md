# STRK PILOT COMPLETE POSTMORTEM — machine-generated

## outcome
- First half closed manually at 0.06539: +$0.273 net on that leg.
- Runner auto-closed at structural invalidation 0.0636 after 1m low 0.06339: -$0.008 net on that leg.
- Net STRK experiment: approximately +$0.265 before considering remaining opportunity cost; small positive but process-rich.

## what worked
1. Early recognition of funding persistence + catalyst implementation narrative produced a fast impulse.
2. Manual half de-risk after the high-volume impulse failed below resistance was validated: post-exit price fell below the partial price.
3. Structure-aware trailing to 0.0636 protected most of the runner gain/avoided the original wide 0.0605 risk.
4. Guardian wick integrity worked: the auto-close triggered on 1m low rather than waiting for a sampled close.

## what did not work
1. Vote/catalyst narrative was already crowded (~91% FOR), so upside surprise was limited.
2. Supply-discipline research showed STRK is not a long-term clean scarcity asset under current staking minting.
3. Negative funding persistence was not enough to overcome sell pressure after the first impulse failure.

## key measurement lesson
The trade made only a small profit, but the exit framework materially improved outcome versus passive holding. This is exactly the type of marginal process edge that compounds: entries remain uncertain, exits become progressively evidence-driven.

## important correction after tick inspection

The runner stop was only ~0.85x 1h ATR below the pre-wick area, and the breach occurred as a single 92k-volume one-minute wick to 0.06339 followed by immediate recovery toward 0.064. Therefore the auto-close cannot yet be called validated risk management. It may have been a stop-run/noise exit. The correct lesson is subtler: structure-aware trailing is right, but structure alone is insufficient if the stop distance is below roughly 1x ATR or if the level is obvious stop liquidity.

## forward rule refinement
For future low-cap narrative pilots:
- partial on first impulse failure remains valid
- runner should be small when catalyst is already consensus
- negative funding can justify a runner but not override structural failure
- sell-the-news time stops should remain pre-registered before event deadlines

## interim counterfactual update — runner exit currently looks costly

At the latest post-exit check, STRK traded roughly +3% above the 0.0636 runner exit. Combined with the single high-volume wick and stop distance of only ~0.85x 1h ATR, the runner exit increasingly looks like a noise/stop-run casualty rather than clean thesis invalidation. This does not prove re-entry was correct, but it strengthens the structural rule already applied to VVV: trailing stops must satisfy both structure and ATR/noise distance.

The decision to disable generic lower-wick auto re-entry remains supported; the failure here is stop placement, not necessarily proof that every reclaim is bullish.

## stop-rule replay validation

Replay of the exact 1m candles around the runner exit shows the stop was hit only by a single 08:01 wick to 0.06339; the lowest 1m close in the window was ~0.06415, safely above the 0.0636 stop. The new ATR-aware close-confirmation rule would not have exited the position. This is direct evidence that the runner stop was noise-sensitive, not just a plausible post-hoc story.
