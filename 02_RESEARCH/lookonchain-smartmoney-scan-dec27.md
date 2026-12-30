# Lookonchain smart-money scan — Dec27 evening

New data source validated: Lookonchain's website exposes SEO-static feed items and detail pages, making it machine-readable without X or Arkham authentication. A continuous collector is now running and writing to `03_MARKET_INTELLIGENCE/timeseries/lookonchain-feeds.jsonl`.

## High-value initial observations
1. **BTC accumulator withdrawal:** whale `bc1qu9mlg6h65m7pz667ur2knc3nv6e798x09qnk34hevxl3rvc98ruqgae2uy` withdrew another 359.3 BTC (~$17.7m) from OKX roughly 7-8h before the scan. Total accumulation is 8,698.8 BTC (~$544.8m) at average $62,631, now deeply underwater. Mempool.space confirms the address holds about 8,698.82 BTC. Interpretation: strong conviction/treasury-like accumulation, but also a large trapped buyer; not automatically bullish.
2. **ETH rotation whale update:** the BTC→ETH whale total is now 5,951 BTC swapped for 190,482 ETH since Nov24, with 158,995 ETH (~$250.5m) already staked. This is large structural ETH demand, but not a fresh intraday catalyst because the update was ~14h old.
3. **VVV absorption:** a new wallet withdrew 251,326 VVV (~$8.36m) from Bybit and staked all of it. Arthur Hayes reportedly bought another 15,600 VVV (~$516k) a few hours before that update and holds profitable positions across HYPE/ENA/UNI/VVV. This supports the staking-absorption side of the VVV thesis, but price remains weak, so flow is not yet dominant.
4. **SOL negative flow:** Kyle Samani reportedly sold another 180,509 SOL (~$10.86m), totaling 1.91m SOL (~$118.8m) in under a month. This is a persistent supply/positioning negative for SOL.
5. **Quantum narrative counterweight:** the share of BTC supply with exposed public keys reportedly fell from35.94% to27.12% over30d, an all-time low. This weakens simplistic “BTC quantum emergency” framing, while still leaving ~$268b exposed.
6. **Tezos PQ proposal:** Tezos plans a PQ migration design for early2027 using state accounts/recovery keys. Adds another credible long-horizon PQ implementation candidate.

## Trading use
These are flow/context priors, not standalone entries. Required next step: measure whether large staking/withdrawal flows precede excess returns after controlling for market beta and whether the source is priced in by publication time. The collector timestamps detection time, but detail pages only provide approximate age text; treat precise causality cautiously.

## First priced-in/flow response check — VVV staking absorption
Approximate timing suggests the new-wallet Bybit withdrawal/staking item appeared after the flow around 07:00-08:00 UTC. VVV rose from32.74 at07:00 to33.30 at08:00 (+1.71%) while BTC rose +0.88%, a modest +0.83pp excess. The move then faded: VVV fell to32.08 by15:00 while BTC was roughly flat-to-up. Preliminary interpretation: even large staking/withdrawal flow is easily absorbed or already anticipated; it is not a standalone chase signal. This is hypothesis-grade because Lookonchain detail timestamps are approximate and the original transaction time is not yet independently reconstructed.

## Primary-chain reconstruction correction — VVV wallet
The initial flow timing inference was wrong because it used publication age rather than transaction time. Basescan shows the Bybit-funded wallet `0x68a476499327A5778fe30812DC3320A2dbA93dA4` began staking around Dec26 15:37 UTC, then transferred 200,000 VVV in two ~100k chunks to `0x889397cEE2d0cADAB0cfc46f7E22dA1ec4da7f6b` around21:17-21:54 UTC. The recipient then staked and currently shows about200,000 sVVV plus423 diem. The original wallet still shows about41,326 sVVV. Thus the broad claim of roughly251k VVV staked is directionally supported across the two wallets, but the flow occurred on Dec26, not within the publication-age window. This is now a standing source-quality rule: Lookonchain is a discovery layer; underlying-chain timestamps are required before any causal price attribution.
Corrected price response: during the actual Dec26 staking/transfer window, VVV moved roughly33.15 at15:00 to33.09 at22:00 while BTC fell slightly. There was no large immediate price response. The correct interpretation is slower liquid-supply reduction, not a chaseable flow spike.

## BTC accumulator event-study — smart-money label rejected
Reconstructed 15 >1 BTC net withdrawal events for `bc1qu9...` since Nov3 using mempool.space timestamps and BTC hourly candles. Immediate 1h mean +0.045% and 4h mean +0.005% are essentially noise. 24h mean -0.906% (n14) and 72h mean -5.056% (n11), heavily influenced by the December crash. The wallet accumulated all the way down from ~77k to ~47k and is deeply underwater. Therefore the Lookonchain “whale accumulation” framing is not evidence of short-term smart-money timing. Use it as a structural demand/trapped-buyer datapoint only. Recent Dec24-27 withdrawals did coincide with rebound, but that is tiny-sample/regime confounded.

