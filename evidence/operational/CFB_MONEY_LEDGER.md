# CFB Money Ledger

Status: ACTIVE APPEND-ONLY CAPITAL / FUNDING SURFACE
Initialized at observed UTC: 2026-10-12T01:24:34Z
Authority: direct user funding instruction/clarification; controlled-capital contract v1.238.
Scope: bankroll funding and its allocation, separate from actual-wager execution records.
Scientific / Champion effect: NONE.

## Confirmed funding

| Funding ID | Transaction | Amount USD | Allocation | Funding event time | Evidence |
|---|---|---:|---|---|---|
| CFB_ORIGINAL_ADD20_FUNDING_001 | New bankroll money added | +$20.00 | UNASSIGNED production/sandbox | Unspecified | User clarified the earlier “Also add 20 to money ledger” instruction meant new money, separate from the four $5 bets |

This posts the original pending instruction exactly once. The later clarification resolves its meaning; it is not a second +$20 transaction. Earlier pending-clarification statements in execution/Health/review evidence stay preserved as historical-at-the-time records and are superseded on funding-versus-stake meaning only.

```cfb-funding-json
{
  "schema": "CFB_FUNDING_TRANSACTION_V1",
  "funding_id": "CFB_ORIGINAL_ADD20_FUNDING_001",
  "idempotency_key": "ORIGINAL_USER_INSTRUCTION_ALSO_ADD_20_TO_MONEY_LEDGER",
  "transaction_type": "BANKROLL_FUNDING",
  "amount_usd": "20.00",
  "status": "POSTED_USER_CONFIRMED_ALLOCATION_UNASSIGNED",
  "budget_class": "UNASSIGNED",
  "funding_event_time": "UNSPECIFIED",
  "recorded_at_utc": "2026-10-12T01:24:34Z",
  "source": {
    "original_instruction": "Also add 20 to money ledger",
    "clarification": "New money added, separate from the four $5 bets",
    "evidence_type": "DIRECT_USER_CLARIFICATION"
  },
  "related_execution_ids": [
    "CFB_OCT09-01",
    "CFB_OCT09-02",
    "CFB_OCT09-03",
    "CFB_OCT09-04"
  ],
  "execution_reference": {
    "path": "evidence/operational/CFB_EXECUTION_LEDGER.md",
    "blob": "75caee4052e02ea7d2453d1d37fd3866e13ecc07"
  },
  "is_wager": false,
  "is_wager_return": false,
  "changes_sandbox_ceiling": false,
  "cash_balance": "NOT_COMPUTABLE_FROM_CURRENT_ALLOCATED_EVIDENCE"
}
```

Confirmed funding recorded in this ledger: **+$20.00**, one transaction. Production/sandbox allocation and actual funding event date/time are not inferred.

## Execution reference snapshot — not another cash transaction

Source: evidence/operational/CFB_EXECUTION_LEDGER.md at75caee4052e02ea7d2453d1d37fd3866e13ecc07, independently recovered at this recording boundary.

- 15 distinct established actual wagers; $53.45 cumulative historical stake.
- The four October9-issued tickets total $20.00 staked.
- Those four tickets have arithmetic return $14.55 and net P/L -$5.45 from recorded finals; sportsbook redemption/payment remains unverified.
- These figures are existing execution/result evidence. The +$20 funding is separate; it does not add another wager, duplicate a $20 stake debit, record a payout, or change result grades.

Opening production/combined bankroll and wager/funding bucket allocation are unresolved, so a combined cash balance is not computed. The separately authorized sandbox state/ceiling remains $20.00, available $20.00, assigned exposure $0.00 under unchanged v1.238; this unassigned funding does not raise the sandbox ceiling to $40 or classify existing wagers as sandbox.

## Append / deduplication control

Before a future funding append, recover this complete ledger and direct source evidence. Require a unique funding_id and idempotency_key; a clarification/repeated mention of the same instruction updates its interpretation prospectively and never creates another credit. Keep contributions, wager stakes, expected/result-grade returns, confirmed payouts, withdrawals and budget transfers distinct. Append new evidence; preserve earlier entries. Compute a bucket balance only after its opening state, funding/execution allocation and relevant cash movements are established. User-confirmed funding is bookkeeping evidence; no bank transfer is performed by this workflow.

No current Hot Sheet, model, decision, execution record, result, allocation, risk limit, task or schedule is changed by this funding entry.


## Complete user-confirmed betting-pot baseline — October23

Run: CFB_BACKLOG_20261023T231844Z. Source: private CFB_Wager_Record_2026-10-23.md, version2, Library identity libfile_8bd8ada1560c8191989440c6f7ddf97f. User confirmed $61.30 is all money wrapped up at this boundary. Baseline event is October23 after the printed 15:57 voucher issuance; receipt timezone remains unspecified, exact user-clarification time is not inferred. This record is a prospective opening snapshot, not a funding transaction, payout, deposit or historical P/L reconciliation.

```cfb-bankroll-snapshot-json
{
  "schema": "CFB_USER_CONFIRMED_BANKROLL_BASELINE_V1",
  "baseline_id": "CFB_COMPLETE_POT_BASELINE_20261023",
  "idempotency_key": "USER_CONFIRMED_COMPLETE_61_30_OCT23_V2",
  "transaction_type": "OPENING_SNAPSHOT_NOT_CASH_FLOW",
  "total_usd": "61.30",
  "available_voucher_usd": "25.30",
  "open_stakes_at_cost_usd": "36.00",
  "additional_historical_holdings_included": false,
  "uncollected_prior_returns_added_usd": "0.00",
  "source_library_file_id": "libfile_8bd8ada1560c8191989440c6f7ddf97f",
  "source_version": "2",
  "execution_ids": [
    "CFB_OCT23-01",
    "CFB_OCT23-02",
    "CFB_OCT23-03",
    "CFB_OCT23-04",
    "CFB_OCT23-05",
    "CFB_OCT23-06",
    "CFB_OCT23-07",
    "CFB_OCT23-08"
  ],
  "execution_reference": {
    "path": "evidence/operational/CFB_EXECUTION_LEDGER.md",
    "blob": "218189ae917ad3c3e79461ae7c6fe6d28c2a2278"
  },
  "is_deposit": false,
  "is_profit": false,
  "changes_sandbox_ceiling": false,
  "budget_class": "UNASSIGNED",
  "lifetime_profit_loss": "UNRESOLVED"
}
```

