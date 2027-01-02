# CFB Established Execution Ledger

Status: ACTIVE APPEND-ONLY OPERATIONAL SURFACE
Initialized: 2026-09-27

## Recovery semantics
Canonical durable ledger for actual established wager executions only. Candidate slips and recommendations are not executions.

## Required fields
- execution timestamp/source when established
- game/market
- exact accepted line/odds/stake
- production or sandbox classification
- execution evidence reference
- linked pre-event Champion/decision references when genuinely available
- settlement state/result when later established

## Contamination boundary
Execution evidence is observational downstream evidence only. It is never a Champion model input, calibration/training input, or basis for retroactively changing a frozen prediction or decision.

## Initial state
Do not backfill from memory. Previously established execution evidence may be appended only when its original evidence can be recovered and classified under the active screenshot/execution controls.

## Write-path validation — 2026-09-27 13:03 CT
- Purpose: controlled repair validation for canonical existing-file mutation.
- Governance effect: none; no decision, execution, settlement, prediction, score, or outcome state created.
- Method: SHA-guarded existing-file update followed by direct repository readback.

## Original-ticket recovery — 2026-10-09 16:59 CT

Run: CFB_EXECUTION_RECOVERY_20261009T215917Z; recorded now from recovered original issued tickets, not manufactured historical decisions.
Evidence manifest: evidence/operational/CFB_ORIGINAL_TICKET_EXECUTION_RECOVERY_2026-10-09.json, blob 2ea1f35c353665c373eb19961aa52692f680dbea; each row maps to original image identity and SHA256.
Common fields: Caesars Sportsbook / Harrah's Columbus; ACTUAL_REAL_MONEY; production/sandbox budget classification UNASSIGNED/UNVERIFIED; printed clock timezone UNSPECIFIED; pre-event Champion/decision links UNRECONCILED; settlement and CLV UNVERIFIED. No automatic recommendation attribution. All event times below are receipt display only, not independently verified kickoffs. Ten tickets are not live-labelled; that alone does not certify pregame timing. Baylor is explicitly live/in-game and excluded from pregame evaluation.

| Execution ID | Issued date/time as printed | Game | Selection / market | Accepted line | American odds | Stake USD | Receipt event time | Timing |
|---|---|---|---|---|---|---|---|---|
| CFB_SEP26-01 | 2026-09-26 12:32 PM | Nebraska at Michigan State | Nebraska / SPREAD | -5.5 | -110 | $5.05 | 2026-09-26 04:00 PM | NOT_LIVE_LABELLED |
| CFB_SEP26-02 | 2026-09-26 12:31 PM | Iowa at Michigan | Iowa / MONEYLINE | N/A | +180 | $2.00 | 2026-09-26 02:30 PM | NOT_LIVE_LABELLED |
| CFB_SEP26-03 | 2026-09-26 12:28 PM | South Florida at Bowling Green | South Florida / SPREAD | -18.5 | -104 | $2.00 | 2026-09-26 04:08 PM | NOT_LIVE_LABELLED |
| CFB_SEP26-04 | 2026-09-26 12:25 PM | Oklahoma at Georgia | Georgia / SPREAD | -13.5 | -109 | $3.00 | 2026-09-26 02:45 PM | NOT_LIVE_LABELLED |
| CFB_SEP26-05 | 2026-09-26 12:25 PM | Wisconsin at Penn State | Penn State / SPREAD | -10 | -107 | $3.00 | 2026-09-26 04:10 PM | NOT_LIVE_LABELLED |
| CFB_SEP26-06 | 2026-09-26 12:26 PM | Colorado at Baylor | Baylor / SPREAD_LIVE | -9.5 | -124 | $3.00 | 2026-09-26 11:03 AM | LIVE_IN_GAME |
| CFB_OCT02-01 | 2026-10-02 07:50 PM | Syracuse at Connecticut | Connecticut / SPREAD | +6.5 | +100 | $3.00 | 2026-10-03 11:05 AM | NOT_LIVE_LABELLED |
| CFB_OCT02-02 | 2026-10-02 07:51 PM | Alabama at Mississippi State | Mississippi State / SPREAD | +5.5 | -107 | $3.00 | 2026-10-03 11:10 AM | NOT_LIVE_LABELLED |
| CFB_OCT02-03 | 2026-10-02 07:51 PM | Ohio State at Iowa | Iowa / SPREAD | +14.5 | -117 | $3.00 | 2026-10-03 02:40 PM | NOT_LIVE_LABELLED |
| CFB_OCT02-04 | 2026-10-02 07:52 PM | Marshall at James Madison | James Madison / SPREAD | -18.5 | -106 | $3.00 | 2026-10-03 02:50 PM | NOT_LIVE_LABELLED |
| CFB_OCT02-05 | 2026-10-02 07:54 PM | Michigan State at Wisconsin | Wisconsin / SPREAD | -9.5 | -121 | $3.40 | 2026-10-03 11:35 AM | NOT_LIVE_LABELLED |

Reconciliation: six Sep26-issued wagers $18.05 plus five Oct2-issued wagers $15.40 = 11 actual wagers / $33.45 staked. One separate historical market board excluded. No raw serials/barcodes, model inputs, market benchmark, closing prices, outcomes or retroactive decisions created. Earlier initial/write-probe history preserved.

## Verified final-score result grades — October 9 prospective reconciliation

Run: CFB_WAGER_RESULT_RECONCILIATION_20261009T223030Z. Evidence: evidence/operational/CFB_ORIGINAL_WAGER_FINAL_RESULT_RECONCILIATION_2026-10-09.json, blob c84336516210f55fbd5d130275202da2b8899092, with exact original source identities, official final-result URLs/date, session retrieval bounds and deterministic signed-line comparison.
These are derived full-game FINAL_SCORE_GRADES, not confirmation of sportsbook settlement/adjudication, ticket redemption or cash payment. Original execution entries remain unchanged. Overtime included in official finals. Book void/cancellation/special rules unverified. Budget classification, receipt timezone, genuine pre-event prediction/decision attribution and CLV remain unverified.

| Execution ID | Official final (selection first) | Accepted market / line | Selection final margin | Signed grade comparison | Final-score grade |
|---|---|---|---|---|---|
| CFB_SEP26-01 | Nebraska 31, Michigan State 13 | SPREAD / -5.5 | 18 | 12.5 | WIN |
| CFB_SEP26-02 | Iowa 20, Michigan 19 | MONEYLINE / N/A | 1 | 1 | WIN |
| CFB_SEP26-03 | South Florida 14, Bowling Green 6 | SPREAD / -18.5 | 8 | -10.5 | LOSS |
| CFB_SEP26-04 | Georgia 41, Oklahoma 13 | SPREAD / -13.5 | 28 | 14.5 | WIN |
| CFB_SEP26-05 | Penn State 20, Wisconsin 24 | SPREAD / -10 | -4 | -14 | LOSS |
| CFB_SEP26-06 | Baylor 23, Colorado 13 | SPREAD_LIVE / -9.5 | 10 | 0.5 | WIN |
| CFB_OCT02-01 | Connecticut 41, Syracuse 42 (OT) | SPREAD / +6.5 | -1 | 5.5 | WIN |
| CFB_OCT02-02 | Mississippi State 23, Alabama 56 | SPREAD / +5.5 | -33 | -27.5 | LOSS |
| CFB_OCT02-03 | Iowa 14, Ohio State 31 | SPREAD / +14.5 | -17 | -2.5 | LOSS |
| CFB_OCT02-04 | James Madison 45, Marshall 17 | SPREAD / -18.5 | 28 | 9.5 | WIN |
| CFB_OCT02-05 | Wisconsin 31, Michigan State 3 | SPREAD / -9.5 | 28 | 18.5 | WIN |

Arithmetic: selected-team final margin + signed accepted spread; moneyline uses final winner only. Positive WIN, negative LOSS, zero PUSH. Eleven distinct actual wagers = 7 WIN / 4 LOSS / 0 PUSH. Ten not-live-labelled tickets = 6 WIN / 4 LOSS (this does not certify their pregame timing); separate Baylor LIVE_IN_GAME = 1 WIN, +0.5 after accepted -9.5. Preserve Baylor outside pregame evaluation. Staked total remains $33.45; cash profit and paid status UNVERIFIED. No model, prediction, historical recommendation, market/close or FIRST_FROZEN scorecard modification.

## Original FIRST_FROZEN row-reference lookup — October 9

Run CFB_WAGER_FROZEN_REFERENCE_QA_20261009T224012Z; audit evidence/operational/CFB_ORIGINAL_WAGER_FROZEN_REFERENCE_AUDIT_2026-10-09.json, blob b13ef5bacf7a47199ca139a429137427f0346fca. Authenticated original artifact10897612260 / producer36216090860 / archiveSHA256 772b8683365ebf62d35fc3813beb138688b84af4172a0b261fd9218691d5adcf; accepted cutoff2026-09-26T03:47:37.497112+00:00. Eleven unique exact ordered team-pair/date references, one original prediction and zero exclusions each. Only alias Connecticut->UConn. Original CSV physical line references below include header. Original prediction values retained in audit unchanged; HOME margin/win semantics explicit. These are accepted pre-GAME artifact references, not proof of predictions before execution or engine recommendations. Independent official game-id certification UNVERIFIED.

| Execution ID | Original game ID | Target CSV line | Prediction CSV line | Source schedule clock |
|---|---|---|---|---|
| CFB_SEP26-01 | 401858464 | 35 | 31 | Date consistent; exact kickoff unverified |
| CFB_SEP26-02 | 401858463 | 25 | 22 | Date consistent; exact kickoff unverified |
| CFB_SEP26-03 | 401862785 | 37 | 33 | Date consistent; exact kickoff unverified |
| CFB_SEP26-04 | 401856700 | 21 | 19 | Date consistent; exact kickoff unverified |
| CFB_SEP26-05 | 401858466 | 36 | 32 | Date consistent; exact kickoff unverified |
| CFB_SEP26-06 | 401856813 | 4 | 4 | Date consistent; exact kickoff unverified |
| CFB_OCT02-01 | 401858252 | 81 | 73 | Date consistent; exact kickoff unverified |
| CFB_OCT02-02 | 401856707 | 73 | 66 | CONFLICT; unresolved |
| CFB_OCT02-03 | 401858473 | 92 | 82 | Date consistent; exact kickoff unverified |
| CFB_OCT02-04 | 401869962 | 101 | 90 | Date consistent; exact kickoff unverified |
| CFB_OCT02-05 | 401858479 | 84 | 75 | Date consistent; exact kickoff unverified |

Mississippi State original frozen start2026-10-03 04:00UTC converts to Oct2 23:00CT; official final page establishes Oct3 event and displays11:07AM kickoff. Preserve original source clock as CONFLICT, cause unresolved; do not use it as authoritative kickoff/deadline. Exact ordered pair and original UTC date give a unique reference; local-date/kickoff lineage certification remains OPEN. No frozen source repair or outcome-selected prediction substitution. Baylor reference does not qualify live execution for pregame analysis. Receipt timezone, pre-execution chronology, genuine Champion/decision attribution, book payment, budget and CLV remain UNVERIFIED. This append supersedes UNRECONCILED only for original FIRST_FROZEN row lookup, not those other fields.

## Original wager historical decision references — October 9

Run CFB_WAGER_DECISION_REFERENCE_QA_20261009T232630Z; audit evidence/operational/CFB_ORIGINAL_WAGER_HISTORICAL_DECISION_REFERENCE_AUDIT_2026-10-09.json, blob 59eab5836ff4716cb44953285b72094ad4752f33. Immutable decision ledger commits aff7c227fac581adcdd80668ff7c9c4bbb26fb81 (October2 23:24:02Z /18:24:02CT, blob6a506b727ce9ece41c64ce6d10c2a88afc95f937) and09c479bca87e08b92b9d3e42b539b27c21be8120 (October3 00:43:58Z /October2 19:43:58CT, blobe2b0f4f7fa72ba793f5c468958f4c25162897c1b) independently read back. Currentledger preserves those bytes; compare API confirms pinnedcommit is main ancestor. Four unique ordered-team/selection/SPREAD references recovered:

| Execution ID | Recorded selection and minimum line | Max negative price | Accepted ticket | Reference comparison |
|---|---|---|---|---|
| CFB_OCT02-01 | UConn +6.5 or better | -115 | +6.5 / +100 | Within recorded limits |
| CFB_OCT02-02 | Mississippi State +5.5 or better | -115 | +5.5 / -107 | Within recorded limits |
| CFB_OCT02-03 | Iowa +14 or better; prefer +14.5 | -120 | +14.5 / -117 | Within recorded limits |
| CFB_OCT02-04 | James Madison -18.5 or better | -115 | -18.5 / -106 | Within recorded limits |

Four matched tickets total$12; all11original wagers remain$33.45. Reference and cutoff compatibility supersede UNRECONCILED only for these four historical-text lookups. This does NOT certify decision quality, calibrated rules, pre-execution sequence, recommendation delivery/causal attribution, budget, settlement or CLV. No outcomes used to select matches. Connecticut/UConn explicit alias only; independent decision-to-execution game-id certification remains unverified. Prior frozen-row references remain unchanged.
Receipt timezone remains UNSPECIFIED. IF printedOctober2 19:50–19:52times are America/Chicago, the19:43:58CTconfirmationcommit precedes them by362/422/422/482seconds; this is labelled conditional, not an established sequence. No receipt timezone or pre-execution status is silently promoted. ForWisconsin CFB_OCT02-05, no explicit BETNOWmatch exists in this pinnedledger; do not substitute UMass (recorded candidate without a recovered ticket). For all sixSeptember26tickets, this ledgerhistory is not pre-execution evidence: its initializationSeptember27postdates tickets. No claim that recommendations were absent elsewhere. Baylor stays LIVE_IN_GAME outside pregame comparisons. Seven references remain not recovered in this scope; all11causal/pre-execution links remain UNVERIFIED.
Disposition: IMMUTABLE_REFERENCES_RECOVERED / FOUR_RECORDED_LIMIT_COMPARISONS_VERIFIED / GENUINE_PREEXECUTION_ATTRIBUTION_INCOMPLETE. Separate terminal closure will retain RUN_INCOMPLETE for this attribution workload. Existing production/scheduler/opaque-write/raw-clock debts remain unchanged. Scientific/Champion effect:NONE; no historical decision/model/market/HotSheet/scorecard/task changes.

## Historical October2 execution-card lineage and bounded search

Run CFB_HISTORICAL_CARD_LINEAGE_QA_20261009T233144Z; audit evidence/operational/CFB_ORIGINAL_WAGER_EXECUTION_CARD_LINEAGE_AUDIT_2026-10-09.json, blob ff6e1274c08ebc734e1ae3d822e49e49e4182535. Exact HotSheet evidence/operational/CFB_WEEK5_HOT_SHEET_2026-09-29_2020CT.md at commit 093a8c978e4441ebda5168ba871ff99e9f9bd826, blob a018b009d6ed4cf29fc5f774e39194ab2815378e, persisted October3 00:44:04Z /October2 19:44:04CT. Internaltitle establishes October2Fridayeveningrefresh despite September29filename; never use filename as timestamp. Commit is direct child of decisionledger09c479bca87e08b92b9d3e42b539b27c21be8120, recorded6seconds earlier. Immutable versions, not currenthead prose, govern historicalreference.
Ten actual-data checks passed:fiveuniquecardgames,47uniquemodeleddisplayrows,allfivecardgamesinfullslateandexplicitpinnedBETNOWledger,4of5actualOct2ticketsoncard,Wisconsinsoleoff-cardticketandpresentonceinfullslate,UMasssolecardentrywithoutoriginalticket,directparentlineage,unverifiedlinks preserved. AliasesConnecticut/UConn andMassachusetts/UMass explicit. Initial local extraction excluded four-column cardrows, then missed UMassalias; both failed closed before auditfile creation; corrected extraction and alltenchecks passed. These probe corrections did not modify historicalcards or create productiondecisions.
Wisconsin is PRESENT in full modeledslate, not missingfromthepublishedboard; it is absentfromtheexplicitfive-selectionexecutioncard. This narrows prior no-BETNOW-match finding without inferring a recommendation from its frozen/benchmark display. Originalactualwager remains validexecutionevidence; off-card describes membershiponly, not userauthorization. UMassrecommendation remains without executionevidence, not assumedplaced. Prior4cutoffcomparisons remainvalid but genuinepreexecution/causal attribution stillUNVERIFIED.
Scoped conversationcontext search recovered reportedwager/grading summaries, market-only observations and five-card summaries; no originalpreexecution Wisconsin/September26recommendation message orreceipt-timezoneconfirmation recovered. Retrievalsummary is not originaltranscript/deliveryproof; inconsistentrelative-age labels excluded. Searchcompleteness NOT_CERTIFIED: neverinfer noearlierrecommendationexistedsomewhereelse. SixSeptember26links remainunrecovered;BaylorLIVE staysoutsidepregamecomparisons. No additionalgeneralhistorysearch is repeated without anewspecificlead.
Disposition:CARD_LINEAGE_VERIFIED / ATTRIBUTION_RUN_INCOMPLETE. Persisted checkpoint does not close receiptclock,independentgameidentity/delivery/causalchoice,budget,settlement,CLV orsource-rulequalification. Olderfailure/rawclock403debts unchanged. No currentHotSheet/market/decision/scorecard/model/scheduler change;scientific/Champion effect:NONE.

## October9 issued tickets — original intake October10 10:45 CT

Run:CFB_OCT09_TICKET_INTAKE_20261010T154541Z; original-source manifest evidence/operational/CFB_OCT09_ORIGINAL_TICKET_INTAKE_2026-10-10.json, blobfbcc829cedaedf6d35c99f8e947e1b2553a8a850. Two visually distinct issued Caesars Sportsbook / Harrah's Columbus tickets establish ACTUAL_REAL_MONEY execution. Original images remain in the user's uploaded-file store; untouched SHA256/source IDs in manifest. Cashable serials, barcode/QR contents and raw images excluded from public repository. Duplicate sweep against current ledger and original eleven-ticket manifest found no equivalent October9-issued rows; these are two new distinct wagers, not repeat photos of prior tickets.

| Execution ID | Issued date/time as printed | Game | Selection / market | Accepted line | American odds | Stake USD | Max win / payout printed USD | Receipt event time |
|---|---|---|---|---|---|---|---|---|
| CFB_OCT09-01 | 2026-10-09 08:31 PM | James Madison at Georgia Southern | James Madison / SPREAD | -7.5 | -107 | $5.00 | $4.65 / $9.65 | 2026-10-10 06:35 PM |
| CFB_OCT09-02 | 2026-10-09 08:27 PM | Boise State at Fresno State | Fresno State / SPREAD | +7 | -113 | $5.00 | $4.40 / $9.40 | 2026-10-10 09:35 PM |

Common qualification: budgetallocation UNASSIGNED production/sandbox; receipt timezone UNSPECIFIED; NOT_LIVE_LABELLED; independent execution/kickoff chronology, genuine recommendation attribution, settlement/redemption/payment and CLV UNVERIFIED. Printed next-day event dates are receipt facts, not independent kickoff certification. Both event clocks are five minutes later than saved operational displays; do not replace those clocks or extend a cutoff. Intake date is not wager-issued date.

Bounded decision-reference comparison: canonicaldecision blob2fa8428caad7e57204c1c9ca6ce5fee4d9acaa5c records Fresno+7-or-better/max-115; accepted+7/-113 is compatible with those numbers. This is numericcompatibility only, not proof of receipt-timezone, preexecutiondecision sequence or causalrecommendation. Its prior public+6.5WAIT remains preserved; an executed+7ticket does not rewrite that observation. Current saved JMU side is PASS; actual ticket is recorded separately without turning PASS into BETNOW or asserting no other prior advice existed. No outcome-driven attribution or frozen prediction alteration.

New actualstake$10.00; printed combinedmaxwin$9.05 / combinedmaxpayout$19.05 ifbothwin, not guaranteed realized returns. Prior11wagers/$33.45 plus these2 =13establishedactualwagers/$43.45 totalhistoricalstake. No new settlement or profit booked. Execution prices certify what these tickets accepted at their printed issue clocks only, not currently available Caesars offers or marketconsensus.

## Additional October9 issued tickets — original intake October10

Run: CFB_OCT09_ADDITIONAL_TICKET_INTAKE_20261010T155228Z; source manifest evidence/operational/CFB_OCT09_ADDITIONAL_ORIGINAL_TICKET_INTAKE_2026-10-10.json, blob 0eaed6f744bdb47f4dc475730a0cdc210a161641. Two additional visually distinct original issued Caesars Sportsbook / Harrah's Columbus tickets establish ACTUAL_REAL_MONEY execution. Private ticket identity and original-byte hash comparison found no duplicates among prior thirteen wagers. Raw images and cashable identifiers excluded from this repository.

| Execution ID | Issued date/time as printed | Game | Selection / market | Accepted line | American odds | Stake USD | Max win / payout printed USD | Receipt event time |
|---|---|---|---|---|---|---|---|---|
| CFB_OCT09-03 | 2026-10-09 08:26 PM | Old Dominion at Appalachian State | Appalachian State / SPREAD | -10 | -110 | $5.00 | $4.55 / $9.55 | 2026-10-10 12:05 PM |
| CFB_OCT09-04 | 2026-10-09 08:26 PM | Miami (OH) at Massachusetts | Massachusetts / SPREAD | +5 | -110 | $5.00 | $4.55 / $9.55 | 2026-10-10 01:05 PM |

Common fields: budget UNASSIGNED production/sandbox; receipt timezone UNSPECIFIED; NOT_LIVE_LABELLED; authoritative kickoff/execution chronology, genuine pre-execution recommendation attribution, settlement/redemption/payment and CLV UNVERIFIED. Receipt event times do not replace operational kickoff clocks or extend practical cutoffs. App State -10/-110 and Massachusetts +5/-110 numerically satisfy saved -10-or-better and +4.5-or-better/max-115 limits; this is numeric compatibility only, not causal recommendation or pre-execution sequence certification. Current offers/consensus are not certified by historical tickets.

