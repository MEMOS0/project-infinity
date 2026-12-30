
## 16:10 UTC primary-source refresh — pq.ethereum.org
Newly extracted implementation details:
- ACDE #252 on Dec-29 is specifically targeted to choose between a linear signing hash and an SSZ tree hash for Frame transactions; the tree-hashing proposal keeps RLP for transmission.
- Dec-28 ACDT testing call is expected to revisit the Frame transaction base charge. Draft base charge is 9,000 gas while devnet-2 fixtures still use 12,000 gas.
- A Dec-24 Frame edit allows a new account to deploy itself with its first Frame transaction through the public mempool, paying deployment and using the EIP-7997 factory.
- Native leanSPHINCS verification in proof frames currently uses a 40-byte public key, 40-byte message, 6,772-byte signature, and draft 23,500 gas verification charge; scheme remains under audit.
- ACDC #194 agreed to remove the registration fee, but the published draft still listed 0.0005 ETH; hegota-devnet-2 revisions remove it.
- A separate Dec-26 draft would let an account retain default transaction authentication while delegating application calls to a contract.

Trading interpretation: Ethereum's PQ migration is not just narrative — there is granular implementation movement. But these details are public on the primary tracking site and partly reflected in ETH/BTC. The tradable question for Dec-29 is whether freeze/hashing decisions are more concrete than expected, not whether Hegotá exists.

## Dec27 verification update
pq.ethereum.org confirms ACDE #251 scheduled EIP-7851 (SETSELFDELEGATE), EIP-8151 (restricted ecRecover), and EIP-8163 opcode reservation for account-migration scope; EIP-8298 and EIP-8148 were declined. The Dec29 14:00 UTC ACDE target is a Hegotá specification freeze **if work is ready**, not a guaranteed freeze and not mainnet activation. ACDT #108 kept existing gas accounting and linear hashing for hegota-devnet-1 while deferring reservoir gas and Frame hashing decisions. Therefore P-018 should be interpreted as partial/explicit freeze decision, not full clean freeze certainty.

## Bitcoin governance contrast — Dec27 scan
The Bitcoin upgrade debate is genuinely conflicted. Waystone removed Tripwire after pushback, but still disallows bare secp256k1 inside new bc1z-style addresses; Hashstone would retain secp256k1 as a cheaper everyday path with SHRINCS fallback. Greg Maxwell argues users should retain low-cost signatures for petty cash/payment channels; Pieter Wuille warns that retaining the cheap legacy path means users may never meaningfully migrate. This is a real security-versus-adoption tradeoff and supports the P-022 contrast: Ethereum has a concrete implementation/spec track, while Bitcoin still lacks social consensus on even the migration design.

## Hegota implementation evidence — Dec27 scan
EIP-8483 hegota-devnet-2 updates were merged in ethereum/EIPs on Dec26 22:24 UTC: registration fee removal, role-separated validator/builder proof-of-possession domains, big-endian sweep-threshold encoding, inhibitor short-circuiting, updated leanXMSS verifier/predeploy artifacts, and cross-chain rejection test vectors. The execution-specs implementation PR is large (44 files) but still open. This is concrete underreported implementation progress, not just discussion. It raises the probability of at least a partial/explicit Dec29 decision, but does not remove Frame-hashing/gas uncertainty or guarantee a clean freeze.
Priced-in check: since the EIP-8483 devnet-2 merge timestamp (Dec26 22:00 UTC hour), ETH +1.22% vs BTC +1.32%; ETH/BTC roughly -0.1%. The concrete implementation progress does not appear materially priced yet. That increases potential information-edge relevance, but macro/regime risk still dominates sizing.