At the user-confirmed baseline: $25.30 available voucher + $36.00 open stakes at cost + $0.00 additional historical uncollected returns = $61.30 total. Cashable voucher identifiers remain private. No settlement, redemption or collection is inferred. The historical +$20 funding remains posted once and is already contained in the user's complete holdings, so it is NOT added to $61.30. Prior stakes/results likewise are not rebooked. Historical opening/cash-flow reconciliation remains unresolved; this baseline supersedes the earlier inability to compute the complete current pot only prospectively. It does not assign production/sandbox buckets or raise the separate sandbox ceiling.

Prospective arithmetic: total pot = available cash/vouchers + open stakes at cost + established uncollected returns. P/L since this baseline = total pot - $61.30 - new deposits + withdrawals. A new wager transfers stake from available funds to open exposure exactly once. Established settlement removes the open stake and recognizes the actual return once as funds or an uncollected claim; score-derived expected returns stay distinct until book settlement is established. Collecting/reinserting a recognized ticket or voucher transfers holdings and is not new funding/profit. Cash retained in the pot after redemption is not a withdrawal. At each new observed holdings update, reconcile the observed amount and retain unexplained differences explicitly. This is accounting implementation, not a money transfer, staking change, prediction, promotion or new schedule.


## October 31 user-confirmed complete holdings snapshot

User supplied photographs of two distinct Caesars Harrah's Columbus vouchers ($25.30 issued October 23, $13.75 issued October 31) and eight October 31 straight-bet tickets totaling $30.00 at cost. User explicitly confirmed these two vouchers plus the placed bets are the *entire current investment*. Snapshot: available vouchers $39.05 + open wagers at cost $30.00 = **$69.05**. This is a holdings snapshot, NOT a deposit, realized P/L, redemption, or independent verification of sportsbook settlement. Eight October 31 tickets: Ohio State-USC over 51 $3 -110; Maryland +2.5 $3 -105; Florida-Georgia over 56.5 $3 -105; Penn State -10.5 $5 -109; Iowa -2.5 $5 -110; Missouri -10 $5 -108; Air Force ML $3 -108; Iowa State +9.5 $3 -105. Distinct ticket images provided in conversation; full ticket identifiers/barcodes omitted from repository. Do not treat tickets as model inputs or recommendation proof. October 23 opening snapshot $61.30 plus Week 8 final-score derived net +$7.75 equals $69.05 arithmetically; sportsbook settlement and intervening cash flows are not independently established. Earlier conversational inference of a $25.30 withdrawal is explicitly superseded: original $25.30 voucher remains held. Do not book withdrawal. No other holdings claimed by user. Production/sandbox allocation remains unassigned. No schedule, decision or model change.


## Additional ad hoc funding — November 7, 2026

User explicitly instructed an additional $20.00 contribution, separate from the previously posted original $20 funding and the $55 weekend wager stakes. Post once as new bankroll funding; no duplicate wager debit, payout, profit, withdrawal or transfer. Actual contribution time and production/sandbox allocation unspecified. Current cash/holdings balance remains unreconciled; sandbox ceiling unchanged.

```cfb-funding-json
{
  "schema": "CFB_FUNDING_TRANSACTION_V1",
  "funding_id": "CFB_ADHOC_ADD20_20261107_001",
  "idempotency_key": "USER_ADDITIONAL_20_ADHOC_20261107_AFTER_NOV06_TICKET_INTAKE",
  "transaction_type": "BANKROLL_FUNDING",
  "amount_usd": "20.00",
  "status": "POSTED_USER_CONFIRMED_ALLOCATION_UNASSIGNED",
  "budget_class": "UNASSIGNED",
  "funding_event_time": "UNSPECIFIED",
  "recorded_at_utc": "2026-11-08T00:43:52Z",
  "source": {
    "original_instruction": "Add twenty additional dollars as an ad hoc entry to the money ledger",
    "evidence_type": "DIRECT_USER_INSTRUCTION"
  },
  "is_wager": false,
  "is_wager_return": false,
  "changes_sandbox_ceiling": false,
  "cash_balance": "NOT_RECONCILED"
}
```

Confirmed explicit funding transactions recorded to date: two totaling $40.00. This is the sum of these recorded contributions, not total lifetime investment or current bankroll. Earlier holdings snapshots remain historical snapshots and are not rebooked.


## November 7 prospective bankroll reconciliation — estimate only

Run CFB_PRODUCTION_READINESS_20261108T043547Z. Direct user outcome statement establishes reported weekend 8-3 ticket record, not collection/payment. Eleven existing tickets cost $55.00; printed payouts applied to reported winners give $102.90 result return and +$47.90 result net. This is a reconciliation note, not another funding record, cash credit, wager debit, payout confirmation or holdings snapshot.

Estimated holdings: October31 user-confirmed $69.05 at-cost snapshot + Week9 hypothetical odds-derived $10.40 net + separately posted November7 $20.00 new funding + November6-ticket user-reported $47.90 net = $147.35. Assumptions: prior wagers settled as calculated, current tickets settle at their printed payouts, no other deposits/withdrawals/adjustments. Week9 $40.40 return is theoretical odds arithmetic, not recovered printed payouts or paid cash. Actual cash/voucher/uncashed-ticket holdings remain NOT_RECONCILED; $147.35 is not a verified cash balance. Do not add $102.90 again on top of the $47.90 net or re-add the original funding included in the October31 snapshot. Ticket redemption later is a holdings transfer, not profit/funding again. No sandbox allocation or ceiling change.


## November 13 observed Caesars payout voucher

CFB_NOV13_VOUCHER_01. Original user-uploaded Harrah's Columbus cashable voucher shows $11.15 issued November 13, 2026 at 16:53 and expiring November 13, 2027 at 16:53 as printed. Timezone unspecified. Source image fingerprint and provenance: `evidence/operational/CFB_NOV13_ADDITIONAL_TICKET_AND_VOUCHER_INTAKE_20261113.json`. Record once as an observed voucher holding. Source of funds, continued possession/redemption, and complete holdings are unconfirmed. This $11.15 observation does not establish new funding, profit, a withdrawal, or settlement of a specific wager. Week 11 issued tickets total $82.00 at cost in the execution ledger. No complete bankroll balance is inferred and older vouchers are not re-counted.

## November 21 execution exposure and observed payout voucher — reconciliation only

Reference: canonical `evidence/operational/CFB_EXECUTION_LEDGER.md` November 21 entries CFB_NOV21-01 through CFB_NOV21-13; original photo-derived intake `evidence/operational/CFB_EXECUTION_TICKETS_20261121_USER_PHOTO_INTAKE.md`.

