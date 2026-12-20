# CFB decision review • where opportunities stalled

December 20, 2026 • Stage 1 complete • [Audited revision](https://github.com/munchie50/cfb-acquisition-bridge/tree/48de796b547fc1d80bc94047d973e162d0a87b4f) • [Recovery Index v1.355](../CFB_ENGINE_CURRENT_RECOVERY_INDEX_v1_355.md) • [Work cost plan](../scheduler_qa/20261215_recovery/work_cost_plan.md)

**Fix the changed-price handoff first. Keep the decision thresholds.** Then test whether an analyst pick that reaches its terms gets an explicit, market-specific answer from the Monitor before the deadline. On Trip B, both such picks received football analysis. The official rows preserved older reasons. No request tried to qualify either pick as a conditional.

This is a diagnostic and proposed repair sequence. The production controller, workflows, schedules, model, decisions, frozen forecasts, tickets and accounting are unchanged by this audit. Nothing in this review extends a window or grants execution authority.

## 1. A release defect that can cost a manual recovery

The [1 PM recovery change](https://github.com/munchie50/cfb-acquisition-bridge/commit/ee2d13921cc01e67b14c312bc488a54d889742c9) correctly uses reviewed decisions for a matching capture, so expired conditionals can be resolved in the draft. It also moved the price mismatch rejection ahead of the fresh review packet. That broke automatic reassessment on this failure path.

- In [collection](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50668516907/job/156347004255), the fresh CBS capture differed. The optional draft raised “inspect the new collection” at 1:17:50 PM CT. The overall collect job succeeded but produced zero actual `CFB_REVIEW_INPUT={...}` log records. The echoed print statement is code.
- [Publication](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50668516907/job/156347138937) failed at 1:18:07 PM looking for a missing preflight artifact. [The pinned controller](../../scripts/cfb_monitor_task.js#L102-L155) expects an explicit “inspect the new artifact” rejection in the publication job and one verified packet in the collect log. The live prompt pinned controller blob `e316b926ec0d27567a1830f8c5a8c44b6fa26342`.
- Offline, the installed status function with the actual jobs and logs returned a completed workflow without a reprice signal. Replacing just the publication error with the old exact error selected collect job 156347004255, attempt 1. It still had no packet. Changing the error text alone cannot recover this path. A missing artifact alone must never authorize a retry.
- The next failure involved three lost planning cutoffs, independently reproduced in the [earlier replay](../scheduler_qa/20261215_recovery/work_cost_plan.md#december-20-afternoon--first-request-accuracy). [Request 4](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50668743051) succeeded after manual recovery. The slot required three manual submissions including two failures. It earns zero unattended successes. No evidence ties this new regression to older scheduled failures.

## 2. Recheck the decision on the actual market

[Routine v5.3](../CFB_ROUTINE_V5_3_OPPORTUNITY_SCREENING_AMENDMENT_20261128.md) requires the full slate and all six sides of each due game. The [analyst rules](../operational/bowls_2026/FOOTBALL_FIRST.md) and [official publication gate](../../scripts/cfb_neutral_publication_gate.py#L136-L169) answer different questions.

| Step | Finding and disposition |
|---|---|
| Screen | Preserve directed teams, intended market and side, source exclusions, earliest cutoff, original limits, prior reason and model lineage. Inspect adjacent prices and key numbers. Verify what could reverse the football case. |
| Analyst window | Refresh by 15 minutes or earlier on news. Enforce signed spread and under minimums, over maximums, any hard floor, blocks and clearance. The existing pilot allows up to 1.25 percentage points of extra break-even cost for ordinary points prices only. Moneylines and combinations remain strict. |
| Evidence | Mixed CBS prices support screening. A conditional needs a qualifying benchmark and material review. The existing profile permits an identified DraftKings or FanDuel retrieval with valid evidence under the applicable rules. Never manufacture consensus. A pending local check alone does not veto analysis. Verify execution separately. |
| Prior PASS | The [Monitor](../../scripts/cfb_monitor_task.js#L249-L302) records a card separately. Unchanged decisions preserve their evidence. Record a current reason for holding the exact side on the card. For an earned change use the existing [V3 review](../../scripts/cfb_conditional_recommendation_profile.py#L112-L143) with the complete prior row, new benchmark and new material evidence after the PASS, committed before the prospective decision. Preserve original terms and clocks. |
| Delivery | Reassess before the earlier deadline. Compare current capture and proposed changes before submission and again at publication. Verify the selected sheet, companion and closure independently. Keep parlays dependent on qualified legs, overlap checks and an exact combined quote. |

### December 17 evidence

[First review](../operational/CFB_MARKET_MONITOR_20261217T151425Z_MANUAL_REVIEW.md) and [updated review](../operational/CFB_MARKET_MONITOR_20261217T151425Z_MANUAL_REVIEW_2.md) discussed both selections. [Request 1](../run_receipts/CFB_MARKET_MONITOR_20261217T151425Z_MANUAL_PUBLICATION_REQUEST.json) and [request 2](../run_receipts/CFB_MARKET_MONITOR_20261217T151425Z_MANUAL_PUBLICATION_REQUEST_2.json) retained the same two PASS rows. Neither contained a V3 change for them. There was no demonstrated compiler rejection of either pick.

| Selection | What changed | What still needed an answer |
|---|---|---|
| Cincinnati spread • 401874406 | The original +14 concern gave way to +15.5 at −108, then +16 at −111 outside the −110 floor, then +16.5 at −110. | Did the improved number outweigh the remaining quarterback, protection, coaching and secondary risks at a qualifying benchmark? |
| BYU moneyline • 401874295 | −102 met −105 on three morning boards. The original PASS discussed the total. | Did the availability evidence and model advantage justify the moneyline despite uncertainty over returns and depth? |

**Prior-row test.** From both requests’ ledger blob `4599fe2f98e80ba99b14773371c5af647f7336f7`, the two full prior rows exactly reproduce the request rows after removing only `state_recorded_at_utc` and `state_evidence`. In isolated tests of `reconsideration()` with synthetic review loading and times, both full-row digests passed the binding and chronology checks. Both compact digests failed. For each game, a benchmark or material observation at the original PASS time also failed, four further expected rejections. The digest prefixes were 70ef698a vs b2ecb6fd for Cincinnati and d0ad53a0 vs 1080694a for BYU. This tests the binding rule only. It supplies no historical evidence of a qualifying recommendation. Reuse the [existing fixture](../../qa/test_cfb_week13_reassessment_replay.py#L88-L114).

On December 20, the [Arizona State spread](../operational/recommendation_reviews/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_401874411.json), [UTSA–Air Force under](../operational/recommendation_reviews/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_401874413.json) and [Wyoming moneyline](../operational/recommendation_reviews/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_401874415.json) used V2 reviews. Their 1 PM reconciliation boundary came before the 3 PM planning cutoff. These cases show a separate route from an unresolved decision. The later changes-only review cannot revive them.

## 3. Results and limits

All amounts here use hypothetical $5 singles graded from saved prices and directed finals. Count one game, market and side once within each comparison. Different times, related markets and retrospective screens overlap. Do not add the rows or infer ticket profit. No closing-line advantage is established.

| Sample | Observed result | Interpretation |
|---|---|---|
| [Weeks 8–10 comparison](../audits/CFB_STRAIGHT_LINE_PRICE_SUNDAY_COMPARISON_20261112.json) | 25 of 26 paired. Opening 15–9–1, +$22.79. Review 15–10, +$17.92. Lines −$5.00 and price +$0.13. | One push becoming a loss explains the line effect. |
| [Week 9 missed deliveries](../audits/CFB_DECISION_QUALITY_AND_MISSED_WINDOWS_20261029.md) × [official scores](../operational/CFB_WEEK9_CANONICAL_56_OFFICIAL_OUTCOME_RECONCILIATION_20261101.json) | Three of six met saved terms but expired unpublished. Cincinnati +6.5 −110 lost, FAU +13.5 −112 won, Middle Tennessee ML −140 lost. Combined 1–2, −$5.54 on $15. | A deadline failure is real even when the missed selections lose. |
| [Week 11 frozen PASS replay](../audits/CFB_WEEK11_PASS_LOST_OPPORTUNITY_REPLAY_20261115.json) | 40 games, 120 selections, 60–59–1, −$56.08 on $600. Spreads −$14.22, totals −$18.12, moneylines −$23.74. | Broadly reversing PASS would have lost 9.35% in this sample. Three markets per game are correlated. |
| [Week 11 price check](../audits/CFB_WEEK11_STRAIGHT_PRICE_AFTERNOON_COMPARISON_20261112.json) | Three of five displays met price in the morning and four of five in the afternoon. Relaxing by one or two odds points added zero in either check. | Same five conditionals twice. No evidence for a general price change. |
| [Week 13 cutoff review](../CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-11-29_R1_NEXT_TESTS.md) | 41 unresolved cases, zero recovered complete packages at cutoff, three permanent gaps. | Prioritize the earliest deadline and preserve missing evidence explicitly. |
| [Trip A and B review](../CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-12-20_WEEK16_R1_ANALYTICS_ADDENDUM.md) | Trip A’s six close passes all lost. Trip B’s seven first observed ideas across six games went 5–2, +$12.96 on $35. | Separate the early board from the 9:05 AM and later boards. The sample is too small to change a threshold. |

**Timing sensitivity.** Re-running the existing paired grader against both Week 11 official result files exactly reproduced the saved primary and sensitivity reports. At 1:35 PM CT, 86 unchanged lines gained $0.57 in price, 31 changed lines lost $9.27 and three were unavailable. Net −$8.70 across 117 matches. At 1:59 PM the 120 matches lost $8.75. Auburn–Mississippi State finished at 50. Over 49.5 −120 won and over 50.5 −110 lost. Excluding that single selection, the differences shrink to +$0.47 and +$0.42. This supports watching important numbers, without a general claim that earlier is better.

### Twelve saved analyst snapshots

Used [the current comparator](../../scripts/cfb_bowl_windows.py) at each stored `as_of` across [the bowl archive](../operational/bowls_2026/TRIP_PLAN.md). B covers Dec 16 1916 and Dec 17 0905, 0917, 0919 and 1401. C covers Dec 18 0900, Dec 19 0907 and 1407, Dec 20 0905, 1040, 1057 and 1117. Times identify filenames. Matched to [the frozen game bindings](CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json) by event and directed selection, consolidating abbreviations including TXSA/UTSA. Total direction identifies the side. Repeated screen rows count toward workload only.

| Scope | Observations | Distinct sides | In window | Recheck | Pass |
|---|---:|---:|---:|---:|---:|
| B before the desk cutoff | 28 | 7 | 5 | 12 | 11 |
| C in the intended batch | 74 | 17 | 0 | 43 | 31 |
| B expired, excluded | 7 | 7 | 0 | 0 | 7 |
| Other batches on C boards, excluded | 4 | 2 | 0 | 2 | 2 |

- Both status columns matched the archive on all 113 rows. Zero status changes between old and pilot. All three comparator tests passed, including the 22-case matrix. Five [10:40 AM entries](../operational/bowls_2026/TRIP_C_20261220_1040CT_WINDOWS.json) differed only in explanations. WYO, UNLV and OREGST moneylines stored a points check as true instead of inapplicable. WMICH and WISC omitted a points failure flag. Use the comparator on future boards and preserve the originals.
- **First qualifying observations.** Both rules first admitted [Cincinnati +15.5 −108 and BYU ML −102](../operational/bowls_2026/TRIP_B_20261217_0905CT_WINDOWS.json) at 9:05 AM. Both won, +$9.53 on $10. Replacing those with [the later quotes](../operational/bowls_2026/TRIP_B_20261217_0919CT_WINDOWS.json) yields +$9.45. Removing only hard floors adds one pilot display at Cincinnati +16 −111 and zero new selections. The earlier December 16 board lacked hard-floor fields. Preserve that uncertainty.
- **Clearance sensitivity.** The timely B rows include 12 held only for review, four also outside points, four blocked with missing inputs, two review plus floor failures and one floor-only failure. Trip C has 43 review-only, 15 review plus block, eight review plus points, seven review plus floor and one review plus points and block. App State–Middle Tennessee was reviewed and omitted from the [deep ranking](../operational/bowls_2026/TRIP_C_20261220_1117CT_DEEP_REVIEW.json). All C outcomes remain pending at the audit boundary.
- For diagnosis only, forcing `cleared=true` while retaining every other saved input produces 35 C displays across 11 distinct sides under either rule. In B it adds three distinct ideas to the two above. FAU ML lost, Iowa–Tennessee over and UConn–FAU under won. Two depend on the same game. This artificial test bypasses football, personnel, source and exposure checks together. It cannot identify a safe rule to remove. A desk hold and an official conditional can coexist.

### Work that can plausibly be saved

Of 102 in-scope rows, 78 repeated a side. Only 29 repeats had the same number, price, limits, reference, cutoff, kickoff, clearance, block status and flags as the preceding observation for that side. Just five also had identical reasoning and a prior quote no older than 15 minutes. All five were in the December 17 update. Cincinnati and the UConn–FAU total changed. At most **five of 102 explanations** were immediate candidates for reuse under this comparison, subject to source and news checks. Preserve all 102 evaluations. No measured savings in time, credits or allowance. Do not build a new cache on this evidence.

## 4. Proposed correction and acceptance order

1. **Changed-price handoff, moderate release risk.** First replay the [collection workflow](../../.github/workflows/cfb_monitor_collection.yml#L107-L164) and [controller](../../scripts/cfb_monitor_task.js#L218-L248) offline. Keep matching-capture compilation on the reviewed rows. For a mismatch preserve a single verified fresh packet bound to that run, attempt, head, profile and unchanged prior rows. Stop publication and require fresh reassessment. Cover both valid and expired prior conditionals. Reject missing or ambiguous packets, stale sources, changed authority, wrong attempts, bad identities and unrelated errors. No blind retry. Keep cutoff and publication checks intact.
2. **Analyst follow-through, low risk in shadow.** Use one shared prior-ledger read only for flagged cases. At the first timely trigger or material change, compare the exact market with the earlier reason. Record what changed, the remaining fact that could reverse the decision and the last timely check. Reuse the existing card and V3 route. Count held, insufficient evidence, qualified, expired and delivered separately. No automatic promotion.
3. **Measure at the existing runs.** Record submissions, forced rechecks, manual interventions, time to both reader links and outcomes for all flagged cases including losses. Require two consecutive timely, independently verified unattended successes on the same configuration for delivery acceptance. Any identity, freshness, authority or coverage discrepancy blocks rollout. Roll back only the tested delta against the verified pre-change version, retaining history and newer work. Leave broader calibration for prospective evidence.

[Earlier repair history](../scheduler_qa/CFB_DECISION_QUALITY_REPAIR_20261029_CONTINUATION.md) · [Bowl comparison](../../qa/cfb_week16_trip_replay.py) · [Week 11 grader](../../scripts/cfb_grade_paired_straights.py) · [Monitor recovery tests](../../scripts/test_cfb_monitor_recovery.cjs)
