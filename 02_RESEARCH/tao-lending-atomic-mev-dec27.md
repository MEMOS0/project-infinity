# Taoswap lending activity is heavily atomic MEV/churn — Dec 27 20:25 UTC

## Primary-chain/API evidence
Latest100 lending positions snapshot (all opened Dec27 in the visible window):
- 59/100 already closed.
- 29/59 closed positions were opened and closed in the **same block** (~49% of closed count).
- Same-block positions represented ~1,640 TAO of proceeds out of ~3,533 TAO visible total (~46%).
- One holder (`5FvY4aFuvX...`) accounted for 25 of those same-block positions.

Holder-specific sample: the latest100 positions for `5FvY4aFuvX...` were **all closed in the same block** and had cumulative realized PnL of ~50.8 TAO. Example: open+close subnet93 short in the same block, proceeds64.019 TAO vs cost63.642 TAO, PnL~0.377 TAO. This looks like leveraged intra-block arbitrage/sandwich flow, not directional subnet conviction.

## Interpretation
- Lending open counts and gross proceeds are **not adoption metrics**. They are heavily contaminated by atomic MEV/churn.
- The large Dec27 opening spike (especially 18:00-19:00 UTC) cannot be read as fresh leveraged-long TAO adoption or even directional subnet positioning.
- The economic mechanism appears closer to: borrow/lift subnet alpha, sell into pool, then repurchase/close inside the same block around price-moving flow. Collateral is only locked intra-block, making this leveraged MEV rather than positional lending.
- Interest burn remains small (~20.7 TAO Dec27 partial day), so direct TAO value accrual is limited even when gross turnover is large.

## Relationship to runtime v603
v603 fixes credited-flow accounting around short covers and circular gamma. It does **not obviously remove the intra-block MEV mechanism itself**. Therefore:
- v603 is positive governance/implementation hygiene;
- but it is not proven to reduce atomic lending churn;
- post-v603 same-block share must be measured before claiming the upgrade changed behavior.

## Required measurement changes
1. `tao-lending-flow-shadow` must classify positions by duration before treating them as positioning signals.
2. Same-block openings/closures are MEV telemetry, not directional positioning.
3. Directional subnet-alpha positioning should use positions still open after at least1h, or changes in end-of-day open interest/collateral.
4. Adoption metrics should prioritize interest burned, unique non-MEV holders, multi-hour open interest, and collateral persistence — never raw opens/proceeds.

## Trading consequence
This further weakens any TAO-long thesis built on raw lending activity. It does not create a short signal either: MEV churn may increase volume/attention while extractive behavior can harm subnet market quality. For PT1, it is another reason not to chase TAO without price acceptance.

## Definitive block-order proof — subnet93 block9816380
Taoswap block/extrinsic explorer shows the exact sequence:
1. extrinsic12: bot/EVM contract opens the leveraged subnet93 short;
2. extrinsic14: another account executes `remove_stake_limit` on subnet93, receiving ~71.97 TAO;
3. extrinsic15: the same bot/EVM contract closes the short.

The victim-sized unstake/sell is bracketed by the leveraged short open and close in the same block. This is direct evidence of intra-block front-running/sandwich-style extraction, not directional lending. The bot's position proceeds were ~64.02 TAO vs close cost ~63.64 TAO, PnL ~0.377 TAO in one block.

This evidence is stronger than inference from duration alone: the lending system is being used as a capital-efficient leveraged MEV amplifier around subnet pool trades.

## Post-v603 persistence check — 20:20 UTC
At least one post-activation position (netuid3 opened20:14:48) was already closed in the same block. Sample is tiny, but v603 clearly did not eliminate atomic same-block lending flow. This supports treating v603 as accounting/emissions hygiene, not an anti-MEV fix.

## MevShield nuance
MevShield is live and `submit_encrypted` extrinsics are visible onchain, so the chain does have an encrypted-transaction mechanism. The sandwiched victim in block9816380 used a plaintext `SubtensorModule.remove_stake_limit` extrinsic. Therefore the correct interpretation is not “no MEV protection exists”; it is that protection is optional/unevenly used and unprotected plaintext flow remains exploitable. Adoption-share measurement is pending; Taoswap extrinsic count endpoints gave inconsistent totals when filtered by call, so do not quote adoption percentages yet.
