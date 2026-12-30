# Funding-edge horizon curve — Dec-27 15:20 UTC

Question: does negative-funding edge appear inside our primary 1-4h execution horizon, or only at 24h?

Method: funding prints aligned to hourly candles; forward open-to-open returns at 1h/4h/8h/24h. Events overlap and are regime-clustered; hypothesis refinement, not proof.

## Key findings
- **TAO negative funding:** 1h mean +0.23/win61%, 4h mean +0.28/win65%, but 8h median negative; strongest only by 24h. Below -1bp improves materially by 24h (n15 mean +2.61/win80%).
- **SUI negative funding:** broad negative is weak at 1-4h. Below -1bp looks strong at 4h/24h but n6 only.
- **PEPE negative funding:** broad negative is small positive at 1h/4h, but below -1bp is essentially flat at 4h (mean +0.03%, win52%). The favorable PEPE evidence is mostly a 24h/right-tail phenomenon, not a clean 1-4h edge.
- **ZEC negative funding:** weak/mixed; median outcomes poor by 8h/24h.
- **VVV negative funding:** positive horizon curve, but positive funding is also positive because VVV trended; funding is not separating much.
- **STRK negative funding:** weak at 1-4h, positive mean only later and heavily trend/event-confounded.

## Trading consequence
Negative funding is generally **not** a high-quality standalone 1-4h entry signal. It may be a position-management/background condition or a 24h probe condition, but it does not justify aggressive short-horizon entries by itself. PEPE SETUP-22 was therefore structurally mismatched to our primary horizon; its failure/weakness is evidence, not bad luck.

Future funding entries must specify whether they are:
1. short-horizon acceptance trades with independent orderflow proof, or
2. patient 24h measurement probes with wider structure-aware exits.
Mixing those two horizons is forbidden.

## Cost-adjusted consequence
The apparent 1-4h gross edge is mostly below realistic roundtrip cost:
- TAO broad negative fwd4 mean +0.28% — roughly breakeven at best after 0.30-0.45% roundtrip cost.
- PEPE broad negative fwd4 mean +0.21%, below -1bp fwd4 mean +0.03% — negative net expectancy after cost.
- SUI broad negative fwd4 mean +0.21% — negative net after cost except perhaps tiny extreme bucket, which is only n6.

Therefore broad negative funding as a standalone 1-4h long entry is effectively refuted on cost-adjusted expectancy, even where gross mean is slightly positive. Surviving variants must either target 24h with wider geometry or require independent acceptance/orderflow confirmation.
