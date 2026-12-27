# CFB_DEC26_D_LOSS_REVIEW • 2026-12-27T04:02:22.423Z

Manual [Trip D review](../operational/bowls_2026/TRIP_D_20261226_LOSS_REVIEW.md) using pregame cards at 919c31563d76f4170f76a8c2f1b5b46d914c5dc5 and independent final scores. The [change](https://github.com/munchie50/cfb-acquisition-bridge/commit/51fc481b7801ee37b1c04f30859f91bbcb037fcd) recorded the review and clarified how to verify the existing shared-leg and reassessment rules. The saved files matched readback. All 618 recovery references and the funding binding passed before and after the change. Eight offline weekly-card tests passed. The actual PDF contained two additional target-only combinations beyond the Saturday data. Both leading pairs depended on the same game total.

- evidence/operational/bowls_2026/TRIP_D_20261226_LOSS_REVIEW.md · 58b64306ef664f51ef59edf2fc4921c69fb79f05
- evidence/operational/bowls_2026/TRIP_PLAN.md · 9a556ea8b534b35fa18579fefa7e107449bbd1c6
- evidence/CFB_ENGINE_CURRENT_RECOVERY_INDEX_v1_391.md · 449346ad69b403aa26094bcd7c24bb657da4d122

## Additional calibration check

Compare the 20 games in batches A–C from the [frozen postseason bindings](../audits/CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json) at 1adc81113a37d548e9eb782fc28a073c9021ce7d with [CBS final scores](https://www.cbssports.com/college-football/scoreboard/) checked December 26 after the last game. Matched both teams within each final and checked sums. Using final total minus predicted total, the average difference was +4.62 points, mean absolute error 10.78 and median absolute error 9.24. Twelve absolute misses exceeded 7.22 points, including four where the final was lower than the projection by more than that amount. This is context for the size of the Minnesota–UCF projection gap. It does not estimate the probability of covering a posted total. There is no basis here to apply a blanket downward correction. No ticket input or parameter adjustment.

| Batch | CBS pair | Points in pair order | Frozen total, rounded |
|---|---|---:|---:|
| A | KENSAW vs TULSA | 23–29 | 55.01 |
| A | BUFF vs NTEXAS | 35–44 | 54.91 |
| A | SALA vs FRESNO | 7–38 | 55.63 |
| B | UCONN vs FAU | 42–17 | 61.98 |
| B | CINCY vs BAMA | 27–37 | 57.36 |
| B | IND vs BYU | 21–31 | 49.35 |
| B | IOWA vs TENN | 25–24 | 44.46 |
| B | BOISE vs TEXAS | 18–44 | 52.82 |
| B | TXTECH vs MIAMI | 33–35 | 59.85 |
| C | APLST vs MTSU | 45–10 | 54.43 |
| C | WMICH vs TXSTSM | 17–65 | 57.02 |
| C | DE vs MIAOH | 9–28 | 54.22 |
| C | TOLEDO vs GAS | 13–21 | 50.53 |
| C | ARIZST vs WASH | 23–41 | 52.54 |
| C | UL vs JAXST | 31–25 | 52.64 |
| C | TXSA vs AF | 7–31 | 49.19 |
| C | STNFRD vs OREGST | 50–35 | 61.79 |
| C | LIB vs NMEX | 20–34 | 47.73 |
| C | WYO vs TULANE | 34–26 | 50.70 |
| C | SDGST vs UNLV | 25–47 | 52.44 |

The next check is the existing E and Q review. Confirm the prior personnel risk, paired alternatives and displayed counts before delivery. The draft test is separate from future performance, official outcomes and scheduled execution.
