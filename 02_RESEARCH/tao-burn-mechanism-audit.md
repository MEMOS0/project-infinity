# TAO BURN MECHANISM AUDIT — 2026-12-27 05:12 UTC

Primary documentation audit adds important nuance to the burn catalyst:

- v508 introduced a unified TAO removal mode defaulting to Burn. Burned TAO reduces Balances issuance but still counts in Subtensor TotalIssuance for halving schedule purposes; it does not push the halving back.
- A pool-liquidity tax can burn a fraction of both subnet TAO and Alpha each block without changing pool price. Root can enable/change the rate, max 50%/yr. Documentation indicates root set it to 1,800bps (18%/yr annualized) shortly after enactment.
- Therefore the current ~1,055 TAO/day burn is not a fixed immutable monetary schedule. It is mechanism-plus-governance-parameter dependent and can be altered by root.
- The catalyst is real, but quality differs from a hard-coded halving or permanent protocol burn. It should be scored as 'active policy burn' with governance reversal risk.

Trading consequence: TAO long theses must monitor TotalTaoBurned rate and pool-tax parameter/governance actions, not assume current burn rate persists automatically.
