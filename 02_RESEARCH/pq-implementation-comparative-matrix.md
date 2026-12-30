# PQ / CRYPTOGRAPHIC-AGILITY COMPARATIVE MATRIX — machine-generated 2026-12-27 07:30 UTC

| dimension | ETH | ZEC | STRK | SUI | NEAR |
|---|---|---|---|---|---|
| implementation status | EF war-mode PQAI priority; devnets live; Hegota EL target Q1-2027 | live NU8/Bonsai transparent-PQ support; fully shielded Ironwood target Jan-2027 | roadmap/testnet Jan-18 target; mainnet migration not live | ML-DSA-65 accepted on mainnet now, optional | ML-DSA accounts/consensus live since earlier upgrades |
| user protection automaticity | account migration mechanism in scope; rollout future | partial; transparent support live, full shielded migration future | no current protection | optional key rotation/multisig/aliases | partial/optional depending account usage |
| migration friction | large signatures/data cost; validator/account migration scope | FROST/multisig caveats | governance+testnet+client rollout uncertainty | large signatures but alias design reduces address churn | wallet/account compatibility complexity |
| narrative recognition | moderate; majors can absorb theme without small-cap scarcity | high, but crowded | rising, vote-driven | low/under-recognized | low/under-recognized vs implementation |
| supply/discipline | no new narrative-specific issuance; fee burn base | no new major issuance, but governance grants overhead | current staking minting dilution; proposed cap not final | less immediate unlock risk but no strong burn sink | fee capture/buyback supportive but small relative to cap |
| near catalyst | Dec-29 Hegota spec target; Q1-2027 mainnet goal | Dec-29 grants vote risk; Jan-2027 too far | Dec-29 vote + Jan-15 unlock + Jan-18 testnet | no major near catalyst known | fee/buyback adoption evidence continuing |
| derivatives setup | slightly negative funding and deep liquidity; strongest execution quality | funding positive after close; not favorable | negative persistent but crowded narrative | mildly positive funding, not favorable | mixed/recently negative but thin evidence |
| trading posture | conditional SETUP-15 probe | closed; re-enter only on fresh acceptance/flow | closed; watch-only reclaim/manual committee | watch breakout acceptance | watch reclaim trigger |

Core conclusion: implementation quality and tradability are different axes. ETH now has the strongest verified organizational commitment and execution liquidity, though not the small-cap beta. SUI/NEAR may be fundamentally under-recognized, while STRK has stronger short-term narrative flow but weaker supply discipline and sell-the-news risk. ZEC remains a strong implementation leader but its shielded-flow timing signal did not validate.

## XRP/XRPL update — Dec27
XRPL fixCleanup 3.5.0 has >94-97% validator support and expected activation Dec31 if threshold holds; it is mostly routine security/correctness cleanup, not itself a PQ upgrade. Ripple/XRPLF are accelerating post-quantum readiness: proof-of-concept work exists, hybrid/PQ signatures are being tested, and a validator-vote-ready PQ signature proposal is targeted by end-Q1 2027 with broader transition through2027. This places XRPL behind ETH/ZEC/ALGO on implemented PQ readiness but ahead of chains with no concrete plan. Public/calendar-known; no immediate edge.

## Polkadot/Cardano update — Dec27
Polkadot Parity published an accelerated PQ transition plan Dec9: optional ML-DSA account security targeted for parachain adoption by end-Q1 2027, with network/consensus migration as a separate harder track. Cardano's Dec9 TSC notes say three years of IOG/ARC foundational PQ research is being accelerated into a 2027 program; drafts are due for community feedback, with NIST primitive evaluation underway. Neither is a near-term implemented edge, but both confirm that PQ migration is becoming industry-wide. This weakens any permanent "only our coin is quantum-ready" moat and makes timing/implementation quality the trade.

## Implementation-quality contrast — Dec27
ETH currently has a narrower but concrete implementation path: joint Hegotá devnet activity, scheduled core EIPs, client code movement, and a dated spec-freeze decision. STRK has a high-support but nonbinding governance poll for a proposed independent merged-mined L1, with no evidence yet of major Bitcoin mining-pool commitment and unresolved minimum-hashrate/censorship questions. For implementation-quality weighting, ETH is materially ahead of STRK even if STRK's narrative sounds more aggressive.