## Publication-response tracker initialized
A new daemon now measures pre/post BTC-adjusted outcomes around exact `datePublished` timestamps. First tiny non-BTC sample (n5): post1h excess mean +0.077pp/median -0.012pp; post4h mean -0.279pp/median -0.177pp. Far too small for a rule, but consistent with the broader anti-chase prior: smart-money publications are discovery/context, not immediate entries.

## BTC accumulator behavior classification — recurring flow, not clean smart timing
Mempool history shows 12 >100 BTC net receipts since Nov3 totaling ~8,553.9 BTC. Timing is clustered: early-Nov large tranches (Nov3-7), then repeated late-December withdrawals around 02:49-03:16 UTC. The wallet often accumulated after positive preceding 24-72h moves rather than after clean dips: Dec19 pre24 +4.98%, Dec25 pre24 +4.66%, while early Nov large tranches preceded major drawdowns. This looks like systematic/OTC/custody accumulation or recurring operational flow, not reliable discretionary market timing. Reinforces graveyard entry: label alone is not alpha.

## Arthur Hayes accumulation item — publication vs transaction response
Lookonchain item87757 was published ~04:23 UTC and said Hayes bought another15,600 VVV about3h earlier (~01:23 UTC). Since the approximate transaction time through19:15 UTC, VVV was roughly flat (+0.24%) and underperformed BTC by ~1.49pp; since publication it was +0.49% but still ~1.42pp behind BTC. UNI was stronger (+2.49% since txn, +0.76pp vs BTC), while HYPE/ENA were roughly BTC-like. Single-case interpretation: Hayes/“smart money” accumulation did not create a clean immediate VVV edge. More evidence for using these feeds as discovery/context, not entries.

## BTC→ETH rotation whale — primary-flow timing reconstructed from screenshots
Lookonchain item87759 was published ~04:54 UTC. Its Arkham screenshots show two distinct flow types:
1. Stakefish batch staking deposits of ~500-633 ETH each, marked ~15h before publication — approximately Dec26 14:00 UTC.
2. THORChain Router inflows to the whale in ~1,000-1,500 ETH chunks marked ~3-13h before publication — approximately Dec26 16:00 through Dec27 02:00 UTC.

Measured price context through19:15 UTC:
- from Dec26 14:00: ETH +2.09% vs BTC +1.63%, excess +0.45pp
- from Dec26 16:00: excess +0.46pp
- from Dec26 20:00: excess +0.46pp
- from Dec27 00:00: excess +0.20pp
- from publication 04:54: excess only +0.07pp

Interpretation: the whale flow likely contributed to modest ETH relative strength before/during the transactions, but by the time Lookonchain published it the information was mostly expressed. This is another confirmation that smart-money publications are discovery/context, not entries. It also gives ETH structural-demand context but not a fresh executable edge.

## Publication-response tracker correction and current tiny-sample stats
A measurement bug was fixed: BTC items were being compared against BTC itself, producing artificial zero excess returns and contaminating aggregate statistics. After correction, nonBTC tiny-sample publication responses are: post1h n5 mean +0.077pp/median -0.012pp; post4h n5 mean -0.279pp/median -0.177pp; post24h n1 -2.487pp. Still far too small for a rule, but consistent with the working principle that publications are amplification/context rather than entry alpha.

## Hayes-basket differential — 19:58 UTC
Since the Hayes publication timestamp (~04:23 UTC), approximate performance: UNI +3.45%, ENA +2.62%, BTC +2.06%, HYPE +1.68%, VVV +0.80%. Only UNI clearly outperformed BTC (+~1.4pp). This reinforces that a smart-money wallet label is not a portable alpha signal across the whole basket. Asset-specific liquidity/narrative/positioning still dominates. No UNI chase: price is already near the public ~$4.70 resistance/amplification zone and there is no fresh fundamental catalyst beyond rotation/smart-money context.

## Measurement upgrade — multi-asset publications
The Lookonchain outcome tracker previously assigned each publication to only the single best-matching asset, so multi-asset whale reports (e.g. Hayes HYPE/ENA/UNI/VVV) measured only one leg and hid cross-asset dispersion. Fixed to create one outcome row per asset (`id:SYM`). Hayes publication now yields four separate forward measurements. This is a measurement-reliability fix, not a trading rule.

## Detection-latency correction — critical
Hayes publication `published_at` was ~04:23 UTC but our collector first detected it at ~18:29 UTC: ~14.1h later. Therefore publication-time forward returns are research context, not proof that the information was tradable by us at that time. The tracker now records `detection_delay_h` and separate `postdetect1h/4h/24h` outcomes. Initial detection-based UNI move was flat-to-small (+0.04pp BTC-adjusted at1h), so the large publication-time UNI outperformance must not be counted as capturable smart-money alpha without resolving the latency source.

## Correction — initial-backfill artifact
The ~14h Hayes detection delay is not evidence of Lookonchain source latency. All 30 rows in the local feed share first detection timestamps within seconds (~18:29 UTC), meaning the collector performed an initial backfill when first started. These rows must be treated as `initial_backfill`/non-capturable for timing alpha. Detection-time outcomes are only meaningful for newly arriving rows after the collector's first cycle.
