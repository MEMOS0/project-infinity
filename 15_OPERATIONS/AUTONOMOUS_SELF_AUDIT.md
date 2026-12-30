# AUTONOMOUS SELF-AUDIT — operating protocol (phases 8/11)
Established 2026-12-30.

## Roles (implemented as independent review passes — explicitly NOT independent evidence)
Multiple passes by the same model do not constitute independent confirmation. Independence comes only from: (a) pre-registration before outcomes exist, (b) disjoint data, (c) frozen locked evaluations, (d) external review like the one triggering this upgrade.

- Researcher pass: generates hypotheses into parking lot; max 2/week quota enforced
- Skeptic pass: integrity_audit.py automated checks + adversarial reading of own positive results (leakage? overlap? selection?)
- Evaluator pass: locked scoring only — never modified after results seen without creating a new version
- Memory curator: beliefs.jsonl maintenance — tombstones preserved, contradicting evidence mandatory field
- Integrity monitor: continuous — runs with watchdog cycle, findings written to integrity-audit.json

## Non-negotiable prohibitions (binding)
1. Never modify a locked evaluation after seeing results without versioning
2. Never silently relax acceptance criteria
3. Never promote a model on unsupported claims
4. Never modify original historical evidence (predictions, timestamps, outcomes, confidence, trades)
5. Never approve own real-money deployment — owner decision always
6. Never weaken owner-defined risk restrictions
7. Fail closed: missing critical data produces INSUFFICIENT_DATA/BLOCKED, never artificial pass

## Error protocol (standing)
record error → root cause → affected conclusions → quarantine → correction → regression test → downstream re-evaluation → original evidence preserved → recovery verification → remaining uncertainty documented. Executed instances: B1-B7 in VERIFIED_BUGS_AND_FIXES.md.