**CFB_NOV21_TICKET_EXPOSURE**: Thirteen distinct user-confirmed actual wagers totaling **$75.00 stake at cost**, with printed potential gross payout **$143.30** and potential profit **$68.30**. This is a reference to existing ticket outlay, NOT a new deposit, separate second stake debit, realized P&L, confirmed sportsbook settlement or confirmed current cash balance. Production/sandbox allocation UNASSIGNED; opening and current holdings remain NOT_RECONCILED. Never sum this note as an additional cash transaction on top of execution ledger entries. Game outcomes and redemption unverified.

**CFB_NOV21_VOUCHER_01**: Separate user-photographed Caesars Harrah's Columbus **$2.90** payout voucher issued November 21 2026 at 11:05, printed expiration November 21 2027 at 11:05. Observed holding only; cashable identifier omitted. Source wager/transaction, possession and redemption status UNVERIFIED. Do not treat as new funding, profit, settlement of one of the 13 wagers, or withdrawal. Do not combine with older voucher snapshots to assert current holdings without a complete fresh user-confirmed snapshot.

Idempotency: CFB_NOV21_TICKET_EXPOSURE and CFB_NOV21_VOUCHER_01 each documented once. No new funding transaction posted. Existing two explicit +$20 funding records ($40 total) unchanged; no sandbox ceiling change. No engine science or task/schedule changes.


## December 16, 2026 • CFB_DEC12_MONEY_RECON_20261216

Reconciliation only. [Execution ledger](CFB_EXECUTION_LEDGER.md) blob 9b4f6a8d7b286b9efa94668b19a3ec6bbea5ec15. No duplicate cash postings. Use the latest complete October 31 snapshot, which already includes the first $20 contribution and open Week 9 stakes at cost.

| Evidence | Change | Estimated pot |
|---|---:|---:|
| Oct 31 complete holdings | Opening | $69.05 |
| Oct 31 tickets, hypothetical return $40.40 on $30.00 (odds rounding unverified) | +$10.40 | $79.45 |
| Nov 7 confirmed additional funding already posted | +$20.00 | $99.45 |
| Nov 6 tickets, reported outcomes at printed payouts $102.90 on $55 | +$47.90 | $147.35 |
| [Nov 13 grades](CFB_WEEK11_OFFICIAL_OUTCOME_QA_20261115_R1.json), 6–7, score return $76.65 on $82 | -$5.35 | $142.00 |
| Nov 21 user-attested aggregate settlement $57.15 on $75 | -$17.85 | $124.15 |
| Nov 28 user-confirmed paid $130.90 on $91.15 | +$39.75 | $163.90 |
| Dec 12 five graded, score return $67.35 on $37 | +$30.35 | $194.25 |

CFB_DEC12-01 through 07 transfer $47 once from estimated prior $163.90, leaving $116.90 before returns. Add $67.35 score-based gross and $10 open at cost for $194.25. Excluding open stakes gives $184.25 including expected returns. Fresno win adds $38.60 gross to $184.25 for $222.85, loss leaves $184.25. December batch net +$58.95 or +$20.35 respectively under normal settlement. Current estimated performance since Oct 31 is +$105.20 excluding funding, open at cost.

User reported a possible $20 on Dec 16. Direction, date and whether distinct from the two confirmed contributions are unresolved. UNPOSTED. If additional funding, estimated pot $214.25 at cost, $242.85 on Fresno win or $204.25 on loss. No change to betting P&L. Explicit posted contributions remain $40 total. Do not add prior voucher observations or rebook returns on collection. No withdrawals inferred, allocation UNASSIGNED, sandbox unchanged.

Actual holdings NOT_RECONCILED. Estimates assume normal payouts and no omitted flows. To reconcile compare one complete snapshot of cash, current vouchers, open stakes and uncollected settled tickets counted once against this bridge. Verify any extra funding separately and retain unexplained differences. No settlement inferred from issuance.

Execution source update for CFB_DEC12_MONEY_RECON_20261216. Use [corrected ticket table](CFB_EXECUTION_LEDGER.md) blob 98f89724fec45495d8539628db9a17c4260f5ee7 in place of the initial batch blob above. Printed maximum payout column restored and all seven rows rechecked in cents. No change to the totals or funds.


## DEC12_FRESNO_FINAL_20261217 • 2026-12-17T20:18:19.009Z

[Execution grades](CFB_EXECUTION_LEDGER.md) 85ca98128366db9eba53cc99aec1b363a938baa2. Replaces the December 16 open-at-cost estimate for the two parlays. The earlier $194.25 estimate included $10.00 of open stakes. Replace that $10.00 with $38.60 printed gross, a net change of +$28.60. Independent check from the pre-batch estimate gives $163.90 − $47.00 + $105.95 = $222.85. December 12 batch net +$58.95, estimated betting performance since Oct 31 +$133.80 excluding funding.

Estimated pot $222.85 under normal settlement. Actual holdings NOT_RECONCILED. No cash receipt assumed. Do not add the same returns again on redemption. The possible additional $20 remains UNPOSTED pending confirmation, which would make the estimate $242.85 only if separate incoming funds. No new deposit, withdrawal, wager or sandbox allocation.

## CFB_DEC17_B01 • December 17 Trip B • Partial intake

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 0e1ea58d79ee6c8cb74531547699ce8930ff7aad, CFB_DEC17-01 through -10. $80.00 singles plus $10.00 parlays = $90.00 placed. Cumulative turnover $503.65 + $90.00 = $593.65 across 110 tickets. Further slips expected.

Prior estimate $222.85 less $90.00 leaves $132.85 excluding these tickets, $222.85 carrying them at cost. Neither figure verifies cash on hand. Replace cost with actual returns as graded, without counting collection twice. No returns, new funding, withdrawal or P&L posted here. Possible separate $20 still UNPOSTED. Actual holdings NOT_RECONCILED. Allocation UNASSIGNED.

## CFB_DEC17_B02 • December 17 Trip B • Partial intake

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob fe15933038425d809c68cd387917e22e46800076. Tickets 11–13 add $10 + $2 + $5 = $17.00. Trip totals $80 singles and $27 parlays, $107.00 across 13 tickets. Cumulative turnover $593.65 + $17.00 = $610.65 across 113 tickets.

Estimated $132.85 less $17.00 leaves $115.85 excluding all 13 tickets. Carrying ungraded tickets at cost gives $222.85. Actual holdings NOT_RECONCILED. No funding, returns or profit posted. Possible separate $20 still UNPOSTED. Allocation UNASSIGNED. More slips expected.

