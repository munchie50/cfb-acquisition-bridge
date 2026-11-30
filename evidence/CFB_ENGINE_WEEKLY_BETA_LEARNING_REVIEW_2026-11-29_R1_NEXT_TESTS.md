# Week 13 Beta review — next-test results and learning dispositions

Actual test continuation 2026-11-30T05:00:22.468Z. Source pin 93706a349173fa5f9ec755088ab55be2a81e6f4d. Companion to the [Week 13 analytics addendum](CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-11-29_R1_ANALYTICS_ADDENDUM.md) and its linked durable action register. Preserve original decisions, scoring, payout and task configurations.

## Deadline-order replay

Matched Thursday's 41 unresolved modeled cases to the Friday nominal groups: four at 07:00 CT and 37 at 13:00 CT. Sources: Nov. 26 full modeled decision review 0fd0a66d4e1335e583a63e5051f4c1d79ee06e45, Thursday Evening follow-up 24936734bc7f907158cf309250478121edb65a8c, Friday morning retrospective 3f71758a3b9484069290214f73daaf5e111c4eec and afternoon retrospective f4985616757eba2fa0a8802ebbbb86b0321ca805. Later records are used solely to identify retained evidence with an original timestamp no later than the applicable cutoff. The Friday 07:38 CT CBS board cannot support the 07:00 slot, and is stale for the 13:00 slot. Both original runs missed the delivery stage. None of the 41 has a recovered cutoff-qualified package supporting a playable recommendation. All 41 had enough retained evidence to queue a deadline disposition for missing required evidence if an operator ran at the deadline. That is administrative no-play eligibility, independent of a completed football evaluation or playable-offer proof. No retroactive decision or avoidable recommendation loss is inferred. Earlier delivery of explicit no-plays is the process opportunity.

Three permanent gaps: Appalachian State–South Alabama retained the 09:39 CT report but lacked verified Singleton assignment and replacement-defense implications; Florida–Florida State lacked Philo/Brown roles and opposing defensive rotations; North Dakota State–San Jose State lacked Weaver/Rolovich assignment, protection and tempo effects, and had inconsistent morning totals. No cutoff-qualified offer recovered for any. Exclude later in-game lineup corroboration. Scripted identity/packet scan about 0.001 s for retained inputs; original per-game analyst effort and incremental acquisition cost are uninstrumented. The existing afternoon manual disposition was recorded at 15:20:36 CT, 2h20m after cutoff; morning disposition at 07:40:41 CT, 40m41s after cutoff. These are delays, not labor time.

**TEST — next existing natural Monitor.** Before cutoff, order open games by practical cutoff, log first scan and last qualifying evidence time, actual disposition, verified publication/receipt, blocker reason and time spent. Report eligible fixtures per deadline, verified on-time dispositions, late/missed and evidence-blocked counts, and analyst elapsed minutes. Freeze each cohort before measuring. Require actual scheduled startup, output and closure readback for natural proof. Benefit earlier useful decisions or explicit no-plays; cost is acquisition and recordkeeping. No task reconfiguration.

## Frozen forecast calibration

Retrospective evaluation of held-out forecasts already frozen before their games. No fitting or threshold selection. Ordered cohorts: Week 9 canonical 56-fixture outcome reconciliation (45 predictions), Week 11 R1 + official R2 supplement (59), Week 12 independently matched outcome-only candidate (56, shown separately), Week 13 canonical outcome QA (54). Week 10 official outcome qualification is retained, but its separately assembled immutable row-level probability/final join was not verified in this slice. No qualified matched Challenger pre-cutoff forecast cohort joined here.

Cells are count / mean home-win forecast / observed home-win rate / Brier.

