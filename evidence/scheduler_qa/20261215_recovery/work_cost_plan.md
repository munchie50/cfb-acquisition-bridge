# CFB Engine work cost plan

December 20, 2026 · Central time · Active work plan and first diagnostic results

**First priority is delivering the card on time with fewer manual rescues.** Keep all five current schedules during bowls. Spend less on repeated recovery, oversized responses and avoidable publication retries. The earlier 29–34 starts proposal would remove real checks. The earlier 40–50% savings estimate also lacks a measured baseline. Use verified delivery and manual rescue counts to judge changes.

[Starting commit](https://github.com/munchie50/cfb-acquisition-bridge/commit/1166faec4d9ffab3453ec44beb1a886e57354edd) · [Recovery Index v1.354](../../CFB_ENGINE_CURRENT_RECOVERY_INDEX_v1_354.md) · [Recovery procedure](README.md#december-18-market-monitor-rollback-plan) · [Trip plan](../../operational/bowls_2026/TRIP_PLAN.md) · [Week 16 review](../../CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-12-20_WEEK16_R1.md)

**Apply now in manual work.** Check review timestamps before submission, reuse verified outputs within their freshness limits, and resume only the missing stage. Leave the Monitor code and schedules alone. The offline candidate would not have helped any of the last five failed slots because each stopped before an assessment was saved.

## Start here on continuation

Recover current main, active contracts and any later checkpoint. Compare the next ordinary Monitor slot with its actual receipt and matching job. As of this check the next slot is December 20 at 1 p.m. CT. If it has passed, use its evidence. Protect earlier deadlines and the independent trip card. Do not launch an extra run to test this plan.

1. **Collection stopped.** Identify the rejected event, date and teams. Verify the existing [bracket and alias logic](../../../scripts/cfb_bowl_board.py) before changing it. The [Miami fix](https://github.com/munchie50/cfb-acquisition-bridge/commit/da9d999ab459a59b617a5fd86cc500bfe07a712f) is already present. Preserve exclusions and reject incorrect identities.
2. **Review inputs exist but no assessment.** Check when inputs became available, last substantive progress and whether the reviewer received the handoff. Verify the existing compact review packet works while optional sources are pending. Reconcile late evidence before any submission. Missing evidence of receipt leaves the cause open.
3. **Assessment or request exists.** Recover the same invocation and first incomplete operation under the [scheduled handoff](../CFB_SCHEDULED_HANDOFF.md). If the invocation ended, preserve its result and use the authorized manual path separately. A new price capture requires fresh judgment and the governed numbered request. If publication already succeeded, finish only missing verification or delivery. Never create a competing writer.
4. **Complete delivery.** Count only a timely unattended run with matching identity, fresh full review, exact request, independent gap-free RUN_PASS and both selected reader links delivered. Require two consecutive successes under the same effective configuration. Latest verified streak is 0 of 2. Keep manual success separate.

## Evidence that changed the priorities

| December sample | Finding | Consequence |
|---|---|---|
| Dec 18–19 both slots and Dec 20 morning | All five scheduler records said completed. All five reconciled closures say RUN_INCOMPLETE. Three had a review input. Two hit CBS matchup identity errors. None had a saved assessment or publication request. | Prioritize collection and handoff before speeding up later writes. These slots span different configurations. |
| Manual Monitor work in that interval | Four separate manual closures report RUN_PASS. The [Sunday publication](../../run_receipts/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_PUBLICATION.json) and [closure](../../run_receipts/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_RUN_CLOSURE.json) match both selected reader files. | Reuse valid completed work at its proved boundary. A manual result cannot count for a failed scheduled slot. |
| Current authority and tasks | All 607 index references matched the pinned Git tree by path and blob. Five enabled schedules matched the [activation record](../20261216_bowl_activation.json). | Reference count and prompt length do not establish how much the model processed. Retain the full index and safeguards. |

### Prevent a known publication retry

Before submitting a new conditional decision, check each immutable review using the existing [conditional review rules](../../../scripts/cfb_conditional_recommendation_profile.py). Require the exact path, blob, accepted ancestry, and recording time ≤ commit time ≤ decision state time ≤ observation time. Preserve the stricter prior-decision ordering for reconsiderations. Use timestamps already available from the current job where verified. Never change the timestamps, round off fractions or relax the gate.

The [failed publication](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50651484883/job/156294073819) rejected the time ordering. For game 401874413 the first commit at 16:37:28 UTC preceded the recorded time by 391 ms. The [next commit](https://github.com/munchie50/cfb-acquisition-bridge/commit/6a90a7b76066359fd73852d30b96485559b0bd16) already contained identical bytes 1.609 seconds after recording, before the first request. The [second request](../../run_receipts/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_PUBLICATION_REQUEST_2.json) used a later valid reference. The other two reviews cleared the lower time bound on their first references.

If this recurs, use only a verified later ancestor with identical bytes that satisfies **all** original limits. If unavailable, flag the exact gap. Keep the compiler and independent checks. This is a manual preparation check. Automatic prevention and time saved remain unproved.

## Spend less on each request

| Request | Do only the work needed |
|---|---|
| Status or saved card | Check current task records, matching closure and applicable saved outputs. Return the result, age, deadline and gaps. Expand research only on an actual review request. |
| Production and catch-up | Use verified current inputs once within their allowed scope. Refresh prices, availability, weather and deadlines. Screen every due game including earlier passes and all required markets. Focus additional research on changed or missing facts. Refresh affected legs, combinations and rankings together. Keep the afternoon review and required delivery. Rebuild a PDF only for material changes, required delivery or a user request. |
| Repeated failure | Check previous fixes and actual logs first. Test one cause against retained inputs. Use parallel work only for independent questions with a clear benefit. Serialize writes. Record results in the existing recovery or weekly record. |

Preserve Production v5 with accepted amendments through [v5.3](../../CFB_ROUTINE_V5_3_OPPORTUNITY_SCREENING_AMENDMENT_20261128.md), v6 test status, Champion v1 and frozen history. Only Monitor publishes official decisions. Keep independent final verification, coverage, trip windows, corrections, rollback and separate ticket and money ledgers. Never use tickets for training.

## Schedule decision

| Role | Bowl starts/week | Normal | Reason to retain |
|---|---:|---:|---|
| Monitor | 14 | 14 | Morning decision and afternoon update |
| Bowl Trip Review | 14 | 0 | Independent fallback, staging, finals and repricing |
| Evening | 7 | 3 | Personnel changes and deadline conflicts before the next Monitor |
| Health | 7 | 7 | [Same-day checks](../../../scripts/cfb_health_handoff.py) cover two Monitor slots per audit date. Cutting four days removes eight same-day checks. |
| Weekly QA | 2 | 2 | Independent outcome checks and learning |
| **Total** | **44** | **26** | **18 fewer starts after the seasonal transition** |

At the existing January 25 handoff, preserve title-result follow-up. Verify Bowl Review expired and Evening returned to Wednesday–Friday at 7:30 p.m. CT. Health has a January 26 restoration check. Compare exact live settings before restoring only the affected schedule from [rollback](../20261216_bowl_rollback.json). That file already includes Bowl Review. Never restore it wholesale. Confirm four active tasks and one free slot. The 41% difference is scheduled frequency only.

## First isolated test and release decision

**Hold the code change.** In replay an interrupted recovery tried to create an assessment already saved. A scratch variant read it back and required exact bytes instead. It still created and verified missing assessments. The clean submission had no call savings. None of the five observed failures reached this point.

| Controlled replay | Existing | Trial |
|---|---:|---:|
| Clean submit, instrumented mock calls | 40 | 40 |
| Four successive resumptions after an assessment existed, mock calls | 74 | 70 |
| Numbered retry recovery, instrumented mock calls | 24 | 23 |

The five avoided duplicate creates carried 338,783 bytes of assessment content in total. The simulation measures request content only. It cannot establish typical traffic, time saved or allowance savings. The repeated startup read crossed a verification boundary and stays. Main, authority, receipt, price and independent readbacks stay fresh.

<details>
<summary>Reproduce the isolated comparison</summary>

Use a disposable copy of the starting commit. The ordinary Git clone failed TLS verification in this environment. The replay used connector-fetched files checked against the commit tree. No live mutations, fabricated Git history or production compiler run. Use [startup](../../../scripts/test_cfb_scheduled_prompts.cjs) and [recovery](../../../scripts/test_cfb_monitor_recovery.cjs) with the [installed Monitor prompt](dec19_monitor_repair.json) field `candidate_prompt` as a plain text argument. In the trial copy only, replace the assessment save in [the controller](../../../scripts/cfb_monitor_task.js) with the following block and point disposable prompt fixtures at the trial blob. Never change historical records or the live pin.

```js
  const body=json({run,startup:blob,commit,review,worker});
  if(savedReview){
    const persisted=await get(checkpoint);
    if(persisted?.content!==body)throw Error("Readback conflict "+checkpoint);
  }else await save(checkpoint,body);
```

Count operations at the recovery test's mock tool entry. Compare clean submit, interrupted source review, card, review and request writes, then the numbered recovery. Compare stored output identities and the remaining operation sequence. Existing startup and recovery suites passed in both copies. The trial rejected wrong startup, conflicting assessment, changed bytes, missing readback, tampered readback and denied access before any derived write. All 20 navigation reader tests passed separately. A real saved-assessment retry with material cost is the trigger to revisit this candidate.

</details>

## Measurement, release and rollback

Use ordinary Health and Weekly QA checkpoints. Compare like-sized slates and deadlines on the same configuration. Count eligible slots, timely verified deliveries, manual rescues, repeated research, failed requests and user interventions. Record elapsed time and comparable usage readings only when observable. Distinguish mixed account usage from per-task cost. Include GitHub compute and maintenance if work moves there. No added cadence or parallel reporting system.

Keep a change only if total work or delivery time improves with identical coverage, authority and verification, no new missed deadlines and no increase in manual rescue. Test one change at a time. Save the current commit, affected blobs, live prompt, schedule, pin and exact inverse before a live edit. Re-read and verify after it. On changed decisions without new evidence, stale inputs, missing checks, duplicate writes or deadline risk, stop and restore only the matching changed field. Reconcile intervening edits first. Preserve every valid decision and financial entry.

After postseason reconciliation use the [existing offseason sequence](../../../CFB_OFFSEASON_ROUTINE.md#process-and-efficiency-work-in-weekly-qa). Trace Week 14 misses first. Compare existing deterministic workers with any proposed transfer using identical inputs, actual cost and verified delivery before considering deployment. This plan installs no new job or production code. To supersede these notes, append a dated correction in this same recovery folder and preserve the original test evidence.

## December 20 follow-up before the afternoon Monitor

[Baseline](https://github.com/munchie50/cfb-acquisition-bridge/commit/e938c78f93d34e8ecb39bc9deb1eea7eec7d073a) · [Read-only review check](../../../qa/cfb_review_clock_preflight.py) · [Verified revision](https://github.com/munchie50/cfb-acquisition-bridge/commit/a5da68d0ab5984e49afbd39d7815c051d57580f2)

**Next action.** Inspect the first ordinary Monitor invocation after the morning failure. The 1 p.m. CT slot was still ahead at this checkpoint. Match its scheduler ID to the original receipt and examine only the first missing stage. Keep the separate trip fallback. No restart, timer change, production deployment or live reliability credit from this work.

**Manual prevention.** For a proposed conditional submission in a verified checkout, run `PYTHONPATH=scripts python3 qa/cfb_review_clock_preflight.py < draft.json` before sending the request. Skip it for rows without a new conditional review. It reads the existing immutable review through the production loader and writes nothing. Where the connector has already verified the reference, ancestry and exact bytes, use the same module’s `check_clock(row, content, committed_at, observed_at)` on that evidence. Keep the original compiler, prior PASS, source, freshness and approval checks. Missing ancestry means verification is incomplete. Rollback is to stop using this optional diagnostic and keep the original manual checks.

The first Sunday request correctly flagged game 401874413 at −391 ms. All three references in the corrected request cleared the clock check. Three earlier drafts had no conditional rows. Eight negative controls and equality at the boundary passed. GitHub confirmed the four distinct reference commits were ancestors of the pinned baseline and their path contents matched. Direct Git checkout failed certificate verification, so the positive replay exercised the clock function on independently verified connector evidence. The command refused missing Git history. A successful command with conditional rows in a full checkout and prevention of a live retry remain unproved.

**Collection evidence.** Recovered the four archived CBS pages from each of [manual publication 50651642716](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50651642716) and [scheduled GitHub collection 50657141589](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50657141589). Both ZIP digests and manifest files matched. The unchanged projector reproduced both captures byte for byte, with 40 games, 80 team rows, 31 future games and four separate quarterfinal slots. The 11:31 a.m. CT collection contained the Miami alias. Six deliberately invalid cases were rejected, including a wrong event, date, opponent, feeder, Miami school and duplicate slot. Optional personnel coverage was unavailable. Preserve direct availability research. This proves the collection repair on observed inputs only.

**Handoff decision.** The installed controller returned all 40 identical game rows and the same capture both before and after late sources in each retained case. Only the optional source groups needed reconciliation. Timing uses Git commit clocks and actual scheduler exits. It does not establish when the reviewer saw the packet.

| CT slot | Review input UTC | Worker source UTC | Seconds from input to exit |
|---|---|---|---:|
| Dec 18 morning | 13:00:58 | 13:01:06 | 26.8 |
| Dec 18 afternoon | 18:56:58 | 18:57:07 | 20.3 |
| Dec 19 afternoon | 19:00:50 | 19:00:57 | 30.2 |

The existing handoff can already start review 7–9 seconds before these optional sources. No extra polling or wait reduction is justified. Keep the December 19 cold-session repair under observation.

**Reuse Sunday findings.** [Weekly QA](../../run_receipts/CFB_WEEKLY_QA_20261220_0900CT_RUN_CLOSURE.json) closed incomplete after the chat ended. All nine finals, directed scores, NCAA and CBS identities, signed margin and total errors and Brier scores agree with the [rolling scorecard](../../operational/CFB_WEEK16_OFFICIAL_OUTCOME_QA_20261220_R1.json) at worker precision. Use the observed CBS ID for the documented North Texas–Buffalo reversal and preserve the frozen team order. Reuse this verified comparison for unchanged rows. Check only new or corrected results and outstanding admission, timeliness and readback evidence during catch-up. Independent source requirements still apply. No scorecard rewrite or promotion. Work allowance saved remains unmeasured.

## December 20 afternoon · first-request accuracy

The 1 PM slot saved the 11-game assessment and card. Manual recovery published at 1:20 PM CT and the independent reader closed the original invocation with zero gaps. Record one manual rescue, three manual submissions, two failed manual submissions, and zero unattended successes toward the two-run requirement. Work allowance and attributable cost were unavailable. [Original closure](../../run_receipts/CFB_MARKET_MONITOR_20261220T190000Z_SLOT_RUN_CLOSURE.json) · [Verified publication](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50668743051)

**Before the next manual submission**, start with the request-bound decision ledger and latest verified collection already in hand. For a conditional becoming PASS, copy its original reconciliation and planning timestamps into the proposed row. Clear the actionable terms as required for PASS. Compare by game ID before sending. Check the proposed capture blob against the latest verified capture. If it differs, inspect all due games for price changes and revisit affected decisions, combinations and rankings. Keep the independent live capture comparison because prices can move again. Reuse the prior football review within its freshness limits. Submit once these checks agree.

**Replay evidence.** Using the two adjacent Week 16 decision packets from the [published ledger](https://github.com/munchie50/cfb-acquisition-bridge/blob/a3190126bb07a4d8e7913bab8f55bf115a1023c3/evidence/operational/CFB_DECISION_WAIT_LEDGER.md), retained the actual compiler-assigned state metadata and overlaid each saved request’s 40 rows. The existing `selected_block` validator rejected [request 2](../../run_receipts/CFB_MARKET_MONITOR_20261220T190000Z_SLOT_PUBLICATION_REQUEST_2.json) and [request 3](../../run_receipts/CFB_MARKET_MONITOR_20261220T190000Z_SLOT_PUBLICATION_REQUEST_3.json) for removing a saved planning cutoff. [Request 4](../../run_receipts/CFB_MARKET_MONITOR_20261220T190000Z_SLOT_PUBLICATION_REQUEST_4.json) passed and exactly reproduced the parsed published decision packet. Six further cases tested removal and a one-second extension separately for each of the three planning cutoffs. All six were rejected. This replay covers decision transitions only. Request 2 also had a changed capture in live execution.

**Next measurement.** At the next ordinary Monitor slot under the current workflow, use the existing Health checkpoint to record whether the first request was accepted, the number of submissions and manual rescues, and the time to independently verified delivery of both selected reader links. Keep the existing schedules and coverage. Hold the duplicate-assessment optimization pending observed material cost. A clean replay or manually recovered slot earns no unattended acceptance credit.

## December 20 • decision review and changed-price recovery

**Continue here.** The [decision audit](../../audits/CFB_WEEK16_DECISION_RESTRICTION_AUDIT_20261220.md) found a break in the afternoon price-change handoff. The [offline proposal and tests](reprice_candidate.patch) are built and replayed. They have no live effect. The existing manual safeguards and verification requirements still apply. Keep the current schedules, six-side coverage and price rules. For an analyst trigger against an official PASS, give a current answer on that specific market. Only build a V3 reconsideration with new qualifying evidence and the full prior ledger row.

**Why this comes first.** [Run 50668516907](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50668516907) rejected changed terms before the fresh packet was emitted, leaving publication without its preflight artifact. That differs from the later lost-cutoff failure. The proposed change preserves reviewed rows on matching captures. On mismatch it compares the accepted rows with the original input, preserves their field order, emits a reassessment packet without a draft and requires independent source verification. Only a verified change can trigger the existing controller's explicit price rejection. The rejected request cannot publish.

**Offline result.** Applied the persisted patch to disposable copies, reran the tests and reversed the patch, restoring both original files byte for byte. Used the December 20 startup, request 2, the later successful capture, the actual 40 prior rows and the unchanged controller. Simulated clocks before and after 1 PM both reached REPRICE with zero writes. The later test supplied the four corrected decisions from request 4. The controller emitted one numbered request in memory with all 40 rows equal to request 4, including the three retained cutoffs. It did not generate new football decisions. The test rejected 16 bad collection or publication inputs, 11 bad controller inputs and three inadequate submissions. This verifies the handoff logic. Git ancestry, raw page normalization, network calls, log transport, clocks and remote writes were simulated. No live delivery, recurring cost reduction or unattended success is claimed.

**Reproduce in isolation.** Start with [the audited files](https://github.com/munchie50/cfb-acquisition-bridge/tree/2d304ffdf8527811b6451e9b071846a9b5f2e96b) in a disposable checkout with Python, PyYAML and Node. Run from the checkout root. Never apply the proposal directly to a live checkout.

```sh
set -eu
proposal=evidence/scheduler_qa/20261215_recovery/reprice_candidate.patch
git apply --check "$proposal"
git apply --whitespace=error "$proposal"
PYTHONPATH=scripts python3 qa/replay_monitor_reprice.py
git apply -R "$proposal"
git diff --exit-code -- .github/workflows/cfb_monitor_collection.yml scripts/cfb_reviewed_monitor_publication.py
```

**Next test before release.** Use the existing isolated workflow procedure with a real verified package. Confirm one complete log packet, artifact transfer, no draft or write on mismatch, fresh assessment, preserved cutoffs and independently verified delivery on the matching path. A missing artifact, drift, ambiguous source or partial log must stop the retry. Recheck the pinned controller and both affected files against the current branch first. The tested workflow blob was `aa554fb3c8537fa5045d1e8fffa73a0d3e2816b9` and publisher blob `76afcf104beb828681cb00465b2d129dccc29163`. Withhold release if either route fails. If later activated and a regression appears, reverse only the deployed change in a forward commit and verify the restored files and live settings. Retain two consecutive natural successes as the delivery standard.

## December 21 · changed-price repair in production

The December 21 7 a.m. CT scheduled Monitor published after three requests, two price rejections and zero manual rescues. First request to independent closure was 9m39s. Exact allowance cost is unavailable. The compiler stopped before delivering the new capture to the reviewer on both rejected submissions. The trip deadline did not cause either rejection. [Morning production receipt](../../run_receipts/CFB_MARKET_MONITOR_20261221T130000Z_SLOT_RUN_CLOSURE.json)

On the isolated QA branch, a deliberately old genuine capture exercised the live stale-request path. [Changed-price workflow](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50811745266) transferred one complete price-change packet with verified source evidence and no publishable draft. The production-pinned controller recognized REPRICE without reconstructing evidence from a failed run. The reviewer reassessed all 96 offers on 16 Trip C/D fixtures, recorded seven changed offers across five games against the seeded request, and submitted one numbered update with the fresh capture. [Matching workflow](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50812062669) published both QA reader outputs and closed RUN_PASS with no gaps. Independent readback matched all 40 decision rows, three planning cutoffs and both selected reader files. This is a deliberately exercised branch test and earns no scheduled delivery credit.

[Production release](https://github.com/munchie50/cfb-acquisition-bridge/commit/1faa2cb44b00117b22bab078774572c361d7e9b8) contains exactly two files. The production workflow is `ec5ea89229b13e837e59a5f145e90c7968c4203d` and the publisher is `7dbf8519a21e0959dd00e1551e83b717187d7482`. Their bytes match the isolated repair, with the production workflow's original main-branch trigger. The live Monitor prompt and schedule still match `dec19_monitor_repair.json`, and its controller pin is `e316b926ec0d27567a1830f8c5a8c44b6fa26342`.

**Rollback.** Baseline `aa5be508e99d20cfb84a664f156a4c8384f30a47`. After checking for intervening changes, restore only `.github/workflows/cfb_monitor_collection.yml` to `aa554fb3c8537fa5045d1e8fffa73a0d3e2816b9` and `scripts/cfb_reviewed_monitor_publication.py` to `76afcf104beb828681cb00465b2d129dccc29163` in a forward commit. Read back the restored blobs and effective live settings. Preserve later operational history and wagers.

**Next scheduled proof.** Start at December 21, 1 p.m. CT. Use the existing Health checkpoint for the next two ordinary Monitor runs under this configuration. Record first-request acceptance, justified repricing, manual recoveries and time to independently verified delivery. Inspect the actual handoff on the next natural price change, including preservation of decision cutoffs. A stale request rejected with complete handoff and successful subsequent delivery is a recovered change. Routine reliability still requires two consecutive unattended deliveries. Work-credit savings remain unmeasured.

[Release-triggered collection](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50812430205) verified the production preflight. A code-only push includes no publication request. [Repository static checks for the release](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/50812430030) are tracked on the release commit.

## December 22 · Decision delivery and work saved

**Health and Weekly QA.** The original [Monday audit](../../operational/CFB_HEALTH_20261221_1630CT_FINDINGS.json) had 20 due-unverified. Replaying it with only the nine [Sunday reconciled decisions](../../operational/CFB_WEEKLY_QA_20261220_0900CT_MANUAL_RECONCILIATION.md) produced six timely manual, three late and 11 unverified. The [dated timing baseline](../../operational/CFB_HEALTH_WEEKLY_QA_20261222_DECISION_TIMELINESS.json) adds those 11 using the [Trip C deadline set before Sunday](https://github.com/munchie50/cfb-acquisition-bridge/blob/c832cfa040c918136b67c1dcb257e56e8b2b6c6f/evidence/operational/bowls_2026/TRIP_PLAN.md). The [10:40 a.m. manual publication](../../run_receipts/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_PUBLICATION.json) delivered seven PASS and three CONDITIONAL decisions. UNLV’s first PASS came in the [1:20 p.m. manual recovery](../../run_receipts/CFB_MARKET_MONITOR_20261220T190000Z_SLOT_PUBLICATION.json), after the 1 p.m. trip cutoff and before Monday’s 7 a.m. engine deadline. Actual departure and venue receipt times are unknown.

At Monday’s original observation clock the combined result is **16 timely manual, four late, none due-unverified and 20 future games**. The four late decisions have manual reconciliations. The selected baseline preserves Weeks 14 and 15. The original Monday findings, Sunday observation, two historical audit gaps and natural delivery records retain their original status.

Seven distinct regression tests exercised the Health reader and timing counter, including altered source bindings, a future delivery at the Sunday morning clock, and both cutoff rules. The selected index matched all 614 referenced files. The publication, decision ledger, money and weekly-review reader checks passed.

**Monitor and recovery.** The three December 21 afternoon reprices repeated exactly 3,283 UTF-8 bytes of quote-comparison text already present in their saved reviews. The scheduled handoff now asks for one comparison per reprice and a fresh assessment of each due game. [Final reprice](../../operational/CFB_MARKET_MONITOR_20261221T190000Z_SLOT_REVIEW_4.md). For status and catch-up, pair the original closure with the latest verified same-run reconciliation before resuming. Sunday's supplement binds its incomplete closure. Tuesday's [verified Monitor](../../run_receipts/CFB_MARKET_MONITOR_20261222T130000Z_SLOT_RUN_CLOSURE.json) resumed from its saved assessment after a tool-call interruption. Allowance savings are unmeasured.

**Decision check.** Replaying the two Trip B looks at their terms and Western Michigan’s +13.5 to +14 change preserved the official dispositions. Trip C’s three authorized conditionals were tracked by exact side and market and expired at cutoff. [B/C follow-through audit](../../audits/CFB_WEEK16_DECISION_FOLLOW_THROUGH_TRIP_D_20261221.md)

### Five Trip D watches through the December 22 morning review

Publications use CT. At 7:03 a.m. the official sheet had five INCONCLUSIVE decisions. The independent 8:56 check matched all 30 morning quotes. Its 8:59 frozen card retained five lead watches. The following terms are historical independent research observations.

| Lead | Change since the previous afternoon | Question for the next existing review |
|---|---|---|
| UCF spread, #1 | −2.5 at −120 held. Barnett confirmed as starter. | Review rotation and Derry. Price was below the independent −115 floor. |
| Virginia–Northwestern over, #2 | 42.5 at −115 held. Forecast gusts eased to 17 mph. | Recheck Chiles and wind. Observed terms met the independent target. |
| Central Michigan spread, #3 | +3.5 at −105 held. Alternative total fell one point. | Recheck QB and left tackle, and whether +3.5 survives. |
| North Carolina spread, #5 to #4 | −6.5 at −110 held. Pitt lost a half-point. | Weigh Illinois’ losses against UNC’s play-caller change. Independent price floor unresolved. |
| Pittsburgh spread, #4 to #5 | +5 at −111 moved to +4.5 at −105. | Reassess on +5.5 or material QB/line news. Independent price floor unresolved. |

The independent card retained the UCF/over and UCF/CMU pairs, added CMU/UNC and replaced the Pitt triple with UCF/CMU/over. All were watches. [Previous card](../../operational/bowls_2026/CARD_D_20261221T200059Z.json) · [Official companion](../../operational/CFB_MARKET_MONITOR_20261222T130000Z_SLOT_BOWL_CARD.md) · [Frozen desk card](../../operational/bowls_2026/CARD_D_20261222T145933Z.json)

**Next proof.** Use the existing Monitor and December 23 9 a.m. trip review to record the first material change and first exact answer by game, market and side. Unresolved at the earlier of departure, binding expiry or 1 p.m. means pass for that trip. Reconciliation on December 24 cannot extend it. Compare first and last timely card versions when qualified finals arrive. Use the next ordinary Health run to check the selected baseline at its own clock. Measure timely answers, user interventions, repeated work and lost coverage in existing receipts.

**Offseason.** Reused the [eight Week 14 traces](../../operational/CFB_HEALTH_WEEKLY_QA_20261207_DECISION_TIMELINESS.json) and [pregame evidence](../../audits/CFB_WEEK14_PREGAME_WAIT_REVIEW_20261207.md). Each had a named open question on the December 1 board, then no verified answer and publication before the cutoff. Two exclusions are separate. Use the eight traces for the season-close normal/interrupted replay. Retain unknown evidence-arrival and departure clocks.

**Rollback.** Baseline commit `7ca43f4cb574eee85835dff6cb0463aa585cf7d7`. Restore the previous timing path and blob `9c5ef2e6862a163d1910841fe1b70e8669d92746` in a forward index preserving subsequent pointers. Reverse only this release’s wording in the handoff and trip plan after checking for intervening edits. Preserve historical decisions and evidence.

## December 22 · Trip-morning handoff, waiting and market selection

Replayed the first and last retained Trip B and Trip C cards against the saved terms. S0 agreement uses the original home margin against the handicap, the total against the posted number, or the win probability against 50% for a moneyline direction. Paired returns are hypothetical $5 singles, including research and held rows. [Frozen lineage](../../audits/CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json) · [Existing replay](../../../qa/cfb_week16_trip_replay.py)

| Trip B market | First and last W–L | Hypothetical net, first → last | S0 direction agrees on each board |
|---|---:|---:|---:|
| Spread | 2–1 | +$4.18 → +$4.10 | 2/3 |
| Total | 2–0 | +$9.01 → +$9.31 | 2/2 |
| Moneyline | 1–1 | −$0.10 → −$0.10 | 2/2 |

Seven selections in six games. No grade changed; prices improved the total by $0.22. Texas Tech +8.5 covered in the only disagreement with S0. Across the separate nine-game scorecard S0 picked seven winners, with margin MAE 11.62 and total MAE 7.99. Future comparisons should separate market switches and test sensitivity to removing each game. [Early B](../../operational/bowls_2026/TRIP_B_20261217_0905CT_WINDOWS.json) · [Late B](../../operational/bowls_2026/TRIP_B_20261217_0919CT_WINDOWS.json) · [Scorecard](../../operational/CFB_WEEK16_OFFICIAL_OUTCOME_QA_20261220_R1.json)

Trip C’s top tens agreed with S0 on nine early and eight late. One top-ten game has since finished: Western Michigan lost at both +13.5 and +14. A late alternate on the same game, Over 56.5 at −105, won. App State was omitted on both boards. All three leaders were pending through the December 22 morning snapshot. These desk results are separate from official scorecard admission. [Early C](../../operational/bowls_2026/TRIP_C_20261220_1057CT_TRIP_ONLY_WINDOWS.json) · [Late C](../../operational/bowls_2026/TRIP_C_20261220_1117CT_DEEP_REVIEW.json) · [Latest frozen desk review](../../operational/bowls_2026/CARD_D_20261222T145933Z.json)

**Temporary heartbeat.** The saved December 18 Evening trial and its inverse were replayed with actual receipt/closure times and simulated polling clocks. On the interrupted December 18 run, both made one read and missed the later closure. On December 21, both made four reads and found the same closure. The guarded trial is dormant: deleting 567 prompt characters saves zero normal polling calls in this replay. Retain the closure check and the stored inverse; retire the expired text at the next necessary Evening prompt maintenance after verifying intervening changes. [Trial and rollback](dec18_heartbeat_trial.json) · [Interrupted closure](../../run_receipts/CFB_EVENING_AVAILABILITY_20261218_1930CT_RUN_CLOSURE.json) · [Normal closure](../../run_receipts/CFB_EVENING_AVAILABILITY_20261221_1930CT_RUN_CLOSURE.json)

### Trip-morning handoff and offline grading release

The last regular Monitor ahead of departure addresses the prior card's open selections. The 9 a.m. desk can check an existing published condition. Material changes that need fresh Monitor authority are flagged with the source time and cutoff in the existing card. The desk still delivers on time. Replay kept CMU’s +3.5 research watch separate from official authority, preserved three pre-cutoff Trip C conditionals and never revived an expired selection.

The offline weekly grader now accepts a verified actual departure via `--departure DEPARTURE.json`, with `at`, `verified: true` and `source`. A planned trip deadline cannot substitute for an actual observation. Pair it with the original card's exact `--checks`; an earlier check only carries to departure when its source explicitly supplied `valid_until` and the applicable window remains open. The legacy “observed at some check” group measures historical observations. Use the new source-specific departure result for the waiting question. Where available, compare arrival of football news, change of call, and the price/number still offered. Missing evidence precludes assigning benefit or loss to waiting. Use the matching market pairs on first/last boards for the same qualified games; unpriced or unfinished pairs carry no return.

Eight targeted tests passed, including conflicting simultaneous books, earlier availability followed by withdrawal, late snapshots, expiry, and both-priced matched finals. The earliest saved v5.4 D board and December 22 morning edition matched four spreads and one total, all pending. The five lead selections were watches; departure was unrecorded. The next proof is the ordinary December 23 pre-departure reviews and the December 27 Sunday comparison using whatever finals and clocks qualify. Repeat over additional trips before changing model weights or moving a scheduled slot.

**Release and rollback.** Roll back only these handoff, trip-plan and offline QA changes against commit `c69033492024570fd59b000070ea953d4e6ddad7` after reviewing intervening edits. Weekly QA's Sunday instructions switch from “Use qa/cfb_weekly_card_qa.py or the same checks.” to “Follow the Weekly QA paragraph of evidence/scheduler_qa/CFB_SCHEDULED_HANDOFF.md using qa/cfb_weekly_card_qa.py or its documented checks.” so the existing worker can find the new guidance on an ordinary run. Reverse that exact sentence only if it still matches. Retain original forecasts, cards, outcome records and the dated comparisons.

### December 22 quarterfinal publication and confidence replay

All four confirmed quarterfinals have independently reproduced pregame S0 forecasts. The isolated publisher, card builder and weekly grader carried them through as four research watches. The original 40 still reproduce from the ordinary Monitor receipt. Before the December 27 1 p.m. Central Q deadline, the remaining release gate is a reviewed Monitor run that can admit the four alongside the existing bowls and read both groups back. The same study records the fixed probability adjustment, historical results and prospective retention criteria. [Evidence, replay and release criteria](../../audits/CFB_QUARTERFINALS_20261222_S0_QA/README.md)

### December 22 · CBS game abbreviations in market collection

The [1 p.m. Monitor closure](../../run_receipts/CFB_MARKET_MONITOR_20261222T190000Z_SLOT_RUN_CLOSURE.json) identifies CBS event 50052516. The collector now resolves an unfamiliar game label against the unique retained event ID, date, source profile and both ordered team rows. A known team code on the wrong side, a TBD on a fixed fixture, a missing or duplicate game, and a mismatched row all fail. Accepted spellings are printed in the existing workflow log. Weeks 13–15 and the fixed bowl board use the same lookup. The separate playoff and neutral-site orientation rules still apply. Weeks 11–12 use their original team-pair normalization.

Local qualification used fresh CBS pages carrying the observed ARIST@WASH label. The failed workflow retained no raw artifact. The old collector reproduced that exception. The updated collector returned all 40 games and 80 rows, with identical projected bytes to the former collector on a spelling-corrected reference. The retained Navy–Army HTML gave the same bytes after a test spelling change. A 69-game Week 13 replay checked SCAR@CLEM and both Oregon spellings using the [saved short names, team links and display names](../../operational/CFB_WEEK13_CBS_FBS_TABLES_20261128T151119Z_PRETRIP.md) for all 138 rows. The compact archive alone lacks the approved display names and still fails the ordered-team check. The separate outcome scoreboard currently identifies Arizona State–Washington by its retained ARIZST@WASH spelling.

Run `PYTHONPATH=scripts python -m unittest scripts.test_cfb_fixture_identity scripts.test_cfb_cbs_full_board_normalizer` for the 33 regression tests. Rollback baseline for both collector files is `ae2abce5537e24c80e8ab9fcc024047119536817`. Revert the repair diff against the current files after checking for intervening edits. The code push exercises the existing capture and archive replay. Only a subsequent scheduled Monitor publication and independent reader can establish unattended delivery after this repair.

**Production verification.** [Collector release](https://github.com/munchie50/cfb-acquisition-bridge/commit/3fe0b84792233e0064a3d5c6c2062477216afba1) was read back byte for byte on main. The [ordinary push workflow](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/51148933393) succeeded. Its collection and archive verifier each logged the observed ARIST@WASH spelling against the two ordered team rows, and the read-only compiler draft passed. The run had no reviewed publication request. The original December 22 afternoon slot and morning Hot Sheet retain their recorded status. Next unattended proof is the December 23 7 a.m. CT Market Monitor.

## December 22 · Trip C opposite-side and rank review

The [11:17 pregame assessment](../../operational/bowls_2026/TRIP_C_20261220_1117CT_DEEP_REVIEW.json) moved Arizona State to fourth, marked THINNER and preferred +9 to +8.5. The [14:04 delta](../../operational/bowls_2026/TRIP_C_20261220_1404CT_DELTA.json) selected the 10:57 baseline. The final window sheet restored third and used ASU in three of five preferred combinations. All official selections had expired. This is a reader and analyst handoff defect. Tickets and final scores are excluded from the counterfactual decision.

Pregame replay at CBS Washington −7.5 (−120): the home margin of 5.03 falls 2.47 short, while the independent 8.47 clears by 0.97. ASU receiver losses favor Washington; Washington backfield losses temper that case. At DK −8.5 (−112) neither margin clears. Washington ML −325 requires 76.47% versus 57.36% frozen and 62% ESPN outright. Keep the weaker ASU assessment, compare Washington at the exact offered number, and pass on promoting Washington on these inputs. No supported reason in the close to restore ASU or prefer three builds sharing it. A and D on the final sheet were alternatives without ASU. This replay establishes the decision path only.

The weekly rule and trip desk now require the same check in their existing review. Markdown and PDF report repeated selections in the leading five. At the next material Trip D review, verify the latest substantive baseline, the opposite at observed terms for each affected game, and the single and parlay readback. Record an actual reversal only when earned. Rollback: selectively revert these reader, routine and trip-plan changes against parent 54336520c3fe332386d23de09dc188c5b46cbfa9, preserving later work and all frozen cards.

Offline verification: all seven opportunity-card tests passed, including an opposite selection on the same game and an extra build outside the leading five. Rendering the frozen Trip D afternoon card showed Central Michigan +3.5 on four of five, UCF −2.5 on three, and Virginia–Northwestern Over 42.5 on three. These are overlap counts on held research combinations. The underlying card was preserved.

## December 27 · Trip E visibility repair

The first Sunday E snapshot had seven games, four primary point matches, two point misses, one football pass and a Houston alternative. Only ECU had an odds floor. The combined flag conflated missing floors with failures. An independent price filter missed same-book point matches, and manual layout bypassed active-only pair checks. The initial eight comparisons repeated the Houston total on six. The separate reviewed layout reduced it to four. Those are exposure counts only.

Changes against 746f9396200e4be399504adf33b463b8f9138b7b affect reader and review only. Reuse the existing six-way and named-book inputs. No new service, wager, scheduler slot, forecast, training or decision write. Additional work consists of local comparisons over the already reviewed menu and PDF review detail. Benefit is visibility and reproducibility. No claim of profit or scheduled reliability.

Verified 24 reader and weekly tests including archived publication, mixed odds floors, cutoff, stale quotes, concentration and PDF/text replay on E and Q at 20261227T150724Z. Legacy D and prior E/Q render smoke checks passed. On the next scheduled delivery check point-only matches, alternate coverage, one-book price exceptions, scope and peak exposure against that delivery's actual PDF and text. Record any gap here. Roll back only these reader changes and their bindings if needed. Retain frozen evidence.

## December 28 · Manual ticket intake

The [first upload](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/52356984699) spent 118 of 169 static-gate seconds on unrelated historical regressions. The [second](https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/52357867110) spent 152 of 213 there. The full recovery check on the runner took at most one second per batch. Separately, the first manual preflight retrieved hundreds of unchanged files. Neither operation checked the new row arithmetic.

Use the [ticket procedure](../../CFB_GITHUB_CONTENTS_PERSISTENCE_PROCEDURE_2026-10-03.md#december-28-2026--manual-ticket-intake). Prepare from pinned ledger and index bytes plus tree metadata. Leave the full byte check in the existing workflow. Only an independently reconstructed three-file append can omit historical replays and the empty Health job. All other work retains the prior workflow. No schedule, grade, capital, model, prediction or approval change.

Both original December 28 batches replayed in a disposable repository. The first raised open cost from $40.00 to $182.70, the second to $217.70, across 17 tickets. Processing all 14 together gave the same totals. The unchanged preflight passed 618 bindings after each replay. Local preparation took under a second per batch with inputs already present. This excludes uploads, reading slips, network transfer, runner queue and closure. The next ordinary batch should record elapsed time, the selected route, duplicate handling and results in its normal receipts. No live speed estimate until that check. If needed, stop using the helper and return to the standard three-file manual append and full preflight. No historical entries need reversing.

## December 30 · Card review and Sunday grading

At dd16014d4951ad09d705b4843c844d32048d0583 the reader did not preserve structured reasons and confidence during build. Restrictions depended on the combination author. The Sunday replay rejected a separate unranked book quote for the same forecast. Retain the stated labels and contrary case, compare the earlier decision with the latest, and enforce side restrictions through both featured groups and linked rows. Keep the money reconciliation in the rendering step alone. Incremental work uses local files and the same two views. No new crawl, worker or scheduled task.

Local verification passed 30 targeted tests, including the archived December 20 publication. Replayed the December 27 and 28 Trip E snapshots without importing ticket outcomes. Seven primary calls, with the explicitly linked duplicate quote counted only once. A separate restriction test removed both Virginia Tech number variants from preferred mixes. The unchanged Trip F preparation snapshot showed eight unlabeled holds and nine restricted examples. Both views agreed on $40 in three distinct tickets touching four games. The grader returned the same result with and without that display. The runtime checkout was unavailable, so the complete recovery preflight used pinned connector bytes including the reassembled and blob-verified Monitor state.

On the next natural card, check the actual delivery time, private reconciliation, duplicate exposure and reason fields in the two views. On Sunday verify decided counts and flagged changes against independent qualified finals after worker closure. Replay establishes behavior only. Timeliness, scheduled delivery and improved forecast accuracy remain unproved.