## DEC17_B_FINALS_01 • December 18, 2026

[Execution grades](CFB_EXECUTION_LEDGER.md) blob 1a4cc2ba4c11033ee8b8fc7be96d6af3101443e7. Tickets 01, 02 and 06 return $57.15 by score on $30.00, net +$27.15. Five singles $50.00 and five parlays $27.00 remain open. No additional turnover. Estimated $115.85 + $57.15 = $173.00 excluding open wagers, or $250.00 carrying $77.00 at cost. Check $222.85 + $27.15 = $250.00. Estimated betting performance since Oct 31 +$160.95 excluding funding. Based on 13 tickets received so far for Dec 17.

Actual holdings NOT_RECONCILED. Settlement and collection unconfirmed. Do not rebook returns on redemption. No new funds assumed. Possible $20 remains UNPOSTED.

## DEC17_B_FINALS_02 • December 18 CT games reconciled December 19

[Execution grades](CFB_EXECUTION_LEDGER.md) blob 635e3e4d17f3d3f0e7f1be70c1d5cd2a5187bbbc. Replace $25.00 held at cost on 03, 08 and 09 with $57.10 score gross. Increment +$32.10. Prior $250.00 estimate becomes $282.10 including $52.00 open at cost ($30 singles, $22 parlays). Excluding open tickets $173.00 + $57.10 = $230.10. Independent check $222.85 − $107.00 + $114.25 + $52.00 = $282.10.

Trip to date 6–0, $55.00 graded and +$59.25. Estimated performance since Oct 31 +$193.05 excluding funding. No turnover change. Based on 13 supplied tickets. Actual holdings NOT_RECONCILED. No settlement or cash receipt assumed. Do not count returns again on collection. Possible extra $20 remains UNPOSTED.

## DEC17_B_FINALS_03 • December 19 CT

[Execution grades](CFB_EXECUTION_LEDGER.md) blob 9d6e921d60f41d3050d3645a7e7efb966f911452. Tickets 04, 07, 10 and 12 add $156.35 score gross against $27.00 held at cost. Increment +$129.35. Prior $282.10 estimate becomes $411.45 with $25.00 open at cost. Excluding open stakes $230.10 + $156.35 = $386.45. Check $222.85 − $107.00 + $270.60 + $25.00 = $411.45.

13 reported tickets. 10–0, net +$188.60 on $82.00 graded. Estimated performance since Oct 31 +$322.40 excluding funding. No new turnover or cash flow. Actual holdings NOT_RECONCILED. No settlement or collection assumed. Avoid double credit on redemption. Possible extra $20 remains UNPOSTED.

## DEC17_B_FINALS_04 • December 20 CT

[Execution grades](CFB_EXECUTION_LEDGER.md) blob 5e2f774689fa3b65e56e4065a9e9c2c5457284bb. Remove the $10.00 held at cost for losing ticket 05 once. No payout. $411.45 − $10.00 = $401.45 including $15.00 still open at cost on 11 and 13. Excluding open stakes $386.45. Check $222.85 − $107.00 + $270.60 + $15.00 = $401.45.

Trip B 10–1 by score, $92 graded, +$178.60. Estimated performance since Oct 31 +$312.40 excluding funding. No added turnover or cash flow. Actual holdings NOT_RECONCILED. Settlement and collection unconfirmed. Possible extra $20 remains UNPOSTED. Do not count score returns twice.

## CFB_CLOSED_CASHED_20261220 • Collection confirmed December 20

The user confirmed all closed tickets cashed. [Execution ledger](CFB_EXECUTION_LEDGER.md) blob 70489487c63a2ddec5bedac52299d1a86aaeefe1. Closed winnings awaiting collection are $0.00 at this cutoff. The December gross of $105.95 + $270.60 = $376.55 uses the recorded ticket payouts and was already included. Collection changes status only. Additional credit $0.00. Earlier settled amounts stand.

Estimated funds excluding open stakes remain $386.45 ($115.85 after the two December batches plus $376.55 gross). Tickets 11 and 13 from December 17 carry $15.00 at cost, for $401.45 estimated total. No new cash count, funding, withdrawal, turnover or profit adjustment. The possible separate $20 remains unposted. Do not credit these returns again.

## CFB_DEC20_C01 • December 20 Trip C • Nine open tickets

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 17861a83d25cf9267c5f6aaa6a819efbca6b2eca. Eight singles $140.00 plus one five-leg parlay $5.00 = $145.00 placed. Cumulative turnover $610.65 + $145.00 = $755.65 on 122 tickets. Estimated funds excluding open stakes $386.45 − $145.00 = $241.45. Trip B carries $15.00 on two tickets and Trip C carries $145.00 on nine. Total $160.00 open at cost on 11 tickets. Estimated total $241.45 + $160.00 = $401.45. No realized P&L on this batch.

Harrah's Columbus kiosk 6 issued a $40.60 voucher at 15:07 on December 20 (suffix 0947). Face value documented. Source of funds, redemption and complete cash holdings unconfirmed. No incremental funding, win, withdrawal or settlement posted for the voucher. Actual holdings NOT_RECONCILED. The earlier possible separate $20 remains unposted.

## CFB_DEC20_C02 • December 20 Trip C • Seven additional open tickets

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 8814b83269c5c65c4335f21a693682af525dfdfd. Two singles ($50.00) and five parlays ($35.00) add $85.00 at cost. Cumulative turnover $755.65 + $85.00 = $840.65 across 129 tickets. Trip C now carries $190.00 on ten singles and $40.00 on six parlays. Trip B carries $15.00 on two open parlays. Total open $245.00 on 18 tickets. Estimated funds outside open wagers $241.45 − $85.00 = $156.45. Carrying open tickets at cost gives $156.45 + $245.00 = $401.45. No new funding, voucher redemption, returns or realized profit recorded. Actual holdings NOT_RECONCILED.

## December 22 CT • Five Trip C tickets graded by score

[Execution grades](CFB_EXECUTION_LEDGER.md) blob 6a86c22016e8067b48bf559fb6dc6b19c5e88e7d. Replace $50.00 of open stake with $77.30 printed gross on three wins and two losses. Estimated pot $401.45 + $27.30 = $428.75. Independent check: $156.45 outside wagers + $77.30 score returns + $195.00 remaining stake = $428.75. Thirteen tickets open, two Trip B for $15 and eleven Trip C for $180. The $233.75 outside open stakes includes $77.30 awaiting settlement and collection confirmation. Actual holdings unreconciled. Do not credit the returns again on collection. Turnover remains $840.65 on 129 tickets. No new funding recorded.

