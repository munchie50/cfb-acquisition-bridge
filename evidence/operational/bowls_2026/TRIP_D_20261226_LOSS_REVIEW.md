# Trip D loss review · Saturday, December 26, 2026

**The card made one fragile scoring assumption look like several opportunities.** The strongest error was promoting Minnesota–UCF Over 41.5 without resolving the concern about Minnesota's ability to score. The two Saturday research pairs both depended on that total. The second error was failing to incorporate a new report on Pittsburgh's starting quarterback.

## What the reader saw

The [Friday afternoon review](CARD_D_20261225T200226Z.json) kept Illinois +7 ahead of the Minnesota total. It explained the risk of relying on scoring with quarterback uncertainty. The [Saturday Monitor](../CFB_MARKET_MONITOR_20261226T130000Z_SLOT_REVIEW.md) put the over first. The [8:50 a.m. CT card](CARD_D_20261226T145026Z.json) adopted that order. Illinois improved to +7.5. The over remained 41.5 at −110, its frozen total stayed 48.72, and the card still cited quarterback and pace risks. UCF naming its starter helped one offense. It did not answer how Minnesota would score.

Friday's 2B identified Minnesota scoring as the risk. Saturday's 2B named Illinois the weakest leg, while the same card called the over fragile in season example 4A. The review gave no football reason why Minnesota's risk had receded. The [previous Trip C review](../../scheduler_qa/20261215_recovery/work_cost_plan.md) had already identified a similar failure to carry a downgrade through to the final ranking. Here the prior card was linked correctly, but the change in judgment lacked support.

| Group checked | Minnesota–UCF Over 41.5 | What the count means |
|---|---:|---|
| Saturday pairs shown first • 2B and TOTALS | 2 of 2 | Removing the over leaves no pair in that group. Both also used the Illinois game. |
| First five stored rows | 3 of 5 | The generic display helper counts the first five, including restricted rows. |
| Saturday comparison grid | 11 of 15 | None of those 11 identified the over as weakest. |
| Full Saturday data | 12 of 17 | Includes the spread alternative and the second totals pair. |
| Saturday PDF | 14 of 19 | Two extra target-only examples used the over. The P1 and 2B labels describe one pair. |
| Season group | 5 of 12 | The footer describes this group only. The 2B pair also appeared in the Saturday group. |

Counts overlap. Do not add them. The PDF showed zero playable or conditional bets and warned against combining the UCF spread and total. Even with the warning, the first-ranked watch and both leading pairs emphasized one outcome. The alternative required UCF −2.5 while the cited number was −3.5. Northwestern was single only. There was no qualifying replacement pair at those terms. Keep the alternatives visible with their actual restrictions.

## Football evidence available before kickoff

**Minnesota–UCF.** The [source review](../CFB_MARKET_MONITOR_20261226T130000Z_SLOT_SOURCE_REVIEW.json) had Lindsey leaving and expected replacement Max Shikenjanski coming in with three pass attempts for 50 yards that season. The [evening check](../CFB_EVENING_AVAILABILITY_20261225_1930CT_SOURCE_REVIEW.json) left some participation unresolved. Calm weather and possible defensive absences supported the over. The inexperienced quarterback and a run-heavy game were credible reasons to challenge it.

The frozen total of 48.72 and UCF margin of 6.05 imply about 27.39 for UCF and 21.33 for Minnesota. The 7.22-point gap compares the projection with the line. It does not estimate a win probability. At 27 UCF points, Minnesota needs 15. A 27–14 score would cover UCF −3.5 and lose Over 41.5. At 10 Minnesota points, UCF needs 32. The 8:45 screen offered both directions at 41.5 and −110. The under had a credible case, but the uncertainty alone did not justify flipping to it. The better pregame treatment was to retain Illinois ahead of the over for research, leave the over out of the lead combinations, and keep the UCF spread as an alternative with its missed target disclosed.

