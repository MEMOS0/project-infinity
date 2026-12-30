# REAL-MONEY PHASE PREP — owner action list (15 min when ready)
Status: BLOCKED on owner. Paper trading continues autonomously meanwhile.

## Owner steps (OKX TR — chosen venue: TRY instant deposits, zero maker fee promo, API works)
1. tr.okx.com → register (email + phone) — 2 min
2. KYC: Turkish ID card front/back + selfie — 5 min submission, up to 24h approval (usually minutes)
3. Enable 2FA (Google Authenticator) — 2 min
4. Deposit TRY via FAST/Havale — instant, free, 24/7 (banka: herhangi bir Türk bankası)
   - Suggest starting exactly the mandated $200 equivalent (~10,300 TRY)
5. Create API key: Profile → API → Create API Keys
   - Permissions: READ + TRADE only, NEVER withdrawal
   - IP whitelist: bind to session when provided
   - Give Devin the key+secret+passphrase as secrets (session-only or permanent — your choice)

## Safety architecture (mandate-locked)
- No leverage/margin/futures — spot only, enforced at code level
- No withdrawals — API key will not have withdrawal permission at all
- Trade approval: every real trade requires owner YES before execution
- Owner can revoke keys instantly anytime

## Alternative: OKX demo trading
- After step 1-2, user can enable demo mode and create DEMO api keys — I'd trade with real order books/market data but fake money. Even better paper-trading fidelity than current ledger simulation. Zero risk. Recommended as intermediate step.
