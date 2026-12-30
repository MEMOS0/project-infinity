# PT3 v3 FORWARD EXPERIMENT PRE-REGISTRATION — 2026-12-27 05:45 UTC

PT3 has been redesigned before any v3 trades:

## rules
- high-conviction crash-reversion assets: ZEC/TAO/NEAR/SUI/SOL
  - entry: 24h return <=-8%
  - size: $25
- experimental/weaker assets: STRK/ALGO
  - entry: 24h return <=-12%
  - size: $15
- max one open position per asset
- exits: +8%, -8%, or 48h
- costs: 15bp per side

## rationale
Broad crash study showed pooled edge weak at -8% but stronger at deeper crashes, and asset-specific dispersion is decisive. Positive historical crash-reversion assets get standard size; weaker/less certain assets require deeper crashes and smaller size.

## integrity note
This is not validated proof. It is a forward experiment designed after observing historical data. Performance must be judged only on trades opened after this timestamp. Also fixed an implementation bug: prior logic could repeatedly open duplicate same-asset positions while a crash persisted.