## December 22 CT • Independence Bowl final

[Execution grades](CFB_EXECUTION_LEDGER.md) blob 8ef4c5f3fbb46027409c7bdb6ccc45b1872fd4c9. Four losses remove $40.00 from open stake at cost, with $0.00 gross return. Estimated pot $428.75 − $40.00 = $388.75. Cross-check: $156.45 estimated outside wagers before score returns + $77.30 in earlier unconfirmed returns + $155.00 on nine open tickets = $388.75. Trip B $15.00 open and Trip C $140.00 open. Turnover $840.65 on 129 tickets. No new funding or collection posted. Actual holdings unreconciled.

## December 23 CT • New Orleans Bowl final

[Execution grades](CFB_EXECUTION_LEDGER.md) blob 28f9d68661d4c6002f304719f2fda6693050428e. Replace the $20.00 Louisiana −3 stake with its $38.35 printed return. Estimated pot $388.75 + $18.35 = $407.10. Cross-check: $156.45 outside wagers before score returns + $115.65 unconfirmed gross returns + $135.00 open at cost = $407.10. Eight tickets open. Turnover $840.65 on 129 tickets. No cash collection or new funding posted. Do not credit the return again on collection.

## December 23 CT • Trip C winning tickets cashed

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 2062ff7537956e4b5b063a97ccffd0165979d123. User confirmed redemption of four Trip C winners. Printed returns total $115.65, already recognized when graded. Additional bankroll credit $0.00. Awaiting collection $0.00. Estimated funds outside open stakes $272.10 ($156.45 + $115.65). Eight open stakes $135.00, estimated total $407.10. No independent cash count supplied.

## December 23 CT • Armed Forces Bowl final

[Execution grades](CFB_EXECUTION_LEDGER.md) blob 2a7c4ef71e653def3813838e41462dbde1edff9f. Replace the $20.00 stake on ticket 08 with its $38.20 printed gross. Estimated bankroll $407.10 + $18.20 = $425.30. Cross-check: $272.10 estimated outside wagers before this return + $38.20 awaiting collection + $115.00 open at cost = $425.30. Seven open tickets. Ticket 13 carries its original $10.00. The prior $115.65 redemption was already accounted for. Turnover $840.65 across 129 tickets.

## December 23 CT • Poinsettia and Frisco Bowl finals

[Execution grades](CFB_EXECUTION_LEDGER.md) blob ba33058d6df9f1bf1e6b2d529c34ddfa24057669. Replace $50.00 at cost with $38.50 gross on the New Mexico +3 win and zero returns on the two Oregon State losses. Estimated bankroll $425.30 − $11.50 = $413.80. Cross-check: $272.10 outside wagers before outstanding returns + $76.70 awaiting collection ($38.20 Armed Forces under and $38.50 New Mexico +3) + $65.00 open at cost = $413.80. Prior $115.65 collection already recorded. Turnover $840.65 on 129 tickets.

## December 24 CT • Wyoming–Tulane final

[Execution grades](CFB_EXECUTION_LEDGER.md) blob 2c74bcb84d0c73357bbf015c8073ecb7f5f9ead1. Replace $30.00 open at cost with $69.20 printed gross. Estimated bankroll $413.80 + $39.20 = $453.00. Cross-check: $272.10 outside wagers before outstanding returns + $145.90 awaiting collection ($76.70 prior plus $69.20 new) + $35.00 open on two tickets = $453.00. Turnover $840.65 on 129 tickets. Collection unconfirmed for these winners.

## December 24 CT • Trip C winning tickets cashed after the Wyoming final

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 47e85ee28f6010a9944017069e79758fa97b50de. The user confirmed collection of the four outstanding winning tickets. Their printed returns total $145.90, already recognized when graded. Additional bankroll credit $0.00. Estimated funds outside open wagers are $418.00 ($272.10 + $145.90 collected). Awaiting collection $0.00. Two open tickets carry $35.00 at cost, for an estimated bankroll of $453.00. Turnover remains $840.65 across 129 tickets.

## CFB_DEC26_D01 • December 26 Trip D • Ten new tickets

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 740174fa76d20e74078f325e2e69d5344392c0d5. Six singles ($120.00) and four parlays ($30.00) add $150.00 of real-money stakes. Nine tickets totaling $145.00 cover Dec 26 alone. One $5.00 six-leg ticket continues through Jan 2. Each ticket counts once. Cumulative turnover $840.65 + $150.00 = $990.65 across 139 tickets.

Trip B carries $5.00 on CFB_DEC17-13 and Trip C carries $30.00 on CFB_DEC20-12. With Trip D, 12 ungraded tickets carry $185.00 at cost. Estimated funds outside wagers $418.00 − $150.00 = $268.00. Estimated bankroll $268.00 + $185.00 = $453.00. Pending collection from previously graded wins remains $0.00. No funding, voucher, payout, realized gain or loss posted. Actual holdings unreconciled.

## December 26 CT • Pinstripe Bowl winner and three parlay updates

CFB_DEC26_D_FINALS_01. [Execution grades](CFB_EXECUTION_LEDGER.md) blob 79deb56e7c9de3ae6f39ce9227769e2b93272c95. Replace the $20.00 stake on CFB_DEC26-01 with its $39.60 printed return. The estimated bankroll moves from $453.00 to $472.60 (+$19.60). Eleven open tickets carry $165.00 at cost, comprising $5.00 on Trip B, $30.00 on Trip C and $130.00 on Trip D. The three winning parlay legs add no payout.

Cross-check $268.00 estimated outside wagers before this return + $39.60 awaiting collection + $165.00 open = $472.60. Estimated amount outside open stakes including the uncollected winner is $307.60. Sportsbook settlement and collection remain unconfirmed. Do not credit the return again on redemption. Turnover stays $990.65 across 139 tickets. No new funding or wager.

## December 26 CT • Fenway and Duke’s Mayo Bowl finals

CFB_DEC26_D_FINALS_02. [Execution grades](CFB_EXECUTION_LEDGER.md) blob 1f87f118c56f336b817306268f1a23f2a30f664a. Close $45.00 at cost and recognize $37.85 for Illinois +7.5. Zero return on the JMU–Pittsburgh total or the five-leg parlay. Two losing legs on the same parlay cost $5.00 once. The estimated bankroll moves from $472.60 to $465.45 (−$7.15).