## BTC vs ETH structural positioning
BTC's quantum problem is narrower than headlines imply — exposed public-key outputs rather than consensus — but governance/upgrade coordination is slow and politically contentious. ETH's PQ scope is also complex, yet it has public devnets, scheduled EIPs, and concrete client implementation work. Therefore ETH may deserve a relative implementation-quality premium versus BTC if the market continues rewarding credible migration execution. This is a relative-value hypothesis, not yet a statistically validated trading rule.

## Value-accrual contrast — implementation is not monetization
ETH currently has stronger PQ implementation evidence than most chains but weak present value accrual: annualized supply growth ~0.88%, burn offset only ~1% of issuance. TAO burn offsets ~30% of issuance but remains net inflationary. ZEC has fixed-cap scarcity long-run but current shielded adoption growth is minimal. PQ implementation quality and token-level value accrual are separate dimensions and must not be conflated.

## SUI implementation detail — verified Dec27
SUI is one of the strongest implementation cases: ML-DSA-65 is live on mainnet since Dec9, devnet/testnet since Oct/Nov, internal audits completed, and address aliases allow key rotation without changing addresses or moving assets. Slush developer-mode support began Dec18; public release/default new PQ wallets target Jan2027. Limitation: optional user signatures are not full network-wide migration, and zkLogin depends on external providers. This is real implementation quality, but price impact still depends on adoption and supply/macro context.

## SUI supply-risk counterweight
SUI's PQ implementation is strong, but token supply pressure is material: ~378k SUI/day stake subsidies (~$216k/day), a Mysten Treasury cliff ~2.07m SUI around Dec30, and the Jan3 monthly unlock ~20-21m SUI (~$12m, ~0.5% market cap). Tokenomics data marks the Dec3 unlock as followed by roughly -22% over14d, though that is not necessarily causal. This supply calendar likely explains why strong implementation alone has not produced sustained outperformance.

## SUI priced-in check
SUI/BTC is down roughly4.6% since the Dec9 ML-DSA mainnet launch and down roughly8.7% since Slush developer mode on Dec18. The market has not rewarded implementation progress. Because supply pressure is heavy and persistent, this underperformance cannot be read as pure mispricing; it may be rational monetization skepticism. Any future SUI long needs evidence that supply absorption or usage/value accrual is improving, not just PQ quality.

## NEAR implementation detail — corrected/confirmed
NEAR really does have meaningful PQ implementation: ML-DSA-65 transaction signatures/access keys are live on mainnet since July20 2026, universal accounts can start with ML-DSA-65 since November, and contracts can verify ML-DSA-65. Scope limits are important: validator keys/block signatures remain classical; hybrid consensus is planned Q1 2027 and full PQ consensus late2027. Thus NEAR is stronger on user-account implementation than the market narrative often credits, but consensus migration remains unfinished and current Intents/privacy-flow momentum is weak.

## NEAR priced-in/monetization check
NEAR/BTC is down roughly29% since Dec8 and3.7% even since the Dec23 explanatory article. PQ account implementation is real but is not being rewarded as a tradable premium. This strengthens the matrix lesson: implementation quality is necessary but insufficient; without current usage momentum/value accrual, the market treats PQ readiness as long-dated infrastructure.

## TAO implementation detail — stronger than initially credited
Bittensor's validators have signed/finalized blocks with ML-DSA-44 since Dec17, and governance keys were upgraded. The network also has a reversible emergency brake that can freeze classical key movement if quantum attacks become practical. V500 supports in-place PQ migration without changing permanent SS58/EVM addresses, across multiple schemes (ML-DSA-44/65/87, SLH-DSA, and rolling commitments), using proof-backed migration. Wallets remain classical by default because PQ signatures are large, so user migration is incomplete — but at the consensus/emergency-response layer TAO is one of the strongest implementation cases. This helps explain why TAO receives a narrative premium versus assets whose PQ support is only optional account-level signing.

## Market reward divergence
TAO/BTC is up roughly9.3% since the Dec17 validator PQ transition and4.4% since the Dec18 public article, while SUI and NEAR implementation progress has not been rewarded. This suggests the market is not paying for "any PQ checkbox"; it pays when implementation is consensus/security-critical, easy to narrate, and bundled with another strong theme (TAO: AI + burn + Musk/looping). Implementation quality must be weighted by narrative salience and value accrual, not treated as a binary score.

