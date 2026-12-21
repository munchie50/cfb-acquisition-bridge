# Sunday Weekly QA · December 20, 2026

**Manual reconciliation complete for the nine eligible finals.** The official record contains nine PASS decisions, six on time and three late. The December 19 scheduled Monitor missed both publications. Both were delivered manually. The original Sunday receipt remains RUN_INCOMPLETE. This follow-up closes the outstanding verification questions at the Sunday cutoff.

[Original closure](../run_receipts/CFB_WEEKLY_QA_20261220_0900CT_RUN_CLOSURE.json) · [Sunday learning review](../CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-12-20_WEEK16_R1.md) · [Game studies and original replay](../CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-12-20_WEEK16_R1_ANALYTICS_ADDENDUM.md)

## Score and timing reconciliation

**Correction to the Sunday review.** UConn 42, Florida Atlantic 17 gives 59 points. Ticket CFB_DEC17-01 under 69.5 won by **10.5**. The original review understated the cushion by ten points. The ledger correctly recorded the win and $19.10 gross. The later December 20 collection confirmation supersedes the review's pending collection status for tickets closed at that time.

All nine elapsed games match the dual-source results and the 27 exact S0 values from December 7. North Texas 44, Buffalo 35 uses the original team order across CBS events 50052503 and 50055083. The other 31 original games were pregame. Seven bracket slots are outside this 40-game forecast population. [Original predictions](../audits/CFB_BOWL_OPENING_20261207/challenger_b_2026_refresh_fair_predictions_v1_246.csv) · [Official rolling results](CFB_WEEK16_OFFICIAL_OUTCOME_QA_20261220_R1.json)

Win probability picked 7 of 9 winners. Margin sign picked 8 of 9. The difference was UConn, favored by 0.11 on margin while FAU had 52.60% win probability. The Brier score was 0.177081. Mean absolute error was 11.623 points on margin and 7.986 on total. The average total forecast was 4.29 points low, falling to 1.82 low without North Texas–Buffalo. This small sample supports continued observation. No comparable Champion FIRST_FROZEN cohort or qualified closing prices were available.

| Original planning target, CT | Games | First official decision | Finding |
|---|---:|---|---|
| Dec 14, 1 PM | 3 | Dec 14, 5:55:19 PM | Late by 4 hours 55 minutes. The Week 15 profile had expired and the Week 16 collection profile was accepted that evening. Earlier analyst advice carried its own expiry. |
| Dec 17, 1 PM | 6 | Dec 14, 5:55:19 PM | On time. The Dec 17, 9:20 AM manual review confirmed all six PASS decisions. |

Both original decision-ledger versions matched their publication receipts and Hot Sheets byte for byte. The timing calculation uses the first official publication at the Sunday worker's observation cutoff. It measures publication against planning targets. Venue availability and user receipt time are separate questions. [Rollover evidence](../scheduler_qa/CFB_DEC14_POSTSEASON_ROLLOVER_VERIFICATION.json) · [First decisions](CFB_WEEK16_HOT_SHEET_2026-12-14_1755CT.md) · [Trip B recheck](CFB_WEEK16_HOT_SHEET_2026-12-17_0920CT.md)

## Delivery audit

| Scheduled slot, CT | What happened | Verified recovery |
|---|---|---|
| Sat 7 AM | Collection rejected CBS event 50052622, BYU–Georgia. | Manual publication at 9:26 AM. |
| Sat 1 PM | Review started. The producer ended before submitting a publication request. The cause of termination is unknown. | Manual publication at 2:59 PM. |
| Sun 9 AM Weekly QA | The scheduler marked completion at 9:03:02 AM. The research job saved its closure at 9:03:45 AM. The separate collection job rejected CBS event 50052623, Miami (FL)–Utah. | The research job finished, the four outputs match the terminal candidate and the later Sunday review scored all nine. The Miami identity correction preceded the successful Sunday manual Monitor. |

The Saturday startup IDs match scheduler history, both ended-run closures and their separate manual evidence. Neither scheduled slot earns unattended publication credit. The Sunday workflow failed overall despite the successful research job. The scheduler's completion record preceded the closure by about 42 seconds. Reuse the saved result through verification when this happens. Replaying the original slot cannot improve its delivery time. [Saturday investigation](CFB_HEALTH_20261219_1630CT_MANUAL_RECONCILIATION.json) · [Sunday workflow](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50641141896) · [Identity correction](https://github.com/munchie50/cfb-acquisition-bridge/commit/da9d999ab459a59b617a5fd86cc500bfe07a712f) · [Sunday manual Monitor](../run_receipts/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_RUN_CLOSURE.json)