Eight open tickets carry $120.00, including Trip B $5.00, Trip C $30.00 and Trip D $85.00. Northwestern $39.60 plus Illinois $37.85 gives $77.45 awaiting collection. Cross-check $268.00 outside wagers before outstanding returns + $77.45 pending + $120.00 at cost = $465.45. No other credit, funding, payout or redemption. Settlement and actual holdings unconfirmed. Do not credit these returns again when cashed. Turnover stays $990.65 across 139 tickets.

## December 26, 2026 CT • 68 Ventures and Cactus Bowl finals

CFB_DEC26_D_FINALS_03. [Execution grades](CFB_EXECUTION_LEDGER.md) blob 1f903f9d88e05d90b0eacdbbf02361f8b399a465. Replace $80.00 at cost with $74.95 in new printed returns for a net change of −$5.05. Estimated bankroll moves from $465.45 to $460.40. Trip D is 4–5 on $145.00 graded, $152.40 gross and +$7.40 net.

Returns awaiting collection by ticket suffix are 9349 $39.60, 8100 $37.85, 2402 $37.85, 4831 $37.10. Total $152.40. 3 open tickets carry $40.00 across trips B, C and D. Cross-check $268.00 outside wagers before collection + $152.40 awaiting collection + $40.00 open at cost = $460.40. Turnover remains $990.65 across 139 tickets. No funding, new stakes, confirmed settlement or cash collection. Do not credit these returns again on redemption.

## CFB_DEC28_EQ01 • December 28, 2026 • Trip E and quarterfinals

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob de94214feb11a848c007e66c692289f1a21b3622. Record CFB_DEC28-01 through 10 once. Nine singles $132.70 plus one two-leg parlay $10.00 add $142.70 at cost. Trip E $125.00 and Q $17.70. Turnover $990.65 + $142.70 = $1,133.35 across 149 tickets. The printed maximum returns are contingent and receive no credit at intake.

Carry CFB_DEC17-13 $5.00, CFB_DEC20-12 $30.00 and CFB_DEC26-10 $5.00. Open cost $40.00 + $142.70 = $182.70 across 13 tickets. Estimated funds outside wagers before collection $268.00 − $142.70 = $125.30. The four December 26 returns totaling $152.40 still await collection confirmation. Estimated bankroll $125.30 + $152.40 + $182.70 = $460.40. No change to realized results. No deposit, withdrawal, voucher, payout or redemption inferred. Actual holdings unconfirmed. Count any later collection once as a transfer of previously recognized returns.

## CFB_DEC28_EQ02 • December 28, 2026 • Four additional Trip E parlays

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 7fcb8e152e879f414c7504559343b2b3c5abd0b7. Tickets CFB_DEC28-11 through 14 add $10.00 + $10.00 + $10.00 + $5.00 = $35.00. Count each once. The full visit now totals $177.70 across 14 tickets, comprising $132.70 in singles and $45.00 in parlays. Cumulative turnover $1,133.35 + $35.00 = $1,168.35 across 153 tickets.

Open cost $182.70 + $35.00 = $217.70 across 17 tickets including the prior $40.00 on trips B, C and D. Estimated funds outside wagers before collection $125.30 − $35.00 = $90.30. The four December 26 returns totaling $152.40 await confirmation of collection. Estimated bankroll $90.30 + $152.40 + $217.70 = $460.40. No funding, payment, redemption, new result or realized change. Actual holdings unconfirmed.

## December 28, 2026 CT • Military Bowl final

CFB_DEC28_E_FINALS_01. [Execution grades](CFB_EXECUTION_LEDGER.md) blob dec4810b8035d229df93e68e7254218bc86201f7. Remove $20.00 on 02 and $10.00 each on 11, 12 and 13 from open cost. Score returns $0.00. Open cost falls from $217.70 to $167.70 and estimated bankroll from $460.40 to $410.40. The winning Army leg on CFB_DEC26-10 earns no separate credit. Trip D’s four returns of $152.40 were previously recognized. Collection remains unconfirmed. No funding, turnover, payout or redemption posted. Actual cash holdings remain unverified.

Position · 13 open at $167.70 · $90.30 outside · $152.40 awaiting collection · $410.40 estimated bankroll · 153 tickets at $1,168.35 turnover.

## December 29, 2026 CT • Holiday and Birmingham Bowl finals

CFB_DEC29_E_FINALS_02. [Execution grades](CFB_EXECUTION_LEDGER.md) blob 05648d7b4480ed4110ca8fb982a8b7a63728e03f. Replace the two $10.00 stakes on CFB_DEC28-03 and 04 with $19.25 and $19.35 in printed returns. Open cost falls from $167.70 to $147.70. The $38.60 gross adds $18.60 net, moving the estimate from $410.40 to $429.00. CFB_DEC28-14 remains open at $5.00 with no partial return.

Four December 26 returns of $152.40 plus these two returns of $38.60 leave $191.00 across six tickets awaiting collection confirmation. Estimated funds outside wagers and outstanding returns remain $90.30. Cross-check $90.30 + $191.00 + $147.70 = $429.00. No new stake, funding, redemption or confirmed payment. Actual cash holdings unverified. Later redemption transfers a previously recognized return without adding profit again.

Position · 11 open at $147.70 · $90.30 outside · $191.00 awaiting collection · $429.00 estimated bankroll · 153 tickets at $1,168.35 turnover.

## December 29, 2026 CT • Trip D winning tickets cashed

CFB_DEC29_D_CASHED_01. The user confirmed collection of the four December 26 winners in the [execution ledger](CFB_EXECUTION_LEDGER.md) at blob 1fb7edcbe75691e904fe39301cc0096a86eebaeb. The printed returns on 01, 02, 04 and 07 total $39.60 + $37.85 + $37.85 + $37.10 = $152.40. These returns were already recognized on grading.

Estimated funds outside wagers rise from $90.30 to $242.70. Outstanding returns fall from $191.00 to $38.60 for Duke and East Carolina. Open cost, turnover, funding and profit are unchanged. No withdrawal or exact holdings count was reported. Cross-check $242.70 + $38.60 + $147.70 = $429.00.

Position · 11 open at $147.70 · $242.70 outside · $38.60 awaiting collection · $429.00 estimated bankroll · 153 tickets at $1,168.35 turnover.


## December 29, 2026 CT • Pop-Tarts and Alamo Bowl finals