## Current comparative ranking — Dec27 evening
| Asset | Implementation quality | Scope completeness | Supply/value-accrual context | Market reward so far |
|---|---|---|---|---|
| TAO | Very strong consensus/emergency implementation; validators PQ since Dec17 | User migration incomplete but in-place migration framework exists | burn offsets ~30% issuance; still net inflationary | Rewarded: TAO/BTC positive since transition |
| ALGO | Very strong user-account implementation; Falcon native live, ML-DSA/Falcon-512 release target early Jan | Consensus/VRF migration later2027 | cleanest supply: capped, ~91% released, no major unlock cliff | Mixed/under reward since latest news; prior-month crowding possible |
| SUI | Strong user-account implementation; ML-DSA-65 mainnet, easy rotation | Consensus not PQ; zkLogin external dependency | weak: continuous subsidies, Dec30 treasury cliff, Jan3 unlock | Not rewarded; SUI/BTC down since milestones |
| NEAR | Strong user-account implementation; ML-DSA live since July | hybrid consensus only planned Q1 2027 | Intents large but current privacy-flow momentum weak | Strongly not rewarded; NEAR/BTC sharply down |
| ETH | Concrete devnet/spec progress, but migration still pre-freeze | broad/complex multi-layer migration | weak current value accrual: supply inflation ~0.88%, burn minimal | Not rewarded relative to BTC yet |
| ZEC | Ironwood/PQ direction real but not fully implemented | usage/privacy adoption currently flat | fixed-cap long-term, but current demand uncertain | Heavily rewarded/leverage-led |
| STRK | ambitious proposal, little implementation proof | unresolved miner commitment/security economics | structural emissions and Jan unlock overhang | Weak/skeptical |

This table is a research prior, not a trading signal. The key lesson is that market reward requires implementation quality + narrative salience + acceptable supply/value-accrual + current flow confirmation.

## NEAR implementation-release analogue
NEAR's July20 ML-DSA activation initially produced a small positive day1 reaction but then substantial underperformance over3-30d. This helps explain why the market now treats account-level PQ support as infrastructure rather than immediate monetary value. Implementation quality must be paired with current usage/value accrual.

## SUI implementation-release analogue
Around SUI's Dec9 ML-DSA mainnet announcement, SUI actually outperformed BTC modestly over1-7d (+3.51pp/+0.42pp excess) during a broad market crash, but excess vanished by14d and SUI/BTC subsequently weakened. Interpretation: implementation news can provide short-lived relative resilience, but persistent supply pressure and lack of monetization dominate beyond the initial window.

## Implementation-event outcome table — exploratory, single-event each
| Event | +1d excess vs BTC | +7d excess | +14d excess | +30d excess | Interpretation |
|---|---:|---:|---:|---:|---|
| ALGO v5.0/native Falcon Aug22 | -2.73pp | -10.54pp | -9.36pp | +7.17pp | sell-the-news first, possible later reward |
| NEAR ML-DSA activation Jul20 | +2.62pp | -4.85pp | -8.67pp | -17.68pp | brief pop then monetization failure |
| SUI ML-DSA mainnet Dec9 | +3.51pp | +0.42pp | -0.10pp | n/a | short-lived resilience, no durable premium |
| TAO validator PQ Dec17 | +4.87pp | +5.76pp | positive so far | n/a | strongest rewarded case, but confounded by AI/burn/narrative and pre-existing relative strength |

Do not overfit this tiny table. It is a prior for event-management, not a statistically validated rule.

## TAO causal confound — lending activation overlapped PQ transition
TAO's validator PQ transition occurred almost exactly when lending activation/early adoption spiked (first nonzero lending day Dec15, peak opens Dec17-18). Therefore TAO's post-Dec17 outperformance cannot be attributed cleanly to PQ implementation. It may reflect a bundle of PQ + lending activation + burn + AI narrative. This reinforces the rule against single-cause narrative explanations.

