# CFB Weekly Beta Learning Review — Nov. 29, 2026 R1

Manual continuation started 2026-11-30T04:36:11.070Z. Bounded Week 13 learning evidence. The original 09:00 CT QA run remains RUN_INCOMPLETE. Scoped canonical scoring admission passed at a166580d and remains in force. Review selection and missing pre-event evidence remain open.

## 1. Executive state

The active production Champion remains v1 and Challenger remains shadow. The official outcome join at 1b94d65a covered 69 CBS finals independently corroborated by NCAA, with 54 FIRST_FROZEN predictions from the retained September 26 archive, 11 original exclusions and four observation-only fixtures. No later refresh replaced an original. The governed scorecard was admitted at dda229a9. Recovery v1.307 independently passed 550 active pointers and selects the archived November 28 09:14 CT Hot Sheet.

## 2. Prediction assessment

Winner classification by frozen home probability was 30/54 (55.56%). Margin MAE 14.903976, total MAE 13.322127 and Brier 0.225251. Mean actual minus frozen was +3.905 home-margin points and +0.976 total points. A single week and a few large misses do not identify a persistent bias.

## 3. Game-level learning

Largest signed margin errors included Georgia +37.982, UCLA −37.544 and Virginia Tech −31.086. Largest total errors included Kansas–Oklahoma State +45.246, New Mexico State–Middle Tennessee +33.015 and TCU–Texas Tech +27.637. Kansas–Oklahoma State finished 47–49 in two overtimes. Separate overtime scoring in a diagnostic before treating the total miss as a regulation-pace signal. The linked official outcome QA artifact retains each game’s frozen inputs and final.

## 4. Champion and market

The frozen forecast is identifiable for the modeled cohort. Qualified opening-to-close market pairs and matching venue execution clocks are incomplete. Cohort-wide market movement, CLV and causal attribution remain unverified. The ticket comparison below uses point forecasts as directional evidence and the actual retained decision states.

## 5. Decisions and historical replay

The selected 09:14 CT view has 61 PASS, one CONDITIONAL, three HISTORICAL_GAP and four OBSERVATION_ONLY. Its conditional was Kansas–Oklahoma State under 65.5 or higher at −115 or better, expiring at 09:45 CT with venue confirmation pending. A score-only grade at 65.5 is loss. No qualified executable Top 10, one-per-game portfolio or engine-published executable parlay was established from this publication. Corresponding hypothetical amounts and returns are unavailable. The actual ticket grades have a separate denominator.

## Week 13 Saturday execution comparison

| Nov. 28 ticket | Printed selection and odds | Stake ($) | Issue clock as printed | FIRST_FROZEN point forecast | Forecast direction at ticket line | Selected pre-event sheet | Score-based grade and net ($) |
|---|---|---:|---|---|---|---|---:|
| 01 | CMU −3 −115 | 5.00 | 09:58 | CMU −6.55 | Agree | PASS | W +4.35 |
| 02 | Kennesaw −3.5 −107 | 5.00 | 09:58 | Kennesaw −20.77 | Agree | PASS | W +4.65 |
| 03 | Kansas State–Iowa State U52.5 −115 | 5.00 | 09:57 | 45.11 total | Agree | PASS | L −5.00 |
| 04 | Houston −3.5 −108 | 5.00 | 09:56 | Houston −7.43 | Agree | PASS | L −5.00 |
| 05 | Kansas–Oklahoma State U65.5 −113 | 10.00 | 09:55 | 50.75 total | Agree | CONDITIONAL | L −10.00 |
| 06 | Washington +13.5 +100 | 10.00 | 09:55 | Oregon −5.02 | Agree | PASS | W +10.00 |
| 07 | Washington–Oregon U51.5 −113 | 5.00 | 09:54 | 52.98 total | Disagree | PASS | L −5.00 |
| 08 | FAU–ECU U58.5 −112 | 5.00 | 09:53 | 47.57 total | Agree | PASS | W +4.45 |
| 09 | Louisiana Tech–Georgia Southern U52.5 −106 | 5.00 | 09:52 | 44.81 total | Agree | PASS | W +4.70 |
| 10 | Michigan–Ohio State O36.5 −110 | 10.00 | 09:52 | 45.49 total | Agree | PASS | W +9.10 |
| 11 | USC −4.5 −114 | 5.00 | 10:05 | UCLA −2.54 | Disagree | PASS | W +4.40 |
| 12 | Penn State −7.5 −103 | 4.15 | 10:07 | Penn State −0.47 | Disagree | PASS | L −4.15 |
| 13 | UNC −5.5 −110 | 5.00 | 10:05 | UNC −6.62 | Agree | PASS | W +4.55 |
| 14 | Parlay A (09/10/01) +594 | 5.00 | 10:03 | See legs | All 3 agree | No approved parlay | W +29.70 |
| 15 | Parlay B (05/08/06) +614 | 5.00 | 10:00 | See legs | All 3 agree | No approved parlay | L −5.00 |
| 16 | Parlays B and A +4850 | 2.00 | 10:02 | See legs | All 6 agree | No approved parlay | L −2.00 |