CFB_DEC29_E_FINALS_03. [Execution grades](CFB_EXECUTION_LEDGER.md) blob 7786c593dc90bfaa7682c6e10a3f9c93961461d4. Remove $40.00 of open cost for CFB_DEC28-05, 06, 09 and 14. Oklahoma State +2.5 and Houston–Oregon Under 60.5 return $9.70 and $38.20. Houston +3.5 and the four-leg parlay return zero. The $47.90 gross adds $7.90 net to the $429.00 prior estimate. Both surviving parlays retain their stakes with no partial return. The earlier Virginia Tech losses stand without another charge.

The $38.60 for Duke and East Carolina plus $47.90 for the two new wins leave $86.50 awaiting collection confirmation on four tickets. The $152.40 from December 26 was already collected and stays in estimated funds outside wagers. Cross-check $242.70 + $86.50 + $107.70 = $436.90. No new wager, funding, payment or redemption recorded. Actual holdings unverified.

Position · 7 open at $107.70 · $242.70 outside · $86.50 awaiting collection · $436.90 estimated bankroll · 153 tickets at $1,168.35 turnover.

## December 30, 2026 CT • Gator and Music City Bowl finals

CFB_DEC30_E_FINALS_04. [Execution grades](CFB_EXECUTION_LEDGER.md) blob c98e693e1ca3b7197c1dcbf15bd2ceb7569de289. Remove $50.00 in open cost for CFB_DEC28-07, 08 and 10. Louisville returned zero. The Penn State single returned $56.55 and the completed Houston–Oregon Under / Penn State parlay returned $36.00. Printed returns of $92.55 less $50.00 staked add $42.55 net to the prior estimate of $436.90. Tickets 11 and 13 were already closed.

Prior uncollected returns of $86.50 plus $92.55 leave $179.05 awaiting collection on six December 28 winners. Trip E is fully graded. The separate Miami–Utah quarterfinal and three older tickets remain open. Cross-check $242.70 + $179.05 + $57.70 = $479.45. December 26 collection stays counted once. No new stake, funding, redemption or sportsbook payment confirmed. Actual cash holdings remain unverified.

Position · 4 open at $57.70 · $242.70 outside · $179.05 awaiting collection · $479.45 estimated bankroll · 153 tickets at $1,168.35 turnover.

## December 30, 2026 CT • Trip E winning tickets cashed

CFB_DEC30_E_CASHED_01. The user confirmed collection of the six December 28 winners in the [execution ledger](CFB_EXECUTION_LEDGER.md) at blob 82fce6adc9387ce10d49e040c17fad41efb5972f. Tickets 03, 04, 05, 06, 08 and 10 returned $19.25 + $19.35 + $9.70 + $38.20 + $56.55 + $36.00 = $179.05. Those returns were already included at grading.

Transfer $179.05 from awaiting collection to estimated funds outside wagers. Outstanding returns fall to $0.00 and estimated funds outside wagers rise from $242.70 to $421.75. The four open stakes, profit, funding and turnover remain unchanged. Cross-check $421.75 + $0.00 + $57.70 = $479.45.

Position · 4 open at $57.70 · $421.75 outside · $0.00 awaiting collection · $479.45 estimated bankroll · 153 tickets at $1,168.35 turnover.

## Ticket intake • 2026-12-31 • CFB_DEC31-01 through 10

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 8a48c7afccb9678cdb9f4090dcbd5bd3c32fabb7. 10 tickets added for $115.00. 14 open at $172.70. Next CFB_DEC31-11. No funding, settlement or collection posted.

Position · 14 open at $172.70 · $306.75 outside · $0.00 awaiting collection · $479.45 estimated bankroll · 163 tickets at $1,283.35 turnover.

## Ticket intake • 2026-12-31 • CFB_DEC31-11 through 17

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 49b83f37e4aa8374baf917285c9287db3d99e0fc. 7 tickets added for $64.05. 21 open at $236.75. Next CFB_DEC31-18. No funding, settlement or collection posted.

Position · 21 open at $236.75 · $242.70 outside · $0.00 awaiting collection · $479.45 estimated bankroll · 170 tickets at $1,347.40 turnover.

## December 31, 2026 CT • Fiesta and ReliaQuest Bowl finals

CFB_DEC31_QF_FINALS_01. [Execution grades](CFB_EXECUTION_LEDGER.md) blob 18e8c08cc2880d321605b71acd968c7beb518eef. Remove $17.70 on Miami -1 and $30.00 on Nebraska +3 from open cost. Miami returned zero. The Nebraska single (CFB_DEC20-12, ending 3054) returns $57.25 by printed terms, including stake. Net change +$9.55 on $47.70 graded moves the estimate from $479.45 to $489.00.

Open cost falls from $236.75 to $189.05. The five surviving Nebraska parlays retain their stakes. No partial credit. Estimated funds outside wagers stay $242.70. The $57.25 return awaits collection confirmation. Cross-check $242.70 + $57.25 + $189.05 = $489.00. No collection, new stake, new funding or other payment recorded. On confirmed collection transfer this return once without recognizing profit again.

Position · 19 open at $189.05 · $242.70 outside · $57.25 awaiting collection · $489.00 estimated bankroll · 170 tickets at $1,347.40 turnover.

## December 31, 2026 CT • Sun and Las Vegas Bowl finals

CFB_DEC31_F_FINALS_02. [Execution grades](CFB_EXECUTION_LEDGER.md) blob 0db6d6536c25ae46ff0500f2a0a4f2a00df8a917. Remove $90.00 of open cost once. The five SMU +10.5 losses cost $55.00. USC +6 and USC ML cost $15.00. The $20.00 Under 69.5 single returns $37.10 including stake. Net change −$52.90 moves the estimate from $489.00 to $436.10. No partial parlay returns or duplicate losses.

The Nebraska +3 return of $57.25 (3054) and USC–Ole Miss Under 69.5 return of $37.10 (3481) total $94.35 awaiting collection confirmation. Estimated funds outside wagers remain $242.70. Open cost falls from $189.05 to $99.05. Cross-check $242.70 + $94.35 + $99.05 = $436.10. By game date, December 31 is 2–7 on $120.00 for $94.35 gross and −$25.65 net so far. The Miami loss belongs to December 30. No new wager, funding, redemption or other payment. Recognize later collection only as a transfer of the recorded returns.

Position · 11 open at $99.05 · $242.70 outside · $94.35 awaiting collection · $436.10 estimated bankroll · 170 tickets at $1,347.40 turnover.