## ETH Sirius prototype update — Dec27
The new stealth-account prototype is research-stage, not a production upgrade: WOTS+ authorization is real in tests, but ML-DSA/Falcon/SLH-DSA are stubs, EIP-8141 is not live, there is no security review, and the two components have not been tested together. This slightly improves ETH's research breadth but does not materially improve production implementation quality.

## Major ETH correction — Dec27 primary-source scan
ETH implementation quality should be revised upward from “concrete but narrow” to **broad research-to-spec pipeline, not yet production**. New ethresear.ch evidence covers PQ-Orbit networking, home-node constraints, EIP-8576 light-client replacement, codeless PQ EOAs, and stealth-account reference implementations. This is much broader than initially credited. It remains unfinished and unofficially scheduled, so it does not yet justify a high-conviction token trade, especially with weak ETH burn/value accrual.

## Tezos addition — Dec27 Lookonchain scan
Lookonchain reports that Tezos co-founder Arthur Breitman published a post-quantum migration design targeting mainnet in early2027. The design uses "state accounts" that can store multiple cryptographic keys plus a recovery key, allowing users to add PQ keys while retaining existing addresses. This is architecturally relevant because it directly addresses migration without forced address changes. It is still a governance/design proposal, not implementation. Tezos should enter the watch universe as a PQ research candidate, but liquidity/attention/execution quality must be measured before any trade.
Execution screen: XTZ currently shows only ~$16k 24h quote volume on OKX, far below tradable liquidity for our execution framework. Tezos remains research-watch only unless broader venue liquidity proves better.

## Catalyst impact scorecard v0.1 — Dec27 evening application
Working model: `implementation_quality × attention_delta × value_accrual_or_supply × positioning_room × liquidity_execution × regime_fit`. Scores are 0-2 each; any near-zero factor kills the trade. This is a discipline tool, not yet a calibrated predictor.

Current examples:
- TAO Musk/Grok continuation: implementation~1.0 (indirect narrative), attention_delta~0.5 (>24h public/media amplification), value_accrual~1.8 (burn+lending real), positioning_room~0.5 (positive funding, crowded leadership, public $180-190.5 resistance), liquidity~0.5 (thin depth), regime~1.5. Product is low despite real strength: explains no-chase while acknowledging continuation risk.
- ETH Hegota/ACDE: implementation~1.5 (real research/spec progress but pre-production), attention_delta~0.7 (public but underpriced relative to Crypto Twitter), value_accrual~0.2 (live burn coverage extremely weak), positioning_room~1.0, liquidity~2.0, regime~1.5. Value-accrual weakness caps conviction; deep liquidity makes it the best watch candidate, not a buy by itself.
- ALGO early-Jan ML-DSA/Falcon release: implementation~2.0, attention_delta~0.4 (catalyst visible), value_accrual~1.5 (supply scarcity strong), positioning_room~1.0, liquidity~0.2 (visible books too thin), regime~1.5. Liquidity near-zero kills executable size even if thesis is good.

Lesson: the model intentionally prevents one strong factor from compensating for a fatal weakness. This is different from additive checklist scoring and should reduce narrative-driven overtrading.

## ETH structural-flow context — Dec27
The BTC→ETH rotation whale flow is large and mostly staked: 190,482 ETH acquired since Nov24, of which158,995 ETH reportedly staked. This is structural demand/supply-lock context, not a fresh entry signal because the latest visible tranches occurred hours before media amplification and ETH's post-publication excess vs BTC was only ~0.07pp. It modestly improves ETH's positioning/structural-demand factor but does not solve weak live monetary value accrual.

## ETH volume-profile context — Dec27 evening
Exact72h minute profile shows ETH's heavy volume nodes around1578/1576 and secondary acceptance around1594-1598. Current price above1600 is therefore above prior value rather than merely retesting it. This improves breakout structure, but does not remove the weak live monetary value-accrual problem or prove fresh demand; pullback acceptance around1598-1600 would be cleaner than chase.

## PT10 early forward snapshot — Dec27 ~20:35 UTC (about2.5h after basket start)
Implementation-quality basket value about $200.57 (+0.29%) versus passive BTC benchmark value about $204.09 (+2.05%) over overlapping live windows. Asset returns: TAO +0.8%, NEAR +0.8%, ETH +0.5%, ALGO +0.1%, SUI flat. Very early and not evidence yet, but implementation quality is not yet translating into beta-beating alpha.