## Actual wagers

Ticket IDs below refer to the original December 12 and 17 batches. The numbers use printed payouts and one stake per ticket. There were no pushes or voids in the graded set. The user confirmed all then-closed tickets cashed at 10:47 AM CT on December 20. Printed timestamps lack a time zone. The execution ledger retains the issue times and source fingerprints. [Execution ledger](CFB_EXECUTION_LEDGER.md) · [Money ledger](CFB_MONEY_LEDGER.md)

| Closed tickets touching the nine games | W–L | Hit rate | Stake | Gross | Net | ROI |
|---|---:|---:|---:|---:|---:|---:|
| Trip A, 02–06 | 4–1 | 80% | $32 | $77.25 | +$45.25 | 141.41% |
| Trip B singles, 01–08 | 7–1 | 87.5% | $80 | $133.80 | +$53.80 | 67.25% |
| Trip B parlays, 09, 10, 12 | 3–0 | 100% | $12 | $136.80 | +$124.80 | 1,040% |
| **Total** | **14–2** | **87.5%** | **$124** | **$347.85** | **+$223.85** | **180.52%** |

The ten singles went 9–1 on $100 for +$72.45. Six parlays went 5–1 on $24 for +$151.40. Trip A 03 and 06 also included Army. Excluding those two mixed tickets gives 13–1 on $117, gross $319.80 and +$202.80. Army-only 01 and 07 are outside both counts. Adding them to the 16-ticket set reconciles December's closed batches to 16–2 on $139, gross $376.55 and +$237.55. Trip B 11 and 13 carry $15 open. Partial leg wins receive zero payout credit.

For context, November 28 produced 9–7 on $91.15, net +$39.75. The recorded season through Sunday's settled batches has 111 closed tickets on $595.65, estimated net +$343.40 and weighted ROI 57.65%. This uses the ledger's $89.30 through Week 10, then −$5.35, −$17.85, +$39.75 and +$237.55. The season inventory includes the live Baylor wager, estimated returns and user-attested settlements. The 18 open tickets totaling $245 at Sunday's end are outside that denominator. [Season baseline](../audits/CFB_2026_SEASON_BETTING_REPLAY_BACKFILL_20261111.md)

### What the last Trip B card showed

The 7:47 PM CT card (Trip_B_Windows.pdf, version 2, December 17) and the December 17 CBS capture recovered by 7:34 PM establish the pregame comparison. The independent card followed the official 1 PM cutoff. Treat displayed prices as mixed-book observations. The table uses actual stakes for results. [Evening analysis](CFB_EVENING_AVAILABILITY_20261217_1930CT_MANUAL_CONTINUATION_REVIEWED_AVAILABILITY_HANDOFF.json) · [Archived quotes](CFB_EVENING_AVAILABILITY_20261217_1930CT_REVIEWED_AVAILABILITY_HANDOFF.json)

| Ticket | Actual selection, $10 each | Card limit and CBS price | Result |
|---|---|---|---:|
| 01 | UConn–FAU under 69.5 −110 | Secondary, 68.5 or higher. Same quote. | +$9.10 |
| 02 | Cincinnati +16.5 −112 | +16 or higher, same points at −110. | +$8.95 |
| 03 | BYU ML +101 | Alternative to +1.5. ML −102. | +$10.10 |
| 04 | Iowa +4 −110 | Wait for +4.5. Same quote at +4. | +$9.10 |
| 05 | Boise State +18.5 −113 | Wait for +20. CBS +18.5 −112. Lost by 26. | −$10.00 |
| 06 | Cincinnati–Alabama over 54.5 −110 | Wait for 52.5 or lower. CBS 54.5 −114. | +$9.10 |
| 07 | Iowa–Tennessee over 36.5 −114 | Hold at 36.5. CBS −108. | +$8.75 |
| 08 | Indiana–BYU over 43.5 −115 | Hold at 43.5. CBS −110. | +$8.70 |

Two ticket prices improved, two matched and four worsened at identical numbers or on the same moneyline. The three in-range or alternate singles returned +$28.15 on $30. Three outside the point limits returned +$8.20 on $30. Two held totals returned +$17.45 on $20. All eight directions had support in the original S0 point or winner projections. Boise had 13.80 points of apparent cushion at +18.5 and still lost the spread by 7.5. The documented opponent and protection risk warranted attention.