## December 31, 2026 CT • Texas Bowl final

CFB_DEC31_F_FINALS_03. [Execution grades](CFB_EXECUTION_LEDGER.md) blob 8b5b903a30ef79eb74e8c63fc12893d0d03a55e8. The winning Nebraska ML / Over 44 parlay (6670) returns $40.10 including $10.00 stake. Two Baylor +2.5 losses cost $15.00. The net gain of $15.10 moves the estimate from $436.10 to $451.20. Remove $25.00 from open cost once. No partial returns on the two advancing tickets.

The three uncollected returns are Nebraska +3 ($57.25), USC–Ole Miss Under 69.5 ($37.10) and the new parlay ($40.10). December 31 game results finish 3–9 on $145.00 with $134.45 gross and −$10.55 net. Miami belongs to December 30. No new wager, funding, payment or collection. A later redemption transfers the recorded amount without adding profit. Check $242.70 + $134.45 + $74.05 = $451.20.

Position · 8 open at $74.05 · $242.70 outside · $134.45 awaiting collection · $451.20 estimated bankroll · 170 tickets at $1,347.40 turnover.

## Ticket intake • 2027-01-01 • CFB_JAN01-01 through 10

[Execution ledger](CFB_EXECUTION_LEDGER.md) blob 446f69aac3b48afe97c70a28c1076446882c2b86. 10 tickets added for $104.45. 18 open at $178.50. Next CFB_JAN01-11. No funding, settlement or collection posted.

Position · 18 open at $178.50 · $138.25 outside · $134.45 awaiting collection · $451.20 estimated bankroll · 180 tickets at $1,451.85 turnover.

## January 1, 2027 CT • Observed Caesars payout voucher

CFB_JAN01_VOUCHER_01. Original user-uploaded Harrah's Columbus payout voucher for $30.00 issued January 1, 2027 at 10:49 and expiring January 1, 2028 at 10:49 as printed; timezone independently unverified. Private source photo SHA-256 c89f2f12dea6d9a3b0147e53db1af53b4fbbce1614fc65cb1ec74b52a0def5a1. Observed cashable voucher holding only. Source of funds, whether derived from previously recognized returns or existing cash, and subsequent collection/redemption are unconfirmed. Record the observation once; do not credit a deposit, profit, payment, withdrawal, additional holdings, or specific wager settlement. No new stake or change to the execution ledger; pending $134.45 remains awaiting collection confirmation. The $30.00 is not added to the existing estimated balance.

Position · 18 open at $178.50 · $138.25 outside · $134.45 awaiting collection · $451.20 estimated bankroll · 180 tickets at $1,451.85 turnover.

## January 1, 2027 CT • December 31 winning tickets cashed

CFB_JAN01_DEC31_CASHED_01. [Execution collection confirmation](CFB_EXECUTION_LEDGER.md) blob 0527de27645f5b7db3d7d323401d880edfb62408. User confirmed collection of the three December 31 game winners: $57.25 + $37.10 + $40.10 = $134.45. These returns were previously recognized in the bankroll estimate. Transfer $134.45 once from awaiting collection to estimated funds outside wagers: $138.25 + $134.45 = $272.70. Outstanding recorded returns fall to $0.00. Open cost $178.50, turnover, funding, and profit remain unchanged. Cross-check $272.70 + $0.00 + $178.50 = $451.20. The previously recorded $30.00 observed voucher is not credited again; no full physical cash/voucher holdings count or withdrawal was reported.

Position · 18 open at $178.50 · $272.70 outside · $0.00 awaiting collection · $451.20 estimated bankroll · 180 tickets at $1,451.85 turnover.

## January 1, 2027 CT • Cotton Bowl final

CFB_JAN01_COTTON_FINAL_01. [Execution grades](CFB_EXECUTION_LEDGER.md) blob c32cb4d7b9a24cc618b4f064a87eae4deb9e495a. Remove $60.00 in newly graded losing open stakes: CFB_DEC26-10 $5.00, CFB_JAN01-02 $20.00, 03 $20.00, 06 $10.00 and 09 $5.00. Gross score return $0.00; net −$60.00. Open cost falls from $178.50 to $118.50 and estimated bankroll from $451.20 to $391.20. The three advancing parlays have no partial returns. Prior collection of $134.45 remains counted once. No new stake, funding, redemption, verified bookmaker settlement or receipt adjustment. Rose Bowl postponed; no assumed void or refund. Cross-check $272.70 + $0.00 + $118.50 = $391.20.

Position · 13 open at $118.50 · $272.70 outside · $0.00 awaiting collection · $391.20 estimated bankroll · 180 tickets at $1,451.85 turnover.

## January 1, 2027 CT • Peach Bowl final

CFB_JAN01_PEACH_FINAL_01. [Execution grades](CFB_EXECUTION_LEDGER.md) blob e4f0baba0ffbaa17b2800a6a9044f0af95bff92c. Remove $34.45 from open cost once: four losses at $24.45 and the $10.00 winning BYU +17.5 single (9896), printed return $19.50 including stake. Net change −$14.95 moves the estimated bankroll from $391.20 to $376.25. Open cost $118.50 − $34.45 = $84.05. Estimated funds outside stay $272.70; $19.50 awaits collection confirmation. No partial credit for advancing parlay, no new funding, wagers, payment, or bookmaker settlement confirmation. Cross-check $272.70 + $19.50 + $84.05 = $376.25. January 1 game-date result to date 1–9 on $94.45, gross $19.50, net −$74.95. On confirmed collection transfer the recorded return once.

Position · 8 open at $84.05 · $272.70 outside · $19.50 awaiting collection · $376.25 estimated bankroll · 180 tickets at $1,451.85 turnover.

## January 2, 2027 CT • Citrus Bowl final

CFB_JAN02_CITRUS_FINAL_01. [Execution grades](CFB_EXECUTION_LEDGER.md) blob 58118501c28a536dc40066eaefbed13ecc79d83a. Oklahoma -2.5 single (0954) closed LOSS on $20.00, gross $0.00. Remove $20.00 once from open cost: $84.05 − $20.00 = $64.05. Estimated bankroll $376.25 − $20.00 = $356.25. Outside funds $272.70 and $19.50 awaiting collection remain unchanged. Cross-check $272.70 + $19.50 + $64.05 = $356.25. No new funding, payment or confirmed redemption.

Position · 7 open at $64.05 · $272.70 outside · $19.50 awaiting collection · $356.25 estimated bankroll · 180 tickets at $1,451.85 turnover.