Of 13 straight bets, 10 aligned directionally with the frozen point forecast and three differed. The selected 09:14 CT sheet recorded 12 PASS decisions and one CONDITIONAL among these ticket matches. The three actual parlay tickets reuse six distinct straight selections. Leg overlap creates no additional outright wagers. A directional match supplies no calibrated value, qualifying close, or attribution to an engine execution. The applicable book-update clocks and qualified closes are unverified. Ticket 05's exact line and price satisfy the conditional number and price, with its 09:55 printed issue after the 09:45 CT expiration if the printed clock was CT. Venue confirmation at decision time and receipt-clock timezone remain unverified.

Sixteen distinct tickets yielded 9 wins and 7 losses, $91.15 staked, $130.90 calculated gross and +$39.75 calculated net (+43.61%). Caesars settlement, redemption and verified cash balance remain open. Tickets were used solely to audit observed executions. Evidence from the pinned repository tree includes the execution ledger, the 09:14 Week 13 Hot Sheet blob 13bb5a999533de4b71deb8c2b874c54c3bf7b7dd, and the independently reconciled outcome and frozen forecast table blob e8d6d2227848d2c35d937efbc728096079cfc8b3.

## 6. Production failures

The 07:00 Monitor missed original capture and startup persistence. The 13:00 Monitor wrote startup but stopped after an empty index payload before direct blob fallback. QA wrote startup, then left results and closure owed. Health wrote startup and left its wider integrity audit owed. Manual CBS capture, QA and scorecard admission recovered outcome work; the original scheduled capture times remain irrecoverable. Recovery through a pinned repository checkout and exact blob comparison restored access to large files. Its benefit is recoverable evidence at the cost of manual work and elapsed delivery time. Net operational effect is mixed until a natural worker demonstrates timely completion.

## 7. Exclusions

Week 13 retains 11 frozen exclusions and four observation-only fixtures. The approved Week 14 profile preserves two prospective PBP exclusions, San Diego State–Boise State and Indiana–UCLA. A fresh governed RDS download returned the identical SHA-256 2639589dd83a0cd1fe61ef6f09208334fa6f7d4582bff4e824e019ca28b9dbf4. Compatible rows for prior IDs 401860929, 401860926 and 401858538 remain absent in that snapshot. Raw event JSON recovered earlier did not meet the frozen schema. The exclusion control held.

## 8. Challenger and Sandbox

No matched, independently accepted same-game Challenger comparison was established in this review. Week 14 prospective installation and neutral replay are operational evidence only. Defer feature or threshold changes pending prospective matched evidence.

## 9. Learning dispositions

- **OPEN — natural startup-to-delivery proof.** Next evidence is a natural Monitor invocation with direct authority recovery, capture, publication and exact terminal closure. Compare time-to-decision and manual effort to the Nov. 29 baseline.
- **OPEN — historical coverage.** Recover the October 9 morning Monitor original candidate/closure/rejection trace and October 10 Weekly QA original artifact/candidate/closure. Preserve the existing coverage watermark.
- **OPEN — qualified execution and close.** Match the conditional to a pre-expiry venue quote and exact timezone, and recover operator settlement evidence before certifying paid results. The computed grade and directional comparison remain usable at their recorded scope.
- **OPEN — PBP source coverage.** Require compatible normalized inputs for the three named historical IDs before rerunning the affected exclusions.

## 10. Changes and model effect

The governed Week 13 outcome admission and ledger pointer repair were already persisted. This review adds retrospective evidence only. Scientific and Champion effects are none. The Week 14 opening remains prospective.

## 11. Next-week learning agenda

Verify fresh Week 14 collection and deadline-ordered screening after the date gate. Measure usable decisions before cutoff, capture qualified offer clocks, and separate overtime and data availability effects in matched error diagnostics. Revisit the two excluded fixtures only when normalized source changes qualify.

## 12. New evidence this week

All 69 finals matched at directed fixture level, the scorecard admitted 54 frozen predictions, and 16 distinct Saturday slips now have calculated grades. The 13:00 worker demonstrated durable startup before stopping at authority retrieval. A material decision-quality or scheduled-reliability improvement remains unproved.

Evidence: [Official outcome QA](operational/CFB_WEEK13_OFFICIAL_OUTCOME_QA_20261129_R1.md), [selected Hot Sheet](operational/CFB_WEEK13_HOT_SHEET_2026-11-28_0914CT.md), [execution ledger](operational/CFB_EXECUTION_LEDGER.md), [admission closure](run_receipts/CFB_WEEKLY_QA_20261129T201900Z_MANUAL_WEEK13_ADMISSION_RUN_CLOSURE.md).