Additional actual stake $10.00; prior thirteen wagers/$43.45 plus two = fifteen actual wagers/$53.45 cumulative historical stake. All four October9-issued tickets now total $20.00 staked; combined printed maximum payout $38.15 if all four win, not realized cash. No settlement or profit booked. User instruction "Also add 20 to money ledger" retained as PENDING_CLARIFICATION: additional bankroll funding versus the four-ticket stake total unspecified. No additional $20 debit or capital credit booked, no budget assignment or changed sandbox balance inferred. No model, frozen prediction, decision, market, Hot Sheet, scorecard or scheduler change.


## Week 6 authoritative settlement — 2026-10-11 07:18 CT

**Cycle:** CFB_MARKET_MONITOR_20261011T120436Z  
**Scope:** Settlement of four established October 9-issued tickets only. Ticket identity, accepted line/price, and unassigned production/sandbox classification remain unchanged. Results do not prove causal recommendation attribution, receipt timezone, or execution chronology and do not alter frozen predictions or earlier decisions.

| Execution ID | Selection | Stake | Accepted price | Authoritative final | Grade | Return | Net P/L | Result source |
|---|---|---:|---|---|---|---:|---:|---|
| CFB_OCT09-03 | Appalachian State -10 | $5.00 | -110 | Old Dominion 10, Appalachian State 3 | LOSS | $0.00 | -$5.00 | Appalachian State Athletics: https://appstatesports.com/sports/football |
| CFB_OCT09-04 | Massachusetts +5 | $5.00 | -110 | Miami (OH) 20, Massachusetts 19 | WIN | $9.55 | +$4.55 | Massachusetts Athletics: https://umassathletics.com/news/2026/10/10/football-minutemen-comeback-falls-one-point-short-to-miami-oh-20-19 |
| CFB_OCT09-01 | James Madison -7.5 | $5.00 | -107 | James Madison 27, Georgia Southern 24 | LOSS | $0.00 | -$5.00 | James Madison Athletics: https://jmusports.com/news/2026/10/11/football-dukes-grind-out-road-win-at-georgia-southern |
| CFB_OCT09-02 | Fresno State +7 | $5.00 | -113 | Boise State 38, Fresno State 31 | PUSH | $5.00 | $0.00 | Reuters: https://www.reuters.com/sports/top-25-roundup-south-carolina-hands-no-16-florida-second-straight-loss--flm-2026-10-10/ |

**Settlement arithmetic:** $20.00 stake; $14.55 return; **-$5.45 net P/L**. No redemption/payment status is inferred. The prior “additional $20” ambiguity remains unresolved; no additional debit, capital credit, or budget assignment is booked.


## October17 issued tickets — original intake October23 QA

Run: CFB_BALANCED_EFFECTIVENESS_QA_20261023T163207Z. Observed intake recording clock 2026-10-23T16:44:40.998961+00:00. Original evidence: evidence/operational/CFB_OCT17_ORIGINAL_TICKET_INTAKE_2026-10-23.json at Git blob ebddadf7b10d6b2e7a0442aa282185d872500517. Nine distinct issued Caesars Sportsbook / Harrah's Columbus tickets, individually visually inspected and privately deduplicated, establish ACTUAL_REAL_MONEY executions. This corrects absent intake; records were not invented from recommendations or outcomes.

| Execution ID | Issued date/time as printed | Game | Selection / market | Accepted line | American odds | Stake USD | Max payout printed USD | Receipt event time |
|---|---|---|---|---|---|---|---|---|
| CFB_OCT17-01 | 2026-10-17 13:26 | North Carolina at Duke | North Carolina / SPREAD | +3 | -110 | $5.00 | $9.55 | 2026-10-17 14:40 |
| CFB_OCT17-02 | 2026-10-17 13:22 | Penn State at Michigan | Penn State / SPREAD | +6 | -110 | $5.00 | $9.55 | 2026-10-17 14:45 |
| CFB_OCT17-03 | 2026-10-17 13:31 | Alabama at Tennessee | Tennessee / SPREAD | +7.5 | -110 | $2.50 | $4.75 | 2026-10-17 14:50 |
| CFB_OCT17-04 | 2026-10-17 13:25 | Kentucky at Oklahoma | Oklahoma / SPREAD | -6.5 | -117 | $2.00 | $3.70 | 2026-10-17 18:45 |
| CFB_OCT17-05 | 2026-10-17 13:24 | Nebraska at Oregon | Nebraska / SPREAD | +7.5 | -110 | $5.00 | $9.55 | 2026-10-17 18:05 |
| CFB_OCT17-06 | 2026-10-17 13:23 | Oklahoma State at Houston | Houston / SPREAD | -4 | -112 | $5.00 | $9.45 | 2026-10-17 18:40 |
| CFB_OCT17-07 | 2026-10-17 13:21 | Georgia Tech at Virginia Tech | Virginia Tech / SPREAD | -8.5 | -112 | $5.00 | $9.45 | 2026-10-17 14:40 |
| CFB_OCT17-08 | 2026-10-17 13:20 | UNLV at Air Force | Air Force / MONEYLINE | N/A | +102 | $2.00 | $4.05 | 2026-10-17 14:40 |
| CFB_OCT17-09 | 2026-10-17 13:29 | Missouri at Ole Miss | Ole Miss / SPREAD | -4 | -112 | $2.55 | $4.85 | 2026-10-17 14:45 |

Common qualification: budget UNASSIGNED production/sandbox; receipt timezone UNSPECIFIED; NOT_LIVE_LABELLED does not certify pregame timing. Displayed event times do not replace independent kickoffs or extend cutoffs. No current offer, recommendation delivery/causal adoption, paid return, bank movement or CLV is inferred. All nine printed ticket identities are distinct and are not prior September26/October2/October9 tickets. Image source IDs/SHA256/size and Nebraska display-order qualification are retained in the manifest; raw serials/barcodes/QR/images excluded from repository. New stake $34.05; prior15/$53.45 plus9 =24 actual wagers/$87.50 cumulative historical stake. The money ledger funding reference remains its unchanged historical15-ticket snapshot, not a claim current total is15. No new funding/allocation or changed sandbox ceiling.

### Derived Week7 final-score grades and saved recommendation comparison

Sources: evidence/scheduler_qa/CFB_BALANCED_EFFECTIVENESS_QA_20261023T163207Z_RESULTS.json; immutable scorecard Git blob d210d8c51106ef393a23a4fb69c6fcdb219e3f16 and pre-event review Git blob 35d11b59ee76d1876060c869efd0950313657fa9. Complete individual references/rationales and reproducible arithmetic in evidence/scheduler_qa/CFB_BALANCED_EFFECTIVENESS_QA_20261023T163207Z_AUDIT.md.

| Execution ID | Grade | Result return using printed payout | Result net | Historical recommendation comparison |
|---|---|---|---|---|
| CFB_OCT17-01 | WIN | $9.55 | $4.55 | OUTSIDE_FINAL_FIVE_RECOMMENDATIONS |
| CFB_OCT17-02 | WIN | $9.55 | $4.55 | WITHIN_RECORDED_LIMITS |
| CFB_OCT17-03 | WIN | $4.75 | $2.25 | OUTSIDE_FINAL_FIVE_RECOMMENDATIONS |
| CFB_OCT17-04 | LOSS | $0.00 | $-2.00 | OUTSIDE_FINAL_FIVE_RECOMMENDATIONS |
| CFB_OCT17-05 | WIN | $9.55 | $4.55 | WITHIN_RECORDED_LIMITS |
| CFB_OCT17-06 | LOSS | $0.00 | $-5.00 | OUTSIDE_RECORDED_PRICE_LIMIT |
| CFB_OCT17-07 | WIN | $9.45 | $4.45 | OUTSIDE_RECORDED_PRICE_LIMIT |
| CFB_OCT17-08 | WIN | $4.05 | $2.05 | WITHIN_RECORDED_LIMITS |
| CFB_OCT17-09 | WIN | $4.85 | $2.30 | OUTSIDE_FINAL_FIVE_RECOMMENDATIONS |

Aggregate7WIN/2LOSS/0PUSH, $34.05 stake, $51.75 result return, +$17.70 result net using printed payouts and ordinary full-game grading. This is not verified book settlement/adjudication/redemption/payment or available cash. Printed cents are not silently replaced by theoretical odds arithmetic. Three within-limit tickets (Nebraska, Penn State, Air Force) graded3–0; VT/Houston prices-112 exceeded preserved-110 floors (1–1); four other tickets were outside final five (3–1). Receipt timezone/pre-execution/causal attribution remain UNVERIFIED. No historical decision is changed to match the actual ticket or its result; original five-card shadow4–1 remains a separate population. This prospective intake supersedes prior no-established-Week7-execution descriptions only from now onward. Historical weekly review bytes and its earlier ledger boundary remain intact.


## October23 issued tickets — canonical backlog integration

Run: CFB_BACKLOG_20261023T231844Z. Source: evidence/operational/CFB_OCT23_ORIGINAL_TICKET_INTAKE_2026-10-23.json at 98d5f3fe20584e79856906b63d9b81f4d1812a54; private saved intake version 2. Eight distinct actual real-money spread tickets at Caesars Sportsbook / Harrah's Columbus. Historical deduplication: all prior 24 executions have earlier issue dates, no October23 rows exist at this fresh boundary, and the saved intake contains eight distinct private ticket identities. Raw images/serials excluded; original image-byte hash replay not performed here.

| Execution ID | Issued date/time as printed | Game | Selection / market | Accepted line | American odds | Stake USD | Max win / payout printed USD | Receipt event time |
|---|---|---|---|---|---|---|---|---|
| CFB_OCT23-01 | 2026-10-23 15:47 | Air Force at Wyoming | Air Force / SPREAD | -5.5 | -110 | $5.00 | $4.55 / $9.55 | 2026-10-23 20:10 |
| CFB_OCT23-02 | 2026-10-23 15:55 | NC State at Stanford | NC State / SPREAD | -7.5 | -107 | $3.00 | $2.80 / $5.80 | 2026-10-23 21:40 |
| CFB_OCT23-03 | 2026-10-23 15:48 | LSU at Auburn | Auburn / SPREAD | +7.5 | -110 | $5.00 | $4.55 / $9.55 | 2026-10-24 11:10 |
| CFB_OCT23-04 | 2026-10-23 15:51 | Texas Tech at Cincinnati | Cincinnati / SPREAD | +11.5 | -106 | $5.00 | $4.70 / $9.70 | 2026-10-24 11:05 |
| CFB_OCT23-05 | 2026-10-23 15:52 | West Virginia at TCU | West Virginia / SPREAD | +10.5 | -108 | $5.00 | $4.65 / $9.65 | 2026-10-24 11:05 |
| CFB_OCT23-06 | 2026-10-23 15:54 | Bowling Green at Buffalo | Buffalo / SPREAD | -3 | -115 | $5.00 | $4.35 / $9.35 | 2026-10-24 14:35 |
| CFB_OCT23-07 | 2026-10-23 15:49 | Michigan State at UCLA | UCLA / SPREAD | -14.5 | -112 | $5.00 | $4.45 / $9.45 | 2026-10-24 14:35 |
| CFB_OCT23-08 | 2026-10-23 15:56 | Ole Miss at Texas | Texas / SPREAD | -3 | -115 | $3.00 | $2.60 / $5.60 | 2026-10-24 18:40 |

Common fields: ACTUAL_REAL_MONEY; budget UNASSIGNED production/sandbox; receipt timezone UNSPECIFIED. Printed issue precedes printed event for all eight; authoritative kickoff chronology and pregame execution are not independently certified. NOT_LIVE_LABELLED; do not mix with explicit Baylor LIVE_IN_GAME. No outcome, sportsbook settlement, paid return, redemption, causal recommendation attribution or CLV is established. Historical tickets are not current available offers. Preserve all recommendation limits and original decisions; separate comparison remains pending.

Batch: 8 actual tickets / $36.00 stake / $32.65 printed maximum win / $68.65 printed maximum payout conditional on all eight winning. Prior24 / $87.50 plus8 / $36.00 =32 established actual wagers / $123.50 cumulative historical stake. This is an inventory count, not32 settled observations or complete lifetime history. User's recollection of eight last week versus nine distinct October17 tickets remains an unresolved count discrepancy; no existing tickets deleted or merged. No result assigned to the eight new tickets.

The same private record establishes the complete current pot $61.30 = $25.30 voucher funds + these $36.00 open stakes at cost at the user's baseline. That snapshot is posted separately in the money ledger, not another wager debit/deposit/return. Historic funding and result-derived returns are not added again. No model input, market, recommendation, frozen prediction, stake rule, allocation ceiling or schedule changed.

## Week 8 Friday established-wager final-score grades — October 24

**Cycle:** `CFB_MARKET_MONITOR_20261024T120126Z`

**Result source:** fresh complete CBS Week 8 response recovered by `2026-10-24T12:04:02Z`, retained at `evidence/operational/CFB_CBS_WEEK8_TEXT_TABLE_CAPTURE_20261024T120402Z.md`. The source page displayed final scores of Wyoming 28, Air Force 14 and Stanford 31, NC State 28.

**Scope:** deterministic full-game score grading for the two established October 23 Friday tickets only. This is not sportsbook settlement, adjudication, redemption, cash payment, current offer, CLV or recommendation attribution.

| Execution ID | Selection | Accepted spread / price | Final (selection first) | Signed spread result | Final-score grade | Printed result return | Result net |
|---|---|---|---|---:|---|---:|---:|
| CFB_OCT23-01 | Air Force | -5.5 / -110 | Air Force 14, Wyoming 28 | -19.5 | LOSS | $0.00 | -$5.00 |
| CFB_OCT23-02 | NC State | -7.5 / -107 | NC State 28, Stanford 31 | -10.5 | LOSS | $0.00 | -$3.00 |

Friday batch: `0 WIN / 2 LOSS / 0 PUSH`, `$8.00` graded stake, `$0.00` result return, `-$8.00` result net. Six October 23 Saturday tickets remain ungraded/open at this boundary (`$28.00` stake). The prior `$61.30` opening-pot snapshot is not recomputed here because sportsbook settlement/payment and the user's current voucher/cash balance remain unverified. Production versus `$20` sandbox allocation remains `UNASSIGNED`; no sandbox execution is inferred. Frozen predictions and original recommendation limits remain unchanged.

## Week 8 Saturday established-wager final-score grades — October 25

**Cycle:** `CFB_MARKET_MONITOR_20261025T120550Z`

**Result source:** fresh complete CBS Week 8 response at `evidence/operational/CFB_CBS_WEEK8_RESULTS_CAPTURE_20261025T120800Z.md` / Git blob `2aa53f5793bb511373eba9bbbf6e6249d3984836`. Official school result pages independently corroborate the six ticket finals.

**Scope:** deterministic full-game grading for the six established October 23 Saturday tickets. Printed ticket payouts are retained; this is not sportsbook adjudication, redemption, payment, available cash, CLV, or recommendation attribution.

| Execution ID | Selection | Accepted spread / price | Final (selection first) | Grade | Printed result return | Result net |
|---|---|---|---|---|---:|---:|
| CFB_OCT23-03 | Auburn | +7.5 / -110 | Auburn 17, LSU 38 | LOSS | $0.00 | -$5.00 |
| CFB_OCT23-04 | Cincinnati | +11.5 / -106 | Cincinnati 37, Texas Tech 24 | WIN | $9.70 | +$4.70 |
| CFB_OCT23-05 | West Virginia | +10.5 / -108 | West Virginia 24, TCU 20 | WIN | $9.65 | +$4.65 |
| CFB_OCT23-06 | Buffalo | -3 / -115 | Buffalo 31, Bowling Green 24 | WIN | $9.35 | +$4.35 |
| CFB_OCT23-07 | UCLA | -14.5 / -112 | UCLA 28, Michigan State 10 | WIN | $9.45 | +$4.45 |
| CFB_OCT23-08 | Texas | -3 / -115 | Texas 34, Ole Miss 27 | WIN | $5.60 | +$2.60 |

**Saturday batch:** `5 WIN / 1 LOSS / 0 PUSH`, `$28.00` graded stake, `$43.75` printed result return, `+$15.75` result net. **Complete October 23 Week 8 batch:** `5 WIN / 3 LOSS / 0 PUSH`, `$36.00` stake, `$43.75` printed result return, `+$7.75` result net. All eight are now final-score graded; sportsbook settlement/payment remains unverified. The `$61.30` prior pot snapshot is not recomputed without verified book payment/current voucher balance. Production versus `$20` sandbox remains `UNASSIGNED`; no sandbox execution is inferred. Frozen predictions and original recommendation limits remain unchanged.



## Week 9 October 31 actual user-confirmed ticket intake and independent final-score grades — November 1

**Run:** CFB_WEEKLY_QA_MANUAL_20261101T174443981Z. **Evidence:** `evidence/operational/CFB_WEEK9_OCT31_EIGHT_TICKET_SCORE_GRADE_20261101.json` / blob `1e197e6c8f88b26e2ce4ea4895802d3a1c141e93`, independently read back; existing canonical `CFB_MONEY_LEDGER.md` October31 user-confirmed photograph-derived ticket inventory and $69.05 holdings snapshot. Eight tickets are **ACTUAL REAL MONEY** by user confirmation; original ticket image IDs/barcodes and precise printed execution clocks are not available in this QA runtime. No historical timestamps, wager attribution, or sandbox allocation invented. Ticket issue date is October31, 2026; production/sandbox = UNASSIGNED. All final-score grades are supported by independently verified official athletics results, **not sportsbook settlement, redemption, paid return or cash movement**.

| Execution ID | Game ID | Selection / market | Accepted number | Odds | Stake | Official final (away-home) | Score grade | Book settlement |
|---|---|---|---:|---:|---:|---|---|---|
| CFB_OCT31-01 | 401858509 | OVER | 51 | -110 | $3.00 | 18-30 | LOSS | UNVERIFIED |
| CFB_OCT31-02 | 401858503 | MARYLAND_SPREAD | 2.5 | -105 | $3.00 | 20-17 | LOSS | UNVERIFIED |
| CFB_OCT31-03 | 401856734 | OVER | 56.5 | -105 | $3.00 | 8-27 | LOSS | UNVERIFIED |
| CFB_OCT31-04 | 401858506 | PENN_STATE_SPREAD | -10.5 | -109 | $5.00 | 17-31 | WIN | UNVERIFIED |
| CFB_OCT31-05 | 401858502 | IOWA_SPREAD | -2.5 | -110 | $5.00 | 0-30 | WIN | UNVERIFIED |
| CFB_OCT31-06 | 401856733 | MISSOURI_SPREAD | -10 | -108 | $5.00 | 34-10 | WIN | UNVERIFIED |
| CFB_OCT31-07 | 401861966 | AIR_FORCE_MONEYLINE | ML | -108 | $3.00 | 26-35 | WIN | UNVERIFIED |
| CFB_OCT31-08 | 401856847 | IOWA_STATE_SPREAD | 9.5 | -105 | $3.00 | 49-51 | WIN | UNVERIFIED |

**Batch:** 8 distinct confirmed actual tickets; 5 score-graded WIN, 3 LOSS, 0 PUSH; $30.00 stake. Hypothetical odds-derived full-game return $40.40 and net $10.40 **only if settled at listed odds without adjustments**; not a printed sportsbook payout, confirmed settlement, profit booking, or voucher change. Earlier 32 established tickets/$123.50 cumulative stake + these eight/$30.00 = **40 recorded distinct actual tickets / $153.50 cumulative historical stakes** at this inventory boundary; historical totals are not a current cash balance or complete lifetime record beyond established evidence. The canonical money ledger already contains the October31 user-confirmed snapshot **$25.30 + $13.75 vouchers + $30.00 open tickets = $69.05 holdings at cost**, not another deposit/withdrawal and not recalculated from the final-score grades. Original image identifiers, exact issue clocks, sportsbook settlement, cash collection, production versus $20 sandbox, and any unrecorded intervening movements remain UNVERIFIED. Do not rebook the $20 funding or infer a $25.30 withdrawal. Frozen model predictions, pregame recommendations, market/decision state and bankroll allocation unchanged.


## November 6 issued tickets — user-confirmed weekend intake November 7

Source: ten original user-uploaded Caesars Sportsbook / Harrah's Columbus issued ticket photographs in this conversation. ACTUAL_REAL_MONEY. Ten distinct private ticket serials visually checked; no raw cashable identifiers copied to repository. Fresh canonical ledger contains no November6 intake; prior40 tickets issued on earlier dates. No duplicate added.

| Execution ID | Game | Selection | Odds | Stake USD | Issued November 6 as printed | Receipt event date/time | Printed max win | Printed max payout |
|---|---|---|---:|---:|---|---|---:|---:|
| CFB_NOV06-01 | Tulsa at Tulane | Over 50 | -110 | $5.00 | 17:59 | 2026-11-07 11:10 | $4.55 | $9.55 |
| CFB_NOV06-02 | Texas at Missouri | Over 42.5 | -106 | $5.00 | 17:58 | 2026-11-07 11:10 | $4.70 | $9.70 |
| CFB_NOV06-03 | Iowa State at Baylor | Baylor -10 | -105 | $5.00 | 18:08 | 2026-11-07 11:05 | $4.75 | $9.75 |
| CFB_NOV06-04 | Oregon at Ohio State | Over 45 | -110 | $5.00 | 18:00 | 2026-11-07 14:40 | $4.55 | $9.55 |
| CFB_NOV06-05 | BYU at Utah | Utah -4.5 | -106 | $5.00 | 17:59 | 2026-11-07 11:10 | $4.70 | $9.70 |
| CFB_NOV06-06 | Colorado at Arizona State | Arizona State -3.5 | -104 | $5.00 | 18:02 | 2026-11-07 18:40 | $4.80 | $9.80 |
| CFB_NOV06-07 | Missouri State at Florida International | Missouri State +4.5 | -109 | $5.00 | 18:09 | 2026-11-07 15:05 | $4.60 | $9.60 |
| CFB_NOV06-08 | Alabama at LSU | LSU -6 | -113 | $5.00 | 18:02 | 2026-11-07 14:40 | $4.40 | $9.40 |
| CFB_NOV06-09 | Illinois vs Nebraska | Nebraska -4 | -110 | $5.00 | 18:05 | 2026-11-06 19:08 | $4.55 | $9.55 |
| CFB_NOV06-10 | Virginia Tech at SMU | Virginia Tech +6 | -113 | $5.00 | 18:04 | 2026-11-06 18:05 | $4.40 | $9.40 |

