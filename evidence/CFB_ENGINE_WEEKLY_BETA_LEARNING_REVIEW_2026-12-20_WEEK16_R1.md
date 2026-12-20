# Week 16 Sunday learning review • December 20, 2026

## Scope and performance

Manual continuation of CFB_WEEKLY_QA_20261220_0900CT. Its original RUN_INCOMPLETE stands. Admit nine verified finals for descriptive prospective S0 evaluation only. The remaining 31 original games have no outcome credit. No FIRST_FROZEN or Champion admission. Preserve the seven bracket slots outside the original census and never transfer a feeder forecast.

[Rolling scorecard](operational/CFB_WEEK16_OFFICIAL_OUTCOME_QA_20261220_R1.json) 989b6546390e120399ac074763d6be0e546b41b3. [Independent arithmetic](audits/CFB_WEEK16_20261220_MANUAL_SCORECARD_READBACK.json) and [decision timing](audits/CFB_WEEK16_20261220_MANUAL_DECISION_TIMELINESS_READBACK.json). Winner direction 7/9. Margin MAE 11.623, total MAE 7.986, Brier 0.17708. Week 14 prospective S0 had 6/8, 6.641, 9.976 and 0.19903 respectively. These small, different populations cannot establish improvement.

## Game-level evidence and market comparison

Home-axis margin, total and home win percent froze December 7 at 21:55:03 UTC. [First retained CBS display](audits/CFB_BOWL_OPENING_20261207/opening_markets.json) recovered 21:57:38 UTC. Errors are forecast minus actual. Buffalo display 50052503 links to final 50055083 by exact teams, date and original game ID. Preserve both. No verified close, CLV or Champion comparison.

Game | S0 margin / total / win % | Home spread | Final away–home | Margin / total error / Brier | First PASS
---|---|---|---|---|---
401874295 Indiana at BYU | 1.07 / 49.35 / 55.53 | -1.5 -115 | 21–31 | -8.930 / -2.653 / 0.198 | timely
401874296 Iowa at Tennessee | 3.42 / 44.46 / 57.93 | -4 -108 | 25–24 | 4.423 / -4.545 / 0.336 | timely
401874297 Boise State at Texas | 4.70 / 52.82 / 64.26 | -20.5 -110 | 18–44 | -21.301 / -9.179 / 0.128 | timely
401874298 Texas Tech at Miami | 10.08 / 59.85 / 75.09 | -6.5 -114 | 33–35 | 8.079 / -8.146 / 0.062 | timely
401874403 Kennesaw State at Tulsa | 7.45 / 55.01 / 63.96 | -6.5 -115 | 23–29 | 1.455 / 3.012 / 0.130 | late
401874404 North Texas at Buffalo | -1.53 / 54.91 / 43.66 | +11.5 -112 | 44–35 | 7.469 / -24.090 / 0.191 | late
401874405 UConn at Florida Atlantic | -0.11 / 61.98 / 52.60 | +3 -112 | 42–17 | 24.893 / 2.981 / 0.277 | timely
401874406 Cincinnati at Alabama | 10.00 / 57.36 / 72.40 | -11.5 -108 | 27–37 | 0.000 / -6.639 / 0.076 | timely
401932016 South Alabama at Fresno State | 2.94 / 55.63 / 55.59 | -6 -110 | 7–38 | -28.055 / 10.629 / 0.197 | late

Fresno and Texas outperformed margin by 28.06 and 21.30. FAU underperformed by 24.89. Buffalo's game exceeded the total forecast by 24.09. The mean signed total error of −4.29 warrants checking possessions and short fields. Test whether the pattern survives removal of the largest miss before proposing any adjustment.

## Decisions and actual execution

All nine canonical decisions were PASS. Six published on time and three after the original deadline. No retroactive conversion of leans into bets. [Ticket ledger](operational/CFB_EXECUTION_LEDGER.md) 5e2f774689fa3b65e56e4065a9e9c2c5457284bb. Actual score results stay separate from forecast evaluation.

- Dec 12 tickets 01 and 07 were Army–Navy only, outside this cohort. Buffalo +11.5 on 02 won while Buffalo ML on 03 lost. Kennesaw +6.5 on 04 covered. Tulsa and Fresno ML on 05 and the Buffalo and Fresno legs on 06 won. All three opening bowl decisions arrived late. Count shared exposure once per ticket.
- Dec 17 singles 01–08 cover the six timely PASS games except Texas Tech–Miami. Under 69.5 won by half a point. Cincinnati +16.5 and over 54.5 both won, as did BYU ML and over 43.5, Iowa +4 and over 36.5. Boise +18.5 lost by 7.5. The saved review flagged that a two-touchdown adjustment would nearly erase the Boise cushion at +19. Keep protection and schedule-strength checks.
- Parlays 09, 10 and 12 won with overlapping legs. Keep 11 and 13 open. Trip B 10–1 on $92 graded, +$178.60 by score. No book reconciliation or official selection credit. No comparable complete price-qualified archived ranking for a simulated return in this review.

## Operational learning and follow-up

The Miami–Utah slug blocked morning collection. After the alias repair, manual collection qualified all 31 original future games. Git second precision initially placed the under proof before its fractional recorded time. Rebinding identical bytes at a later commit allowed publication without changing evidence. [Manual Monitor closure](run_receipts/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_RUN_CLOSURE.json) verified both readers. This cost one failed publication attempt. Use a later verified ancestor when receipt precision conflicts and test on the next natural cycle.

Saturday 07 and 13 CT natural delivery remains unverified. No historical backfill. Sunday manual publication met the trip decision deadline. Track UNLV separately by 13 CT. On the next cohort compare timely early windows versus subsequent changes using only timestamped pregame evidence. Retain losses and pushes. Keep unpriced alternatives ungraded. No retraining, promotion or schedule changes.