| Week | n | 0–<0.25 | 0.25–<0.50 | 0.50–<0.75 | 0.75–1.00 |
|---|---:|---|---|---|---|
| 9 | 45 | 3 / 0.151 / 0.333 / 0.251 | 12 / 0.391 / 0.583 / 0.270 | 17 / 0.626 / 0.588 / 0.240 | 13 / 0.838 / 0.846 / 0.135 |
| 11 | 59 | 4 / 0.168 / 0.750 / 0.543 | 14 / 0.395 / 0.286 / 0.202 | 29 / 0.623 / 0.586 / 0.246 | 12 / 0.851 / 0.583 / 0.314 |
| 12 | 56 | 2 / 0.183 / 0.500 / 0.323 | 14 / 0.408 / 0.286 / 0.226 | 23 / 0.624 / 0.739 / 0.195 | 17 / 0.835 / 0.765 / 0.161 |
| 13 | 54 | 6 / 0.172 / 0.167 / 0.131 | 20 / 0.406 / 0.600 / 0.268 | 20 / 0.629 / 0.500 / 0.261 | 8 / 0.842 / 0.875 / 0.100 |
| Pooled canonical | 158 | 13 / 0.166 / 0.385 / 0.285 | 46 / 0.399 / 0.500 / 0.248 | 66 / 0.626 / 0.561 / 0.249 | 33 / 0.844 / 0.758 / 0.192 |

Lower middle underforecast repeats in Weeks 9 and 13 and reverses in Weeks 11 and 12. Upper middle overforecast repeats in Weeks 9, 11 and 13 and reverses in QA-only Week 12. Pooled canonical gaps are +10.1 and −6.5 percentage points in those two bins. Small bins and cross-week variation do not support fitting a correction. **MONITOR** with the same bins on subsequent frozen cohorts and finish the independently verified Week 10 join when reconstructable. Cost is exact row provenance and matched opportunities; benefit is better confidence assessment.

## Pregame totals stress

Use the original pregame card's saved rules and displayed totals; no outcomes used in choosing stress values for the replay. For unders use the retained 13-possession plus one-TD projection; for overs use the retained 10-possession minus one-TD projection. Count a cushion only if stressed projection remains strictly on the candidate side of its displayed total. This is a deterministic historical probe using frozen pregame text, not a prospective candidate qualification. The 35 distinct explicitly matched rows are an evidence-selected subset of 53 Saturday fixtures, all PASS at the retained card. 33 under and two over comparisons lost directional cushion under their stated stress. That is no lost actionable coverage in this subset, and no causal validation of the stress rule.

Kansas–Oklahoma State retained the under at 65.5 in its 62.6 faster-pace plus one-TD scenario (2.9 points). A second incremental touchdown beyond that case gives 69.6 and erases the cushion. That extension is a retrospective diagnostic only; it does not establish a new actionable threshold. Official Oklahoma State and Kansas box scores corroborate 34–34 at the end of regulation (68 points) and 47–49 final (96 points). Regulation alone already exceeded 65.5 by 2.5; overtime added 28. Sources: https://okstate.com/sports/football/stats/2026/kansas/boxscore/17445 and https://kuathletics.com/sports/football/stats/2026/oklahoma-st-/boxscore/20539. Scripted extract time is included in the ~0.001 s retained-record scan; actual analyst cost and impact on recommendation coverage remain unmeasured. **TEST IN SANDBOX** only after a prospectively fixed stress protocol and a qualified matched cohort with lineup, possessions, short-field inputs and regulation/OT splits. No model or published threshold change.

## Market and replay

Tracked repository and targeted evidence search yielded no independently certified point-in-time export with same-book event/market/side/units/quote type, immutable source, observed time, decision time and deadline. Source verifier and analytics adapter real-input runs remain blocked; prior deterministic tests stand. No new original priced and timestamped Top 10 or parlay card and no authoritative printed timezone for ticket 1795 were located. Reused bounded conditional and close-pass outcome-only QA. Paid slips stay execution evidence only. No additional replay or CLV claim.

Full Weekly QA remains RUN_INCOMPLETE. This append-only learning disposition advances deadline measurement to a prospective trial in the existing task. No financial, model or scientific effect.
