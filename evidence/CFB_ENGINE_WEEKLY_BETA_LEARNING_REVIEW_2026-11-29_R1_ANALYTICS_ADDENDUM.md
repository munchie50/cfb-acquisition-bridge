# Week 13 Beta learning review — analytics and testing addendum

Actual continuation 2026-11-30T04:55:46.485Z. Companion to the qualified [Week 13 Beta review](CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-11-29_R1.md), blob 8150302cd1b7d2b7138637615963b538beae7da1. Reuses canonical scoring at dda229a9 and payout reconciliation at 5042a5c8. Research pin c4d63bb89a95010e1e2ac084e193c3d2baecde5e. Scope is read-only retrospective learning and deterministic QA.

## Data utilization

| Evidence | Denominator and knowledge boundary | Used or held |
|---|---|---|
| Official outcomes and FIRST_FROZEN | 69 directed final rows at the Nov. 29 outcome audit; 54 original forecasts frozen Sept. 26 03:47:37Z, 11 original exclusions, four observational fixtures | Reused admitted accuracy and error metrics. Computed new fixed-width calibration bins on exactly the 54 eligible rows. The other 15 support coverage accounting only. |
| Pregame football and decisions | Nov. 26 09:38 CT review accounted for 52 upcoming modeled games, 11 PASS and 41 INCONCLUSIVE. Nov. 28 09:13 CT pretrip card matched 53 Saturday fixtures and reused the 08:36 CT football review. | Used snapshots to identify timing and evidence gaps. The 41 unresolved Thursday evaluations are a workload measure. The final sheet has 61 PASS, one CONDITIONAL, three historical decision gaps and four observation-only rows. These different populations cannot be subtracted to claim an on-time conversion rate. |
| Pregame market | Selected sheet, Nov. 28 09:14:20 CT, 69 rows. Display market fields contain 68 mixed-book fallbacks and one identified retrieval-only benchmark. CBS response recovered by 09:11:19 CT. | Used to reconcile source roles and decision exposure. Held for numeric book movement, CLV or ROI. Recovery time cannot establish an operator update, matched closing quote or counter offer. Seven logged close-pass positions and the single conditional remain eligible for outcome-only comparisons already recorded. |
| Challenger and normalized feed | Existing prospective S2 artifacts located for earlier weeks; no qualified same-game Week 13 freeze matched to these 54 rows. Current Week 14 projected population is separate. | No Week 13 comparative improvement claim. Advance only with immutable same-game, pre-cutoff outputs and common eligible support. |
| Execution | 16 deduplicated Saturday tickets, user-confirmed gross paid $130.90, settlement reconciled separately | Reused QA result for execution only. Held out of model, feature, calibration and decision inference inputs. |
| Point-in-time analytics export | Tracked source census found no certified JSONL with immutable authentic source attestations and quote/decision clocks | Real analytics v1 run blocked. The same CBS retrieval row cannot be silently converted into qualified same-book market history. |

## Fixed probability bins

Target is home win. Bins are left-closed/right-open except the final bin includes 1. Cutoff is Sept. 26 FIRST_FROZEN; labels are corroborated Week 13 finals. Previously admitted Brier 0.225251 and 30/54 winner classifications remain authoritative.

| Home-win probability | Games | Actual home wins | Mean forecast | Actual rate | Brier |
|---|---:|---:|---:|---:|---:|
| 0–<0.25 | 6 | 1 | 0.172 | 0.167 | 0.131 |
| 0.25–<0.50 | 20 | 12 | 0.406 | 0.600 | 0.268 |
| 0.50–<0.75 | 20 | 10 | 0.629 | 0.500 | 0.261 |
| 0.75–1.00 | 8 | 7 | 0.842 | 0.875 | 0.100 |

Mean actual minus forecast was +3.905 home-margin points and +0.976 total points. The middle bins are the priority for a matched multiweek evaluation. Their one-week sample does not justify recalibration.

## Learning and next tests

| Finding | What was knowable before the decision | Hypothesis and governed next test | Benefit / cost / disposition |
|---|---|---|---|
| Review delivery and timing | Thursday's 41 unresolved modeled decisions and recorded deadline groups were visible. Three Friday games ended as historical gaps: Appalachian State–South Alabama, Florida–Florida State, and North Dakota State–San Jose State. | Test an early deadline-ordered evidence sweep on the next applicable natural Monitor run. Preserve observations, actual decision times, and usable offers. Compare on-time disposition rate by authorized deadline group, with missed and evidence-blocked games explicit. | Potentially more usable coverage without changing thresholds. Cost is earlier targeted collection and receipt verification. TEST, natural proof pending. |
| Middle-probability calibration | The frozen probability was known; this week's results were unavailable. | Compare the same bins on held-out, time-ordered weeks, accounting for cohort size and variation. Test stability before proposing a sandbox recalibration. | Could improve confidence estimates; cost is matched data and validation effort. MONITOR. |
| Kansas–Oklahoma State total | The saved 09:13 CT card documented projected possessions, short-field/return scoring risk and a later availability update. Result, two overtimes, and sportsbook execution timing were unknown. | Separate regulation and overtime in a diagnostic and run matched pregame stress cases for short fields and extra possessions. Track how often acceptable-number conclusions change under the same prospective stress rule. | Could improve robustness; adds review time and may pass valid opportunities. TEST in sandbox after a qualified matched input set exists. |
| Market data use | Source labels and unknown operator clocks were visible. | Capture an independently certified same-book point-in-time feed with immutable source hash and true decision clock. Run the existing adapter and verifier, then assess quote conflict, timing and matched-close coverage. | Enables eligible movement comparisons; collection/verification cost remains to be measured. TEST; source blocked. |

## Tests executed

- Existing analytics invariant QA passed under normal and optimized Python. Source identity verifier negative-path suite passed. Exact implementation blobs 243d394c915b8c6b50be9b567f4677db0cb7c221 and 57b284a2c2b38202dbc40a14fef00a3e215abe9d.
- 28 decision attribution/opportunity diagnostic tests passed. Two Week 13 authentic-ancestry reassessment tests passed on full Git history. Reused the existing 69-game original-clock saved-bookkeeping audit; no changed publication inputs.
- Weekly pipeline status: deterministic QA executed; real certified quote/decision analytics and matched Challenger sandbox comparison remain evidence-blocked. No new candidate qualifies for prospective Beta exposure and no natural scheduled reliability inferred.
- Original complete priced Top 10/parlay snapshots and authoritative ticket-clock timezone remain unavailable. Existing payout closure stands. Weekly QA remains RUN_INCOMPLETE. No changes to Champion, frozen forecasts, money, deadlines, task definitions or recommendations.
