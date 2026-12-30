# SOURCE REGISTRY — quality and regime usefulness

Ratings: access reliability / informational value / latency / bias risk. Updated as sources prove or fail usefulness.

| source | current use | strengths | weaknesses | regime usefulness |
|---|---|---|---|---|
| OKX public candles/tickers | price/action/backtests | reliable machine data, broad alts | venue not dominant in all assets | all regimes |
| Binance public candles | execution benchmark, broad liquidity proxy | deep liquidity, familiar cost model | some assets absent (VVV spot) | liquid majors |
| DefiLlama fees/revenue | protocol revenue momentum | comparable cross-protocol series | gross fees vs retained revenue ambiguity; for VVV it only measures on-chain buyback/burn, not total usage revenue | fundamental rotations |
| VeniceStats API | VVV usage/staking/burn/vesting | rich primary on-chain time series, near-real-time, weekly report API | community-run analytics, methodology must be understood metric-by-metric | VVV position management and demand/supply imbalance |
| NearStats API | NEAR Intents volume/usage/asset flows/confidential TVL | combines NEAR first-party totals, Explorer, DefiLlama checks, live generated JSON, route/chain/user metrics | first-party confidential components may be opaque; privacy-route signals are not confirmed confidential transaction counts; public-sample endpoints are not total volume | NEAR adoption trend and thesis validation |
| ZecZcash ZCSH CSV | ZEC ETF flows | clean CSV, daily settled T+1; first study: outflow next-day mean -0.71% vs inflow>=$5M +2.29% | one-day lag, weekend gaps, causality/reflexivity confound | institutional bid/regime confirmation, not standalone trigger |
| ZecBlock/ZcashWatch | ZEC issuance/halving/network stats | chain-observed subsidy, daily issuance, lockbox allocation | secondary dashboards; must cross-check against ZIPs for consensus details | ZEC structural supply modeling |
| tokenomics/unlock aggregators | unlock risk | forward supply schedule | figures conflict; continuous emissions vs cliffs can be misread | pre-event risk only |
| TokenRadar/Tokenomist/Blockworks | tokenomics cross-check | quick supply/unlock discovery | inconsistent methodologies | initial screen, never sole evidence |
| delvingbitcoin | PQ/security catalysts | high-signal technical discussion | very early, often not market-relevant | structural migration research |
| project governance forums | catalyst calendars | primary-source detail | low frequency, noisy threads | event preparation |
| mainstream skeptical press (Ars/WIRED/Register) | narrative temperature | good contrary signal / hype absence check | often dismissive or late | narrative maturity measurement |
| crypto news outlets | attention/catalyst discovery | fast broad coverage | promotional bias, shallow causality | attention regimes, not proof |
| X/Twitter snippets via search | positioning/narrative | immediate sentiment | manipulation/noise/bots | short-term attention only |

## active measurement rules
- No source is treated as predictive until its observations are linked to labeled outcomes.
- Source usefulness is regime-tagged, not global.
- Conflicting supply/unlock data must be cross-validated before changing position risk.

## 2026-12-27 source-quality additions
- Symbolic Software: high-value technical audit source for formal-verification claims; skeptical but evidence-specific. Useful for cutting through proof-theatre narratives.
- Schneier on Security: high-quality amplifier/filter for cryptographic consensus, but not primary evidence; use as signal that criticism has reached mainstream security discourse.
- Unchained: good mainstream crypto distribution monitor; useful for measuring when technical disputes reach broader market audience.
- VeniceAI official/Bankless: necessary for tokenomics schedule; official claims must still be verified onchain because emissions rate is owner-set, not hard-coded.
- NSA press releases: primary high-credibility source for cryptographic-transition urgency; use exact wording, do not extrapolate to immediate practical breaks.
- Axios: useful mainstream interpreter of government/AI-lab cryptographic disclosures; separate confirmed facts from speculative framing.
- ZecStats public API — free no-key JSON/CSV Zcash network data; full shield/deshield daily flow CSV since 2026-06-29, live summary, CC BY 4.0. Useful for ZEC specialist flow research; requires timestamp alignment and regime-stability checks. Added after inverse-flow study.
- Ethereum Foundation Blog — primary source for EF research priorities, PQAI status, devnets, parameter freezes, and EthBench. High informational value for structural catalysts; still distinguish organizational priority from shipped mainnet code.
- The Block — useful fast secondary source for dated protocol-catalyst windows such as Hegota spec finalization; verify against EF/core-dev primary material before sizing trades.
- pq.ethereum.org updates — curated primary Ethereum PQ decision log; best source for exact Hegota/Izar/ACDE/ACDC status and for distinguishing targeted dates from guaranteed outcomes.
- Federal Reserve FOMC calendar — primary source for meeting/minutes dates; use instead of remembered macro dates. Dec-30 2026 minutes confirmed.
- Sui Blog / sui.io/post-quantum — primary source for ML-DSA mainnet status, wallet rollout timing, and implementation caveats.
- Lookonchain website feeds — high-value machine-readable smart-money/onchain discovery layer. Exact `datePublished` exists in page metadata, but underlying transactions may be many hours older; use for discovery and publication-response measurement, never direct causality without chain reconstruction.
- mempool.space API — reliable free BTC address/transaction reconstruction. Useful for whale-address telemetry and exact flow timing; labels still do not imply smart timing.
- Basescan — high-value Base-chain transaction reconstruction and token-holder inspection. Use for primary validation of EVM smart-money claims; scraping is slower/fragile compared with RPC.
- Base public RPC endpoints — useful for continuous ERC20 balance/supply telemetry such as VVV/sVVV/diem; rate-limited, so collect sparse snapshots rather than block scanning.