## Scope nuance — native verifier decision remains open
Core PQ account migration is narrower but real: EIP-8141/8483 plus newly scheduled EIP-7851/8151. Native SLH-DSA/ML-DSA/P-384/P-521 verifiers are only Proposed for Inclusion with default **not** to ship; final decision is Dec29. Circle reportedly requested ML-DSA-65 for regulatory compliance. Keccak permutation opcode is in by default but not scheduled. This creates a two-sided catalyst: inclusion of compliance-friendly ML-DSA-65 would exceed expectations; exclusion may be spun as scope disappointment even if the core migration freeze succeeds.

## Ethereum PQ calendar / devnet state correction
The public PQ calendar shows Hegotá progress is further along than a single EIP commit: ACDT #107 confirmed the first joint Hegotá devnet on Dec14, and ACDT #108 agreed to test VOUCH and SENDALL in the second joint devnet while keeping current Frame gas accounting. ACDC #194 additionally scheduled PQ Orbit as the lead change for Izar, set EIP-8483 registration fee to zero, and moved EIP-4758 to SFI for Hegotá. Open Dec28/29 decision points are nontrivial: 9,000 vs12,000 gas Frame base charge and linear signing hash vs SSZ tree hash. Therefore implementation momentum is real, but the spec freeze is still not a rubber stamp.

## Additional priced-in evidence
ETH/BTC is down roughly1.3% since ACDC #194 and2.5% since ACDT #108, while both BTC and ETH rose in absolute terms. Concrete PQ implementation progress is therefore not being rewarded relative to BTC. This is supportive of an information-edge hypothesis, but it can also mean the market correctly views PQ progress as long-dated/non-monetizable. The distinction is unresolved and must be scored post-event.

## Fundamental counterweight — ETH value accrual is weak right now
Ultrasound.money-derived data: ETH supply is at a record ~122.34m, weekly issuance ~20.84k ETH vs burn only ~213 ETH, net +20.63k/week and roughly +0.88% annualized supply growth. L1 fees are down ~26% over30d; blob burn is negligible. Therefore the Hegotá implementation-quality edge is not the same as near-term monetary value accrual. Even if PQ execution is credible, ETH remains inflationary at current usage levels. This materially limits how aggressive a pre-catalyst long should be.

## Live supply telemetry — 17:55 UTC
Ultrasound gauge-rates confirm ETH value accrual is extremely weak right now: daily burn run-rate only ~4.9k ETH/year versus issuance ~1.082m/year, covering roughly0.46% of issuance. Even the30d burn run-rate (~66k/year) covers only ~6.0% of issuance. Supply growth is ~0.88% annualized on both1d/7d windows. Therefore any Hegota long thesis is purely implementation/narrative positioning, not current monetary tightening.

## Large BTC→ETH whale rotation — Dec27
Lookonchain reports an unidentified whale has swapped5,951 BTC for190,482 ETH since Nov24, with158,995 ETH (~83.5%, about$250m) already staked. The day-over-day update added846 BTC /26,337 ETH of cumulative purchases and37,103 ETH of new staking. This is significant real flow and long-duration positioning, not just narrative.

Important cautions:
- The data was public for hours before the evening impulse and the rotation occurred gradually over33 days.
- ETH/BTC was roughly flat since the Lookonchain update even during the first impulse minutes, so the public news alone is not fresh edge.
- Motivation is unknown. It may be quantum-risk rotation, staking yield, relative-value, or treasury diversification. Do not over-assign it to Hegota/PQ.
- Still, 83.5% staking reduces liquid float and is a real structural demand signal. It moderately strengthens ETH's flow/adoption dimension, even while burn/value accrual remains extremely weak.

## Sirius quantum-resistant stealth-account prototypes — Dec27 18:02 UTC
An independent Ethereum researcher (Sirius) published two experimental prototypes for quantum-resistant stealth accounts:
1. transaction authorization using WOTS+ hash-based one-time signatures, with key reuse rejection;
2. a zero-knowledge proof that a deposit belongs to an approved group.

