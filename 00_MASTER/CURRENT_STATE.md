# CURRENT STATE — 2026-12-27 03:32 UTC

## active mandate
PROJECT INFINITY active-trading/paper-trading mandate. Never stop research/monitoring unless owner says stop. Real-money trades require explicit approval; no leverage/futures/withdrawals/new deposits.

## portfolio snapshot
- cash: $99.20
- positions:
- TAO qty 0.268558 entry 185.9 inv 181.0 t1 200.0
- NEAR qty 22.179032 entry 2.251 inv 2.14 t1 2.6
- latest prices: {'TAO': 181.65, 'NEAR': 2.231, 'ZEC': 803.6, 'BTC': 49262.1, 'ALGO': 0.107}

## active automation (all singleton-protected)
- collector.py: spot prices/spread/volume every 5min
- guardian.py: invalidation auto-close + edge-triggered setup alerts every 1min; now watches ALGO triggers too
- flow_collector.py: orderbook spread/depth/trade aggression every 15min
- intents_health_collector.py: NEAR Intents denominator/operational health every 30min
- catalyst_daemon.py: catalyst RSS/primary-source scan every 15min
- derivatives_collector.py: funding/open-interest snapshots every 15min
- multi_flow_collector.py: OKX+Coinbase+KuCoin venue microstructure every 15min
- feature_builder.py/outcome_labeler.py: unified intuition feature/label dataset

## current decision state
- TAO: hold while above inv 181. Independent thesis partially rehabilitated by burn + validator ML-DSA migration, but user wallets not fully PQ and burn partly priced. Anthropic catalyst downgraded: research acceleration, not operational break.
- NEAR: hold above inv 2.14. Funding-squeeze interaction supports existing position: negative funding + prior24h down historically strongest conditional subset. Operational risk exists but denominator evidence neutralizes worst interpretation.
- ZEC: no entry yet. Wait zone-A 755-775, breakout >825 + volume, or absorption confirmation. Vote is Tuesday Dec-29 20:00 UTC, ambiguous event risk not simple bullish catalyst.
- ALGO: SETUP-5 conditional. Trigger only official mainnet vote/release scheduling OR 4h close >0.115 + volume OR pullback 0.098-0.101 with contraction. $25 max initial due illiquidity.
- STRK: SETUP-6 conditional. Strongest quantum-theme performer; wait breakout >0.0685+volume, pullback 0.052-0.055, or post-unlock absorption. Major mid-Jan unlock risk.

## latest research additions
- `10_DECISIONS/analysis/strk-pre-research.md`: STRK missed-opportunity correction; quantum/AI L1 catalyst but heavy unlock risk.
- `10_DECISIONS/analysis/near-valuation-critical-audit.md`: NEAR retained-revenue valuation ~118x annualized, not ~21x gross-fee framing.
- `03_MARKET_INTELLIGENCE/venue-representativeness-audit.md`: OKX only 3-6% volume; orderflow requires cross-venue agreement.
- `02_RESEARCH/privacy-regulation-correction.md`: KuCoin Dec-31 is withdrawal close not fresh trading delisting; EU AMLR uncertainty applies to ZEC too.
- `02_RESEARCH/fed-minutes-pre-event-matrix.md`: January hike already ~86-88% priced; dovish surprise is asymmetric positive.

- `02_RESEARCH/funding-prior-move-interaction.md`: negative funding is bullish only after prior24h decline; not after prior rise. P-012 registered for NEAR.
- `02_RESEARCH/quantum-basket-leadlag-microstudy.md`: basket co-moves contemporaneously, then mean-reversion/rotation by lag4; ALGO idiosyncratic.
- `10_DECISIONS/analysis/algo-pre-research.md`: ALGO credible January PQ catalyst but no mainnet vote yet; thin liquidity.
- `10_DECISIONS/analysis/zec-cdrgp-vote-deep-dive.md`: revealed ballots favor infrastructure and reject many large retroactive security payouts; vote timing corrected to Tuesday.
- `10_DECISIONS/analysis/tao-independent-thesis-check.md`: TAO burn/PQ validator migration real independent catalyst.

## immediate watchpoints
- TAO inv 181 (guardian auto-close)
- NEAR inv 2.14
- Monday Asia 00:00-08:00 UTC Dec-28: P-005 resolution window
- Tue Dec-29 20:00 UTC: ZEC CDRGP vote close
- Wed Dec-30 19:00 UTC: Fed minutes
- Dec-31: KuCoin XMR withdrawal close (downgraded: trading already ended Nov-30)


## 2026-12-27 04:08 UTC — post-TAO-stop state
- PT1 value about $197.56: cash $147.77, only open position NEAR 22.179 @2.251 (value ~$49.8). TAO fully closed after invalidation wick 180.98 <=181; realized trade loss about -$2.23 across two exits.
- Guardian upgraded: stop breaches now use recent 1m candle lows rather than only point-in-time ticker samples. Profit-protection alert added at +2% unrealized gain.
- Parallel portfolios live under watchdog: PT2 passive BTC ~$200.39, PT3 cash $200, PT4 ~$197.12 with realized -$1.57 after invalid duplicate cleanup, PT5 cash $200.
- Watchdog now monitors/restarts 14 data/trading daemons every 5 minutes; first cycle zero missing.
- Market snapshot: TAO 181.45, NEAR 2.245, ZEC 808.8, BTC 49396, ALGO 0.1074, STRK 0.06168.