Batch: 10 straight tickets, $50.00 stake, $46.00 printed maximum win, $96.00 printed maximum payout if all win. Prior40/$153.50 plus10/$50.00 =50 recorded actual tickets/$203.50 cumulative historical stakes; this is inventory, not current balance or complete lifetime history. Printed amounts retained without replacing cents with theoretical odds arithmetic.

Budget production/sandbox UNASSIGNED; receipt timezone UNSPECIFIED; no live labels. Printed issue precedes printed event for all ten (VT by one printed minute); independent actual kickoff/pregame chronology UNVERIFIED. Results, book settlement, redemption, paid returns, CLV, frozen-reference and causal recommendation attribution UNVERIFIED. Intake does not certify these as engine recommendations. No new deposit, withdrawal, current holdings balance or sportsbook payout inferred. Screenshots are downstream execution evidence only, excluded from model/training/calibration and retrospective decision changes. Original image provenance is retained in the intake receipt.


## November 6 additional three-leg parlay — November 7 user-confirmed intake

Execution ID: CFB_NOV06-11. ACTUAL_REAL_MONEY; Caesars Sportsbook / Harrah's Columbus. User instruction: "Add this too." Original issued ticket photograph Library identity libfile_93d918f140108191a90c1fdfe3d57499; filename IMG_DA9D5B63-2F07-41FA-A850-48C3D18E0A81.jpeg; SHA256 4accc95b789c162fc747faae9675fe30b1270078e93de89bbbe1886784a7477b; 397957 bytes. Recorded at observed UTC 2026-11-08T00:42:41.846016+00:00. Private serial visually distinct from prior ten; no existing CFB_NOV06-11 or parlay intake at fresh baseline cb061b61a73bc3b710a8f06c81bc7f686a95c15a. Cashable serial/barcode omitted.

Issued as printed: November6,2026 17:57; receipt timezone UNSPECIFIED. One $5.00 three-leg parlay at +605. Printed max win $30.25; printed max payout $35.25.

| Leg | Game | Selection | Printed leg odds | Receipt event time |
|---|---|---|---:|---|
| 1 | BYU at Utah | Utah -4.5 spread | -106 | 2026-11-07 11:10 |
| 2 | Cincinnati at Houston | Cincinnati +10.5 spread | -112 | 2026-11-07 14:40 |
| 3 | Missouri State at Florida International | Missouri State +4.5 spread | -109 | 2026-11-07 15:05 |

Count as ONE wager and ONE $5 stake, not three additional stakes. Utah and Missouri State overlap separate straight tickets CFB_NOV06-05 and07; those are distinct wagers, not duplicates. Weekend aggregate: 11 tickets (10 straight plus1parlay), $55.00 stake, $76.25 printed maximum profit, $131.25 maximum combined payout if all tickets win. seven spread straights/$35 plus three total straights/$15, and one parlay/$5. Prior40/$153.50 plus11/$55.00 =51 recorded tickets/$208.50 cumulative historical stakes.

No live label; printed issue precedes printed event. Independent actual kickoff/pregame chronology, results, book settlement/redemption/payment, CLV and genuine pre-event model/decision attribution UNVERIFIED. Production/sandbox budget UNASSIGNED. No funding, withdrawal or current cash balance inferred. Downstream execution evidence only; no model/training/calibration, frozen prediction, historical recommendation, market publication or schedule change.


## November 7 weekend results — direct user confirmation

Run CFB_PRODUCTION_READINESS_20261108T043547Z. Source: user stated, "All bets hit except lsu, va tech and Nebraska." Applies to the eleven November6-issued tickets already recorded, including the three-leg parlay. Classification USER_REPORTED_TICKET_RESULTS, not independently verified official scores, book settlement, redemption or paid cash. Original execution facts and prior unknown-at-intake records retained.

| Execution ID | Selection | User-reported result | Printed result return USD | Net USD |
|---|---|---|---:|---:|
| CFB_NOV06-01 | Tulsa-Tulane over50 | WIN | 9.55 | +4.55 |
| CFB_NOV06-02 | Texas-Missouri over42.5 | WIN | 9.70 | +4.70 |
| CFB_NOV06-03 | Baylor -10 | WIN | 9.75 | +4.75 |
| CFB_NOV06-04 | Oregon-Ohio State over45 | WIN | 9.55 | +4.55 |
| CFB_NOV06-05 | Utah -4.5 | WIN | 9.70 | +4.70 |
| CFB_NOV06-06 | Arizona State -3.5 | WIN | 9.80 | +4.80 |
| CFB_NOV06-07 | Missouri State +4.5 | WIN | 9.60 | +4.60 |
| CFB_NOV06-08 | LSU -6 | LOSS | 0.00 | -5.00 |
| CFB_NOV06-09 | Nebraska -4 | LOSS | 0.00 | -5.00 |
| CFB_NOV06-10 | Virginia Tech +6 | LOSS | 0.00 | -5.00 |
| CFB_NOV06-11 | Utah/Cincinnati/Missouri State three-leg parlay | WIN | 35.25 | +30.25 |

User-reported aggregate 8 WIN /3 LOSS /0 PUSH, $55.00 stake, $102.90 printed-result return, +$47.90 net. Seven winning straights return $67.65; winning parlay returns $35.25. This records one result per existing ticket and no new wager or extra leg stake. No full-game scores, Champion scoring, book cash movement, or historical recommendation attribution inferred. User-confirmed funding remains separate.


## November7 actual tickets — independent final-score corroboration

Run CFB_WEEK10_CLOSEOUT_20261108T044606Z. Source evidence/operational/CFB_WEEK10_INCREMENTAL_CLOSEOUT_20261108T044606Z.json, Git blob eb7b3a51acb43eb5e4ea39f5a119c70858497c1f; exact directed identities joined to authenticated original cohort. Final-score evidence corroborates the earlier user-reported8WIN3LOSS; book adjudication/redemption/payment remain UNVERIFIED. No new wager, stake debit, funding or cash return posted.

| Execution ID | Selection | Final away-home | Grade calculation | Final-score grade | Source class |
|---|---|---|---|---|---|
| CFB_NOV06-01 | Tulsa-Tulane over50 | Tulsa60-Tulane10 |70-50=20|WIN|OFFICIAL_FINAL_VERIFIED|
| CFB_NOV06-02 | Texas-Missouri over42.5 |Texas34-Missouri20|54-42.5=11.5|WIN|OFFICIAL_FINAL_VERIFIED|
| CFB_NOV06-03 | Baylor-10 |IowaState31-Baylor42|42-31-10=1|WIN|OFFICIAL_FINAL_VERIFIED|
| CFB_NOV06-04 | Oregon-OhioState over45 |Oregon41-OhioState28|69-45=24|WIN|OFFICIAL_FINAL_VERIFIED|
| CFB_NOV06-05 | Utah-4.5 |BYU20-Utah28|28-20-4.5=3.5|WIN|OFFICIAL_FINAL_VERIFIED|
| CFB_NOV06-06 | ArizonaState-3.5 |Colorado10-ArizonaState20|20-10-3.5=6.5|WIN|CBS_FINAL_CORROBORATED_OFFICIAL_PENDING|
| CFB_NOV06-07 | MissouriState+4.5 |MissouriState20-FIU23|20-23+4.5=1.5|WIN|OFFICIAL_FINAL_VERIFIED|
| CFB_NOV06-08 | LSU-6 |Alabama31-LSU13|13-31-6=-24|LOSS|OFFICIAL_FINAL_VERIFIED|
| CFB_NOV06-09 | Nebraska-4 |Nebraska13-Illinois24|13-24-4=-15|LOSS|OFFICIAL_FINAL_VERIFIED|
| CFB_NOV06-10 | VirginiaTech+6 |VirginiaTech28-SMU51|28-51+6=-17|LOSS|OFFICIAL_FINAL_VERIFIED|
| CFB_NOV06-11 | Utah-4.5/Cincinnati+10.5/MissouriState+4.5 |Utah28-20;Cincinnati24-Houston31;MissouriState20-FIU23|leg cushions+3.5/+3.5/+1.5;allthreecover|WIN|OFFICIAL_FINAL_VERIFIED_ALL3LEGS|

ArizonaState20-10 is additionally corroborated by the AP recap hosted by CBS: https://www.cbssports.com/college-football/news/jake-fette-leads-arizona-state-past-colorado-in-20-10-win/ . School sources reached in this invocation remained stale; do not label this one independently official-verified. Ten tickets have official-game final support (nine straights plus parlay); one straight remains CBS-corroborated. Ticket printed payouts still give $102.90 result return/$47.90 net on $55 stakes. These are existing result arithmetic, not additional cash postings. $147.35 bankroll remains conditional estimate. Frozen predictions, original decision history and recommendation attribution unchanged.


## November 13 Week 11 actual issued-ticket intake

Seven visually distinct Caesars Sportsbook / Harrah's Columbus original issued tickets, confirmed actual real-money executions by user submission. Private cashable identifiers are omitted. Source evidence and comparison detail: `evidence/operational/CFB_NOV13_SEVEN_TICKET_INTAKE_20261113.json`. The printed issue date is November 13, 2026. Receipt timezone is unspecified. All issue clocks precede their printed event clocks and agree with the saved slate on the event time if interpreted as Central. Actual kickoff was not independently verified. Budget allocation UNASSIGNED. Result grades and sportsbook settlement pending. Ticket evidence is downstream only.

| Execution ID | Game ID | Game | Accepted selection | Odds | Stake | Issue time as printed | Event date/time as printed | Printed max win | Printed max payout |
|---|---|---|---|---:|---:|---|---|---:|---:|
| CFB_NOV13-01 | 401870752 | Jacksonville State at Western Kentucky | Jacksonville State -7.5 | -105 | $10.00 | 16:41 | 2026-11-14 14:30 | $9.50 | $19.50 |
| CFB_NOV13-02 | 401862827 | North Texas at UTSA | North Texas -2.5 | -108 | $5.00 | 16:42 | 2026-11-14 20:00 | $4.65 | $9.65 |
| CFB_NOV13-03 | 401856860 | Houston at Colorado | Houston -7.5 | -109 | $5.00 | 16:43 | 2026-11-13 21:15 | $4.60 | $9.60 |
| CFB_NOV13-04 | 401858526 | Illinois at UCLA | Illinois +10.5 | -115 | $5.00 | 16:44 | 2026-11-13 20:00 | $4.35 | $9.35 |
| CFB_NOV13-05 | 401858521 | Washington at Michigan State | Washington -3 | -110 | $5.00 | 16:44 | 2026-11-14 15:15 | $4.55 | $9.55 |
| CFB_NOV13-06 | 401858524 | Minnesota at Penn State | Under 42 | -114 | $5.00 | 16:45 | 2026-11-14 18:00 | $4.40 | $9.40 |
| CFB_NOV13-07 | 401861967 | James Madison at UConn | James Madison -5 | -105 | $5.00 | 16:47 | 2026-11-14 11:00 | $4.75 | $9.75 |

Batch: seven straight tickets, six spreads and one total, $40.00 stake, $36.80 printed maximum win and $76.80 printed maximum payout. Prior 51 tickets / $208.50 plus seven / $40.00 gives 58 recorded actual tickets / $248.50 historical stakes. Available cash/holdings are unverified. The saved 15:21 CT pre-trip Hot Sheet recorded PASS for all seven. Jacksonville State matched its prior conditional number and price floor (0 points, 0 odds points); North Texas matched the prior number and missed the prior price floor (0 points, −3 odds points). Both prior limits had been superseded in the saved pre-trip card. The other five executions were off-card and had no recovered recommendation terms for a numeric comparison. No active recommendation match is established for this batch.


## November 13 additional Week 11 issued tickets

Five straights and one four-leg parlay, six distinct Caesars Sportsbook / Harrah's Columbus actual real-money tickets, issued November 13, 2026. Visually deduplicated against the earlier seven; private cashable identifiers omitted. Evidence and term comparisons: `evidence/operational/CFB_NOV13_ADDITIONAL_TICKET_AND_VOUCHER_INTAKE_20261113.json`. Printed clock timezone unspecified, consistent with venue Central time and retained schedule where corroborated. Result grades and sportsbook settlement pending. Budget unassigned. Observational execution evidence only.

| Execution ID | Game ID | Game | Accepted selection | Odds | Stake | Printed issue time | Printed max win | Printed max payout |
|---|---|---|---|---:|---:|---|---:|---:|
| CFB_NOV13-08 | 401856888 | Tennessee at Texas A&M | Tennessee -2.5 | -110 | $10.00 | 16:39 | $9.10 | $19.10 |
| CFB_NOV13-09 | 401856858 | Baylor at BYU | Baylor +7.5 | -115 | $10.00 | 16:40 | $8.70 | $18.70 |
| CFB_NOV13-10 | 401858525 | Nebraska at Rutgers | Nebraska -13.5 | -110 | $10.00 | 16:48 | $9.10 | $19.10 |
| CFB_NOV13-11 | Multiple | Four games | Four-leg parlay | +1248 | $2.00 | 16:49 | $24.95 | $26.95 |
| CFB_NOV13-12 | 401856883 | Missouri at Georgia | Georgia -16.5 | -107 | $5.00 | 16:50 | $4.65 | $9.65 |
| CFB_NOV13-13 | 401858519 | Purdue at Iowa | Iowa -17.5 | -102 | $5.00 | 16:52 | $4.90 | $9.90 |

Parlay legs: Tennessee -2/-110, Baylor +7.5/-115, Jacksonville State -7.5/-105, Georgia -16.5/-107. One $2 stake at the printed combined +1248 with $26.95 printed maximum payout. No matching advised combined parlay. Baylor and Tennessee met saved conditional terms, with printed timezone and full placement-time condition verification unresolved. Nebraska and Iowa were off-card PASS. Georgia was off-card PASS and laid one point beyond its prior -15.5 limit at three odds points better than -110.

Batch: six wagers, $42.00 stake, $61.40 printed maximum win, $103.40 printed maximum payout. November 13 combined: 13 wagers, $82.00 stake, $180.20 printed maximum payout. Ledger cumulative: 64 tickets / $290.50 historical stakes. Voucher evidence is tracked in the money ledger.

## November 21 Week 12 actual issued-ticket reconciliation — 13 straights

User-submitted original Caesars Sportsbook / Harrah's Columbus ticket photos; source extraction and ticket suffix dedup evidence: `evidence/operational/CFB_EXECUTION_TICKETS_20261121_USER_PHOTO_INTAKE.md`. Thirteen distinct receipt IDs, none duplicated within this batch or matching prior dated tickets. Cashable full identifiers deliberately omitted from this canonical ledger. All actual real-money execution evidence; not a recommendation, not model input. Printed issue and event clocks are receipt observations (timezone unspecified), not independently confirmed kickoff times; timing class NOT_LIVE_LABELLED, actual pregame status unverified. Budget class UNASSIGNED. Champion/decision linkage UNRECONCILED. All sportsbook settlements PENDING / UNVERIFIED.

| Execution ID | Matchup | Accepted selection / spread | Odds | Stake | Printed issue | Printed event | Max win | Max payout |
|---|---|---|---:|---:|---|---|---:|---:|
| CFB_NOV21-01 | Arizona at Kansas State | Kansas State +10 | -113 | $5.00 | 11:04 | Nov21 18:05 | $4.40 | $9.40 |
| CFB_NOV21-02 | Georgia at South Carolina | Georgia -15 | -107 | $5.00 | 11:03 | Nov21 18:40 | $4.65 | $9.65 |
| CFB_NOV21-03 | Maryland at USC | USC -17.5 | -110 | $5.00 | 11:03 | Nov21 17:20 | $4.55 | $9.55 |
| CFB_NOV21-04 | Texas Tech at Baylor | Baylor +5.5 | -114 | $5.00 | 11:02 | Nov21 14:45 | $4.40 | $9.40 |
| CFB_NOV21-05 | LSU at Tennessee | Tennessee +1 | -110 | $10.00 | 11:01 | Nov21 14:45 | $9.10 | $19.10 |
| CFB_NOV21-06 | UCLA at Michigan | Michigan +3.5 | -110 | $5.00 | 11:01 | Nov21 14:40 | $4.55 | $9.55 |
| CFB_NOV21-07 | Indiana at Washington | Indiana -9 | -110 | $5.00 | 11:00 | Nov21 14:40 | $4.55 | $9.55 |
| CFB_NOV21-08 | Iowa at Illinois | Illinois +9.5 | -110 | $10.00 | 10:59 | Nov21 13:35 | $9.10 | $19.10 |
| CFB_NOV21-09 | Louisiana-Monroe at Appalachian State | Appalachian State -14 | -107 | $5.00 | 10:59 | Nov21 13:35 | $4.65 | $9.65 |
| CFB_NOV21-10 | North Carolina at Virginia | North Carolina -1 | -114 | $5.00 | 10:57 | Nov21 11:35 | $4.40 | $9.40 |
| CFB_NOV21-11 | Northwestern at Minnesota | Northwestern -3 | -104 | $5.00 | 10:56 | Nov21 11:05 | $4.80 | $9.80 |
| CFB_NOV21-12 | Wisconsin at Purdue | Wisconsin -4.5 | -112 | $5.00 | 10:56 | Nov21 11:05 | $4.45 | $9.45 |
| CFB_NOV21-13 | Wofford at Ole Miss | Ole Miss -50 | -106 | $5.00 | 10:52 | Nov21 11:00 | $4.70 | $9.70 |

**Timing caution:** Northwestern and Wisconsin receipts show only nine minutes between printed issue and event times; Ole Miss shows eight minutes. Do not classify these as confirmed pregame merely because receipts lack a LIVE label. Source photo time versus event time alone is not sufficient to certify actual kickoff.

Batch 13 tickets, $75.00 stake, $68.30 printed potential win, $143.30 printed potential gross payout. Previous 64 tickets / $290.50 historical stakes -> 77 tickets / $365.50 historical stakes. This is cumulative historical wagering volume, not bankroll balance or new funding. No verified W/L/P or realized P&L posted. Reconcile against saved pre-placement decisions only when exact timestamped decision evidence supports attribution; never infer engine approval from a ticket. Separate $2.90 payout voucher is money-ledger observation only.


## November 22 timing-evidence supersession for Nov21 near-event tickets — no execution mutation

The Nov21 batch's original **Timing caution** remains valid that printed event times and absent LIVE labels cannot certify pregame status; however, its implicit *actual kickoff not independently verified* premise is now superseded for **CFB_NOV21-11, -12, -13**. Official school/conference postgame box-score evidence is retained in `evidence/audits/CFB_NOV21_THREE_TICKET_ACTUAL_KICKOFF_QA_20261122.json` (blob `a2b605c5190a06b8de055c8e9839f95507f5acde`). Actual kickoffs: Northwestern @ Minnesota **11:03 CT**, Wisconsin @ Purdue **11:06 CT** (12:06 Eastern), Wofford @ Ole Miss **11:02 CT**. Against printed issue times 10:56, 10:56, 10:52, the respective gaps would be 7, 10, 10 minutes **only if the ticket issue clock is America/Chicago**. Receipt-clock timezone remains unverified; canonical execution timing classifications stay **UNVERIFIED**. No odds, stakes, ticket count, grade, settlement, bankroll, model, or decision attribution changes. Do not reopen kickoff-source research without contrary evidence; next missing evidence is the actual receipt clock timezone or sportsbook transaction clock.


## November 22 user-attested Nov21 settlement amount — operator receipts not independently inspected

User explicitly confirmed in conversation that Caesars settled the November 21 batch and that the **aggregate actual gross payout was $57.15**, matching the independently calculated conditional return for 13 recorded tickets. Aggregate stake was $75.00, so **user-attested batch net is -$17.85**. Evidence class: USER_ATTESTED_SETTLEMENT_AGGREGATE; not OPERATOR_RECEIPT_VERIFIED, and not independent per-ticket redemption confirmation. The 5-win/8-loss result grading remains the existing QA candidate; do not silently upgrade each ticket to operator-verified. This is a historical settlement confirmation, **not** a new $57.15 funding event, additional wager, or instruction to debit stakes again. Preserve the separate $2.90 voucher as unrelated. Cash/bankroll ledger and individually verified operator settlement fields remain unchanged pending reconciliation of actual payment/redemption channel and per-ticket proof. No model, frozen prediction, canonical scorecard, decision attribution or scheduled-task change.


## November 28, 2026 — Week 13 Saturday actual ticket intake

Source: nine original user-uploaded Caesars Sportsbook slips from Harrah's Columbus, retained in the conversation. All are real-money straight wagers. Ticket suffixes are retained for deduplication. Issue and event times are November 28 as printed; actual kickoff and receipt-clock timezone are unverified. Timing classification: UNVERIFIED. Production/sandbox allocation: UNASSIGNED. Outcome and sportsbook settlement: pending verification for all nine.

| Execution ID | Ticket suffix | Matchup | Accepted selection | Odds | Stake | Printed issue | Printed event | Printed max win | Printed max payout |
|---|---|---|---|---:|---:|---|---|---:|---:|
| CFB_NOV28-01 | 4140 | Central Michigan at Ball State | Central Michigan -3 | -115 | $5.00 | 09:58 | 11:05 | $4.35 | $9.35 |
| CFB_NOV28-02 | 9218 | Kennesaw State at Western Kentucky | Kennesaw State -3.5 | -107 | $5.00 | 09:58 | 12:05 | $4.65 | $9.65 |
| CFB_NOV28-03 | 8633 | Kansas State at Iowa State | Under 52.5 | -115 | $5.00 | 09:57 | 13:05 | $4.35 | $9.35 |
| CFB_NOV28-04 | 7584 | Baylor at Houston | Houston -3.5 | -108 | $5.00 | 09:56 | 20:35 | $4.65 | $9.65 |
| CFB_NOV28-05 | 1795 | Kansas at Oklahoma State | Under 65.5 | -113 | $10.00 | 09:55 | 17:20 | $8.85 | $18.85 |
| CFB_NOV28-06 | 9008 | Washington at Oregon | Washington +13.5 | +100 | $10.00 | 09:55 | 18:40 | $10.00 | $20.00 |
| CFB_NOV28-07 | 2332 | Washington at Oregon | Under 51.5 | -113 | $5.00 | 09:54 | 18:40 | $4.40 | $9.40 |
| CFB_NOV28-08 | 2588 | Florida Atlantic at East Carolina | Under 58.5 | -112 | $5.00 | 09:53 | 12:05 | $4.45 | $9.45 |
| CFB_NOV28-09 | 1716 | Louisiana Tech at Georgia Southern | Under 52.5 | -106 | $5.00 | 09:52 | 11:05 | $4.70 | $9.70 |