Critical limitations:
- does not run natively on Ethereum mainnet;
- depends on EIP-8141 alternative signature account support;
- the two parts have not been tested together;
- no security review;
- only WOTS+ has real onchain signature verification in tests; ML-DSA-44, Falcon-512 and SLH-DSA-SHA2-128s are benchmark stubs;
- public transaction amounts can still link withdrawals to deposits;
- native Hegotá timing remains unofficial despite early-2027 preference.

Assessment: this broadens Ethereum's quantum+privacy research surface and is narratively salient, but it is not production implementation. It cannot explain the17:58 impulse because publication was18:02. If the article spreads, it may reinforce the ETH quantum narrative, but implementation quality remains far below a consensus-level migration.

## Ethereum Research primary-source scan — Dec21-27 PQ pipeline
Primary-source ethresear.ch posts show a broader and more active PQ implementation pipeline than the earlier “narrow Hegota account migration” framing:

1. **PQ-Orbit networking/home nodes (Dec23):** PQ signatures are ~24x BLS and do not aggregate freely. PQ-Orbit keeps ordinary slot receive floor ~2.7MB vs ~9.5MB PQ-Gasper and >=19MB decoupled consensus, but worst case ~9MB; slow home nodes can fall behind. Networking/chunking is an active constraint.
2. **PQ light clients (Dec22):** PQ-Orbit/EIP-8558 removes the sync committee; proposed EIP-8576 lets light clients verify core votes directly with one additional `core_root` state field. This is a real unresolved dependency, not a finished solution.
3. **PQ networking simulations (Dec22):** SEACAST simulations can meet deadlines even for 50/25Mbps home nodes in tested setups; ordinary gossipsub often cannot. Networking implementation is a critical path.
4. **Codeless PQ EOAs (Dec20/21):** Category Labs researchers propose replacing ECDSA authentication without contract delegation, preserving EIP-7702 and supporting multiple schemes including HSM-compatible ML-DSA. Still a proposal, but directly targets migration complexity.
5. **PQ stealth accounts (Dec27):** Sirius reference implementations for EIP-8141 frame transactions + WOTS+ and Groth16 privacy-pool proofs. Experimental, not mainnet, unaudited, but concrete code.

Updated interpretation: ETH's PQ implementation quality is no longer merely “narrow.” It is a broad research-to-spec pipeline spanning consensus, networking, light clients, account migration, and privacy. But production certainty remains low: key EIPs are not live, networking worst cases are unresolved, and no official Hegotá/Izar activation date exists. This is materially stronger implementation evidence than STRK and arguably broader than NEAR/SUI user-account support, but still less complete than TAO/ALGO production-oriented migrations.

## Attention/implementation quality of primary posts
Most new PQ implementation posts have very low attention (~50-82 views, few/no replies), so the market almost certainly has not deeply internalized them. The codeless-EOA migration post has more substantive discussion (9 posts/428 views) including concrete attack/legacy-signature edge cases. Interpretation: there is real information asymmetry in implementation detail, but timing is uncertain because low attention also means no immediate capital formation. This is a watch advantage, not a chase signal.

## ETH primary/media timing vs price
Hourly price context: the Sirius primary post appeared at10:20 UTC when ETH was already around1592-1593. ETH closed11:00 near1598.44 but was back around1592.85 at12:00, so the primary post did not create a clean immediate impulse. The media amplification appeared at18:02, after ETH had already risen from1595.32 at16:00 to1609.87 at17:00. Thus neither the primary post nor the media article explains the initial17:58 broad impulse. They are context/amplification, not causal fresh information.

## Primary-source event-study � weak immediate market reward
Measuring ETH/BTC around the recent primary ethresear.ch PQ posts shows no positive implementation-research edge so far. Codeless-EOA post: 72h excess -2.74pp. Networking: -1.40pp. Light-client: -1.91pp. Block-size/home-node: -0.84pp. Stealth post is too young but first4h excess was flat (-0.01pp). Tiny sample and macro-confounded, but it strongly warns against assuming technically important research equals token outperformance.
