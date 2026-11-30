# Morning Market Monitor authority handoff repair

Authenticated starting main da7c48e9040b7e9219794434af94cb405f38e271. Task 6ae766e788d881919726d0eeb44450dd, live rollback revision 2026-11-29T19:05:19.760379+00:00. No explicit configured model was exposed, environment selection inherited, effective historical runtime identity not exposed.

| Boundary | Nov. 29 07:00 scheduled 3a97ac92-6d80-8328-a4ec-5fa0f2afdc17 | Nov. 29 13:00 scheduled 838da5f2-97f4-832e-94c5-cb87db9325ea | Nov. 30 manual Week 14 opener |
|---|---|---|---|
| Main | Authenticated read succeeded | Authenticated read succeeded | Authenticated read succeeded |
| Startup | Write discovered; never dispatched; no readback | Write and independent readback verified | Write and independent readback verified |
| Recovery index | Not reached as a production stage | File read returned blob a9d096b74c5d8a5e5bd7616e9651f4870a26ddd3 and empty payload; direct blob fallback identified and not dispatched | Exact current index recovered and used |
| CBS and compiler | Not attempted | Not attempted | Full CBS tables saved/read back (10 fixtures, 20 rows); existing Week 14 compiler replay passed |
| Canonical publication and selector | Not attempted | Not attempted | Atomic publication 59e0facd; selector and 557 pointers passed |
| Terminal closure | Not attempted | Not attempted | 7e67de15 followed by CI acceptance closure da7c48e9 |

Morning report and scope retained in Nov. 29 manual receipt 1322c394d4ea0b7fbf2e713227f79440ce919654 and its linked candidate. Afternoon task result reports no direct-blob dispatch. This demonstrates workflow divergence and an omitted recovery operation. It does not establish worker inability or why the earlier worker stopped. The existing startup block already specifies immediate dispatch, so it was left intact. Selected-publication CI 46418725709 passed; CI is separate from task execution.

## Installed repair

Prompt-only task update, independently read back at 2026-11-30T12:32:34.032877+00:00. Prior prompt SHA-256 9a021e6432d42296491e16585d4a52fc9f77020796bac3570b756edef6c9b436; installed SHA-256 9fc70245b2c5de655de321ad0068c861d468979c83b68e68f7fe579a94174ae4. Task identity, schedule, model configuration, ownership and inherited environment matched before/after. The Week 14 fallback uses the current accepted opener checkpoint and requires exact index blob dispatch on empty Contents payload, then pinned checkout on incomplete blob recovery. The source handoff now supplies the Week 14 URL, normalizer profile, lineage and 10-game/20-row bounds explicitly. No task created, enabled or run on demand. Existing handoff canary uses a fixed historical QA request path and tests helper identity, not this authority-payload boundary, so it was not invoked.

Exact rollback: read evidence/scheduler_qa/CFB_MONITOR_AUTHORITY_HANDOFF_20261130T123211Z_ROLLBACK.json at 71dc5d443284d83ee5c9ab227a79a4b4dfd941f7, blob 116a1169517031f2400b8997bf4b23fb97d75831, and apply its prompt-only restore arguments if rollback is authorized and the live revision is rechecked. Verified original configuration and exact prompt bytes before mutation.

Exact replacement:
If discovery does not establish a newer accepted checkpoint, verify evidence/CFB_ENGINE_CURRENT_RECOVERY_INDEX_v1_312.md at the authenticated current main as the opening Week 14 recovery checkpoint. After github_fetch_file returns an index blob with an empty or truncated payload, immediately dispatch github_fetch_blob on that exact SHA before any status summary. Require complete exact bytes and a matching Git blob. If that call fails or yields incomplete bytes, attempt the established pinned Git checkout path in the persistence procedure and verify the index blob there. If no exact current index can be recovered, record the actual fallback results, keep canonical mutations blocked, attempt independent CBS acquisition where the active profile is verified, and proceed to terminal persistence.

Exact source insertion:
For confirmed WEEK14, use https://www.cbssports.com/college-football/odds/FBS/2026/regular/week-14/ and the same full-table projection below. Use scripts/cfb_cbs_full_board_normalizer.py with --profile WEEK14 and --lineage evidence/audits/CFB_WEEK14_APPROVED_PROSPECTIVE_BINDINGS_20261129.json. Require 10 directed games and 20 team rows, no missing identities, then persist and independently verify the exact tables before compiler work. Use the Week 14 continuation compiler and current accepted selector parents.

## Proof status

Authenticated manual direct-blob probe returned the complete-content field (2,763,555 characters, final v1.312 checkpoint present) for ba874cb487d77835749db1dd25493d4451ec7eb2. The same pinned Git blob and current consumer preflight were independently verified in publication QA. Prompt readback is installed evidence only. No post-edit scheduled invocation was available at the check. Next original slot remains Nov. 30 07:00 CT. Verify its startup/write/readback and exact authority fallback if triggered, then source/capture, timely decisions or evidence-backed no-plays, publication, selector and terminal closure. Repair remains provisional. Original failures preserved. No scientific or Champion effect.
