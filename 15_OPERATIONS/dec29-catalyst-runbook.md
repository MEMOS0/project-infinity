# Dec29 catalyst measurement runbook — ETH Hegota / STRK vote

## Purpose
Measure event impact without hindsight narrative. No automatic trade. Entries require separate committee and executable setup status.

## Pre-event baseline
For each asset, record 6h/1h pre-event:
- spot price and BTC/ETH ratio
- funding print and current forecast funding, normalized bp-per-8h
- OI USD and 6h/24h OI change
- aggressive buy share and multi-venue depth
- spread/depth execution cost
- pre-event return vs BTC: priced-in measurement

## ETH Hegota / ACDE
Open predictions:
- P-018: at least partial Hegota PQ spec freeze or explicit freeze decision.
- P-022: ETH/BTC higher 72h after decision window.

Scoring outcomes:
1. explicit freeze/spec decision
2. partial progress/no freeze
3. delay/no decision

Post-event labels: +1h/+4h/+24h/+72h ETH raw, BTC-adjusted, and ETH/BTC ratio. Separate implementation progress from price reaction. A positive decision with no price response implies already priced or low value-accrual salience; positive price response without decision is narrative/positioning noise.

## STRK merged-mining vote
Open prediction:
- P-020: after poll closes/passes, STRK underperforms BTC over following24h because outcome is priced/crowded.

Scoring outcomes:
1. passes
2. fails
3. delayed/unclear

Post-event labels: +1h/+4h/+24h/+72h raw and BTC-adjusted. Also track funding normalization: if extreme negative funding persists despite passing, do not assume squeeze is exhausted.

## Decision rules after measurement
- Do not chase the first 15m candle.
- If event is positive but price already outperforming pre-event, wait for retest/acceptance.
- If event is positive and price does not respond within4h, treat as priced-in/low-salience.
- If event is negative/delayed and price holds with negative funding, measure absorption but do not automatically buy.

## STRK pre-event scenario matrix
Current positioning input (Dec27 evening): chronic extreme negative funding (~-4 to -5bp/8h), OI rising modestly, price flat/slightly firm. This can mean either crowded-short squeeze fuel or informed bearish positioning into unlock/catalyst. Because STRK's historical negative-funding evidence is fat-tail/unstable, funding alone is not a buy.

Scenarios:
1. Vote passes + funding normalizes + price pops into resistance: likely sell-the-news; supports P-020.
2. Vote passes + funding remains extreme negative + price fails to rise: bearish absorption/low salience; do not squeeze-chase.
3. Vote passes + price holds retest with spot/depth confirmation: possible continuation, but needs fresh committee.
4. Vote fails/delays + price holds: strong absorption signal, measure but do not auto-buy.
5. Vote fails/delays + price breaks support: confirms crowded-short information advantage; no long.

## Pre-event priced-in check — Dec27 20:45 UTC
### STRK merged-mining vote
The vote/poll was already public before the weekend, with ~91% support widely reported Dec25-27. From Dec25 12:00 UTC to Dec27 ~20:45 UTC, STRK fell about4.0% while BTC fell about0.3% — roughly -3.7pp BTC-adjusted. The initial Christmas pump has already faded. This strengthens the sell-the-news/absorption concern and means a positive vote outcome is unlikely to be new information.

### ETH Hegota/PQ scheduling
Post-quantum account changes/scheduling were already reported around Dec19-21. From Dec21 13:00 UTC to Dec27 ~20:45 UTC, ETH rose about7.6% but BTC rose about11.0% — roughly -3.4pp BTC-adjusted. Implementation progress has not translated into ETH/BTC leadership so far. This supports the weak direct monetary value-accrual thesis and means P-022 requires actual post-decision relative strength, not just positive technical news.

### STRK positioning update — 20:17 UTC
Funding remains extreme negative (~-4.8bp/8h), but OI is slightly falling (~$18.28m→$18.17m over the last hour) rather than building, while perp premium remains negative (~-9bp). This is not yet a visible short-covering squeeze. It looks more like persistent bearish/perp discount positioning with marginal deleveraging. No long.

## Pre-event funding update (Dec-27 23:40 UTC)
STRK funding normalized to -0.98bp/8h (from chronic -4/-5bp extremes) as price bled -10.4%/72h. Squeeze fuel partially burned off BEFORE the vote — the chronic-negative-funding squeeze thesis is weaker than it was. This shifts scenario probabilities: less squeeze upside if passes, and failure/no-decision downside less cushioned by short covering. P-020 (post-vote underperformance) unaffected directionally. Re-measure funding tomorrow 12:00 UTC pre-event.
