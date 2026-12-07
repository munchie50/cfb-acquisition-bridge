# December 7 manual Engine Health findings

Run CFB_HEALTH_20261207T223902Z_MANUAL_DEC7. Reviewed 2026-12-07T22:40:11.881Z against scheduled start 881ff5cfda3b006c2c3bc8f342a4712f80997126. Original Health slot 2a86f42d-2b74-8321-9ecd-d686df9c194a wrote only 86a284ed54a305c584e12a92e75d3f946be8c555. Original remains RUN_INCOMPLETE. Manual result RUN_INCOMPLETE for scheduled delivery evidence and retained historical gaps.

| Monitor slot CT | Scheduler run | Original evidence and disposition |
|---|---|---|
| 07:00 | fd9c54ab-4e64-832f-8aa4-e1da66979df3 | Scheduler completed. Original startup, owned sheet and closure unrecovered in pinned tree and Dec 7 reconciliation 648ec6199. Earliest operation unverified. |
| 13:00 | 723b016b-9d58-8321-9320-55eaf17cb82e | Exact latest-result match. Startup e90d1fb4 / acf91c5e2335ab028780b25b5398aea7b878397e. Authority read not attempted. No natural publication or closure. |

## Selected publication and schedules

evidence/CFB_ENGINE_CURRENT_RECOVERY_INDEX_v1_319.md 611f4fa6e9692d6a2d834cb5b81e5d5f80ec5fc5. Current Frontier checked against the pinned Git tree. Hosted selected-publication job 147033599020, run 47935122023 attempt 1, head 881ff5cfda3b006c2c3bc8f342a4712f80997126, succeeded after scheduled Health returned. Its scope includes selected sheet, decision binding and canonical recovery checks. No Health artifact from the job. Sheet 4fda914c30a128c1f349255537684c31395b31dd; six-market manual PASS on Navy–Army. First verified manual publication 20:54:56Z, receipt 332cb181. Deadline Friday Dec 11 13 CT. No naturally delivered decision verified. Market, decision, execution and FIRST_FROZEN identities matched the sheet and pinned tree:
- evidence/operational/CFB_DECISION_WAIT_LEDGER.md 2471071d8085161491e73e6bbe0cbc365266d669
- evidence/operational/CFB_EXECUTION_LEDGER.md 3503530916e5ca4f0aaca92e3ea6203d28592328
- evidence/operational/CFB_MARKET_MONITOR_STATE.md 72b9792cc6d7f97c10aba803c78805a431c1d16a
- evidence/operational/CFB_POSTGAME_FIRST_FROZEN_SCORECARD.md 88babef9aa20801533c51d644849bb998ccf6254

Timeliness source evidence/operational/CFB_HEALTH_WEEKLY_QA_20261207_DECISION_TIMELINESS.json 9c5ef2e6862a163d1910841fe1b70e8669d92746. Contains per-game receipts, deadlines and earliest available misses. Week 14 {"due":8,"due_on_time":0,"missed":8,"due_unverified":0,"early_on_time":0,"pending":0,"exclusions":2,"timely_manual":0,"timely_natural":0,"later_manual_reconciliations":8}. Week 15 {"due":0,"due_on_time":0,"missed":0,"due_unverified":0,"early_on_time":1,"pending":0,"exclusions":0,"timely_manual":1,"timely_natural":0,"later_manual_reconciliations":0}. Late manual recovery does not erase any missed cutoff.

Bowl handoff 4f7a40dfabad1815d7d82e711e333cfc3b884a42 and opening card b148bd69f4be373be3978357460f1beda38a662e were read independently. Separate from active one-game selector. Three open-trip games, one conditional Buffalo +11.5 at −112 or better, zero local-counter confirmations. Original review expires Dec 8 at 07 CT; next Monitor owns renewal/retirement. No pickup overdue at this actual-time review. Batch review Dec 14 by 07 CT, 13 CT backup before provisional departure. Earlier real cutoff controls.

Historical watermark per Dec 1 manual closure 27c9f0bc remains open for Oct 9 Monitor terminal/rejection trace, Oct 10 QA original artifact and terminal, and Kansas–Oklahoma State printed-clock timezone. Reviewed this run for new evidence in current authority; no movement certified. No financial or publication mutation.
