# Taoswap subnet-alpha lending flow — first read Dec27

A new `tao-lending-flow-shadow` daemon now forward-tracks individual subnet-alpha lending openings. Mechanism correction is essential: these are alpha positions, not TAO-price longs/shorts.

Initial backfill caveats: page-limited, clustered, and not enough independent events. Still, first measurements are informative:
- raw short openings with1h label: n39 mean alpha return -0.73%, only11 positive — apparently strong downward continuation/impact
- after thinning same-subnet events by2h: n23 mean flips to +0.32% because of one huge +17% outlier, but median remains -0.10% and only7/23 positive
- buy-long openings: thin n47, fwd1h mean -0.06%, median ~0,23 positive — no obvious immediate long-edge

Interpretation: subnet-alpha shorts may have modest negative impact/continuation, but the unthinned result is heavily inflated by clustering. Large openings can also print zero when pool liquidity/price data is thin. This is a promising primary-source telemetry stream, not yet a trading rule. It cannot be executed in PT1 because subnet alphas are outside the OKX spot universe, but it can sharpen TAO ecosystem/value-accrual interpretation.

## Classification correction — atomic MEV contamination
After adding `positioning_class`, visible rows classify as: 30 atomic same-block,85 closed-nonatomic,72 open/unknown,19 unclassified because no longer visible. Forward outcomes are noisy and small; there is currently no robust directional edge in any class. The earlier opening-based analysis is superseded: raw openings must not be interpreted as positioning. Future analysis should exclude atomic same-block rows and separately require positions to remain open at least1h.
