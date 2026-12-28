# Historical receipt audit

At main `eb98a5d4`, all 2,099 files in `evidence/run_receipts/` were read, verified against their Git blob IDs and classified. This covers 5,258,049 bytes, 1,561 Markdown files and 538 parsed JSON files. [File ledger](receipts.tsv) uses one-based data row numbers from [the original tree](tree.tsv), excluding the header, for exact path, size and identity. It contains no prompts or private identifiers. The [operations review](operations.md) separately assesses task slots and manual intervention.

**The formats got easier to verify. The archive does not establish a season-wide scheduler success rate.** Different eras include manual interventions, narrow tests, upgrade work and production. Several records may refer to one event. A missing receipt may have been recorded elsewhere. Keep the raw artifacts and use verified invocation-level joins before deciding that a delivery succeeded or failed.

## What the records actually contain

| Filename month | All files | Closure records | JSON closures | PASS signal | INCOMPLETE signal | FAIL signal | Mixed or other |
|---|---:|---:|---:|---:|---:|---:|---:|
| September | 18 | 2 | 0 | 1 | 1 | 0 | 0 |
| October | 684 | 219 | 0 | 84 | 86 | 1 | 48 |
| November | 802 | 249 | 26 | 10 | 205 | 0 | 34 |
| December | 554 | 126 | 104 | 39 | 83 | 0 | 4 |
| No full date in name | 41 | 18 | 0 | 8 | 1 | 0 | 9 |
| Total | 2,099 | 614 | 130 | 142 | 376 | 1 | 95 |

Month uses the first full 2026 date in a filename. The month is a grouping key only. Dates can reflect a prior cycle, local time or UTC. Of 614 closure records, 607 use the RUN_CLOSURE naming pattern and seven have a short closure suffix. JSON required an exact run-state value under classification, terminal, status, outcome or final_terminal_state. 127 JSON records supplied one. For Markdown, the signal is a literal RUN_PASS, RUN_INCOMPLETE or RUN_FAIL token family. A single family occurs in 392 closures, several in 84 and none in eight. These are mentions, including negations and historical references. For example, row 2840 expressly says that scheduled PASS was not evaluated. Row 3890 records a failed clock check, before canonical operations. It does not indicate a failed live scheduled invocation.

| Family | Closures | PASS signal | INCOMPLETE signal | FAIL | Mixed or other | December JSON with exact run, candidate blob and status match |
|---|---:|---:|---:|---:|---:|---|
| MM, Market Monitor | 285 | 62 | 206 | 0 | 17 | 29 pass, 27 incomplete |
| EV, Evening Availability | 39 | 8 | 31 | 0 | 0 | 3 pass, 14 incomplete |
| HE, Health | 90 | 2 | 77 | 0 | 11 | 25 incomplete |
| QA, Weekly QA | 27 | 5 | 15 | 0 | 7 | 6 incomplete |
| Other tests, repairs, accounting and ancillary work | 173 | 65 | 47 | 1 | 60 | None |

Families follow the role field when recognized, otherwise the filename. The Monitor series shifted from 38/69 incomplete signals in October to 137/150 in November and 30/63 in December. November had 23 DNS mentions in Monitor closures and 42 across all closures. Changed classifications, availability of receipts and work mix prevent causal or before/after rate claims. December's 104 tightly bound closure records verify internal consistency only. Another three November JSON records have matching candidate paths, blobs and status but lack the common run field. The Nov 20 13:03 UTC candidate used classification for DNS resolution and status for the run result. Comparing classification alone would create a false discrepancy.

## Broken handoff or just a different filename?

- Counted 464 starts, 579 terminal candidates, 614 closures, 18 legacy standalone receipts and 424 related records. The latter comprise 60 ready markers, 51 publication requests, 32 publication outputs, 17 delivery checks, ten stage traces, three observations and 251 other supporting records.
- Matching stems recover 376 starts with closures and 571 candidates with closures. Of eight remaining candidates, seven have explicit closure filename references. The outstanding candidate and its start at tree rows 3752 and 3751 are the same Nov 22 manual Monitor attempt. Its body records incomplete work. No matching closure under these joins.
- Of 88 remaining starts, five have legacy peers and one more has a verified blob reference under a different name. Row 3755 identifies the startup blob at 3798 despite different prefixes. **82 starts remain unresolved under these joins** including 52 Monitor, ten Health, five Evening, five Weekly QA and ten others. This is a tracing queue. Later recoveries can use different identities. Cross-check the slot ledger, historical reconciliation records, task history and original commit evidence before attributing a missed run.
- A text-only comparison also suggested two conflicting candidate/closure pairs. Rows 2841/2840 distinguish manual readiness from an upcoming slot. Rows 4009/4007 separate successful quarantine QA from the preserved earlier failure. These are scope differences.

## Resource and reliability conclusions

Retry or rerun text occurred in 145 files, including 35 closures. Counts include negative instructions and the same recovery described twice. Six files mention timeout, four as a command limit, one as a bounded instruction and one as an unproved explanation. The single rate-limit text match concerns preview access in row 3707. No scheduler throttle rate follows from this evidence. Row 4129 documents an authenticated write test succeeding at 3,145,728 characters and failing at 5,242,880 and 6,942,678. The mechanism and precise boundary remain unknown. A size-sensitive write failure and worker DNS failure require separate diagnoses.

**P1, high impact, medium effort and low production risk in shadow.** Reuse the existing receipt verifier to derive a read-only crosswalk by role, scheduled clock, invocation, original versus recovery, candidate path and blob, output identities and actual final result. Replay the two false conflicts and the nonmatching startup prefix. Keep unresolved records visible. Reject duplicate invocations, mismatched blobs and retrospective credit. Revert to original receipt lookup on disagreement. Measure time to identify the last proved stage and manual restarts avoided. Preserve every version and negative case. No runtime savings demonstrated.

**Ledger key.** Stem groups use the earliest tree row after removing the lifecycle token, collapsing repeated underscores and retaining the rest of the stem. Peer flags S, C, K and L identify start, candidate, closure and legacy. Closure mentions are row numbers of literal name references plus the verified cross-name blob link. Word flags T, R, L, D, M and S indicate timeout, retry/rerun, rate limit or 429, DNS, manual and scheduled text respectively. Hyphens mean no match or inapplicable. The disposition column identifies the evidence level or next inspection. All records are retained.
