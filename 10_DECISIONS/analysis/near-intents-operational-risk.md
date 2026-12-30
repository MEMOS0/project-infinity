# NEAR INTENTS OPERATIONAL-RISK REVIEW — 2026-12-27 03:09 UTC

## trigger
Expanded catalyst scanner surfaced multiple NEAR governance-forum support complaints that were not visible in price/volume analysis.

## verified cases read directly from gov.near.org
1. Oct-9 topic: user alleges 575,830 TRX (~$193k) 1Click swap stuck FAILED since Sep-12, refundedAmount 0, no destination tx, no support response. 4 posts, no visible team resolution in thread.
2. Dec-8 topic: near.com limit order filled 100%; $25,800 USDC input, 0.514 BTC payout stuck IN_PROGRESS/no refund. 2 posts, no visible resolution.
3. Dec-8 topic: $3,893 USDT TRC-20 deposit confirmed on-chain but not credited; support reportedly says stuck at deposit address/manual sweep needed.
4. Dec-22 topic: $64 USDC 1Click swap failed since Oct-30, no refund, no reply for a month.
5. Dec-23 topic: 998 USDT withdrawal pending 4+ days; user says six tickets plus Discord escalation produced no substantive response. Same thread reports scammers impersonating NEAR support in forum private messages.

## multi-dimensional assessment
- **Protocol vs product:** these are not consensus failures and do not prove NEAR Intents protocol insolvency. They are execution/support/frontend operational failures.
- **Severity:** not noise. The $193k alleged stuck case and $25.8k payout case are economically material even if isolated.
- **Frequency:** forum search shows a cluster of distinct stuck/refund/support topics in Dec. No comparable visible set of resolved-case posts found in quick search.
- **Thesis impact:** negative for adoption-quality and machine-economy UX. If agents/users cannot rely on settlement recovery, the Intents moat is weaker than raw volume implies.
- **Counterweight:** $46B cumulative volume means most intents obviously execute. Forum complaints are a selected failure sample, not a representative denominator. No evidence of systemic loss across users.
- **Trading impact:** not a thesis invalidator by itself because positions are based on repricing of adoption/quantum/privacy infrastructure, not direct use of near.com. But it reduces conviction and blocks any size upgrade until operational-risk denominator is better understood.
- **Narrative impact:** if mainstream media picks up "$193k stuck/no support" stories, NEAR recognition rally could be delayed or reversed.
- **Monitoring value:** gov.near.org is now a high-signal negative-catalyst source, already included in expanded catalyst scanner.

## decision
HOLD current NEAR position unchanged: price structure and invalidation are unchanged, and evidence is operational not protocol-invalidating. However:
- conviction downgraded from high to medium-high operational-risk-adjusted
- no add-on-breakout until either support-risk is contextualized or position validates through time/price
- thesis invalidator added: repeated unresolved high-value settlement failures or an official acknowledgment of systemic refund failure would require exit/reassessment

## open measurement need
Need denominator: number/value of failed or manually remediated intents versus total daily intents. Without it, frequency is unknown. This is exactly the kind of claim that must not become a story without measurement.


## DENOMINATOR ADDENDUM — Intents Desk measurement (2026-12-27 03:11 UTC)

Found independent public dashboard `intents.datablock.pro` (NEAR/DataBlock hackathon product, medium source quality) measuring 1Click operational health directly.

Measured snapshot:
- last 24h sample: 24,271 swaps; average refunded share 5.14%, latest full hours mostly 0.9-8.5%
- stuck right now: 19 swaps, oldest ~17.9h; visible stuck rows mostly PROCESSING and many very recent
- overdue refunds: ZERO public cases currently listed; totals cases 0 / usd 0
- payout checks: no mismatch/no_tx in visible 30d states, but sample tiny (2 verified), so weak evidence
- recent incidents exist but dominant reason is QUOTE_EXPIRED. Example Dec-21 network incident: 3,898 swaps, 425 refunded (11.1%), $3.04m input; Dec-21 partner incident: 444 swaps, 230 refunded (51.8%), $275k input, reason INTENT_SUBMIT_FAILED
- feed includes user complaints about support but also at least one user saying a similar issue was rectified

Interpretation correction: the forum complaints are real negative evidence, but the denominator is much better than the complaints-only sample implied. A 5% refund share is not the same as a 5% loss/stuck rate: QUOTE_EXPIRED refunds often mean the refund mechanism worked as designed. Zero overdue public refunds is a meaningful counterweight. Operational risk remains a thesis discount, not a thesis break.

New monitoring rule: track stuck count, oldest stuck age, overdue refund count/USD, refund share, and incident reason mix. Escalate only if overdue refunds persist >24h, stuck count rises materially, or high-value INTENT_SUBMIT_FAILED incidents repeat.