Nine distinct tickets, $55.00 staked, $50.40 printed maximum profit, $105.40 combined printed maximum payout. Washington spread and Washington–Oregon total are separate straight tickets. The Kansas–Oklahoma State ticket matches the one-trip card's number and price threshold; its 09:55 printed issue is later than the card's 09:45 CT expiration if the ticket clock is CT. See [one-trip pregame card](CFB_WEEK13_NOV28_ONE_TRIP_PREGAME_CARD.md). Engine authorization and Champion linkage are unverified. Execution evidence only. Exclude these tickets from model inputs, recommendations, calibration and training. No realized P&L, cash movement or reconciled holdings inferred.


## November 28, 2026 — second Week 13 Saturday ticket batch

Source: eight original user-uploaded Caesars Sportsbook photos from Harrah's Columbus. Seven distinct new real-money tickets. The Louisiana Tech at Georgia Southern under 52.5 straight ticket ending 1716 matches CFB_NOV28-09, including its 09:52 issue, -106 odds, $5.00 stake and $9.70 maximum payout. Count it once. Issue and event times are as printed on November 28. Actual kickoff and receipt-clock timezone remain unverified. Timing classification UNVERIFIED. Production/sandbox allocation UNASSIGNED. Outcome, sportsbook settlement and pre-event engine attribution remain unverified.

| Execution ID | Ticket suffix | Ticket type | Accepted selection | Odds | Stake | Printed issue | Printed event | Printed max win | Printed max payout |
|---|---|---|---|---:|---:|---|---|---:|---:|
| CFB_NOV28-10 | 7822 | Straight | Michigan at Ohio State over 36.5 | -110 | $10.00 | 09:52 | 11:10 | $9.10 | $19.10 |
| CFB_NOV28-11 | 5504 | Straight | USC -4.5 at UCLA | -114 | $5.00 | 10:05 | 14:40 | $4.40 | $9.40 |
| CFB_NOV28-12 | 4593 | Straight | Penn State -7.5 at Maryland | -103 | $4.15 | 10:07 | 14:35 | $4.05 | $8.20 |
| CFB_NOV28-13 | 6995 | Straight | North Carolina -5.5 vs. NC State | -110 | $5.00 | 10:05 | 11:05 | $4.55 | $9.55 |
| CFB_NOV28-14 | 7796 | 3-leg parlay | A | +594 | $5.00 | 10:03 | See legs | $29.70 | $34.70 |
| CFB_NOV28-15 | 1756 | 3-leg parlay | B | +614 | $5.00 | 10:00 | See legs | $30.70 | $35.70 |
| CFB_NOV28-16 | 0100 | 6-leg parlay | B followed by A | +4850 | $2.00 | 10:02 | See legs | $97.00 | $99.00 |

Parlay A (CFB_NOV28-14), legs in printed order:

1. Louisiana Tech at Georgia Southern under 52.5 (-106), 11:05.
2. Michigan at Ohio State over 36.5 (-110), 11:10.
3. Central Michigan -3 at Ball State (-115), 11:05.

Parlay B (CFB_NOV28-15), legs in printed order:

1. Kansas at Oklahoma State under 65.5 (-113), 17:20.
2. Florida Atlantic at East Carolina under 58.5 (-112), 12:05.
3. Washington +13.5 at Oregon (+100), 18:40.

CFB_NOV28-16 is one separate ticket containing all six legs in the printed order B then A. Each parlay's printed stake is booked once at ticket level. Leg overlap with other tickets does not create additional straight executions.

Second batch: four straights and three parlays, $36.15 staked, $179.50 printed maximum profit and $215.65 combined printed maximum payout. November 28 cumulative: 16 distinct tickets (13 straights and three parlays), $91.15 staked, $229.90 printed maximum profit and $321.05 combined printed maximum payout. Execution evidence only. Exclude these slips from model inputs, recommendations, calibration and training. No realized profit or cash movement inferred.


## November 28, 2026 — 4:33 p.m. CT score-based ticket grades

Source: [Week 13 CBS score reconciliation](CFB_WEEK13_NOV28_CBS_SCORE_RECONCILIATION_20261128T223359Z.md), captured 2026-11-28T22:33:59Z. Grades use exact ledger terms and printed maximum payouts. Live and pregame tickets stay open. Caesars settlement and redemption remain unverified. This is execution-only accounting evidence.

| Execution ID | Bet | Score or leg basis | Grade | Calculated net |
|---|---|---|---|---:|
| CFB_NOV28-01 | Central Michigan -3 | C. Michigan 17, Ball St. 10 (final) | Win | +$4.35 |
| CFB_NOV28-02 | Kennesaw State -3.5 | Kennesaw St. 35, W. Kentucky 31 (final) | Win | +$4.65 |
| CFB_NOV28-03 | Kansas State–Iowa State under 52.5 | Kansas State 20, Iowa St. 38 (final) | Loss | -$5.00 |
| CFB_NOV28-04 | Houston -3.5 | Pregame on CBS | Open | — |
| CFB_NOV28-05 | Kansas–Oklahoma State under 65.5 | Pregame on CBS | Open | — |
| CFB_NOV28-06 | Washington +13.5 | Pregame on CBS | Open | — |
| CFB_NOV28-07 | Washington–Oregon under 51.5 | Pregame on CBS | Open | — |
| CFB_NOV28-08 | FAU–East Carolina under 58.5 | FAU 42, East Carolina 16 (final) | Win | +$4.45 |
| CFB_NOV28-09 | Louisiana Tech–Georgia Southern under 52.5 | Louisiana Tech 3, Ga. Southern 41 (final) | Win | +$4.70 |
| CFB_NOV28-10 | Michigan–Ohio State over 36.5 | Michigan 0, Ohio State 45 (final) | Win | +$9.10 |
| CFB_NOV28-11 | USC -4.5 | USC 28, UCLA 3 (End 2nd) | Open | — |
| CFB_NOV28-12 | Penn State -7.5 | Penn State 3, Maryland 23 (3rd 12:33) | Open | — |
| CFB_NOV28-13 | North Carolina -5.5 | NC State 6, North Carolina 35 (final) | Win | +$4.55 |
| CFB_NOV28-14 | 3-leg parlay A | #9 win, #10 win, #1 win | Win | +$29.70 |
| CFB_NOV28-15 | 3-leg parlay B | #5 open, #8 win, #6 open | Open | — |
| CFB_NOV28-16 | 6-leg parlay | #5 open, #8 win, #6 open, #9 win, #10 win, #1 win | Open | — |

Graded: 7 wins and 1 loss on $45.00 staked, $101.50 calculated gross and +$56.50 calculated net. Eight open tickets carry $46.15 stake. Calculated results do not establish book settlement, redemption or a cash balance.


## November 28, 2026 — 10:46 PM CT score-based ticket grades

Source: [Week 13 CBS score reconciliation](CFB_WEEK13_NOV28_CBS_SCORE_RECONCILIATION_20261129T044639Z.md), captured 2026-11-29T04:46:39Z. Retain original executions and earlier observations. Grades use CBS finals and the printed ticket terms. Caesars settlement and redemption remain unverified. This is execution-only evidence.

| Execution ID | Bet | Score or leg basis | Grade | Calculated net |
|---|---|---|---|---:|
| CFB_NOV28-01 | Central Michigan -3 | C. Michigan 17, Ball St. 10 (final) | Win | +$4.35 |
| CFB_NOV28-02 | Kennesaw State -3.5 | Kennesaw St. 35, W. Kentucky 31 (final) | Win | +$4.65 |
| CFB_NOV28-03 | Kansas State–Iowa State under 52.5 | Kansas State 20, Iowa St. 38 (final) | Loss | -$5.00 |
| CFB_NOV28-04 | Houston -3.5 | Baylor 16, Houston 17 (3rd 5:03) | Open | — |
| CFB_NOV28-05 | Kansas–Oklahoma State under 65.5 | Kansas 47, Oklahoma State 49 (final/2OT) | Loss | -$10.00 |
| CFB_NOV28-06 | Washington +13.5 | Washington 33, Oregon 27 (final/2OT) | Win | +$10.00 |
| CFB_NOV28-07 | Washington–Oregon under 51.5 | Washington 33, Oregon 27 (final/2OT) | Loss | -$5.00 |
| CFB_NOV28-08 | FAU–East Carolina under 58.5 | FAU 42, East Carolina 16 (final) | Win | +$4.45 |
| CFB_NOV28-09 | Louisiana Tech–Georgia Southern under 52.5 | Louisiana Tech 3, Ga. Southern 41 (final) | Win | +$4.70 |
| CFB_NOV28-10 | Michigan–Ohio State over 36.5 | Michigan 0, Ohio State 45 (final) | Win | +$9.10 |
| CFB_NOV28-11 | USC -4.5 | USC 45, UCLA 10 (final) | Win | +$4.40 |
| CFB_NOV28-12 | Penn State -7.5 | Penn State 27, Maryland 26 (final) | Loss | -$4.15 |
| CFB_NOV28-13 | North Carolina -5.5 | NC State 6, North Carolina 35 (final) | Win | +$4.55 |
| CFB_NOV28-14 | 3-leg parlay A | #9 win, #10 win, #1 win | Win | +$29.70 |
| CFB_NOV28-15 | 3-leg parlay B | #5 loss, #8 win, #6 win | Loss | -$5.00 |
| CFB_NOV28-16 | 6-leg parlay | #5 loss, #8 win, #6 win, #9 win, #10 win, #1 win | Loss | -$2.00 |

9 wins, 6 losses, 0 pushes and 1 open. On $86.15 graded stake, calculated gross is $130.90, including returned winning stakes, and calculated net is +$44.75. Total stake $91.15, of which $5.00 is open. No cash balance inferred.

## November 29, 2026 — final Nov. 28 score-based ticket grades

Reviewed 2026-11-29T17:34:00Z. Source: [Week 13 CBS final reconciliation](CFB_WEEK13_NOV29_CBS_FINAL_RECONCILIATION_20261129.md), blob 1b6d3a187319b5be29a9cd2dc16cbb47b65ddfa6. The 15 previously graded tickets retain their verified score bases. Ticket 7584, CFB_NOV28-04, has printed terms Houston -3.5 at -108, $5.00 stake. Houston won by three, producing a calculated loss.

| Execution ID | Bet | Score or leg basis | Grade | Calculated net |
|---|---|---|---|---:|
| CFB_NOV28-01 | Central Michigan -3 | C. Michigan 17, Ball St. 10 (final) | Win | +$4.35 |
| CFB_NOV28-02 | Kennesaw State -3.5 | Kennesaw St. 35, W. Kentucky 31 (final) | Win | +$4.65 |
| CFB_NOV28-03 | Kansas State–Iowa State under 52.5 | Kansas State 20, Iowa St. 38 (final) | Loss | -$5.00 |
| CFB_NOV28-04 | Houston -3.5 | Baylor 27, Houston 30 (final); winning margin 3 | Loss | -$5.00 |
| CFB_NOV28-05 | Kansas–Oklahoma State under 65.5 | Kansas 47, Oklahoma State 49 (final/2OT) | Loss | -$10.00 |
| CFB_NOV28-06 | Washington +13.5 | Washington 33, Oregon 27 (final/2OT) | Win | +$10.00 |
| CFB_NOV28-07 | Washington–Oregon under 51.5 | Washington 33, Oregon 27 (final/2OT) | Loss | -$5.00 |
| CFB_NOV28-08 | FAU–East Carolina under 58.5 | FAU 42, East Carolina 16 (final) | Win | +$4.45 |
| CFB_NOV28-09 | Louisiana Tech–Georgia Southern under 52.5 | Louisiana Tech 3, Ga. Southern 41 (final) | Win | +$4.70 |
| CFB_NOV28-10 | Michigan–Ohio State over 36.5 | Michigan 0, Ohio State 45 (final) | Win | +$9.10 |
| CFB_NOV28-11 | USC -4.5 | USC 45, UCLA 10 (final) | Win | +$4.40 |
| CFB_NOV28-12 | Penn State -7.5 | Penn State 27, Maryland 26 (final) | Loss | -$4.15 |
| CFB_NOV28-13 | North Carolina -5.5 | NC State 6, North Carolina 35 (final) | Win | +$4.55 |
| CFB_NOV28-14 | 3-leg parlay A | #9 win, #10 win, #1 win | Win | +$29.70 |
| CFB_NOV28-15 | 3-leg parlay B | #5 loss, #8 win, #6 win | Loss | -$5.00 |
| CFB_NOV28-16 | 6-leg parlay | #5 loss, #8 win, #6 win, #9 win, #10 win, #1 win | Loss | -$2.00 |

16 tickets: 9 wins, 7 losses, no pushes or open tickets. $91.15 staked, $130.90 calculated gross and +$39.75 calculated net. Sportsbook settlement, redemption and cash balance remain unverified. Execution evidence only.

## Week 13 Saturday Caesars tickets — user-confirmed settlement

Recorded 2026-11-30T04:48:44.217Z UTC. All 16 tickets CFB_NOV28-01 through CFB_NOV28-16 are USER_CONFIRMED_SETTLED. See [settlement reconciliation](CFB_WEEK13_NOV28_CAESARS_SETTLEMENT_RECONCILIATION.md). Prior score-based totals are retained: 9 wins, 7 losses, $91.15 staked, $130.90 calculated gross, +$39.75 calculated net. Exact sportsbook-paid amounts, redemption and cash movement remain unverified. No duplicate grading or financial posting.


## Week 13 Saturday Caesars tickets — user-confirmed payout

Recorded 2026-11-30T04:51:57.288Z. All 16 tickets CFB_NOV28-01 through CFB_NOV28-16 are USER_CONFIRMED_PAID at the amounts itemized in [the payout reconciliation](CFB_WEEK13_NOV28_CAESARS_PAYOUT_RECONCILIATION.md), using original ticket intake transcriptions and verified grades. Gross paid $130.90 on $91.15 staked, for +$39.75 net. No separate cash or funds posting. Original printed-clock timezone remains unverified.


## December 12, 2026 • Caesars Sportsbook, Harrah’s Columbus

CFB_DEC12_TICKETS_20261216T1610Z • User-confirmed real-money executions. Budget UNASSIGNED. Original photo SHA-256 and ticket suffix only. Printed clocks precede listed starts, timezone unspecified. Printed terms control rounding. Score grades as of December 16 morning, Caesars settlement and redemption unverified.

| Execution ID | Suffix | Issued | Selection or legs | Odds | Stake | Max win | Max payout | Grade | Score gross | Photo SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---|---:|---|
| CFB_DEC12-01 | 8154 | 12:57 | Army +3 | -109 | $10.00 | $9.15 | $19.15 | WIN | $19.15 | f04bb3553d975ce5cf155620c51272d156a29ab0a2eb2c80ea50654340ff168a |
| CFB_DEC12-02 | 2413 | 12:57 | Buffalo +11.5 | -109 | $15.00 | $13.75 | $28.75 | WIN | $28.75 | 90c9ad4d13ce7a84121e76113d8d512dd618475775c91140db96d0a235292958 |
| CFB_DEC12-03 | 6732 | 12:58 | Army ML +136 (W) / Buffalo ML +360 (L) | +985 | $2.00 | $19.70 | $21.70 | LOSS | $0.00 | d2363eab3dd9109748350c7ea287a7874565c19384b6b40a3f0ac5ba3684f42e |
| CFB_DEC12-04 | 9537 | 12:59 | Kennesaw State +6.5 | -102 | $5.00 | $4.90 | $9.90 | WIN | $9.90 | 4ea9a42c99c3ee9792e5eb977126e46cfe12e9db04ab6114211dacbc3065e76d |
| CFB_DEC12-05 | 1828 | 12:59 | Tulsa ML -260 (W) / Fresno State ML -190 (open) | +111 | $5.00 | $5.55 | $10.55 | OPEN | — | e93a2a07c7169f14220de76e4e9fcc22d1f3a27a2f7dcb92c7670529eb4cf576 |
| CFB_DEC12-06 | 2429 | 13:00 | Army +3 -109 (W) / Buffalo +11.5 -109 (W) / Fresno State ML -190 (open) | +461 | $5.00 | $23.05 | $28.05 | OPEN | — | dbcb1b35ef6daf0d4b4fd7f227227a4ceb020cb6d580daaf3268402c847b17d3 |
| CFB_DEC12-07 | 5677 | ~13:02 (blurred) | Navy–Army over 40.5 | -110 | $5.00 | $4.55 | $9.55 | WIN | $9.55 | fc0b32f551981d9e9e057aae048b5b27ced7fce1d55dd6e77b4f4cf04fa52b05 |

Printed fixtures and grade evidence (match by teams and date, preserve neutral-site listing differences)