Trip A's Buffalo +11.5 and Kennesaw +6.5 beat the December 12 display on price. The first had 9.97 points of S0 room, the second faced a projected 7.45-point loss. Both covered. Ticket 03 lost on Buffalo ML despite the winning Army leg. Tickets 05 and 06 won with shared Fresno ML. The $10 tied to Fresno returned $38.60. Ticket 06 repeated Buffalo +11.5 from 02, putting $20 on that leg across the two tickets. [Trip A observations](CFB_20261212_MANUAL_BOWL_MARKET_PERSONNEL_RECHECK.md)

### Dependence and replay

Trip B went **10–1, +$178.60 on $92 graded** for a 194.13% return. Tickets 10 and 12 supplied $111.50, or 62.4% of that profit. Both also depended on the Boca under, Cincinnati +16.5 and Iowa +4. Removing both leaves +$67.10 on $85. The following sensitivities change one shared result at a time, holding unrelated outcomes fixed. Groups overlap.

| Graded Trip B dependency | Tickets | Stake | Gross at risk | Net across Trip B if those tickets lose |
|---|---|---:|---:|---:|
| Cincinnati +16.5 | 02, 09, 10, 12 | $22 | $155.75 | +$22.85 |
| UConn–FAU under 69.5 | 01, 10, 12 | $17 | $137.60 | +$41.00 |
| Iowa +4 | 04, 10, 12 | $17 | $137.60 | +$41.00 |
| BYU +1 | 09, 10 | $10 | $85.05 | +$93.55 |
| BYU ML | 03, 12 | $12 | $71.85 | +$106.75 |
| Indiana–BYU over 43.5 | 08, 12 | $12 | $70.45 | +$108.15 |

A BYU loss by at least two would remove both spread and moneyline payouts. Holding its total fixed cuts Trip B net to $21.70. Tickets 09 and 10 used BYU +1 in place of +1.5. Tickets 10 and 12 took Iowa +4 in place of +4.5. Ticket 12 paired BYU ML with the over. Ticket 11 shares Cincinnati and BYU ML. Ticket 13 shares the Boca under. Both open tickets depend on UNLV ML and Nebraska +3.

**Hypothetical comparison at $5 per selection.** The saved grader reproduced the seven-row morning screens at +$13.09 and +$13.31. Texas Tech was a blocked comparison, outside the four ranked analyst singles. All 29 rows across the two Trip C boards stayed pending. The official nine PASS decisions imply zero stake and undefined ROI. The archived cards do not establish a complete ranked official Top 10.

| Evening card sensitivity | W–L | Stake | Gross | Net | ROI |
|---|---:|---:|---:|---:|---:|
| Preferred or secondary, including BYU +1.5 | 3–0 | $15 | $28.65 | +$13.65 | 91% |
| Wait at displayed numbers | 2–1 | $15 | $18.94 | +$3.94 | 26.27% |
| Hold | 2–0 | $10 | $19.18 | +$9.18 | 91.8% |
| All eight, one BYU side | 7–1 | $40 | $66.77 | +$26.77 | 66.93% |

These are separate observations of the same games. The four spread choices went 3–1, +$8.65 on $20. The four totals went 4–0, +$18.12 on $20. Replacing BYU +1.5 with its listed alternate ML adds $0.35. Of the evening options A–D, only A cleared the displayed points. A covered. B–D also covered at their stated thresholds, but Iowa +4.5 was unavailable in this snapshot. E–H still contained future games. Combined offers were absent, so no simulated parlay profit is assigned. Printed ticket prices apply only to actual executions.

## Next matched check

Use the two already archived Trip C rankings to compare exact point changes, prices and market switches after finals. Count each shared game once when testing rank separation. Track whether a new analyst trigger received a market-specific review before expiry. The prior scorecard and board replay resolved the scoring questions without repeating collection. Reusing those results limited the manual work to verification and the additional execution comparison. The value of changing any selection limit is still uncertain. Keep the original forecasts and test whether any advantage persists after removing the largest shared payout.

<details>
<summary>Verification records and source versions</summary>

The timing rows list game ID, disposition, planning deadline and first canonical publication in UTC. The original worker reported nine due decisions as unverified. The evidence here resolves those nine for the Sunday review. Saturday rows list scheduler ID, original outcome, manual run and manual outcome.

