# ETH Hegota/ACDE measurement protocol (pre-registered 2026-12-28 01:08 UTC, event Dec-29 14:00 UTC)

## Setup facts at registration
- ETH currently ~1574, weak-composite tonight, corr 0.91 with BTC (pure beta tonight)
- ACDE (All Core Devs) calls rarely move price directly but Hegota upgrade scoping could include account-abstraction/EOF/fork-timing news with narrative weight
- Measurement infrastructure: dec29_catalyst_capture daemon already baselining ETH/STRK/TAO/SOL/NEAR/BTC every minute

## Pre-registered measurements
1. Baseline: ETH price at 13:30 UTC (T-30min) + orderbook depth/funding state
2. Windows: +1h/+4h/+24h BTC-excess after 14:00
3. Key comparison: does ETH outperform BTC in the 4h following ONLY if material upgrade news drops (news-contingent branching — classify post-hoc by what actually announced, but the classification RULES pre-registered: material = new fork date, major EIP inclusion/exclusion surprise, or security incident; immaterial = routine scoping/timing confirmation)
4. Prediction-market-style discipline: no positions pre-event (thin edge, high noise) — measurement only

## Pre-registered hypotheses
- H-A: immaterial outcome (base case 70%) — ETH tracks BTC within +-0.5% through the window
- H-B: if material positive — ETH +1-3% BTC-excess within 4h but FADES by 24h (sell-the-news per implementation-upgrade cycle documented in memory)
- H-C: if material negative (delay/exclusion) — ETH -1-2% BTC-excess with slower recovery than BTC