- Dec 12 14:00 [Navy 24, Army 27](https://d14ordba5neen9.cloudfront.net/news/2026/12/12/football-defeats-navy-in-127th-army-navy-game-27-24). Army covered by 6, total 51 cleared by 10.5.
- Dec 15 16:30 [Kennesaw State 23, Tulsa 29](https://www.cbssports.com/college-football/gametracker/recap/NCAAF_20261215_KENNST%40TULSA/). Kennesaw covered by 0.5 and Tulsa won outright.
- Dec 15 20:00 [North Texas 44, Buffalo 35](https://ubbulls.com/sports/football/stats/2026/north-texas/boxscore/8599). Buffalo covered by 2.5 but lost outright.
- Dec 16 18:30 [Fresno State vs South Alabama](https://gobulldogs.com/news/2026/12/14/football-fresno-state-lands-in-puerto-rico-for-transperfect-san-juan-bowl). On final, grade 05 and 06 together using one ML outcome. Append only the incremental result. Hold voids or adjusted payouts for book evidence.

Seven tickets / $47.00. Four straights 4–0 on $35.00 (+$32.35). Three parlays on $12.00, one loss and two open. Five graded tickets yield $67.35 on $37.00 (+$30.35). $10.00 open, $38.60 combined possible return. Cumulative 77 / $365.50 plus 16 / $91.15 plus 7 / $47.00 = 100 tickets / $503.65 turnover.

### Execution QA

[12:48 CT Hot Sheet](CFB_WEEK15_HOT_SHEET_2026-12-12_1248CT.md) at 029a1c6e retained PASS. S0 Army +1.50 projected winning margin and 51.60 total vs actual +3 and 51. Army +3 -109 improved on displayed -112, ML matched +136. Over 40.5 -110 required three more points than 37.5 +100 at a worse price. [Bowl recheck](CFB_20261212_MANUAL_BOWL_MARKET_PERSONNEL_RECHECK.md) at 6405d453 had no renewed clearance. At identical spreads, Buffalo -109 and Kennesaw -102 improved on -110. Buffalo ML +360 exceeded +350. Tulsa -260 and Fresno -190 cost more than -235 and -178. Comparisons are historical snapshots, no closing-line or executable-price claim. No official recommendation credit. Review missed opportunities separately from recommendation performance. Count repeated legs once per distinct selection for analysis, never as independent bets or additional stakes. Shared Fresno risk is concentrated. No training, calibration, frozen decision or Champion changes.


## DEC12_FRESNO_FINAL_20261217 • 2026-12-17T20:18:19.009Z

Score update only. Supersedes the two OPEN score grades in CFB_DEC12_TICKETS_20261216T1610Z. The original tickets and first five grades stand. [San Juan final and source records](bowls_2026/20261217_trip_A_outcomes.json) dbec64155a82de61f01893dff65946794ed6d94c. South Alabama 7, Fresno State 38, game 401932016, CBS 50052530, NCAA 6679717. Both share the same Fresno moneyline result.

| Ticket | Suffix | Earlier winning legs | Final leg | Score grade | Stake | Score gross | Net |
|---|---|---|---|---|---:|---:|---:|
| CFB_DEC12-05 | 1828 | Tulsa ML | Fresno State ML | WIN | $5.00 | $10.55 | +$5.55 |
| CFB_DEC12-06 | 2429 | Army +3, Buffalo +11.5 | Fresno State ML | WIN | $5.00 | $28.05 | +$23.05 |

Dec 12 batch 6–1, zero ungraded, $47.00 staked, $105.95 gross and +$58.95 by printed payouts. Four singles 4–0 and three parlays 2–1. No new wagers or turnover. Caesars settlement and redemption unconfirmed. No model credit or training.


## December 17, 2026 • Caesars Sportsbook, Harrah’s Columbus • Trip B batch 1

CFB_DEC17_B01 • Real money, allocation UNASSIGNED. More tickets expected. Issued before printed starts, local ticket clocks with no timezone printed. December 18 UConn–FAU 10:10, Cincinnati–Alabama 13:40, Indiana–BYU 19:15. December 19 Iowa–Tennessee 11:10 and Boise State–Texas 14:45. Use printed payouts. No scores, settlement or collection inferred.

| Execution ID | Suffix | Issued | Selection or legs | Odds | Stake | Max win | Max payout | Grade | Score gross | Photo SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---|---:|---|
| CFB_DEC17-01 | 7789 | 19:54 | UConn at Florida Atlantic Under 69.5 | -110 | $10.00 | $9.10 | $19.10 | UNGRADED | — | da7e01a3e3ef47d781bb8c8b73fc7a88e125db4725af4fc2dc14187436d04dc2 |
| CFB_DEC17-02 | 8037 | 19:54 | Cincinnati +16.5 at Alabama | -112 | $10.00 | $8.95 | $18.95 | UNGRADED | — | 0290ead15e8bcbb4ce2cfc4fac895e5b723565089040f08cdd4cbba772027328 |
| CFB_DEC17-03 | 2325 | 19:56 | BYU ML vs Indiana | +101 | $10.00 | $10.10 | $20.10 | UNGRADED | — | 135632a24f32d9d957071c9ddf09f1764a3bbd3c0bcb483268517eefc1dae975 |
| CFB_DEC17-04 | 7069 | 19:56 | Iowa +4 at Tennessee | -110 | $10.00 | $9.10 | $19.10 | UNGRADED | — | 752c0c57a903c97ed7358c8a5fd18a9051f2d338754f0c76e3681824f4c26865 |
| CFB_DEC17-05 | 2051 | 19:57 | Boise State +18.5 at Texas | -113 | $10.00 | $8.85 | $18.85 | UNGRADED | — | baa0a92ba5128671efe32c781d2bd2f46220c4fd74132f4d35ab5fe70341f301 |
| CFB_DEC17-06 | 4713 | 19:57 | Cincinnati at Alabama Over 54.5 | -110 | $10.00 | $9.10 | $19.10 | UNGRADED | — | 644aff08e604e50316fad5916b13037295b3704d3336925ffdc536f962a50398 |
| CFB_DEC17-07 | 6090 | 19:58 | Iowa at Tennessee Over 36.5 | -114 | $10.00 | $8.75 | $18.75 | UNGRADED | — | a053b7b0029b37ca7571476e639b5c572e167624b5505e4be15affd3e3ef8be3 |
| CFB_DEC17-08 | 8992 | 19:59 | Indiana at BYU Over 43.5 | -115 | $10.00 | $8.70 | $18.70 | UNGRADED | — | 4d9347fbca2c4be9645007ba66e1e4c0325a5b88500b46a83035ea4cd008bcc6 |
| CFB_DEC17-09 | 9833 | 20:00 | Cincinnati +16.5 -112 / BYU +1 -107 | +266 | $5.00 | $13.30 | $18.30 | UNGRADED | — | d5f53d3edcd54962d39b9c42727bec4e9ac4497963d8f5c0fad32a7a71a3aa45 |
| CFB_DEC17-10 | 3733 | 20:01 | Iowa +4 -110 / Cincinnati +16.5 -112 / BYU +1 -107 / UConn at Florida Atlantic Under 69.5 -110 | +1235 | $5.00 | $61.75 | $66.75 | UNGRADED | — | f3cefa5e95980734eabf6059173fa17cf4bb45ddecb948ec4c32a211d345cb30 |

Eight singles $80.00 and two parlays $10.00. Maximum gross $237.70 including $90.00 stake, maximum win $147.70. Count stakes once per ticket. BYU ML and BYU +1 are separate markets. Historical Trip B PASS decisions stand. Execution and outcome QA only, no recommendation credit or model use. Through batch 1, 110 tickets and $593.65 turnover. Continue at CFB_DEC17-11 after duplicate checks.


## December 17, 2026 • Caesars Sportsbook, Harrah’s Columbus • Trip B batch 2

CFB_DEC17_B02 • Real money, allocation UNASSIGNED. Three pregame parlays in photo order. Ticket times as printed. More slips expected. Retain batch 1 event times for shared games. Additional starts as printed in 2026 unless indicated below.

| Execution ID | Suffix | Issued | Selection or legs | Odds | Stake | Max win | Max payout | Grade | Score gross | Photo SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---|---:|---|
| CFB_DEC17-11 | 8773 | 20:03 | Cincinnati +16.5 -112 / BYU ML +101 / Oregon State ML -130 / UNLV ML -132 / Nebraska +3 -110 | +2159 | $10.00 | $215.85 | $225.85 | UNGRADED | — | 72f7bf47886b45248ee241ef927c3ecfdcdad196c25a1e3160f5f7a8cd151652 |
| CFB_DEC17-12 | 7878 | 20:09 | Super Parlay with Indiana–BYU SGP (BYU ML and Over 43.5 together +275) / UConn–FAU Under 69.5 -110 / Cincinnati +16.5 -112 / Iowa +4 -110 | +2488 | $2.00 | $49.75 | $51.75 | UNGRADED | — | 10419f128608aac52579cd4dbf2d8dea842e8fdf176d176d43f95cbd16b351b0 |
| CFB_DEC17-13 | 0697 | 20:08 | UConn–FAU Under 69.5 -110 / Georgia Southern ML -420 / UNLV ML -132 / LSU ML -260 / James Madison ML -197 / Nebraska +3 -110 | +1556 | $5.00 | $77.80 | $82.80 | UNGRADED | — | ea0d40fc9922ae125c19468dfcaa1fec23bf8666c53ea8a6bf5ab0e38989a567 |

Dec 22 Toledo at Georgia Southern 16:00, Dec 23 Stanford at Oregon State 18:30, Dec 24 San Diego State at UNLV 18:00, Dec 26 James Madison at Pittsburgh 13:00, Dec 31 Florida at Nebraska 11:10, Jan 2 2027 Iowa State at LSU 18:30.

Printed maxima govern. A void on the Super Parlay can change its terms. No separate stake for the SGP or repeated legs. Batch $17.00, maximum gross $360.40. Trip so far 13 tickets, $107.00 stake, maximum gross $598.10. No settlement or recommendation credit inferred. Execution and outcome QA only. Continue at CFB_DEC17-14.

## DEC17_B_FINALS_01 • December 18, 2026 • First two finals

[Verified results](bowls_2026/20261218_trip_B_first_two_finals.json) blob f84049b74bfaaa3cb5484d341e7b267fb9cc61f0. UConn 42–17 Florida Atlantic (59). Alabama 37–27 Cincinnati (64). Supersedes UNGRADED for the following three singles only. Score grades use ticket terms. Settlement and redemption unconfirmed.

| Ticket | Selection | Grade | Stake | Score gross | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC17-01 | Under 69.5 | WIN | $10.00 | $19.10 | +$9.10 |
| CFB_DEC17-02 | Cincinnati +16.5 | WIN | $10.00 | $18.95 | +$8.95 |
| CFB_DEC17-06 | Over 54.5 | WIN | $10.00 | $19.10 | +$9.10 |

| Open parlay | Winning legs | Remaining |
|---|---|---|
| CFB_DEC17-09 | Cincinnati +16.5 | BYU +1 |
| CFB_DEC17-10 | Cincinnati +16.5, UConn–FAU Under 69.5 | Iowa +4, BYU +1 |
| CFB_DEC17-11 | Cincinnati +16.5 | BYU ML, Oregon State ML, UNLV ML, Nebraska +3 |
| CFB_DEC17-12 | UConn–FAU Under 69.5, Cincinnati +16.5 | BYU ML with Over 43.5 as one SGP, Iowa +4 |
| CFB_DEC17-13 | UConn–FAU Under 69.5 | Georgia Southern ML, UNLV ML, LSU ML, James Madison ML, Nebraska +3 |

Seven winning leg occurrences across five open parlays. No partial returns. Singles 03, 04, 05, 07 and 08 remain open. Graded 3–0 on $30.00, $57.15 gross and +$27.15 net. Ten open for $77.00. Additional slips expected starting at 14. Apply verified finals to any later uploads as applicable. No model or official decision changes.

## DEC17_B_FINALS_02 • December 18 CT games reconciled December 19

[Trip B results](bowls_2026/20261218_trip_B_finals.json) blob 471f8780309c4b9c01641a9c50fb193c2985d7df. Indiana 21, BYU 31. Total 52. BYU ML, BYU +1 and Over 43.5 won. Prior grades stand. Supersedes open status for 03, 08 and 09 and updates the remaining parlay legs. No new stakes, official credit or model changes.

| Ticket | Selection | Grade | Stake | Score gross | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC17-03 | BYU ML | WIN | $10.00 | $20.10 | +$10.10 |
| CFB_DEC17-08 | Indiana–BYU Over 43.5 | WIN | $10.00 | $18.70 | +$8.70 |
| CFB_DEC17-09 | Cincinnati +16.5 and BYU +1 | WIN | $5.00 | $18.30 | +$13.30 |

| Open parlay | Newly won | Remaining |
|---|---|---|
| CFB_DEC17-10 | BYU +1 | Iowa +4 |
| CFB_DEC17-11 | BYU ML | Oregon State ML, UNLV ML, Nebraska +3 |
| CFB_DEC17-12 | BYU ML and Over 43.5 (same-game pair) | Iowa +4 |
| CFB_DEC17-13 | No change | Georgia Southern ML, UNLV ML, LSU ML, James Madison ML, Nebraska +3 |

Three new wins on $25.00 return $57.10 by score (+$32.10). Cumulative 6–0 on $55.00, $114.25 gross, +$59.25 net. Seven open for $52.00 including singles 04, 05, 07. Book settlement and collection unconfirmed. Additional slips can resume at 14.

## DEC17_B_FINALS_03 • December 19 CT • Iowa at Tennessee

[Verified final](bowls_2026/20261219_trip_B_iowa_final.json) blob 1b09b788d998502d1cb976398a40292223e46adb. Iowa 25, Tennessee 24. Iowa +4 covered and 49 points cleared 36.5. Iowa was the final pending leg on 10 and 12. Prior grades stand. Supersedes open status for the four rows below.

| Ticket | Selection | Grade | Stake | Score gross | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC17-04 | Iowa +4 | WIN | $10.00 | $19.10 | +$9.10 |
| CFB_DEC17-07 | Over 36.5 | WIN | $10.00 | $18.75 | +$8.75 |
| CFB_DEC17-10 | Four-leg parlay | WIN | $5.00 | $66.75 | +$61.75 |
| CFB_DEC17-12 | Five-leg Super Parlay | WIN | $2.00 | $51.75 | +$49.75 |

Four wins on $27.00 return $156.35 by score (+$129.35). Trip 10–0 on $82.00, $270.60 gross, +$188.60. $25.00 open across 05 Boise State +18.5 ($10), 11 Oregon State ML / UNLV ML / Nebraska +3 remaining ($10) and 13 Georgia Southern ML / UNLV ML / LSU ML / James Madison ML / Nebraska +3 remaining ($5). Collection and settlement unconfirmed. No recommendation credit or model changes. Continue intake at 14.

## DEC17_B_FINALS_04 • December 20 CT • Boise State at Texas

[Dual-source outcome](CFB_WEEK16_OFFICIAL_OUTCOME_QA_20261220_R1.json) 989b6546390e120399ac074763d6be0e546b41b3. December 19 game 401874297, CBS 50052493, NCAA 6677588. Boise State 18, Texas 44. Supersedes the open grade for ticket 05 only.

| Ticket | Suffix | Selection | Score grade | Stake | Gross | Net |
|---|---|---|---|---:|---:|---:|
| CFB_DEC17-05 | 2051 | Boise State +18.5 at -113 | LOSS by 7.5 ATS | $10.00 | $0.00 | -$10.00 |

Trip B 10–1 on $92.00 graded with $270.60 gross and +$178.60 net by score. Tickets 11 and 13 remain open for $10 and $5. Their remaining legs are unchanged from DEC17_B_FINALS_03. Total staked $107 across 13 tickets. No new placement, settlement or redemption recorded. No recommendation or training credit.

## CFB_CLOSED_CASHED_20261220 • User-confirmed redemption

Recorded 2026-12-20T16:47:23.724Z. The user confirmed “All closed tickets are cashed”. Mark all tickets already closed at this cutoff settled, with all winning proceeds collected. This supersedes earlier collection-pending notes. Losses have zero due. Preserve prior paid amounts, existing grades and original ticket evidence. The confirmation does not apply to later closures.

| Batch | Cashed winners | Closed losses | Closed stake | Gross from printed payouts |
|---|---|---|---:|---:|
| CFB_DEC12 | 01, 02, 04, 05, 06, 07 | 03 | $47.00 | $105.95 |
| CFB_DEC17 | 01, 02, 03, 04, 06, 07, 08, 09, 10, 12 | 05 | $92.00 | $270.60 |

December totals are 16 winners and two losses on $139.00, with $376.55 gross and +$237.55 net using printed terms. The user confirmed collection without stating a separate dollar amount. No closed payout remains outstanding. CFB_DEC17-11 ($10) and CFB_DEC17-13 ($5) remain OPEN. No additional turnover, new wager or model input.

## December 20, 2026 • Caesars Sportsbook, Harrah’s Columbus • Trip C batch 1

CFB_DEC20_C01. Nine user-supplied real-money pregame tickets, allocation UNASSIGNED. Local clocks as printed. All nine OPEN and ungraded. Printed max payouts include stake. Original upload order with the voucher excluded. Ticket images are execution evidence only.

| Execution ID | Suffix | Issued | Selection or legs | Odds | Stake | Max win | Max payout |
|---|---|---|---|---:|---:|---:|---:|
| CFB_DEC20-01 | 6352 | 15:06 | Dec 21 13:40 Western Michigan at Texas State, Western Michigan +13.5 | -107 | $10.00 | $9.35 | $19.35 |
| CFB_DEC20-02 | 4216 | 14:55 | Dec 23 20:10 Liberty at New Mexico, New Mexico +3 | -108 | $20.00 | $18.50 | $38.50 |
| CFB_DEC20-03 | 1816 | 14:55 | Dec 22 12:40 Delaware at Miami (OH), Miami (OH) +2.5 | -102 | $20.00 | $19.60 | $39.60 |
| CFB_DEC20-04 | 3597 | 14:54 | Dec 23 18:40 Stanford at Oregon State, Oregon State ML | -124 | $20.00 | $16.15 | $36.15 |
| CFB_DEC20-05 | 3016 | 14:54 | Dec 22 16:10 Toledo at Georgia Southern, Under 52.5 | -112 | $10.00 | $8.95 | $18.95 |
| CFB_DEC20-06 | 4832 | 14:53 | Dec 22 Arizona State at Washington, Arizona State +9 | -110 | $20.00 | $18.20 | $38.20 |
| CFB_DEC20-07 | 9939 | 14:52 | Dec 24 13:40 Wyoming at Tulane, Wyoming ML | -130 | $20.00 | $15.40 | $35.40 |
| CFB_DEC20-08 | 9515 | 14:52 | Dec 23 16:40 UTSA at Air Force, Under 54.5 | -110 | $20.00 | $18.20 | $38.20 |
| CFB_DEC20-09 | 6564 | 15:00 | 5-leg parlay in printed order: Dec 24 18:10 San Diego State at UNLV, UNLV -2.5 (-110) / UTSA +10 (-110) at Air Force / Oregon State ML (-124) vs Stanford / Wyoming ML (-130) at Tulane / Western Michigan +13.5 (-107) at Texas State | +2153 | $5.00 | $107.65 | $112.65 |

Eight singles cost $140.00. One five-leg parlay costs $5.00. Total $145.00 at risk, $232.00 maximum win, $377.00 maximum gross. Each ticket counts once. Arizona State photo is blurred, with suffix transcribed as 4832. The separate $40.60 voucher is recorded in the money ledger. Next Trip C intake 10.

## December 20, 2026 • Caesars Sportsbook, Harrah’s Columbus • Trip C batch 2

CFB_DEC20_C02. Seven real-money pregame tickets OPEN and ungraded. Upload order. Local clocks as printed. All amounts follow printed terms. Allocation UNASSIGNED. The Nebraska single was placed on this trip for the Dec 31 game. Ticket photos are execution evidence only.

| Execution ID | Suffix | Issued | Selection or legs in printed order | Odds | Stake | Max win | Max payout |
|---|---|---|---|---:|---:|---:|---:|
| CFB_DEC20-10 | 5859 | 14:56 | Dec 23 13:10 Louisiana -3 at Jacksonville State | -109 | $20.00 | $18.35 | $38.35 |
| CFB_DEC20-11 | 4051 | 15:03 | Dec 22 12:40 Miami (OH) +2.5 (-102) vs Delaware / Dec 22 16:10 Toledo–Georgia Southern Under 52.5 (-112) | +275 | $5.00 | $13.75 | $18.75 |
| CFB_DEC20-12 | 3054 | 15:07 | Dec 31 11:10 Nebraska +3 vs Florida | -110 | $30.00 | $27.25 | $57.25 |
| CFB_DEC20-13 | 3540 | 14:56 | Dec 23 16:40 UTSA–Air Force Under 54.5 (-110) / Dec 24 13:40 Wyoming ML (-130) at Tulane | +238 | $10.00 | $23.80 | $33.80 |
| CFB_DEC20-14 | 3521 | 14:59 | Dec 22 19:40 Arizona State +9 (-110) at Washington / Dec 23 16:40 UTSA–Air Force Under 54.5 (-110) / Dec 24 13:40 Wyoming ML (-130) at Tulane | +545 | $10.00 | $54.50 | $64.50 |
| CFB_DEC20-15 | 2633 | 15:03 | Dec 22 19:40 Arizona State +9 (-110) at Washington / Dec 23 16:40 UTSA +10 (-110) at Air Force | +264 | $5.00 | $13.20 | $18.20 |
| CFB_DEC20-16 | 8492 | 15:01 | Dec 23 16:40 UTSA–Air Force Over 54.5 (-110) / Dec 24 13:40 Wyoming ML (-130) at Tulane / Dec 22 19:40 Arizona State +9 (-110) at Washington / Dec 22 16:10 Toledo–Georgia Southern Under 52.5 (-112) / Dec 22 12:40 Miami (OH) +2.5 (-102) vs Delaware | +2317 | $5.00 | $115.85 | $120.85 |

Two singles $50 and five parlays $35, total $85.00. Ticket 16 takes Over 54.5 in UTSA–Air Force. Tickets 08, 13 and 14 take Under 54.5 in that game. Their printed payouts cannot all be collected. Trip C now carries $230 on 16 open tickets. Trip B tickets 11 and 13 carry $15 with three and five remaining legs respectively. Next Trip C intake 17.

## December 22, 2026 CT • Trip B and C score reconciliation

Verified ESPN final scoreboards for [December 21](https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=20261221) and [December 22](https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=20261222). Game 401874408 Texas State 65–17 Western Michigan. Game 401874409 Miami (OH) 28–9 Delaware. Game 401874410 Georgia Southern 21–13 Toledo, 34 total. Game 401874407 App State 45–10 Middle Tennessee had no open ticket. Arizona State–Washington (401874411) was in progress.

| Ticket | Printed selection | Grade by score | Stake | Gross | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC20-01 | Western Michigan +13.5 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC20-09 | Five-leg parlay, Western Michigan +13.5 lost | LOSS | $5.00 | $0.00 | −$5.00 |
| CFB_DEC20-03 | Miami (OH) +2.5 | WIN | $20.00 | $39.60 | +$19.60 |
| CFB_DEC20-05 | Toledo–Georgia Southern Under 52.5 | WIN | $10.00 | $18.95 | +$8.95 |
| CFB_DEC20-11 | Miami (OH) +2.5 and Toledo–Georgia Southern Under 52.5 | WIN | $5.00 | $18.75 | +$13.75 |

CFB_DEC17-13 won its Georgia Southern ML leg. UNLV ML, LSU ML, James Madison ML and Nebraska +3 remain. CFB_DEC20-16 won Miami (OH) +2.5 and the Cure Bowl under. Arizona State +9, UTSA–Air Force Over 54.5 and Wyoming ML remain. No additional stake or partial payout for those legs.

Five closed by score, 3–2 on $50.00, $77.30 printed gross and +$27.30 net. Trip B has two open ($15). Trip C has eleven open ($180). Book settlement and collection unconfirmed for the new winners. Ticket evidence is execution-only.

## December 22 CT • Independence Bowl final

[ESPN scoreboard](https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=20261222) event 401874411, STATUS_FINAL. Washington 41, Arizona State 23. Arizona State +9 missed by nine.

| Ticket | Selection lost | Stake | Gross | Net |
|---|---|---:|---:|---:|
| CFB_DEC20-06 | Arizona State +9 single | $20.00 | $0.00 | −$20.00 |
| CFB_DEC20-14 | Arizona State +9, three-leg parlay | $10.00 | $0.00 | −$10.00 |
| CFB_DEC20-15 | Arizona State +9, two-leg parlay | $5.00 | $0.00 | −$5.00 |
| CFB_DEC20-16 | Arizona State +9, five-leg parlay | $5.00 | $0.00 | −$5.00 |

Four tickets closed as losses by score. Trip C through December 22: 3 wins and 6 losses, $90.00 graded, $77.30 gross, −$12.70 net. Seven Trip C tickets (02, 04, 07, 08, 10, 12, 13) remain open for $140.00. Two Trip B tickets (11, 13) remain open for $15.00. Next Trip C intake 17.

## December 23 CT • New Orleans Bowl final

[ESPN scoreboard](https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=20261223) event 401874412, STATUS_FINAL. Louisiana 31, Jacksonville State 25. CFB_DEC20-10 (5859), Louisiana −3 at −109: WIN by three against the spread. $20.00 stake, $38.35 printed gross, +$18.35 net. Collection and book settlement unconfirmed.

Trip C now 4–6 on $110.00 graded, $115.65 gross, +$5.65 net. Trip C 02, 04, 07, 08, 12 and 13 remain open for $120.00. Trip B 11 and 13 remain open for $15.00. Eight outstanding, $135.00 at cost. Next Trip C intake 17.

## December 23 CT • Trip C winning tickets cashed

User confirmed all outstanding winning tickets cashed through the New Orleans Bowl. Printed gross by ticket: CFB_DEC20-03 $39.60, CFB_DEC20-05 $18.95, CFB_DEC20-11 $18.75, CFB_DEC20-10 $38.35. Total $115.65 collected on four tickets. No graded winner awaits collection at this cutoff. Eight open tickets carry $135.00 at cost.

## December 23 CT • Armed Forces Bowl final

[ESPN scoreboard](https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=20261223) event 401874413, STATUS_FINAL. Air Force 31, UTSA 7, total 38. CFB_DEC20-08 (9515), Under 54.5 at −110: WIN. $20.00 stake, $38.20 printed gross, +$18.20 net. Collection unconfirmed.

CFB_DEC20-13 (3540) won its Under 54.5 leg. Wyoming ML at Tulane remains on the $10.00 two-leg parlay ($33.80 printed gross if it wins). No partial return. Previously closed parlays retain their grades. Trip C now 5–6 on $130.00 graded, $153.85 gross and +$23.85 net. Five Trip C tickets (02, 04, 07, 12, 13) carry $100.00 and two Trip B tickets (11, 13) carry $15.00. Next Trip C intake 17.

## December 23 CT • Poinsettia and Frisco Bowl finals

[ESPN final scoreboard](https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=20261223). Stanford 50, Oregon State 35 (401915245). New Mexico 34, Liberty 20 (401874414).

| Ticket | Selection | Grade | Stake | Printed gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC20-04 | Oregon State ML | LOSS | $20.00 | $0.00 | −$20.00 |
| CFB_DEC17-11 | Five-leg parlay with Oregon State ML | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC20-02 | New Mexico +3 | WIN | $20.00 | $38.50 | +$18.50 |

Three tickets closed by score, $50.00 graded, $38.50 gross, −$11.50 net. Trip C now 6–7, $170.00 graded, $192.35 gross, +$22.35 net. Trip C 07, 12 and 13 carry $60.00. Trip B 13 carries $5.00. Four open tickets, $65.00 at cost. Next Trip C intake 17.

## December 24 CT • Wyoming–Tulane final

[ESPN scoreboard](https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=20261224) event 401874415, FINAL. Wyoming 34, Tulane 26. CFB_DEC20-07 Wyoming ML won: $20.00 stake, $35.40 gross, +$15.40. CFB_DEC20-13 won both UTSA–Air Force Under 54.5 and Wyoming ML: $10.00 stake, $33.80 gross, +$23.80. Two wins, $69.20 gross and +$39.20 net. Trip C 8–7, $200.00 graded, $261.55 gross, +$61.55 net. CFB_DEC20-12 Nebraska +3 ($30) and CFB_DEC17-13 ($5 parlay with UNLV ML, LSU ML, James Madison ML and Nebraska +3 remaining) are open. Next Trip C intake 17.

## December 24 CT • Trip C winning tickets cashed after the Wyoming final

The user confirmed all winning tickets cashed. The four Trip C winners awaiting collection were CFB_DEC20-08 (UTSA–Air Force Under 54.5, $38.20), CFB_DEC20-02 (New Mexico +3, $38.50), CFB_DEC20-07 (Wyoming moneyline, $35.40) and CFB_DEC20-13 (Under 54.5 / Wyoming moneyline parlay, $33.80). Their printed returns total $145.90. Together with the $115.65 collected December 23, all eight settled Trip C winners have now paid $261.55. Outstanding winning returns: $0.00. Open stakes: $30.00 on CFB_DEC20-12 and $5.00 on CFB_DEC17-13.

## December 26, 2026 • Caesars Sportsbook, Harrah’s Columbus • Trip D batch 1

CFB_DEC26_D01. Ten real-money tickets from the user’s original photos in upload order. OPEN at intake, ungraded, allocation UNASSIGNED. All issued before the listed games. Times are local as printed, with no timezone on the slips. Ticket 07 appears to read 09:58 but the final minute digit is unclear. Printed payouts include the stake. Only the last four digits of each ticket appear below.

| Execution ID | Suffix | Issued | Selection or legs in printed order | Odds | Stake | Max win | Max payout | Photo SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---|
| CFB_DEC26-01 | 9349 | 09:54 | Northwestern -1.5 vs Virginia | -102 | $20.00 | $19.60 | $39.60 | 6535e849898f8ab69481ad530936436a9b2a042514223cae14147a57f7f8b888 |
| CFB_DEC26-02 | 8100 | 09:54 | Illinois +7.5 at North Carolina | -112 | $20.00 | $17.85 | $37.85 | ef5baf1f5ca2281f073ca65c15654ba1e17bfe2a74369caf2f76c7719feb4d20 |
| CFB_DEC26-03 | 5015 | 09:55 | Minnesota–UCF Over 41.5 | -110 | $20.00 | $18.20 | $38.20 | 28a544797a15c14c8c366cb12179aea652a03c39a40617f74fe05b0f50ba1619 |
| CFB_DEC26-04 | 2402 | 09:55 | UCF -3.5 vs Minnesota | -112 | $20.00 | $17.85 | $37.85 | 2932f754227c7fb315c59e7781f6f9adb7c57a771a5806a70df957db411319eb |
| CFB_DEC26-05 | 1300 | 09:56 | UCF -3.5 (-112) / Marshall ML (-193) / Pittsburgh ML (+260) / North Carolina -7.5 (-108) / Northwestern -1.5 (-102) | +3846 | $5.00 | $192.30 | $197.30 | 9ac6960195681e7930db7d409036f0661d7015925fd9c14d50b561347d6772c1 |
| CFB_DEC26-06 | 5075 | 09:58 | James Madison–Pittsburgh Over 49.5 | -108 | $20.00 | $18.50 | $38.50 | c26440b8a9cd4f0f7551b4c88d13a75d3e25999f80208a363e8acb3c1f6b251b |
| CFB_DEC26-07 | 4831 | 09:5? | Marshall–Central Michigan Over 43.5 | -117 | $20.00 | $17.10 | $37.10 | 9f3ae6bb92ca5023b871ce48a62c6d9d5ea2c41045b0761967334067e811082d |
| CFB_DEC26-08 | 4435 | 09:59 | Illinois +7.5 (-112) / Minnesota–UCF Over 41.5 (-110) | +262 | $10.00 | $26.15 | $36.15 | f8484ae278a6188a2807046851fce478da41f1c1177831d0ebc3e7caf6b17ff7 |
| CFB_DEC26-09 | 9241 | 10:01 | Super Parlay, 4 legs. Minnesota–UCF same-game pair (+240) [UCF -3.5 and Over 41.5] / Illinois +7.5 (-112) / Northwestern -1.5 (-102) | +1175 | $10.00 | $117.45 | $127.45 | a01d9bb93d59ac2744d6ead1664697e6c2889aa63405cc00fcc7fa3e5166548a |
| CFB_DEC26-10 | 3355 | 10:04 | Jan 1 11:00 Iowa +10 (-114) at Notre Dame / Dec 28 13:10 Army +2 (-107) at Virginia Tech / Dec 29 20:10 Houston–Oregon Under 57.5 (-109) / Dec 31 14:55 USC–Ole Miss Under 62.5 (-115) / Jan 1 15:15 BYU +17 (-110) at Georgia / Jan 2 11:10 Wisconsin ML (+130) vs Oklahoma | +5616 | $5.00 | $280.80 | $285.80 | a47c8799fbd6b9db6ac84c2170fd24d049ea001e37507f031b28ce5e4e08d18e |

Tickets 01–09 cover Dec 26. The printed event times are Virginia–Northwestern 11:10, James Madison–Pittsburgh 13:10, Illinois–North Carolina 14:40, Marshall–Central Michigan 16:40 and Minnesota–UCF 18:40. Ticket 10 spans Dec 28, 2026 through Jan 2, 2027. Its six legs belong to a single $5.00 Trip D purchase. For ticket 09, +240 is the combined price of the same-game pair. Individual prices for those legs were not printed. Preserve the book’s repricing if a leg is voided.

Six singles ($120.00) and four parlays ($30.00) total $150.00 across 23 selections in 11 games. Tickets 02, 08 and 09 take Illinois +7.5 opposite North Carolina -7.5 on 05. With normal grading and no voids, the batch can return at most $678.50 gross if Illinois covers or $674.35 if North Carolina covers. Ticket 05 also takes Pittsburgh ML opposite the James Madison ML leg of CFB_DEC17-13. Five tickets (03, 04, 05, 08, 09) share Minnesota–UCF, with $65.00 in stakes counted once per ticket.

[Morning Monitor review](CFB_MARKET_MONITOR_20261226T130000Z_SLOT_REVIEW.md), [Trip D research](bowls_2026/CARD_D_20261226T145026Z.json) and [fixture assignments](bowls_2026/CARD_SCOPES_20261224_SATURDAY_D.json) provide pre-event context. The five Saturday PASS decisions and the 09:00 CT visit cutoff stand. No recommendation credit or retroactive decision change. Photos are execution evidence only. No grades, settlement, collection, closing-line comparison or model inputs inferred. Next Trip D intake 11.

## December 26, 2026 CT • Pinstripe Bowl final and Hawaiʻi Bowl leg

CFB_DEC26_D_FINALS_01. [CBS postseason scoreboard](https://www.cbssports.com/college-football/scoreboard/FBS/2026/postseason/16/) checked at 14:38 CT. [Northwestern 20, Virginia 14](https://www.cbssports.com/college-football/gametracker/live/NCAAF_20261226_UVA@NWEST/) final (401874417). Northwestern won by six, covering the accepted -1.5 by 4.5. The [Dec 24 official box score](https://unlvrebels.com/sports/football/stats/2026/san-diego-state/boxscore/18244) confirms UNLV 47, San Diego State 25 (401874416). The earlier Trip B leg had still been listed as pending.

| Ticket | Grade by score | Remaining selections or return |
|---|---|---|
| CFB_DEC26-01 (9349) | WIN, Northwestern -1.5 at -102 | $20.00 staked, $39.60 printed return, +$19.60 net. Collection unconfirmed. |
| CFB_DEC26-05 (1300) | Leg 5 won, Northwestern -1.5. OPEN, 1 of 5 won. | UCF -3.5, Marshall ML, Pittsburgh ML and North Carolina -7.5 |
| CFB_DEC26-09 (9241) | Leg 4 won, Northwestern -1.5. OPEN, 1 of 4 won. | UCF -3.5 and Minnesota–UCF Over 41.5 as the same-game pair, plus Illinois +7.5 |
| CFB_DEC17-13 (0697) | Leg 3 won, UNLV ML. OPEN, 3 of 6 won including UConn–FAU Under 69.5 and Georgia Southern ML. | James Madison ML, Nebraska +3 and LSU ML |

James Madison–Pittsburgh was in progress. No other pending selection had a verified final. Previously eliminated tickets stay closed. No partial parlay return. Trip D is 1–0 on $20.00 graded, with tickets 02–10 open for $130.00. Together with CFB_DEC17-13 ($5.00) and CFB_DEC20-12 ($30.00), eleven tickets remain open for $165.00. Next Trip D intake 11.

## December 26, 2026 CT • Fenway and Duke’s Mayo Bowl finals

CFB_DEC26_D_FINALS_02. [CBS bowl scoreboard](https://www.cbssports.com/college-football/scoreboard/BOWLS/2026/postseason/bowls/) checked at 19:02–19:03 CT. James Madison 31, Pittsburgh 17 (401874418), 48 total. [Illinois 35, North Carolina 14](https://www.cbssports.com/college-football/gametracker/boxscore/NCAAF_20261226_ILL@UNC/) (401874419). Both final. Graded at the printed terms.

| Ticket | Selection | Grade by score | Stake | Gross | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC26-06 (5075) | James Madison–Pittsburgh Over 49.5 at -108 | LOSS | $20.00 | $0.00 | −$20.00 |
| CFB_DEC26-05 (1300) | Five-leg parlay +3846. Pittsburgh ML lost and North Carolina -7.5 also missed. One ticket loss. | LOSS | $5.00 | $0.00 | −$5.00 |
| CFB_DEC26-02 (8100) | Illinois +7.5 at -112 | WIN | $20.00 | $37.85 | +$17.85 |

CFB_DEC17-13 (0697) won leg 5, James Madison ML. Four of six won. Nebraska +3 and LSU ML remain. CFB_DEC26-08 (4435) won Illinois +7.5, leaving Minnesota–UCF Over 41.5. CFB_DEC26-09 (9241) won Illinois +7.5 alongside Northwestern -1.5, leaving the same-game pair of UCF -3.5 and Over 41.5. No partial returns. The prior Northwestern single stays posted once.

Marshall–Central Michigan had reached 24–24 in the third quarter. Ticket 07 Over 43.5 remains open pending a final. Minnesota–UCF was also in progress. Three new grades, 1–2 on $45.00, $37.85 gross and −$7.15 net. Trip D through these finals is 2–2 on $65.00, $77.45 gross and +$12.45 net. Trip D tickets 03, 04, 07, 08, 09 and 10 carry $85.00. Including CFB_DEC17-13 ($5.00) and CFB_DEC20-12 ($30.00), eight tickets carry $120.00. Collection unconfirmed. Next Trip D intake 11.

## December 26, 2026 CT • 68 Ventures and Cactus Bowl finals

CFB_DEC26_D_FINALS_03. Checked through 21:49:03 CT. [CBS](https://www.cbssports.com/college-football/scoreboard/BOWLS/2026/postseason/bowls/) and the [Mid-American Conference](https://getsomemaction.com/news/2026/12/27/football-central-michigan-falls-in-68-ventures-bowl-to-marshall.aspx) confirm Marshall 41, Central Michigan 24 (401874420). The total of 65 cleared 43.5 by 21.5. The [ESPN scoreboard](https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=20261226&groups=80) confirms all five games final, including [UCF 24, Minnesota 3](https://www.espn.com/college-football/game/_/gameId/401874422/minnesota-ucf) (401874422). The 27 combined points missed 41.5. UCF covered −3.5. The two Minnesota–UCF selections on 09 are a same-game pair. Grade the entire ticket once.

| Ticket | Printed selection | Grade by score | Stake | Gross | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC26-07 (4831) | Marshall–Central Michigan Over 43.5 at -117 | WIN | $20.00 | $37.10 | +$17.10 |
| CFB_DEC26-03 (5015) | Minnesota–UCF Over 41.5 at -110 | LOSS | $20.00 | $0.00 | −$20.00 |
| CFB_DEC26-04 (2402) | UCF −3.5 at -112 | WIN | $20.00 | $37.85 | +$17.85 |
| CFB_DEC26-08 (4435) | Illinois +7.5 and Minnesota–UCF Over 41.5 at +262 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC26-09 (9241) | UCF −3.5 and Minnesota–UCF Over 41.5, Illinois +7.5, Northwestern −1.5 at +1175 | LOSS | $10.00 | $0.00 | −$10.00 |

Marshall ML won on the already eliminated ticket 05. Its UCF −3.5 leg won. Pittsburgh ML and North Carolina −7.5 had already lost. No second debit. The three earlier game finals and all prior credits stand. 5 new grades, 2–3 on $80.00, $74.95 gross, −$5.05 net. Trip D is 4–5 on $145.00 graded, $152.40 gross and +$7.40 net.

3 open tickets carry $40.00 across trips B, C and D. CFB_DEC17-13 (0697, $5.00) has four of six legs won with Nebraska +3 and LSU ML remaining. CFB_DEC20-12 (3054, $30.00) is Nebraska +3. CFB_DEC26-10 (3355, $5.00) has all six legs ahead, starting December 28 with Army +2. No parlay leg pays separately. Collection remains unconfirmed. Next Trip D intake 11.

## December 28, 2026 • Caesars Sportsbook, Harrah’s Columbus • Trip E and quarterfinals, batch 1

CFB_DEC28_EQ01. Ten real-money tickets in photo order. OPEN and ungraded at intake, allocation UNASSIGNED. Each was issued before its printed event time. All times are local as printed. The slips omit the time zone. The last minute digit on 04 is blurred and appears to be 3. Each suffix was checked against the barcode. The older Army +3 ticket CFB_DEC12-01 also ends in 8154. It is a different purchase from 09.

| Execution ID | Suffix | Issued | Selection or legs in printed order | Odds | Stake | Max win | Max payout | Photo SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---|
| CFB_DEC28-01 | 5060 | 12:02 | Miami (FL) -1 at Utah | -107 | $17.70 | $16.55 | $34.25 | 07cf9bc826c2d8d63fa555ec3ade4d79fe48c690acec26bcfd0a5a6ec0ee212c |
| CFB_DEC28-02 | 1681 | 11:52 | Virginia Tech +6.5 vs Army | -114 | $20.00 | $17.55 | $37.55 | b1209914dfcd779b8754abf706e79b683d526a25f35bbfb1302aea915bc01027 |
| CFB_DEC28-03 | 7351 | 11:52 | Duke +10.5 at Arizona | -108 | $10.00 | $9.25 | $19.25 | 5de5d397cb772ebc93b2d2c50a783b06953681bf370ce841011fb993731ecaaa |
| CFB_DEC28-04 | 9011 | 11:53? | East Carolina +14 at South Carolina | -107 | $10.00 | $9.35 | $19.35 | 1d4aa6ca22ec6efe3f90d55046ec1fb2f1d320d603a5691b8c2a41fea5f432cd |
| CFB_DEC28-05 | 9734 | 11:54 | Oklahoma State +2.5 at Clemson | -106 | $5.00 | $4.70 | $9.70 | 0bbaa9e37b1e3cfd4c4a37668e176e69ba0043956a8cee193515dfece4ae71dc |
| CFB_DEC28-06 | 7862 | 11:54 | Houston–Oregon Under 60.5 | -110 | $20.00 | $18.20 | $38.20 | 59e119d9775273817ffb135d230dd1dc27d93c79422b4c6dd07ddcd3939a1be2 |
| CFB_DEC28-07 | 0080 | 11:56 | Louisville +9.5 at Auburn | -110 | $10.00 | $9.10 | $19.10 | 663816f6b75123706b0cefe8434b1c9fe15310eb9a69e20d1633b0f217e72225 |
| CFB_DEC28-08 | 2291 | 11:57 | Penn State +4.5 at Kentucky | -113 | $30.00 | $26.55 | $56.55 | 1b487e76885ef8a1973b68a4601a5b8c27ec7fd13854a22305b562f731617b12 |
| CFB_DEC28-09 | 8154 | 11:57 | Houston +3.5 at Oregon | -114 | $10.00 | $8.75 | $18.75 | 2d48ab555eb7af8e4209652d6579eb3566a0ae788edf7a757bac9da30f1344e1 |
| CFB_DEC28-10 | 4891 | 11:58 | Houston–Oregon Under 60.5 (-110) / Penn State +4.5 at Kentucky (-113) | +260 | $10.00 | $26.00 | $36.00 | 3e32cab0c9fac5441f8c7fd0d9028d784841b4edf5a352dd55d4b6f045efdc3e |

Printed event times by ticket, with both legs of 10 linked to their games.

- Dec 28 · 13:10 Army–Virginia Tech (02), 16:10 Duke–Arizona (03).
- Dec 29 · 13:10 East Carolina–South Carolina (04), 16:40 Oklahoma State–Clemson (05), 20:10 Houston–Oregon (06, 09, 10 leg 1).
- Dec 30 · 10:40 Louisville–Auburn (07), 14:10 Penn State–Kentucky (08, 10 leg 2), 18:45 Miami (FL)–Utah (01).

Nine singles cost $132.70 with $252.70 maximum gross. One two-leg parlay costs $10.00 with $36.00 maximum gross. Total $142.70 across 11 selections in eight games. All ten can win together for $288.70 gross including stakes, or $146.00 net. Use the printed amounts. Trip E covers 02–10 ($125.00). Quarterfinal Q covers 01 ($17.70). Keep Miami -1 and East Carolina +14 eligible for a push. Count 10 once with no payment for individual legs.

Houston–Oregon appears on $40.00 of new tickets, including $30.00 on Under 60.5. CFB_DEC26-10 separately holds Under 57.5 and Army +2. Preserve both lines, including Virginia Tech +6.5 on 02. Penn State +4.5 appears on $40.00 of new tickets. The same $10.00 parlay is in both game totals. Three earlier open tickets carry $40.00, bringing open exposure to $182.70 on 13 tickets. Next December 28 intake 11.

[Monitor review](CFB_MARKET_MONITOR_20261228T130000Z_SLOT_REVIEW_3.md), [Trip E](bowls_2026/CARD_E_20261228T173555Z.json), [quarterfinals](bowls_2026/CARD_Q_20261228T173555Z.json) and [combined visit](bowls_2026/VISIT_EQ_TOP10_20261228T173555Z.json) are pre-event context. Preserve seven E passes and the separate Q research scope. Execution evidence only. No retroactive authorization, recommendation credit, model input, settlement or cash collection.

## December 28, 2026 • Caesars Sportsbook, Harrah’s Columbus • Trip E, batch 2

CFB_DEC28_EQ02. Four additional real-money parlays in photo order. OPEN and ungraded, allocation UNASSIGNED. All issued before their earliest printed event. Times local as printed, time zone omitted. Each ticket has one stake. The printed dollar amounts govern even when the displayed odds are rounded.

| Execution ID | Suffix | Issued | Selection or legs in printed order | Odds | Stake | Max win | Max payout | Photo SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---|
| CFB_DEC28-11 | 5944 | 11:59 | Penn State +4.5 at Kentucky (-113) / Virginia Tech +6.5 vs Army (-114) | +254 | $10.00 | $25.40 | $35.40 | fa7363986523ab2244854e33c8eb3a2723a9a90cbcfba20f6bbe98809459de2b |
| CFB_DEC28-12 | 6065 | 11:59 | Virginia Tech +6.5 vs Army (-114) / Houston–Oregon Under 60.5 (-110) | +259 | $10.00 | $25.85 | $35.85 | 44274dcbacabb9c82a1d95efac595bd6b87df0f5e8b622b94ed800cca16b78db |
| CFB_DEC28-13 | 5315 | 11:59 | Houston–Oregon Under 60.5 (-110) / Virginia Tech +6.5 vs Army (-114) / Penn State +4.5 at Kentucky (-113) | +576 | $10.00 | $57.55 | $67.55 | 0c23ad3e29131e0a0e89cad1705cff9fa55d0d01ce6f3b56975b62caaecb07f6 |
| CFB_DEC28-14 | 3728 | 12:01 | East Carolina +14 at South Carolina (-107) / Duke +12 at Arizona (-109) / Houston +3.5 at Oregon (-114) / Oklahoma State +2.5 at Clemson (-106) | +1253 | $5.00 | $62.65 | $67.65 | 6b4454e9dac63ff2e0ce82df765186f9ccc36e35d9e3cfc9801e9ff9fd65f6dd |

Printed events in 2026, by leg in ticket order.

- 11 · Dec 30 14:10 Penn State–Kentucky / Dec 28 13:10 Army–Virginia Tech.
- 12 · Dec 28 13:10 Army–Virginia Tech / Dec 29 20:10 Houston–Oregon.
- 13 · Dec 29 20:10 Houston–Oregon / Dec 28 13:10 Army–Virginia Tech / Dec 30 14:10 Penn State–Kentucky.
- 14 · Dec 29 13:10 East Carolina–South Carolina / Dec 28 16:10 Duke–Arizona / Dec 29 20:10 Houston–Oregon / Dec 29 16:40 Oklahoma State–Clemson.

Duke +12 on 14 differs from +10.5 on 03. Retain the possibility of a push on Duke +12 or East Carolina +14 and use the book’s adjusted parlay return when established. Tickets 10, 11 and 12 are the three pairs within 13. A miss on Penn State +4.5 (08, 10, 11, 13, $60.00), Virginia Tech +6.5 (02, 11, 12, 13, $50.00) or Houston–Oregon Under 60.5 (06, 10, 12, 13, $50.00) would lose the single and three parlays. The Houston spread on 09 and 14 adds $15.00 for $65.00 across six December 28 tickets involving Houston–Oregon. These exposures overlap. Keep CFB_DEC26-10 separate.

The four new tickets add $35.00, with $171.45 printed maximum win and $206.45 maximum gross. Combined December 28 visit totals are nine singles and five parlays, 22 selections across eight games. All 14 can win together for $495.15 gross including $177.70 staked, or $317.45 net. Trip E carries $160.00 and quarterfinal Q $17.70. With the three earlier tickets, 17 open tickets carry $217.70. Next December 28 intake 15.

[Pre-event Trip E research](bowls_2026/CARD_E_20261228T173555Z.json) and [Monitor review](CFB_MARKET_MONITOR_20261228T130000Z_SLOT_REVIEW_3.md) remain unchanged. The seven PASS decisions stand. Execution evidence only. No result, collection, model input or retroactive recommendation inferred.

## December 28, 2026 CT • Military Bowl final • Trip E

CFB_DEC28_E_FINALS_01. [CBS final](https://www.cbssports.com/college-football/gametracker/NCAAF_20261228_ARMY@VATECH/) and [second report](https://www.gobblercountry.com/virginia-tech-football/33049/virginia-tech-hokie-football-gets-run-over-by-army-34-18) agree on Army 34, Virginia Tech 18. Neutral game 401874423, CBS 50052496. Virginia Tech +6.5 missed by 9.5 points. Grade each ticket once against its printed number.

| Execution | Graded selection | Ticket result | Stake | Score return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC28-02 | Virginia Tech +6.5, straight | LOSS | $20.00 | $0.00 | −$20.00 |
| CFB_DEC28-11 | Virginia Tech +6.5, leg 2 of 2 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC28-12 | Virginia Tech +6.5, leg 1 of 2 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC28-13 | Virginia Tech +6.5, leg 2 of 3 | LOSS | $10.00 | $0.00 | −$10.00 |

Four tickets close for −$50.00. Later Houston and Penn State results have no further financial effect on 11–13. CFB_DEC26-10 remains OPEN at $5.00. Army +2 won the second printed leg, the first leg completed. The remaining five are Houston–Oregon Under 57.5, USC–Ole Miss Under 62.5, Iowa +10, BYU +17 and Wisconsin ML. No partial payout.

[The scoreboard](https://www.cbssports.com/college-football/scoreboard/FBS/2026/postseason/bowls/) showed Duke–Arizona in progress. Preserve Duke +10.5 on 03 and +12 on 14 separately. No other open game was final. December 28 tickets 01, 03–10 and 14 carry $127.70, including $110.00 on E and $17.70 on Q. With CFB_DEC17-13, CFB_DEC20-12 and CFB_DEC26-10, 13 open tickets carry $167.70. Next December 28 intake 15. Score grades only. No collection confirmation or change to the pregame record.

## December 29, 2026 CT • Holiday and Birmingham Bowl finals • Trip E

CFB_DEC29_E_FINALS_02. Score review at 2026-12-29T23:20:43Z. Each final is recorded once against the printed ticket terms.

- December 28 Holiday Bowl, game 401915453, CBS 50052527. [Arizona](https://arizonawildcats.com/sports/football/stats/2026/duke/boxscore/32319) and [CBS](https://www.cbssports.com/college-football/gametracker/recap/NCAAF_20261228_DUKE@ARIZ/) confirm Arizona 24, Duke 14. Duke lost by 10. The straight covered by 0.5 and the parlay leg by 2.
- December 29 Birmingham Bowl, game 401874424, CBS 50052524. [East Carolina](https://ecupirates.com/game-center/14585) and [CBS](https://www.cbssports.com/college-football/gametracker/boxscore/NCAAF_20261229_ECU@SC/) confirm South Carolina 35, East Carolina 27. East Carolina lost by 8 and covered both +14 selections by 6.

| Execution | Selection | Grade | Stake | Gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC28-03 (7351) | Duke +10.5 | WIN | $10.00 | $19.25 | +$9.25 |
| CFB_DEC28-04 (9011) | East Carolina +14 | WIN | $10.00 | $19.35 | +$9.35 |

CFB_DEC28-14 (3728) stays OPEN. East Carolina +14 (leg 1) and Duke +12 (leg 2) both won. Houston +3.5 (leg 3) and Oklahoma State +2.5 (leg 4) remain. Carry the single $5.00 stake once. No partial payment. The printed $67.65 gross requires both remaining legs to win.

The two singles return $38.60 on $20.00 for +$18.60. Trip E is 2–4 on six closed tickets at $70.00, $38.60 gross and −$31.40 net, including the four Military Bowl losses already recorded. Trip E 05–10 and 14 carry $90.00. Quarterfinal 01 carries $17.70. With CFB_DEC17-13, CFB_DEC20-12 and CFB_DEC26-10 at $40.00, 11 tickets remain open at $147.70.

The [scoreboard](https://www.cbssports.com/college-football/scoreboard/) showed Oklahoma State–Clemson in progress and Houston–Oregon upcoming. Preserve Houston–Oregon Under 57.5 on CFB_DEC26-10 separately from Under 60.5 on CFB_DEC28-06 and 10. Tickets 11–13 remain closed. Next December 28 intake 15. Score grades only. Collection and sportsbook settlement unconfirmed. No change to forecasts or pregame decisions.

## December 29, 2026 CT • Trip D collection confirmed

CFB_DEC29_D_CASHED_01. The user confirmed cashing all December 26 winners. The four previously graded winning tickets are now CASHED. The dollar amounts below are their recorded printed returns. The exact redemption time was not reported.

| Execution | Ticket ending | Selection | Return |
|---|---|---|---:|
| CFB_DEC26-01 | 9349 | Northwestern -1.5 | $39.60 |
| CFB_DEC26-02 | 8100 | Illinois +7.5 | $37.85 |
| CFB_DEC26-04 | 2402 | UCF -3.5 | $37.85 |
| CFB_DEC26-07 | 4831 | Marshall–Central Michigan Over 43.5 | $37.10 |

Total collected $152.40. No December 26 winning ticket remains uncollected. CFB_DEC26-10 (3355) is still OPEN at $5.00 with five legs pending. No early cash-out was reported. December 28 tickets 03 (Duke, $19.25) and 04 (East Carolina, $19.35) still await collection confirmation. All prior grades stand. Eleven open tickets carry $147.70.


## December 29, 2026 CT • Pop-Tarts and Alamo Bowl finals • Trip E

CFB_DEC29_E_FINALS_03. Scores checked by 2026-12-30T05:41:30Z against the printed selections.

- Pop-Tarts Bowl, game 401874425, CBS 50052497. [Clemson](https://clemsontigers.com/news/2026/12/29/hauser-breaks-ncaa-record-as-clemson-falls-to-oklahoma-state-44-21) and [CBS](https://www.cbssports.com/college-football/gametracker/boxscore/NCAAF_20261229_OKLAST@CLEM/) confirm Oklahoma State 44, Clemson 21. Oklahoma State +2.5 covered by 25.5.
- Alamo Bowl, game 401874426, CBS 50052498. [Houston](https://uhcougars.com/game-center/17127) and [Oregon](https://goducks.com/game-center/24919) show Oregon 38, Houston 16 at the end of the fourth quarter. [CBS](https://www.cbssports.com/college-football/gametracker/live/NCAAF_20261229_HOU@OREG/) records the final kneel. The 54 points cleared Under 60.5 by 6.5 and Under 57.5 by 3.5. Houston +3.5 missed by 18.5.

| Execution | Selection | Grade | Stake | Gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC28-05 (9734) | Oklahoma State +2.5 | WIN | $5.00 | $9.70 | +$4.70 |
| CFB_DEC28-06 (7862) | Houston–Oregon Under 60.5 | WIN | $20.00 | $38.20 | +$18.20 |
| CFB_DEC28-09 (8154) | Houston +3.5 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC28-14 (3728) | Four legs, Houston +3.5 lost | LOSS | $5.00 | $0.00 | −$5.00 |

On 14, Oklahoma State +2.5 won leg 4, joining East Carolina +14 and Duke +12. Houston lost leg 3, closing the ticket at 3 of 4 with one $5.00 loss. The Under 60.5 legs on 12 and 13 won, but both tickets already lost on Virginia Tech. No second charge.

Two parlays advance without any payout. CFB_DEC28-10 (4891, $10.00) won Under 60.5 and needs only Penn State +4.5 for the printed $36.00 gross. CFB_DEC26-10 (3355, $5.00) won Under 57.5, joining Army +2. USC–Ole Miss Under 62.5, Iowa +10, BYU +17 and Wisconsin ML remain.

Four new grades on $40.00 return $47.90 for +$7.90. Including East Carolina from the earlier entry, tickets decided by December 29 games went 3–2 on $50.00 for $67.25 gross and +$17.25 net. The Duke game was December 28. Trip E is 4–6 on $110.00 graded for $86.50 gross and −$23.50 net.

Seven open stakes total $107.70. Trip E holds $50.00 on 07, 08 and 10. Quarterfinal 01 holds $17.70. CFB_DEC17-13, CFB_DEC20-12 and CFB_DEC26-10 carry $40.00. Next December 28 intake 15. Score grades only. No sportsbook payment, redemption or change to prior decisions or forecasts.

## December 30, 2026 CT • Gator and Music City Bowl finals • Trip E closed

CFB_DEC30_E_FINALS_04. [CBS](https://www.cbssports.com/college-football/scoreboard/) and the [NCAA](https://www.ncaa.com/news/football/article/2026-12-30/2026-27-college-football-bowl-game-schedule-scores-tv-channels-times) confirmed both [final scores](bowls_2026/CARD_E_20261231T000708Z.json) by 2026-12-31T00:07:08Z. The earlier [Gator Bowl conflict](bowls_2026/CARD_E_20261230T200652Z.json) is resolved.

- Gator Bowl, game 401874427. [Auburn](https://auburntigers.com/sports/football/schedule) 61, [Louisville](https://gocards.com/game-center/26800) 17. The [scoring summary](https://gocards.com/news/2026/12/30/football-cards-drop-taxslayer-gator-bowl-contest-to-no-23-auburn) puts 45–17 in the third quarter and 51–17 early in the fourth. Louisville +9.5 missed by 34.5.
- Music City Bowl, game 401874428. [Penn State](https://gopsusports.com/sports/football/schedule/season/2026) 27, [Kentucky](https://ukathletics.com/boxscore/penn-state-7/) 20. Penn State +4.5 covered by 11.5. The Houston–Oregon total of 54 had already won the first leg of 10.

| Execution | Selection | Grade | Stake | Gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC28-07 (0080) | Louisville +9.5 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC28-08 (2291) | Penn State +4.5 | WIN | $30.00 | $56.55 | +$26.55 |
| CFB_DEC28-10 (4891) | Houston–Oregon Under 60.5 / Penn State +4.5 | WIN | $10.00 | $36.00 | +$26.00 |

Penn State +4.5 also won leg 1 of 11 and leg 3 of 13. Both tickets remain losses on Virginia Tech +6.5. No second charge or return. The three newly graded tickets went 2–1 on $50.00 for $92.55 gross and +$42.55 net. Trip E closes at 6–7 on $160.00 for $179.05 gross and +$19.05 net. The six winners 03–06, 08 and 10 await collection confirmation.

Four tickets remain OPEN at $57.70. CFB_DEC28-01 (5060) is a separate $17.70 quarterfinal single on Miami (FL) -1 vs Utah. CFB_DEC20-12 (3054) carries $30.00 on Nebraska +3. CFB_DEC17-13 (0697, $5.00) needs Nebraska +3 and LSU ML. CFB_DEC26-10 (3355, $5.00) needs USC–Ole Miss Under 62.5, Iowa +10, BYU +17 and Wisconsin ML. Next December 28 intake 15. Score grades only. No confirmed sportsbook payment, redemption or change to pregame decisions.

## December 30, 2026 CT • Trip E collection confirmed

CFB_DEC30_E_CASHED_01. The user confirmed all winning tickets were cashed. The six outstanding winners issued December 28 are now CASHED at their recorded printed returns. Exact redemption time was not reported.

| Execution | Ticket ending | Selection | Return |
|---|---|---|---:|
| CFB_DEC28-03 | 7351 | Duke +10.5 | $19.25 |
| CFB_DEC28-04 | 9011 | East Carolina +14 | $19.35 |
| CFB_DEC28-05 | 9734 | Oklahoma State +2.5 | $9.70 |
| CFB_DEC28-06 | 7862 | Houston–Oregon Under 60.5 | $38.20 |
| CFB_DEC28-08 | 2291 | Penn State +4.5 | $56.55 |
| CFB_DEC28-10 | 4891 | Houston–Oregon Under 60.5 / Penn State +4.5 | $36.00 |

Total collected $179.05. No graded winner awaits collection. The four December 26 winners were already cashed and are excluded. All previous grades stand. CFB_DEC17-13, CFB_DEC20-12, CFB_DEC26-10 and CFB_DEC28-01 remain OPEN at $57.70 combined. No early cash-out was reported.

## Ticket intake • 2026-12-31 • CFB_DEC31-01 through 10

Caesars Sportsbook, Harrah’s Columbus. Real money, OPEN, ungraded, allocation UNASSIGNED. Local times as printed. Execution evidence only.
Trip F, batch 1. Ten user photos in order, pregame by printed event times. The partly visible slip behind 01 is 03, counted once. The last digit of the issue minute on 03 is blurred, approximately 09:49. Two singles and eight parlays cover seven games and 24 legs. Printed amounts govern. SMU +10.5 repeats on 01, 05, 08, 09 and 10 ($55 combined). USC–Ole Miss Under 69.5 appears on 02, 08 and 10 ($35). Exposures overlap. Keep the earlier Under 62.5 and Nebraska +3 tickets separate. Preserve all PASS decisions and restrictions on the [pre-event Trip F comparison](bowls_2026/CARD_F_20261231T150704Z.json). No recommendation credit or model input. No prior tickets graded in this intake.

| Execution ID | Suffix | Issued | Selection or legs in printed order | Odds | Stake | Max win | Max payout | Photo SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---|
| CFB_DEC31-01 | 8951 | 09:47 | SMU +10.5 at UCLA (-107, Dec 31 2026 13:10) | -107 | $20.00 | $18.70 | $38.70 | 3db33a2af358cc214ea967b513e7fff3d772c6b471df2c808a4656be1eaae4cf |
| CFB_DEC31-02 | 3481 | 09:47 | USC–Ole Miss Under 69.5 (-117, Dec 31 2026 14:55) | -117 | $20.00 | $17.10 | $37.10 | d945d03fdd949f8f0545192900c0fa2c0581d7ddbb903cdfc1f750d36ed6b576 |
| CFB_DEC31-03 | 6670 | 09:49? | Nebraska ML vs Florida (+110, Dec 31 2026 11:10) / Baylor–Missouri Over 44 (-110, Dec 31 2026 18:40) | +301 | $10.00 | $30.10 | $40.10 | d5f903487feadb131746dee620b6dead24f9b7a47b8145881fd8aed4ca87d46d |
| CFB_DEC31-04 | 3711 | 09:50 | Baylor +2.5 at Missouri (-104, Dec 31 2026 18:40) / USC +6 at Ole Miss (-113, Dec 31 2026 14:55) | +270 | $10.00 | $26.95 | $36.95 | 01afa52cbfd00e1cb11064c24cc7ef3ce6c04face434163978667af1f73324e6 |
| CFB_DEC31-05 | 6741 | 09:51 | SMU +10.5 at UCLA (-107, Dec 31 2026 13:10) / Memphis–Louisiana Tech Under 55.5 (-113, Jan 2 2027 14:40) | +265 | $10.00 | $26.45 | $36.45 | dac2717e156db8fca9398b4d7d08a49f3bffcf78cc04b2e542cce18d698e9815 |
| CFB_DEC31-06 | 6196 | 09:51 | Nebraska +2.5 vs Florida (-110, Dec 31 2026 11:10) / Ohio +10 at North Dakota State (-108, Jan 2 2027 15:40) | +268 | $10.00 | $26.75 | $36.75 | 2aaf0c02f5dcb1fe1ba282e839afc29626f026e27b98e5d79fef2761cf3b8893 |
| CFB_DEC31-07 | 2467 | 09:52 | LSU -7 vs Iowa State (-106, Jan 2 2027 18:40) / Memphis–Louisiana Tech Under 55.5 (-113, Jan 2 2027 14:40) / Baylor +2.5 at Missouri (-104, Dec 31 2026 18:40) | +619 | $10.00 | $61.85 | $71.85 | 6082c48d0d319d34d086722b73f5cc7ab742d43580603900511ec188c3e1cff8 |
| CFB_DEC31-08 | 4413 | 09:52 | USC–Ole Miss Under 69.5 (-117, Dec 31 2026 14:55) / Nebraska +2.5 vs Florida (-110, Dec 31 2026 11:10) / SMU +10.5 at UCLA (-107, Dec 31 2026 13:10) | +585 | $10.00 | $58.50 | $68.50 | 0838ba4548f784cbcdc5dcdeada4cf3b6b887e178826534e229bee991628cdac |
| CFB_DEC31-09 | 9099 | 09:53 | SMU +10.5 at UCLA (-107, Dec 31 2026 13:10) / Ohio +10 at North Dakota State (-108, Jan 2 2027 15:40) / LSU -7 vs Iowa State (-106, Jan 2 2027 18:40) | +624 | $10.00 | $62.40 | $72.40 | cd870695b1be93ae9ad9863dacfa8f4bef49c1eb64e8fc0240743e3adc41859a |
| CFB_DEC31-10 | 3520 | 09:54 | USC–Ole Miss Under 69.5 (-117, Dec 31 2026 14:55) / Baylor +2.5 at Missouri (-104, Dec 31 2026 18:40) / SMU +10.5 at UCLA (-107, Dec 31 2026 13:10) / Ohio +10 at North Dakota State (-108, Jan 2 2027 15:40) / Memphis–Louisiana Tech Under 55.5 (-113, Jan 2 2027 14:40) | +2455 | $5.00 | $122.75 | $127.75 | 773160d42f36440de85c9712b974da9e71da30e9f7ad2c3d7e3ac073b7fd518f |

## Ticket intake • 2026-12-31 • CFB_DEC31-11 through 17

Caesars Sportsbook, Harrah’s Columbus. Real money, OPEN, ungraded, allocation UNASSIGNED. Local times as printed. Execution evidence only.
Trip F, batch 2, including January 1 quarterfinal legs. Seven distinct user photos in submitted order. All issued before their printed starts. The two singles and five parlays add 24 legs. The visit now has 17 tickets for $179.05. Retain Over 44.5 on 11 separately from Over 44 on 03. Ohio +10 appears on 06, 09, 10, 15, 16 and 17 ($55 combined). Keep Missouri -2.5 on 12 opposite Baylor +2.5 on 04, 07, 10 and 17. Texas -3.5 on 12 opposes Wake Forest ML on 13. Oklahoma -2.5 on 14 opposes Wisconsin +2.5 on 12 and Wisconsin ML on 13. Printed payouts cannot all be realized together. Preserve the [Trip F comparison](bowls_2026/CARD_F_20261231T150704Z.json) and [quarterfinal review](bowls_2026/CARD_Q_20261228T173555Z.json) without recommendation credit, grading, settlement or model input.

| Execution ID | Suffix | Issued | Selection or legs in printed order | Odds | Stake | Max win | Max payout | Photo SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---|
| CFB_DEC31-11 | 1704 | 10:04 | Baylor–Missouri Over 44.5 (-107, Dec 31 2026 18:40) / Memphis–Louisiana Tech Under 55.5 (-113, Jan 2 2027 14:40) / USC–Ole Miss Under 69.5 (-117, Dec 31 2026 14:55) | +577 | $4.05 | $23.35 | $27.40 | ce5e473bf07a2993b23432e056b745421cc01bc8daa2f078079a8b4391a18ae3 |
| CFB_DEC31-12 | 2282 | 10:03 | Wisconsin +2.5 vs Oklahoma (-108, Jan 2 2027 11:10) / Texas -3.5 at Wake Forest (-104, Jan 1 2027 19:15) / Georgia -17.5 vs BYU (-107, Jan 1 2027 15:15) / Missouri -2.5 vs Baylor (-117, Dec 31 2026 18:40) | +1255 | $5.00 | $62.75 | $67.75 | 05a7bead30288fdcb2b10ac5341d6ee8988371bdeaf1b4d447f19cc5ff511bbd |
| CFB_DEC31-13 | 4517 | 10:00 | UCLA ML vs SMU (-360, Dec 31 2026 13:10) / USC ML at Ole Miss (+185, Dec 31 2026 14:55) / Notre Dame ML vs Iowa (-380, Jan 1 2027 11:15) / Georgia ML vs BYU (-950, Jan 1 2027 15:15) / Wake Forest ML vs Texas (+143, Jan 1 2027 19:15) / Wisconsin ML vs Oklahoma (+119, Jan 2 2027 11:10) | +2606 | $5.00 | $130.30 | $135.30 | 4f225300d32d8802fe3c4ac64fa52142dfd5ff8ab01173713c10889bdd7781de |
| CFB_DEC31-14 | 0954 | 09:57 | Oklahoma -2.5 at Wisconsin (-112, Jan 2 2027 11:10) | -112 | $20.00 | $17.85 | $37.85 | 73c3c277fd95c89b438f1baa8bd34fd999b213728e497666b2ab66db646da020 |
| CFB_DEC31-15 | 6631 | 09:57 | Ohio +10 at North Dakota State (-108, Jan 2 2027 15:40) | -108 | $20.00 | $18.50 | $38.50 | 2805f62d130b448fbe73bd6c42b351770dd436d54e3c74ae043178dd9b4398ea |
| CFB_DEC31-16 | 6034 | 09:56 | USC–Ole Miss Under 69.5 (-117, Dec 31 2026 14:55) / Ohio +10 at North Dakota State (-108, Jan 2 2027 15:40) / Memphis–Louisiana Tech Under 55.5 (-113, Jan 2 2027 14:40) / LSU -7 vs Iowa State (-106, Jan 2 2027 18:40) | +1209 | $5.00 | $60.45 | $65.45 | bd544ce75eee8cd7727ec216dcf7f5a25a20a66504a83adf81f263cb190de4dd |
| CFB_DEC31-17 | 7955 | 09:55 | Nebraska +2.5 vs Florida (-110, Dec 31 2026 11:10) / Baylor +2.5 at Missouri (-104, Dec 31 2026 18:40) / Ohio +10 at North Dakota State (-108, Jan 2 2027 15:40) / Memphis–Louisiana Tech Under 55.5 (-113, Jan 2 2027 14:40) / LSU -7 vs Iowa State (-106, Jan 2 2027 18:40) | +2542 | $5.00 | $127.10 | $132.10 | 0e8dd3c08c986e7a44af59dadee7a87e4ba511ce660e62318b346625fae5f6a6 |

## December 31, 2026 CT • Fiesta and ReliaQuest Bowl finals

CFB_DEC31_QF_FINALS_01. Checked through 2026-12-31T22:08:36Z against the issued tickets. Both results were still open in the execution ledger.

- December 30 Fiesta Bowl, CBS 50052623. [Utah](https://utahutes.com/news/2026/12/30/utah-football-wins-cfp-quarterfinal-at-vrbo-fiesta-bowl) 35, [Miami (FL)](https://www.ncaa.com/news/football/article/2026-12-30/2026-27-college-football-playoff-schedule-dates-tv-channel-sites) 18. The [quarterfinal record](bowls_2026/CARD_Q_20261231T145849Z.json) already advanced Utah. Miami -1 missed by 18.
- December 31 ReliaQuest Bowl, game 401874429. [Nebraska](https://huskers.com/news/2026/12/31/huskers-rally-for-22-18-win-over-no-18-florida) 22, [Florida](https://floridagators.com/sports/football/schedule/2026) 18. The final replaces the [provisional 18–8 Florida lead](bowls_2026/CARD_F_20261231T200353Z.json) for grading. Nebraska ML won, +3 covered by 7 and +2.5 covered by 6.5.

| Execution | Selection | Grade | Stake | Gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC28-01 (5060) | Miami (FL) -1 | LOSS | $17.70 | $0.00 | −$17.70 |
| CFB_DEC20-12 (3054) | Nebraska +3 | WIN | $30.00 | $57.25 | +$27.25 |

Two singles closed, 1–1 on $47.70 with $57.25 gross and +$9.55 net. Nebraska awaits collection confirmation. Trip C closes at 9–7 on $230.00 for $318.80 gross and +$88.80 net. The December 28 visit including the separate Miami quarterfinal closes at 6–8 on $177.70 for $179.05 gross and +$1.35 net. Its six winners were previously collected.

| Open parlay | Nebraska leg won | Remaining selections |
|---|---|---|
| CFB_DEC17-13 (0697) | +3, five of six won | LSU ML |
| CFB_DEC31-03 (6670) | ML | Baylor–Missouri Over 44 |
| CFB_DEC31-06 (6196) | +2.5 | Ohio +10 |
| CFB_DEC31-08 (4413) | +2.5 | USC–Ole Miss Under 69.5 / SMU +10.5 |
| CFB_DEC31-17 (7955) | +2.5 | Baylor +2.5 / Ohio +10 / Memphis–Louisiana Tech Under 55.5 / LSU -7 |

No partial returns. Nebraska +3 also won on CFB_DEC17-11, already lost on Oregon State ML. No second charge. [SMU–UCLA](https://smumustangs.com/game-center/14896) and [USC–Ole Miss](https://www.cbssports.com/college-football/gametracker/boxscore/NCAAF_20261231_USC%40MISS/) were still live at the check. Keep CFB_DEC26-10 Under 62.5 separate from the December 31 Under 69.5 selections. Baylor–Missouri and the January games remain pending.

19 tickets remain OPEN at $189.05. All 17 December 31 tickets carry $179.05, plus $5.00 each on CFB_DEC17-13 and CFB_DEC26-10. Next December 31 intake 18. Score grades only. No confirmed payment, collection, recommendation credit or forecast change.

## December 31, 2026 CT • Sun and Las Vegas Bowl finals

CFB_DEC31_F_FINALS_02. [Verified scores](bowls_2026/CARD_F_20270101T003414Z.json) checked 2027-01-01T00:34:14Z. The [CBS scoreboard](https://www.cbssports.com/college-football/scoreboard/) marked both games final.

- Sun Bowl, game 401874396. [UCLA 30, SMU 0](https://www.ncaa.com/news/football/article/2026-12-30/2026-27-college-football-bowl-game-schedule-scores-tv-channels-times). SMU +10.5 missed by 19.5. One single and four parlays lost $55.00 combined. UCLA ML won leg 1 of 13.
- Las Vegas Bowl, game 401874430. [USC](https://usctrojans.com/game-center/35796) 24, [Ole Miss](https://olemisssports.com/game-center/16652) 35 at the end of the fourth. USC +6 missed by 5 and USC ML lost. The total of 59 won Under 69.5 by 10.5 and Under 62.5 by 3.5.

| Execution | Deciding selection | Grade | Stake | Gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC31-01 (8951) | SMU +10.5 | LOSS | $20.00 | $0.00 | −$20.00 |
| CFB_DEC31-02 (3481) | USC–Ole Miss Under 69.5 | WIN | $20.00 | $37.10 | +$17.10 |
| CFB_DEC31-04 (3711) | USC +6 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC31-05 (6741) | SMU +10.5 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC31-08 (4413) | SMU +10.5 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC31-09 (9099) | SMU +10.5 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC31-10 (3520) | SMU +10.5 | LOSS | $5.00 | $0.00 | −$5.00 |
| CFB_DEC31-13 (4517) | USC ML | LOSS | $5.00 | $0.00 | −$5.00 |

CFB_DEC31-08 and 10 won Under 69.5 but lost on SMU. Count the loss on each once. CFB_DEC31-13 lost on USC ML despite the UCLA ML win. The Las Vegas Bowl decided three additional tickets for +$2.10 on $35.00. Eight newly closed tickets went 1–7 on $90.00, returning $37.10 for −$52.90. The winning single awaits collection.

| Open parlay | Winning leg | Still needed |
|---|---|---|
| CFB_DEC26-10 (3355) | Under 62.5, three of six won | Iowa +10 / BYU +17 / Wisconsin ML |
| CFB_DEC31-11 (1704) | Under 69.5 | Baylor–Missouri Over 44.5 / Memphis–Louisiana Tech Under 55.5 |
| CFB_DEC31-16 (6034) | Under 69.5 | Ohio +10 / Memphis–Louisiana Tech Under 55.5 / LSU -7 |

No partial returns. December 31 tickets 03, 06, 07, 11, 12, 14, 15, 16 and 17 remain open at $89.05. Of these, 03, 07, 11, 12 and 17 depend on Baylor–Missouri. Keep Over 44 on 03 separate from Over 44.5 on 11. CFB_DEC17-13 needs only LSU ML. Including the two earlier $5 parlays, 11 open tickets carry $99.05. Next intake CFB_DEC31-18. No confirmed payment or redemption, forecast change or recommendation credit.

## December 31, 2026 CT • Texas Bowl final

CFB_DEC31_F_FINALS_03. [Score check](bowls_2026/CARD_F_20270101T042101Z.json) at 2027-01-01T04:21:01Z. [CBS](https://www.cbssports.com/college-football/scoreboard/) marked Missouri 31, Baylor 28 final. [Baylor](https://baylorbears.com/sports/football/schedule/2026) confirms the loss. Game 401874431 totaled 59. Both Over 44 and Over 44.5 won. Missouri −2.5 covered by half a point.

| Execution | Deciding selection | Grade | Stake | Gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC31-03 (6670) | Nebraska ML / Baylor–Missouri Over 44 | WIN | $10.00 | $40.10 | +$30.10 |
| CFB_DEC31-07 (2467) | Baylor +2.5 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC31-17 (7955) | Baylor +2.5 | LOSS | $5.00 | $0.00 | −$5.00 |

Three newly closed tickets went 1–2 on $25.00, returning $40.10 for +$15.10. The winner awaits collection. CFB_DEC31-04 and CFB_DEC31-10 had already lost on USC and SMU respectively. No second loss.

| Open parlay | Winning leg | Still needed |
|---|---|---|
| CFB_DEC31-11 (1704) | Over 44.5, two of three won | Memphis–Louisiana Tech Under 55.5 |
| CFB_DEC31-12 (2282) | Missouri −2.5 | Wisconsin +2.5 / Texas −3.5 / Georgia −17.5 |

No partial returns. Open December 31 tickets 06, 11, 12, 14, 15 and 16 carry $64.05. CFB_DEC17-13 and CFB_DEC26-10 carry $5.00 each. All eight remaining tickets at $74.05 depend on January 1–2 games. Next intake CFB_DEC31-18. December 31 game results finish 3–9 on $145.00 with $134.45 gross and −$10.55 net. No redemption or payment confirmed. Original forecasts and decisions remain unchanged.

## Ticket intake • 2027-01-01 • CFB_JAN01-01 through 10

Caesars Sportsbook, Harrah’s Columbus. Real money, OPEN, ungraded, allocation UNASSIGNED. Local times as printed. Execution evidence only.
Jan 1 quarterfinal trip, 10 distinct user photos in submitted order. Three singles and seven parlays (25 total selections including three single legs); all issued before printed starts, timezone not independently established. Preserve exact printed payouts and group prices for the six-leg Super Parlay; individual SGP leg prices not printed. Prior [Jan 1 trip review](bowls_2026/CARD_Q_JAN01_TRIP_REVIEW_20270101T050933Z.json) was research-only, no official execution clearance or recommendation attribution. Iowa +11 occurs on 02, 03 and 06 ($50 stake); Wake Forest +3.5 on 02, 04 and 06 ($40); Wake Forest ML on 01 and 07 ($14.45); Georgia ML on 04, 06 and 09 ($25). Notre Dame -11 opposes Iowa +11; Texas -3.5 opposes Wake Forest +3.5; Georgia -17.5 opposes BYU +17.5; Iowa and Notre Dame ML, Texas and Wake Forest ML oppose each other. Printed payout totals are not jointly attainable. Prior open exposure preserved; no grading, settlement, collection, model input, or funding.

| Execution ID | Suffix | Issued | Selection or legs in printed order | Odds | Stake | Max win | Max payout | Photo SHA-256 |
|---|---|---|---|---:|---:|---:|---:|---|
| CFB_JAN01-01 | 0303 | 10:47 | Wake Forest ML vs Texas (+145, Jan 1 2027 19:15) / BYU–Georgia Over 50 (-109, Jan 1 2027 15:15) / Notre Dame ML vs Iowa (-440, Jan 1 2027 11:15) | +476 | $4.45 | $21.20 | $25.65 | 18edd558f89d549b63727964982e39c2859dbef564f47568c9ee2ce9c52bb8c8 |
| CFB_JAN01-02 | 6246 | 10:39 | Iowa +11 at Notre Dame (-108, Jan 1 2027 11:15) / Wake Forest +3.5 vs Texas (-112, Jan 1 2027 19:15) | +265 | $20.00 | $52.90 | $72.90 | 7ead1e1f168f19373c22c5d28fdc553256df66d3b8d1f3340fa2f41b63025665 |
| CFB_JAN01-03 | 7251 | 10:40 | Iowa +11 at Notre Dame (-108, Jan 1 2027 11:15) | -108 | $20.00 | $18.50 | $38.50 | 998b3fc406bfc87fb06bf4818ea90545c0f46015e898ee18c8e3944d1d55c125 |
| CFB_JAN01-04 | 7641 | 10:40 | Georgia ML vs BYU (-950, Jan 1 2027 15:15) / Wake Forest +3.5 vs Texas (-112, Jan 1 2027 19:15) | +109 | $10.00 | $10.90 | $20.90 | aff5d891a3371ef306c772c9ee65518cb13e9c4549ef3fa0c07fda1c775f96d6 |
| CFB_JAN01-05 | 9043 | 10:42 | Notre Dame -11 vs Iowa (-112, Jan 1 2027 11:15) / Texas -3.5 at Wake Forest (-108, Jan 1 2027 19:15) / BYU–Georgia Over 50 (-109, Jan 1 2027 15:15) | +599 | $5.00 | $29.95 | $34.95 | 43b9d1961d4f5ed75eea22ca39a948788a229ca884bdfb87fbccf0562aa3ef5a |
| CFB_JAN01-06 | 3716 | 10:42 | Iowa +11 at Notre Dame (-108, Jan 1 2027 11:15) / Georgia ML vs BYU (-950, Jan 1 2027 15:15) / Wake Forest +3.5 vs Texas (-112, Jan 1 2027 19:15) | +303 | $10.00 | $30.30 | $40.30 | f4a301e5775a4acf70493c48ec215cbd94f73b87ba42e8bb7e3ef32b145039c7 |
| CFB_JAN01-07 | 3062 | 10:39 | Wake Forest ML vs Texas (+145, Jan 1 2027 19:15) | +145 | $10.00 | $14.50 | $24.50 | 5fe723fb543daeb1415c25e8f80932fa67d77cdaf7ffdda2bc28f53e926e0e2e |
| CFB_JAN01-08 | 9896 | 10:43 | BYU +17.5 at Georgia (-105, Jan 1 2027 15:15) | -105 | $10.00 | $9.50 | $19.50 | 984578af37fba4e17efb9c500783014d98a17a0d3e0ccf2747aed31a7d973162 |
| CFB_JAN01-09 | 8396 | 10:44 | 6-leg Super Parlay: SGP Georgia ML + BYU–Georgia Over 50 (group +102, Jan 1 2027 15:15) / SGP Iowa ML + Iowa–Notre Dame Under 45.5 (group +550, Jan 1 2027 11:15) / SGP Texas ML + Texas–Wake Forest Over 45.5 (group +190, Jan 1 2027 19:15); individual leg prices not printed; void adjustments per receipt | +3708 | $5.00 | $185.40 | $190.40 | 3c0b8a2fd2446a96ac56b9acbb8f69f0ea46e3aa44a80bebdfb11c5a0c7ea786 |
| CFB_JAN01-10 | 3216 | 10:46 | Notre Dame -11 vs Iowa (-112, Jan 1 2027 11:15) / Texas -3.5 at Wake Forest (-108, Jan 1 2027 19:15) / Georgia -17.5 vs BYU (-115, Jan 1 2027 15:15) | +582 | $10.00 | $58.15 | $68.15 | d34c36141572c9d87d560f546d736f6cd35f8caf1524a7b8baaeebb150f0ad3d |

## January 1, 2027 CT • December 31 collection confirmed

CFB_JAN01_DEC31_CASHED_01. User explicitly confirmed that all three winning tickets from December 31 totaling $134.45 were cashed during today's trip. Exact redemption time and payment composition not reported. Mark the three previously graded winners CASHED at their recorded printed returns.

| Execution | Ticket ending | Selection | Return |
|---|---|---|---:|
| CFB_DEC20-12 | 3054 | Nebraska +3 | $57.25 |
| CFB_DEC31-02 | 3481 | USC–Ole Miss Under 69.5 | $37.10 |
| CFB_DEC31-03 | 6670 | Nebraska ML / Baylor–Missouri Over 44 | $40.10 |

Total collected $134.45. No previously graded winner awaits collection. All previous grades and the 18 open tickets at $178.50 remain unchanged. The separate observed $30.00 voucher is not counted as an additional return; its precise source within the trip remains unconfirmed. No early cash-out, new wager, funding or forecast change.

## January 1, 2027 CT • Cotton Bowl final

CFB_JAN01_COTTON_FINAL_01. Checked 2027-01-01T22:12:31Z against the [CBS schedule](https://www.cbssports.com/college-football/schedule/GAC/) and [official CFP schedule](https://collegefootballplayoff.com/sports/football/schedule), both confirming Notre Dame 34, Iowa 21 FINAL (CBS-50052621). Notre Dame won by 13; total 55. Iowa +11 missed by 2, Iowa +10 missed by 3, Notre Dame -11 covered by 2, Iowa ML and Under 45.5 lost. The previously retained [quarterfinal schedule change and pending-final record](bowls_2026/CARD_Q_20270101T195734Z.json) is preserved; the final supersedes its pending Iowa status for grading only.

| Execution | Deciding selection | Grade | Stake | Gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC26-10 (3355) | Iowa +10 | LOSS | $5.00 | $0.00 | −$5.00 |
| CFB_JAN01-02 (6246) | Iowa +11 | LOSS | $20.00 | $0.00 | −$20.00 |
| CFB_JAN01-03 (7251) | Iowa +11 | LOSS | $20.00 | $0.00 | −$20.00 |
| CFB_JAN01-06 (3716) | Iowa +11 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_JAN01-09 (8396) | Iowa ML / Under 45.5 SGP both lost | LOSS | $5.00 | $0.00 | −$5.00 |

Five newly graded tickets went 0–5 on $60.00 for $0.00 score-derived gross return and −$60.00 net. Four January 1 tickets total $55.00; the earlier December 26 ticket costs $5.00. A loss on two legs in the Super Parlay is one ticket loss, not two. No grade or charge repeated.

| Open parlay | Winning leg | Still needed |
|---|---|---|
| CFB_JAN01-01 (0303) | Notre Dame ML | Wake Forest ML / BYU–Georgia Over 50 |
| CFB_JAN01-05 (9043) | Notre Dame -11 | Texas -3.5 / BYU–Georgia Over 50 |
| CFB_JAN01-10 (3216) | Notre Dame -11 | Texas -3.5 / Georgia -17.5 |

Georgia–BYU still in progress; no final grades. Texas–Wake Forest is postponed to January 2 at 15:00 CT per official CFP schedule and prior verified schedule-change record. The six otherwise open tickets containing that game remain unresolved: CFB_DEC31-12 and CFB_JAN01-01, 04, 05, 07, 10 ($44.45 combined); no assumed sportsbook void, repricing, refund, or settlement. Six other older open tickets CFB_DEC17-13 and CFB_DEC31-06, 11, 14, 15, 16 (six older excluding 12) remain open, along with the surviving BYU +17.5 single. No partial parlay returns. Thirteen open tickets total $118.50: seven older at $69.05 and six January 1 at $49.45. Prior $134.45 collection unchanged; no new collection, funding or forecast changes.

## January 1, 2027 CT • Peach Bowl final

CFB_JAN01_PEACH_FINAL_01. Checked 2027-01-02T00:40:54Z. [CBS postseason results table](https://www.cbssports.com/college-football/schedule/GAC/) lists Georgia 31, BYU 15 in the Result column; [public bowl history](https://en.wikipedia.org/wiki/Peach_Bowl) corroborates the result. CBS live tracker and official CFP page were stale at check; official dual-source science qualification remains pending. Score-derived execution grades only. Georgia won by 16; total 46. BYU +17.5 covers by 1.5, Georgia -17.5 loses by 1.5, Over 50 loses by 4.

| Execution | Deciding selection | Grade | Stake | Gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_JAN01-01 (0303) | BYU–Georgia Over 50 | LOSS | $4.45 | $0.00 | −$4.45 |
| CFB_JAN01-05 (9043) | BYU–Georgia Over 50 | LOSS | $5.00 | $0.00 | −$5.00 |
| CFB_JAN01-10 (3216) | Georgia -17.5 | LOSS | $10.00 | $0.00 | −$10.00 |
| CFB_DEC31-12 (2282) | Georgia -17.5 | LOSS | $5.00 | $0.00 | −$5.00 |
| CFB_JAN01-08 (9896) | BYU +17.5 | WIN | $10.00 | $19.50 | +$9.50 |

Five newly closed tickets: 1–4 on $34.45; $19.50 gross score-derived return and −$14.95 net. Prior Cotton Bowl losses remain unchanged. CFB_JAN01-04 (7641), Georgia ML / Wake Forest +3.5, advances with Georgia ML won; no partial payout. CFB_JAN01-07 (3062), Wake Forest ML, remains open. Rose Bowl postponed to Jan 2 15:00 CT; no sportsbook void, refund or repricing assumed.

Six other previously listed open tickets remain: CFB_DEC17-13 and CFB_DEC31-06, 11, 14, 15, 16. Eight open total $84.05; six older at $64.05 and two Jan 1 at $20.00. January 1 game-date closed totals 1–9 on $94.45, gross $19.50, net −$74.95. January 1 issuance cohort closed 1–7 on $84.45, gross $19.50, net −$64.95; two open at $20.00. Return $19.50 awaits collection confirmation. No new stake, funding, receipt adjustment, collection, or verified sportsbook settlement; no model or recommendations changed.

## January 2, 2027 CT • Citrus Bowl final

CFB_JAN02_CITRUS_FINAL_01. Checked 2027-01-02T21:00:09Z. NCAA college football live results source (cfb_schedule_summary_source, generated 2027-01-02 15:59:27 ET; game 11e1a0fd-24f6-42aa-abd1-3e1c599ab44d / sr:match:76881464) reports Oklahoma 12, Wisconsin 10, status complete, Q4 00:00, explicit End Game event 20:47:29Z. [CBS game tracker](https://www.cbssports.com/college-football/gametracker/NCAAF_20270102_OKLA@WISC/) was stale at 9–10, fourth quarter, 2:00 remaining; final CBS corroboration pending. Score-derived execution grading only, not official science qualification. Oklahoma won by two; the printed -2.5 spread missed by half a point.

| Execution | Deciding selection | Grade | Stake | Gross return | Net |
|---|---|---|---:|---:|---:|
| CFB_DEC31-14 (0954) | Oklahoma -2.5 | LOSS | $20.00 | $0.00 | −$20.00 |

One newly closed ticket (0–1). Remaining games Texas–Wake Forest, Memphis–Louisiana Tech, Ohio–North Dakota State and Iowa State–LSU not complete at check; seven tickets remain open: CFB_DEC17-13, CFB_DEC31-06, 11, 15, 16, CFB_JAN01-04 and 07 at $64.05. Prior BYU +17.5 return $19.50 still awaits collection. No new stake, funding, redemption, payment, void, or recommendation change. Previous grades unchanged.
