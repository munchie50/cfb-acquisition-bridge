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