```json
{
  "run": "CFB_WEEKLY_QA_20261220_0900CT",
  "scope": "Manual Sunday verification and execution supplement",
  "verified_at_utc": "2026-12-21T17:51:53.395Z",
  "source_commit": "5132176e5b1f18b3f5a16d24b17cfb0a30beba8f",
  "scheduler_id": "3c4ec1c6-4e30-8333-a8d2-c8e24b1ebb1d",
  "original_classification": "RUN_INCOMPLETE",
  "original_workflow": 50641141896,
  "collection_job": 156261371921,
  "research_job": 156261481012,
  "scheduled_delivery_credit": false,
  "manual_verification": "VERIFIED",
  "recorded_score_correction": {
    "game_id": "401874405",
    "ticket": "CFB_DEC17-01",
    "total": 59,
    "under": 69.5,
    "winning_margin": 10.5,
    "ledger_adjustment_cents": 0
  },
  "timing": {
    "as_of": "2026-12-20T15:03:26.789490+00:00",
    "totals": {
      "due": 9,
      "due_on_time": 6,
      "missed": 3,
      "due_unverified": 0,
      "early_on_time": 0,
      "pending": 31,
      "exclusions": 0,
      "timely_manual": 6,
      "timely_natural": 0,
      "later_manual_reconciliations": 3
    },
    "due": [
      [
        "401874403",
        "missed",
        "2026-12-14T19:00:00+00:00",
        "2026-12-14T23:55:19.592827+00:00"
      ],
      [
        "401874404",
        "missed",
        "2026-12-14T19:00:00+00:00",
        "2026-12-14T23:55:19.592827+00:00"
      ],
      [
        "401932016",
        "missed",
        "2026-12-14T19:00:00+00:00",
        "2026-12-14T23:55:19.592827+00:00"
      ],
      [
        "401874405",
        "due_on_time",
        "2026-12-17T19:00:00+00:00",
        "2026-12-14T23:55:19.592827+00:00"
      ],
      [
        "401874406",
        "due_on_time",
        "2026-12-17T19:00:00+00:00",
        "2026-12-14T23:55:19.592827+00:00"
      ],
      [
        "401874295",
        "due_on_time",
        "2026-12-17T19:00:00+00:00",
        "2026-12-14T23:55:19.592827+00:00"
      ],
      [
        "401874296",
        "due_on_time",
        "2026-12-17T19:00:00+00:00",
        "2026-12-14T23:55:19.592827+00:00"
      ],
      [
        "401874297",
        "due_on_time",
        "2026-12-17T19:00:00+00:00",
        "2026-12-14T23:55:19.592827+00:00"
      ],
      [
        "401874298",
        "due_on_time",
        "2026-12-17T19:00:00+00:00",
        "2026-12-14T23:55:19.592827+00:00"
      ]
    ]
  },
  "saturday": [
    [
      "fd8203a4-76dc-8328-809d-b06937a92627",
      "RUN_INCOMPLETE",
      "CFB_MARKET_MONITOR_20261219T152311Z_MANUAL",
      "RUN_PASS"
    ],
    [
      "aff1dc6f-7620-832e-8c0a-a821bab0adc8",
      "RUN_INCOMPLETE",
      "CFB_MARKET_MONITOR_20261219T205614Z_MANUAL",
      "RUN_PASS"
    ]
  ],
  "readback": {
    "evidence/run_receipts/CFB_WEEKLY_QA_20261220_0900CT_RUN_STARTED.json": "d0310ebd1b09fa3a0055ad97ee2c1df05381d51a",
    "evidence/run_receipts/CFB_WEEKLY_QA_20261220_0900CT_TERMINAL_CANDIDATE.json": "87154fc4fd9f25421192afb53f141e7bd6957ff7",
    "evidence/run_receipts/CFB_WEEKLY_QA_20261220_0900CT_READY.json": "ae60743e4f3eae4b84cd8779114e95a89617bbd5",
    "evidence/run_receipts/CFB_WEEKLY_QA_20261220_0900CT_RUN_CLOSURE.json": "49fb85badbfbbb83d11932bb27bd27ab902bb13f",
    "evidence/operational/CFB_WEEKLY_QA_20261220_0900CT_CONTINUATION.json": "b053b233cb3774f8fb5a559679627e957a35e44f",
    "evidence/operational/CFB_WEEKLY_QA_20261220_0900CT_WORKER_WEEKLY_FINDINGS.json": "d392b40c2c1985c7dda5594e587dd113f87d3d5d",
    "evidence/operational/CFB_WEEKLY_QA_20261220_0900CT_WORKER_SOURCE.json": "9188db7a0294365b6d2ee0a3a400216c710764c0",
    "evidence/operational/CFB_POSTGAME_FIRST_FROZEN_SCORECARD.md": "88babef9aa20801533c51d644849bb998ccf6254",
    "evidence/operational/CFB_WEEKLY_QA_20261220_0900CT_WORKER_TIMELINESS.json": "dd2db23df2d0a529d2ed1ef4d35eb61455422845",
    "evidence/operational/CFB_WEEK16_OFFICIAL_OUTCOME_QA_20261220_R1.json": "989b6546390e120399ac074763d6be0e546b41b3",
    "evidence/audits/CFB_WEEK16_20261220_MANUAL_SCORECARD_READBACK.json": "2006ce576e19f717fc9cd7a6e8187c366ec16fd0",
    "evidence/audits/CFB_WEEK16_20261220_MANUAL_DECISION_TIMELINESS_READBACK.json": "a86736598b76436f351b17a437adad21eecb79f4",
    "evidence/audits/CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json": "1adc81113a37d548e9eb782fc28a073c9021ce7d",
    "evidence/CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-12-20_WEEK16_R1.md": "dfc4dd969e5ea7f6c80c8c3c6d37e3d3d725a781",
    "evidence/CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-12-20_WEEK16_R1_ANALYTICS_ADDENDUM.md": "676bbd8bcaba24447064052503321994bd68aca8",
    "evidence/run_receipts/CFB_MARKET_MONITOR_20261214T235218Z_MANUAL_RUN_CLOSURE.json": "02d2314d22ac9118bd5c00036a80635454275b48",
    "evidence/run_receipts/CFB_MARKET_MONITOR_20261217T151425Z_MANUAL_RUN_CLOSURE.json": "4d7e7f05749579b16f1487aca3103fbf52d1acb6",
    "evidence/scheduler_qa/CFB_DEC14_POSTSEASON_ROLLOVER_VERIFICATION.json": "fc4b1de3c36e2493fa1a316d484c917e180167ed",
    "evidence/operational/CFB_HEALTH_20261219_1630CT_MANUAL_RECONCILIATION.json": "99868871cb446cac0587ac3e50f702f01885a418",
    "evidence/run_receipts/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_RUN_CLOSURE.json": "5c563a0c79fc56525226e943e9579d49188ec68f",
    "evidence/operational/CFB_EXECUTION_LEDGER.md": "8814b83269c5c65c4335f21a693682af525dfdfd",
    "evidence/operational/CFB_MONEY_LEDGER.md": "ea675df5f6397d81ba2d19fced3bcd2a91b9726c",
    "evidence/operational/CFB_BOWL_BATCH_A_20261207_PRETRIP_CARD.md": "b148bd69f4be373be3978357460f1beda38a662e",
    "evidence/operational/CFB_20261212_MANUAL_BOWL_MARKET_PERSONNEL_RECHECK.md": "81de281fef364d86158dd53dc571d5b2024d199e",
    "evidence/operational/CFB_MARKET_MONITOR_20261217T151425Z_MANUAL_BOWL_CARD_2.md": "4afee33b000e171076270f47e693b38984e29397",
    "evidence/operational/CFB_MARKET_MONITOR_20261217T151425Z_MANUAL_CBS_CAPTURE.md": "845397ab4e0518d4500456e5978a8cab13a1058f",
    "evidence/operational/CFB_EVENING_AVAILABILITY_20261217_1930CT_REVIEWED_AVAILABILITY_HANDOFF.json": "9ef6fc30d9f2c428ce9b0391bb47ae524b3a9768",
    "evidence/operational/CFB_EVENING_AVAILABILITY_20261217_1930CT_MANUAL_CONTINUATION_REVIEWED_AVAILABILITY_HANDOFF.json": "d4c841b9874473e6f4d4e8368a3a76ab09892b3a",
    "evidence/operational/bowls_2026/TRIP_B_20261217_0905CT_WINDOWS.json": "64a327ab533d4e7a58bf5ac780fa60699dfb8ea9",
    "evidence/operational/bowls_2026/TRIP_B_20261217_0919CT_WINDOWS.json": "6276890c56989e32d1eb2def3d19dd4e6a4a040c",
    "evidence/operational/bowls_2026/TRIP_C_20261220_1057CT_TRIP_ONLY_WINDOWS.json": "4f5df342bcc41a5b6fae3dd8bab1bee141c277db",
    "evidence/operational/bowls_2026/TRIP_C_20261220_1117CT_DEEP_REVIEW.json": "9715a3aca31c55359dcf1cc44024b4465cae9c52",
    "qa/cfb_week16_trip_replay.py": "6cbd0dff2285e4b00fc96c02e7af681612a54065",
    "scripts/cfb_grade_paired_straights.py": "8a3dc5c074f682631a3257b9b52bdf38ee1c2d2f",
    "scripts/cfb_decision_timeliness.py": "df7dfb42d941db60fe708e9171f3191bffcfdc95",
    "evidence/audits/CFB_2026_SEASON_BETTING_REPLAY_BACKFILL_20261111.md": "2bda1e62f0e2ea63106fb2184857e0ee7a934b64"
  }
}
```

</details>
