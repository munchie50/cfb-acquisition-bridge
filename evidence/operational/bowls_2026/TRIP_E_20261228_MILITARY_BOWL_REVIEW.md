# Military Bowl review • December 28, 2026

**One weak lean drove four ticket losses.** The independent Trip E card put Virginia Tech second and called it the weakest leg on three of four featured parlay examples. The final writeup explained the value of a bigger spread. It never explained why the matchup risk that kept Tech out of the leading combinations on Sunday was now tolerable three times. The [official review](../CFB_MARKET_MONITOR_20261228T130000Z_SLOT_REVIEW_3.md) retained PASS. The way the companion ranked and reused the pick warrants review in its own right.

## What changed before kickoff

| Evidence, Central time | Primary spread in the comparison | Assessment |
|---|---|---|
| [Dec 26, 8:50 a.m.](CARD_E_20261226T145026Z.json) | Army +2, first | Option against a depleted front. Army guard uncertainty. |
| [Dec 27, 9:07 a.m.](CARD_E_20261227T150724Z.json) | Army +1.5, fourth | Lean survived a weaker number. |
| [Dec 27, 2:02 p.m.](CARD_E_20261227T200223Z.json) | Virginia Tech +2.5, fourth | Below the +3 target. Option and wind kept Tech out of the leading combinations. Army −2.5 was outside the old Army window. |
| [Dec 28, 9:01 a.m.](CARD_E_20261228T150126Z.json) | Virginia Tech +3.5, second | Covering a field goal improved the bet. The option and wind remained concerns. Army −3.5 was assessed separately. |
| [Dec 28, 11:35 a.m.](CARD_E_20261228T173555Z.json) | Virginia Tech +6, second | Low confidence, WATCH. The risk section cited Army’s run game, the wind and three missing Tech starters. The case for Tech relied on the extra points. |

At +6.5 a six-point loss wins and a seven-point loss still loses. That difference matters. It does not establish that Tech could force enough stops to stay within one score. The old Army +2 was gone. A defensive case for Army did not automatically make laying the new number attractive. The defensible reader treatment was to keep Tech visible as a speculative single and leave it out of repeated leading combinations.

The [7 a.m. assessment](../CFB_MARKET_MONITOR_20261228T130000Z_SLOT_REVIEW_2.md) had already connected personnel and weather to Army’s advantage. The [11:35 card](CARD_E_20261228T173555Z.json) marked Tech weakest in E2B, E2C and E3A. E2A avoided the game. Among the three separate held examples E-H1 also used Tech. On the [combined visit card](VISIT_EQ_TOP10_20261228T173555Z.json), Tech ranked fourth and appeared in L3B, L4A, L5A and L5B. Both five-leg examples therefore shared the risk. Different books and half-points did not diversify it. These are overlapping examples, not additional purchases.

## What the football evidence said

