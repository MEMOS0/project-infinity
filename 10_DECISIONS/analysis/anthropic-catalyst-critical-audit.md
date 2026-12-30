# CRITICAL CATALYST AUDIT — Anthropic crypto-notes (2026-12-27 03:14 UTC)

## verdict
The December-22 Anthropic crypto-notes repository does **not** contain an attack on ECDLP, discrete logarithms, or integer factoring. The market narrative "AI is breaking classical cryptography now" is not supported by the closest available audit.

## evidence hierarchy read
1. Primary repository README: contents are "rough notes and working ideas", as-is, no warranty; PRs/issues not accepted.
2. Independent reader report (Rubinstein index/report, 223 folders/193k files/20.6M Lean lines): explicit topic table states:
   - ECDLP: "Never attacked"
   - discrete logarithm: "Never attacked"
   - integer factoring: "No factoring algorithm anywhere"
   - nothing independently verified by the report author
3. Symbolic Software review of all 222 notes: multiple headline claims outrun what Lean proves. Example: ML-DSA quantum reduction is slower than directly breaking ML-DSA; no theorem bounds total reduction runtime.
4. The actual number-theoretic advance is polynomial factoring under GRH/zero-free half-plane assumptions. Important mathematically, but not ECC-breaking and not Bitcoin-key recovery.

## what the notes DO show
- AI can produce very large volumes of formal-looking cryptographic/mathematical material quickly.
- Some real useful formalization and engineering may exist.
- AI-assisted cryptographic research acceleration is real.
- But research acceleration is not the same as operational cryptanalysis.

## market-impact dimensions
- **Catalyst quality:** wave-4's causal catalyst is weaker than market interpretation. This increases mean-reversion/fade risk.
- **Structural theme:** still intact because Ethereum/enterprise/government migration deadlines exist independently of Anthropic hype. The theme does not require AI to have broken ECC.
- **Narrative timing:** fragile. If sophisticated participants widely recognize "no ECDLP attack", marginal momentum buyers may disappear.
- **Asset differentiation:** assets with real implementations (ZEC builder artifacts, NEAR ML-DSA work, Ethereum mandatory path) should outperform pure narrative beta if the hype leg corrects.
- **BTC impact:** no direct cryptographic emergency from these notes. Bitcoin governance friction remains the real issue.
- **Position impact:** TAO wave-continuation thesis downgraded; NEAR fundamental thesis less affected but still sentiment-linked.

## decision impact
- Do not add to TAO/re-enter on the Anthropic catalyst alone.
- Current TAO half-position can remain governed by technical invalidation because additional downside to inv is small and orderflow defense is real; however conviction is lower and target-taking should be faster.
- P-007 becomes even more important: actual classical-cryptanalysis evidence has NOT yet been published as of this audit.

## process lesson L13
A catalyst being real (repo exists) is not the same as the market's interpretation being true. Before sizing narrative trades, classify what the primary evidence actually proves: operational break / theoretical attack / implementation migration / research acceleration / mere discussion. This must be part of pre-trade catalyst grading.


## MAINSTREAM-FRAMING ADDENDUM — 2026-12-27 03:16 UTC
Search of Bloomberg Law/CNBC/Decrypt coverage shows the market framing was not even consistently "AI broke crypto." CNBC framed it as Anthropic research *tempering quantum jitters*; Bloomberg described a knee-jerk rally/short-covering after research on migration paths. Decrypt emphasized Anthropic singling out Bitcoin and Zcash, calling Zcash "perhaps the most sophisticated cryptography ever deployed" and highlighting Project Tachyon.

Implications:
- The rally was attention + positioning, not new proof of operational cryptographic breakage.
- ZEC has the cleanest asset-specific mention in mainstream coverage; TAO's benefit is mostly beta/AI adjacency, weaker evidence.
- This strengthens the existing preference for ZEC rotation entries over TAO momentum re-entry.
- It does NOT override the no-Sunday-thin-tape discipline. Wait for pre-committed ZEC triggers.
