# HISTORICAL RECONCILIATION — partial-close entry-fee accounting (Phase 5)
Generated 2026-12-30 ~14:30 UTC. Classification: **CONFIRMED — FIXED AND VERIFIED**.

## The bug (reproduced)
`exec_close.py` computed `entry_cost_alloc = original_entry_fee × frac` where `frac` is the
fraction of the *remaining* position being closed. A 50% partial close allocates 50% of the
original fee; a later full close of the remainder allocates **100% of the original fee again**.
Total charged: 1.5× instead of 1.0×. Root cause: allocation referenced the immutable original
fee instead of a decrementing remaining-cost basis.

## Production evidence (immutable ledger, PT1)
| sym | sequence | allocations | correct total | overcharge |
|---|---|---|---|---|
| TAO | close-partial → close-full (Dec-27) | 0.0748875 + 0.0748875 | 0.0748875 | **$0.0749** |
| STRK | close-partial → close-full | 0.01498 + 0.01498 | 0.01498 | **$0.0150** |

Total historical overcharge: **$0.0899** across 2 positions. All other closes were single
full closes — unaffected. Impact direction: realized PnL understated by the overcharge;
net expectancy metric biased downward by ~$0.09 total (~$0.009/trade over 10 closes). Not
material to any conclusion, but exactly the class of silent accounting drift the review targets.

## Correction implemented
- `exec_close.py`: remaining-cost-basis accounting — allocates proportional share of the
  position's `entry_fee_remaining`; invariant `sum(alloc) + remaining == original fee` holds
  by construction. Legacy positions without the field reconstruct the basis from `fees_usd`
  minus prior allocations.
- `exec_open.py`: positions now carry `orig_qty` and `entry_fee_remaining` from birth.
- Original ledger NOT overwritten (per instructions). No retroactive correction applied to
  cash: the $0.0899 stays as a documented permanent discrepancy note here rather than a silent rewrite.

## Regression tests — `python tests/test_fee_accounting.py` — ALL PASS
```
PASS full close exact allocation
PASS 50%+full close totals original fee (was 1.5x before fix)
PASS repeated partials conserve total fee
PASS zero-movement close
PASS duplicate close cannot re-allocate
AUDIT-CONFIRMED historical over-allocation: TAO allocs [0.0748875, 0.0748875] sum 0.149775
PASS historical audit ran
```

## Remaining limitations
- PT14/PT15 shadow systems use whole-position entry/exit accounting (no partials) — unaffected.
- Legacy reconstruction for multi-position same-asset overlaps is approximate; no such case exists in the current ledger.
- Interrupted-write / concurrent-execution hardening (atomic writes) is a Phase-11 item, not yet implemented.