- [Virginia Tech’s own pregame report](https://hokiesports.com/news/2026/12/23/roth-report-bowling-in-annapolis-hokies-hope-to-end-2026-on-high-note) put Army’s rushing average at 309 yards and its season low at 180. Tech was 0–4 straight up when conceding more than 150. That is a matchup warning, not a four-game spread record. [Tech’s run defense](https://www.si.com/college/virginiatech/football/five-virginia-tech-players-with-the-most-to-prove-in-the-postseason-01m927ghxgss) had gone from 93.4 yards allowed per game through the Clemson win to 210.3 over four November losses. [All-ACC tackle Kemari Copeland opted out](https://www.si.com/college/virginiatech/football/full-game-preview-and-score-prediction-for-virginia-tech-football-vs-army-military-bowl-01maxp2z46tf) and Tech had just dismissed its defensive coordinator.
- The strongest case for Tech was [Army’s vulnerable defense](https://techsideline.com/article/2026/12/22/game-preview-virginia-tech-faces-army-military-bowl) against a team that had averaged 272 passing yards. Army had yet to face a Power Four opponent. But rain and wind threatened the pass game, and any empty possession was costly. [Army had converted 80% of fourth downs and scored TDs on 27 of 35 red-zone trips](https://goarmywestpoint.com/documents/download/2026/12/19/Games_Notes_vs._Virginia_Tech.pdf). Long drives could still produce a blowout.
- [CBS game log and box score](https://www.cbssports.com/college-football/gametracker/NCAAF_20261228_ARMY@VATECH/) show TD drives of 80, 75 and 72 yards to start. All four first-half Army touchdown drives reached fourth down, one extended by a Tech offside. A late first-half punt turnover supplied a four-yard field after three long scores. Army ran for 341 yards, converted 5 of 6 fourth downs and ran 67 plays to Tech’s 45. Tech averaged more yards per play, 6.2 to 5.8, yet went 1 of 7 on third down and 0 of 2 on fourth. Possessions and finishing separated them. [Final](https://www.cbssports.com/college-football/scoreboard/FBS/2026/postseason/bowls/) Army 34, Virginia Tech 18.

## What the frozen forecast missed

The [Dec 7 snapshot](../../audits/CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json), game 401874423, implied Tech 26.70 and Army 25.66. Tech’s outright win probability was 51.74%. The model overshot Tech by 8.70 and undershot Army by 8.34. Those errors nearly canceled in the total, off 0.36, while the margin missed by 17.04. The [input history](../../audits/CFB_BOWL_OPENING_20261207/challenger_b_2026_refresh_chronology_audit_v1_246.csv) ended Nov 28 for both teams. Army had 11 prior games, excluding Bryson Luter’s 188 yards against Navy on Dec 12. That performance was available for the manual review. There is no evidence a refresh alone would have fixed the pick.

Provisional comparison of the [24 matched Sunday finals](../CFB_WEEKLY_QA_20261227_0900CT_WORKER_WEEKLY_FINDINGS.json) plus this final. Use the side with more than 50% outright win probability. Average absolute errors are points. Lower Brier scores indicate better probability estimates.

| Games grouped by Central date | Correct winners | Margin error | Total error | Brier |
|---|---:|---:|---:|---:|
| Dec 15–19 | 7/9 | 11.62 | 7.99 | 0.177 |
| Dec 21–26 | 9/15 | 17.64 | 13.28 | 0.240 |
| Dec 21–28 including Army | 9/16 | 17.60 | 12.48 | 0.242 |

The last two rows overlap. The deterioration was visible before the Military Bowl. It is uneven, with margin error improving from 19.24 on ten matched Trip C games to 14.42 on five Trip D games. The [Sunday identity exception](../CFB_WEEKLY_QA_20261227_0900CT_CARD_LEARNING_ADDENDUM.md) for Arizona State–Washington remains excluded from model metrics. Its real tickets remain graded. These short, different slates cannot establish a lasting model change.

## Real tickets and concentration

[Execution](../CFB_EXECUTION_LEDGER.md) and [money](../CFB_MONEY_LEDGER.md) are downstream accounting. Group tickets by the date they became decided, including older parlays on their first losing or last winning leg. Use printed returns by score. Open stakes, deposits and collection transfers have no effect on net.

| Central dates | Singles | Parlays | Graded stake | Net |
|---|---:|---:|---:|---:|
| Dec 14–20 | 9–1, +$72.45 | 5–1, +$151.40 | $124.00 | +$223.85 |
| Dec 21–27 | 10–5, +$81.40 | 2–8, −$22.45 | $355.00 | +$58.95 |
| Dec 28 through Army | 0–1, −$20.00 | 0–3, −$30.00 | $50.00 | −$50.00 |

The current partial result is below the previous recorded weekly low of −$17.85 on November 21. See the [earlier ticket history](../../audits/CFB_2026_SEASON_BETTING_REPLAY_BACKFILL_20261111.md) and December 16 ledger reconciliation. This compares dollars with completed weeks at different stake levels. It does not rank first games or predict the final week.

Three Dec 17 parlays (09, 10, 12) shared Cincinnati +16.5 and a BYU side, winning $124.80 net on $12.00. The same dependence magnified losses later. Since December 21 three selections eliminated 11 of 17 losing tickets and $130 of $200 in losing stakes. Each ticket below appears once. These sums measure exposure, not savings guaranteed by changing the cards.

| Losing selection | Tickets by issue date | Stakes eliminated |
|---|---|---:|
| Arizona State +9 | Dec 20 • 06, 14, 15, 16 | $40 |
| Minnesota–UCF Over 41.5 | Dec 26 • 03, 08, 09 | $40 |
| Virginia Tech +6.5 | Dec 28 • 02, 11, 12, 13 | $50 |

Tech accounted for $30 of $45 in new parlay stakes. The three losing parlays formed two pairs and their three-leg combination. The earlier Army +2 win pays nothing by itself. Remaining overlap includes Penn State +4.5 on $40 and Houston–Oregon Under 60.5 on $30, sharing the $10 ticket 10. Across both Houston markets and the older Under 57.5, $50 of live stakes touch Houston–Oregon. Those amounts overlap. No new bet is required to address the loss.

## Verification and next review

The [existing card procedure](../../CFB_ROUTINE_V5_4_WEEKLY_CARDS_20261221.md#when-a-side-weakens-or-fails) already calls for a reason to restore a side and repeat it. At the next card review compare the last football objection with the actual featured mixes and the strongest version without the disputed leg. Check across lengths and books. A better number needs an explanation of how it covers the specific risk. Keep the lean visible if that case falls short. This uses the saved review and requires no new task. Any effect on future performance remains unproved.

The [weekly replay](../../../qa/cfb_weekly_card_qa.py) processed nine earlier E snapshots. The full 11:35 E and combined visit replays rejected repeated selections at different books for 401874425 and 401874426 respectively. Independently grading the exact Tech rows gave losses at +5.5 and +6 on both boards. Army +2 and +1.5 on earlier boards won. The last snapshots were inspected by game ID and leg, without editing them. The weekly helper also defers mixed pending and losing combinations. Real ticket losses here use the execution ledger’s first-loss treatment. Retain the multi-book replay issue for QA. No hypothetical parlay return, verified closing price, official scorecard admission, model adjustment, schedule change or restart of paused work.