## Google News RSS — amplification/timing discovery
Useful for locating syndicated crypto-media timestamps and headline framing, but not reliable as a primary catalyst timestamp. Example Dec27 TAO: BigGo amplification appeared around17:58 UTC explicitly after TAO had already risen4.3%, while the original Musk/Grok linkage was public >24h earlier. Use Google News to reconstruct the amplification chain, never as proof of information freshness.

## Lookonchain embedded screenshots — partial primary-flow reconstruction
Even when Arkham blocks direct entity access, Lookonchain detail pages sometimes embed screenshot images with useful age labels, counterparties, value sizes, and partial addresses. These images can reconstruct approximate transaction sequencing without bypassing access controls. Example Dec27 BTC→ETH whale: screenshots showed Stakefish batch deposits ~15h pre-publication and THORChain Router inflows ~3-13h pre-publication, proving the flow was mostly pre-publication. Treat as approximate visual evidence, not exact chain timestamps.

## Taoswap primary API/docs — added Dec27 evening
- `https://api.taoswap.org/llms.txt` and `https://docs.taoswap.org/trade/shorts/` are high-value primary sources for Bittensor subnet data and lending mechanics.
- Critical mechanic: lending shorts/longs are subnet-alpha positions, not TAO-price positions. Use for subnet flow, collateral locking, interest burn, and ecosystem value-accrual analysis.
- `subnet-price-history` supports minute resolutions (`1,5,15,30,60,240`) and prices alpha in TAO, enabling direct alpha-vs-TAO forward measurement.
- Position-level lending API can be forward-tracked, but events are clustered and often MEV/arbitrage-like; thin by subnet/time before inference.

## Subtensor primary-chain RPC — added Dec27 evening
- HTTPS RPC `https://entrypoint-finney.opentensor.ai` supports standard Substrate methods (`chain_getHeader`, `chain_getBlockHash`, `state_getRuntimeVersion`).
- Use it to verify whether a GitHub runtime release is actually live; release text can lag/lead chain state. Runtime v603 example: GitHub said “awaiting signatures”, but chain state already progressed to spec603 minutes later.
- Aura pre-runtime digest slot numbers can estimate activation timing when block timestamp decoding is unavailable.
- High-value primary source for TAO catalyst verification; preferable to social/news reposts.

## Taoswap lending/explorer endpoint lessons — Dec27 evening
- `/v1/lending/overview/` gives open positions, collateral, proceeds, interest burned and switches/params.
- `/v1/lending/stats/daily/` gives daily opens/closes/proceeds/open proceeds; use it for adoption trends but never raw turnover alone.
- `/v1/lending/positions/` includes opened/ended block/time and realized PnL; same-block open-close share is the key MEV contamination control.
- `/blocks/{block}/extrinsics/` can prove sandwich ordering directly. Example block9816380 showed leveraged short open before a large unstake and close after it.
- `/subnets` provides rich market/emission/liquidity/holder data; now collected every10m in `tao-subnets.jsonl`.
- Taoswap subnet `price_evolution_h_1/h_24/d_7` fields are percentage-point units (e.g. `4.18` = +4.18%), not decimal fractions. `moving_price` is not a reliable fixed-horizon prior close and should not be used to reconstruct exact 1h returns. [verified 2026-12-27]
- TAO supply accounting critical distinction: `SubtensorModule.TotalIssuance` is gross ever-minted TAO and does **not** fall when TAO is burned; `Balances.TotalIssuance` is actual TAO in existence and does fall. Taoswap `total_issuance_tao` appears closer to gross Subtensor issuance, so do not use its lack of decline to deny the burn. Verify burn with `SubtensorModule.TotalTaoBurned` or trackers that cross-check the Balances/Subtensor gap. [verified 2026-12-27]
- High-quality TAO burn trackers: `https://taoburn.live/` and `https://shizzyunchained.com/subnet-news/tao-burn`; both describe direct chain-storage reads of `TotalTaoBurned`, `Balances.TotalIssuance`, and per-block burn counters. Use them as secondary derivatives of primary chain state, not independent verification by themselves. [added 2026-12-27]
- `https://bittensor.ai/explorer/runtime/{spec}` is a high-value primary-derived runtime explorer: it reports enactment block, upgrade extrinsic/event, first block/time, runtime APIs, and exact metadata/call/storage diffs. Use it instead of expensive manual RPC scanning for runtime activation studies; still treat as derived secondary indexing and cross-check critical claims against chain RPC when possible. [verified 2026-12-27]

## Google DeepMind blog RSS — added Dec27 21:35 UTC
`https://deepmind.google/blog/rss.xml` is a primary-source feed for Gemini/AI-safety/model-capability posts. Added to `catalyst_watch.py` after the Dec27 cryptanalysis-safeguards post was first discovered through slower secondary/search channels. High priority for AI-cryptanalysis/PQ narrative detection.