[UCF won 24–3](https://gophersports.com/game-center/23517). Minnesota gained 184 yards on 56 plays and converted 3 of 13 third downs. Its only points came from a 56-yard field goal. UCF's first 17 points came on possessions starting at the Minnesota 32, 35 and 45 after a blocked punt, interception and fumbled punt return. See the [drive chart](https://www.espn.com/college-football/playbyplay/_/gameId/401874422). UCF could build a lead on short fields without sustained scoring from either offense. Minnesota scored about 18.33 below its implied projection, accounting for 84% of the 21.72-point total error. This describes the miss. It cannot isolate a quarterback's causal contribution.

**James Madison–Pittsburgh.** The morning Monitor listed an unresolved starter. A [Panther-Lair report](https://247sports.com/college/pittsburgh/article/pitt-football-beau-jackson-starting-quarterback-wasabi-fenway-bowl-294852756/) published at 7:29:29 a.m. CT (13:29:29 UTC in the article metadata) named Beau Jackson. This was after the Monitor and before the final desk check. The card still cited uncertainty. The report warranted a targeted recheck of Pitt scoring and the opposite side given existing line absences. The card displayed the raw over at 50.5 and held Pitt +7.5. It did not recommend Pitt moneyline or rank the over as a preferred single.

[James Madison won 31–17](https://jmusports.com/news/2026/12/26/football-dukes-top-pitt-in-boston-for-second-ever-bowl-win). The teams had 45 points in the third quarter. Pitt missed a short field goal and JMU used 9:42 on a fourth-quarter field-goal drive. At JMU's 31, Pitt needed 19 to beat 49.5. A close miss still exposed the need to distinguish the model direction from the current football assessment. No claim that the missed field goal would have left the rest of the game unchanged.

## Pregame card replay

The existing [weekly grading tool](../../../qa/cfb_weekly_card_qa.py) replayed the frozen cards against all five completed [ESPN events](https://site.api.espn.com/apis/site/v2/sports/football/college-football/scoreboard?dates=20261226&groups=80) observed at 21:49:03 CT and cross-checked with [CBS](https://www.cbssports.com/college-football/scoreboard/). This is manual score-based research. No official outcome admission or Sunday scheduled credit.

| Card version CT | First three ranked games | All five primary markets | Unpriced combinations |
|---|---:|---:|---:|
| [Dec 21, original visit](CARD_D_20261221.json) | 1–2 | 1–4 | 0–3 |
| [Dec 24, 9:31 p.m., Saturday plan](CARD_D_20261225T033113Z.json) | 3–0 | 4–1 | 3–0 |
| [Dec 25, 9:08 a.m.](CARD_D_20261225T150840Z.json) | 2–1 | 2–3 | 2–15 |
| [Dec 25, 2:02 p.m.](CARD_D_20261225T200226Z.json) | 2–1 | 2–3 | 2–15 |
| [Dec 26, 8:50 a.m.](CARD_D_20261226T145026Z.json) | 2–1 | 2–3 | 2–15 |

The first three here use one primary market per game. The PDF also numbered alternatives and pairs. Friday's and Saturday's top-three counts were identical even though their lead picks switched. The Saturday data had 2 of 7 two-leg examples, 0 of 5 three-leg and 0 of 5 four-leg examples win by score. Both winning examples, ALT and P2, carried restrictions. All 17 were official passes with no verified combined price. They overlap heavily. No parlay return or independent sample of 17 can be inferred. The five frozen total directions all favored overs. Only two cleared the displayed lines. This slate cannot justify blanket unders or a model weight change.

## Separate accounting check

[Execution ledger](../CFB_EXECUTION_LEDGER.md) and [money ledger](../CFB_MONEY_LEDGER.md), through CFB_DEC26_D_FINALS_03. Ticket evidence appears only in this accounting comparison. It did not supply inputs to the pregame replay or ranking.

| Lost tickets | What failed | Stakes lost |
|---|---|---:|
| 03, 08, 09 | Over 41.5 was the sole losing selection on both parlays and lost as a single. Ticket 08 matched the pair's points. Ticket 09 added a same-game combination the card warned against. | $40 |
| 06 | James Madison–Pittsburgh Over 49.5 finished at 48. | $20 |
| 05 | Pitt ML and North Carolina −7.5 both lost. UNC opposed the main Illinois lean. One ticket loss. | $5 |

Four wins and five losses on $145 graded. Printed returns $152.40, net +$7.40. The open $5 six-leg ticket falls outside those figures. The repeated over accounts for $40 of $65 in losing stakes and $20 of $25 in losing parlay stakes. The slips show which outcomes were shared. They cannot establish which card the bettor consulted.

## Check for the next visit

The [E](CARD_E_20261226T200220Z.json) and [Q](CARD_Q_20261226T200220Z.json) December 26 afternoon versions are historical comparisons for the new Monday visit. No renewed prices or approvals.

- E1–E5 each have two or three legs. Army +2, Penn State +3.5 and Houston–Oregon Under 58.5 each appear three times. E5 contains all of E2 and all of E4. Only E1 avoids both Army and the under. E1/E4 and E2/E3 share no games within each pair of examples. Keep R1–R3 separate.
- Q1–Q4 include Iowa +10.5 and Wake Forest +3.5 three times each. Q4 contains Q1 and Q2. Only Q3 avoids Iowa and only Q1 avoids Wake. Q1 and Q3 have no games in common. No draft combination avoids both Iowa and Wake.
- Separately, the existing six-leg ticket already includes Army +2, Houston–Oregon Under 57.5, Iowa +10 and BYU +17. Distinguish exact repeats from different numbers that can still lose together. Exposure is information after ranking, never an input to football confidence.

At Sunday staging and Monday's 9 a.m. review, verify new personnel evidence, evidence for any change in preference, and the exact shared selections on the actual leading tickets. Show an independent alternative if supported and say when none qualifies. Preserve prior limits. Compare the card, chat and PDF before delivery. Record whether a weak common leg changed or stayed for a documented football reason. The review reuses existing snapshots and checks. No added job or subscription. The effect on future accuracy remains unproven.

Base revision 919c31563d76f4170f76a8c2f1b5b46d914c5dc5. Saturday data blob ad1c96a1115b49dcfa80e194ed42532a1e9c9f2e. Friday comparison 51304ce46df8a4bdae7426d9c5c8fa3ce6a250e8. PDF reviewed separately, CFB_Trip_D_2026-12-26_AM.pdf, pages 1–2. The pregame review is reproducible using game IDs 401874417, 401874418, 401874419, 401874420 and 401874422 in the card's team order. To undo the reader clarification, remove only the repeated-legs subsection from the trip plan and refresh its index binding. Preserve the dated analysis and all frozen evidence.
