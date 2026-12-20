# Week 16 learning review · December 20, 2026
## What the first nine bowl games teach us

**The most useful change is to revisit a specific bet when it reaches its trigger.** Cincinnati moved past the spread that explained the original PASS. BYU's moneyline became attractive on a game whose original PASS discussed the total. Both appeared on the analyst card while their official game decisions still said PASS. The next review should say what the remaining football concern is, or send a supported change to Market Monitor before the price expires.

Companion to the [Sunday learning review](CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-12-20_WEEK16_R1.md). Evidence through 1:38 PM CT on [the December 20 snapshot](https://github.com/munchie50/cfb-acquisition-bridge/tree/e0755955081971b36caadb1464db3c82f15a1685). All times below are Central. The [rolling scorecard](operational/CFB_WEEK16_OFFICIAL_OUTCOME_QA_20261220_R1.json) has 9 verified finals and 31 pending games. This is a descriptive evaluation of the [December 7 prospective S0 forecasts](audits/CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json). Champion evaluation, cash accounting and official recommendation credit are outside this analysis.

## Forecast check

I matched all nine original game IDs, ordered teams, exact prediction strings, kickoff times and live CBS IDs to the scorecard. North Texas–Buffalo links the original CBS event 50052503 to 50055083. Each first retained CBS comparison uses the displayed home handicap with the sign reversed to express home margin. Those mixed-book observations were collected 155 seconds after the forecast freeze. No closing-line or execution inference follows. [First retained board](audits/CFB_BOWL_OPENING_20261207/opening_markets.json)

| Nine full games | S0 | First retained CBS display |
|---|---:|---:|
| Mean absolute error in margin | 11.62 | 8.33 |
| Games closer to the actual margin | 2 | 7 |
| Mean absolute error in total | 7.99 | 9.17 |

Using the away spread instead gives the same 8.33 average error. Using either the over or under line separately gives 9.17. The forecasts got 7 winners right with a Brier score of 0.1771. Three games accounted for 71.0% of the absolute margin error. The other six averaged 5.06 points of error. The CBS margin advantage shrinks to 1.73 points if Texas is removed. Fresno and FAU were large misses for both forecasts.

**Totals sensitivity.** S0 averaged 4.29 points below the final. Removing North Texas–Buffalo reduces that to 1.82. Texas Tech–Miami was 20–20 after four quarters and 35–33 after two overtimes. Using regulation for that game alone reduces the nine-game shortfall to 1.18. Removing both games leaves a 0.91 shortfall over seven. Combining the regulation substitution with removal of Buffalo flips the sign to 1.68 points high over eight. These are sensitivity checks. Full-game grades include overtime. The case for raising every total is weak. [Texas Tech scoring by quarter](https://texastech.com/sports/football/stats/2026/miami/boxscore/22124)

## Four game reviews

I used the archived trip records to establish what the analyst considered. The dated team previews below show what was publicly available by the trip deadline. This review recovered those pages afterward. Actual participation and drive results are postgame evidence.

**North Texas 44, Buffalo 35.** The 54.91 projection missed by 24.09. The advance review already identified pace and a possible return of the passing game as threats to the under. Buffalo's December 11 preview listed North Texas back Jahiem White at 1,483 rushing yards and 16 touchdowns. The starter and line questions were still open. [Advance review](operational/CFB_BOWL_BATCH_A_20261207_PRETRIP_CARD.md) · [Buffalo preview](https://ubbulls.com/news/2026/12/11/bulls-to-face-north-texas-in-frisco-football-classic-on-tuesday)

- There were 930 yards on 143 plays, 6.50 yards per play and seven offensive touchdown drives of at least 75 yards. White scored on an 80-yard run. Each team threw three interceptions.
- Buffalo's interception return and kick produced seven points. North Texas scored 17 on drives starting at the Buffalo 48, 12 and 31. Those 24 points describe scoring circumstances. Subtracting them would assume ordinary starts yielded zero.
- The chart has 15 North Texas possessions and 14 Buffalo possessions after merging Buffalo's third-quarter fragments at 6:28. A defensive interference penalty erased the apparent change of possession. The drive went 85 yards from the Buffalo 15. Excluding two half-ending kneel series leaves 27 possessions. Check explosive ability alongside likely possessions and short-field risk before backing a narrow under. [Gamebook and play-by-play](https://ubbulls.com/sports/football/stats/2026/north-texas/boxscore/8599) · [Buffalo recap](https://ubbulls.com/news/2026/12/16/bulls-fall-to-north-texas-in-frisco-football-classic)

**Fresno State 38, South Alabama 7.** S0 favored Fresno by 2.94. South Alabama's tackle and guard uncertainty was documented before the trip. Fresno's December 8 report identified Dylan Hampsten with six sacks and 10.5 tackles for loss. Pairing the named rusher with the uncertain blockers gave a specific reason to discount the underdog. Fresno's quarterback change was reported on game day after the trip deadline. [Personnel review](operational/CFB_MARKET_MONITOR_20261212T030350Z_MANUAL_BOWL_PERSONNEL_RECONCILIATION.md) · [Fresno preview](https://gobulldogs.com/news/2026/12/8/football-bulldogs-earns-pac-12-all-conference-honors-in-first-season-of-new-league) · [Quarterback report](https://gvwire.com/2026/12/16/fresno-state-to-change-quarterbacks-starting-khristian-martin-for-san-juan-bowl/)

Fresno led 394–347 in total yards and 5.6–5.3 per play. Three touchdowns followed starts at the South Alabama 35, 30 and 37 after a failed fourth down, a fumble and an interception. South Alabama converted one of seven fourth downs. Hampsten had three of Fresno's five sacks. A slight yardage edge became a 31-point win through pressure, field position and failed conversions. The full margin would overstate the repeatable yardage advantage. [Drive chart](https://usajaguars.com/sports/football/stats/2026/fresno-state/boxscore/11842) · [Fresno recap](https://gobulldogs.com/news/2026/12/16/football-bulldogs-roll-past-south-alabama-to-win-transperfect-san-juan-bowl)

**UConn 42, Florida Atlantic 17.** S0 had UConn by 0.11 and gave FAU a 52.60% win probability. That conflict deserved attention before relying on FAU's price. The trip review flagged interim play calling and protection. UConn had held three straight opponents below 100 rushing yards. It outrushed FAU 175–75. FAU went 3 of 13 on third down and 1 of 4 on fourth, scored on two of four red-zone trips and took 86 penalty yards. UConn scored on all three red-zone trips. Compare drive conversion and rushing matchups before assigning the margin to coaching. [UConn preview](https://uconnhuskies.com/news/2026/12/15/football-huskies-ready-for-bowl-match-up-with-florida-atlantic) · [Box score](https://uconnhuskies.com/sports/football/stats/2026/florida-atlantic/boxscore/26142)

**Texas 44, Boise State 18.** S0 had Texas by 4.70 against 20.5 on the first board. Boise averaged 214.1 rushing yards and allowed 0.77 sacks per game. Texas allowed 100.8 rushing yards per game. Both teams ran 71 plays. Texas led 205–38 on the ground and 6.4–4.5 in yards per play. Texas had one sack. Boise lost its starting quarterback during play. The results support checking run dependence against opponent quality. The injury and the degree of schedule adjustment remain separate uncertainties. [Boise notes](https://texaslonghorns.com/documents/download/2026/12/14/2026-12-19_Boise_State_Football_Game_Notes_at_Texas.pdf) · [Texas defense](https://texaslonghorns.com/news/2026/12/11/no-5-football-trio-named-to-walter-camp-first-team-all-americans) · [Box score](https://texaslonghorns.com/sports/football/stats/2026/boise-state/boxscore/24055) · [Boise recap](https://broncosports.com/news/2026/12/19/no-12-broncos-fall-to-no-5-longhorns-in-first-round-of-college-football-playoff)

## Decision audit at the trip deadlines

All nine games first received a saved official PASS on December 14 at 5:55:19 PM. Trip A missed its 1 PM deadline by 4 hours 55 minutes. Trip B had a decision on file 67 hours before its December 17 deadline. A saved decision proves publication timing only. [Decision ledger audit](audits/CFB_WEEK16_20261220_MANUAL_DECISION_TIMELINESS_READBACK.json)

### Trip A · three late publications

| Game | Evidence available before the deadline | Assessment |
|---|---|---|
| Kennesaw State–Tulsa | Tulsa −6.5 had 0.95 points of cushion. A quarterback change was reported. | Thin advantage. PASS was defensible. The late touchdown and two-point conversion produced a six-point win. |
| North Texas–Buffalo | Buffalo +11.5 was conditional until December 8 at 7 AM. The number reappeared while quarterback and blocking questions remained. | Expired. Buffalo covered by 2.5 and lost outright. The spread and moneyline had different cases. |
| South Alabama–Fresno | South Alabama +3.5 on December 12 fell short of the +7.5 watch number with both blocking and staffing uncertainty. | The number and matchup supported a hold. The later margin adds no pregame evidence. |

[December 12 recheck](operational/CFB_20261212_MANUAL_BOWL_MARKET_PERSONNEL_RECHECK.md) · [Tulsa gamebook](https://tulsahurricane.com/sports/football/stats/2026/kennesaw-state/boxscore/16518)

The [December 7 advance card](operational/CFB_BOWL_BATCH_A_20261207_PRETRIP_CARD.md) had seven ranked ideas across three games. Using the first price printed for each, Buffalo +11.5 at −112 won by score, +$4.46 on a hypothetical $5. All six close passes lost, −$30 on $30. They were South Alabama +6.5 at −110, Buffalo ML +330, North Texas–Buffalo under 58.5 at −110, Tulsa −6.5 at −115, Kennesaw–Tulsa over 52.5 at −110 and South Alabama ML +180. These linked outcomes illustrate why dropping every PASS restriction would be costly. Their prices are December 7 observations, separate from the December 14 deadline.

### Trip B · six timely PASS decisions and seven analyst ideas

The [December 17 card](operational/CFB_MARKET_MONITOR_20261217T151425Z_MANUAL_BOWL_CARD_2.md) used 9:19 AM quotes, published at 9:20 and required refreshing by 9:34. The [review](operational/CFB_MARKET_MONITOR_20261217T151425Z_MANUAL_REVIEW_2.md) described the football risks. The [afternoon source](operational/CFB_MARKET_MONITOR_20261217T190000Z_SLOT_REVIEW_INPUT.json) arrived 40.57 seconds after 1 PM. The [2 PM board](operational/bowls_2026/TRIP_B_20261217_1401CT_WINDOWS.json) recorded expiry. Whether an eligible price was available at the counter remains unknown.

| Quoted idea | Pregame judgment | Score result | Hypothetical net on $5 |
|---|---|---:|---:|
| Cincinnati +16.5 −110 | Reached +14.5 and −110. The original +14 concern was resolved. QB, protection and secondary concerns remained provisional. Reassess this spread. | W | +$4.55 |
| BYU ML −102 | Met −105. S0 55.53% against 50.50% break-even. Indiana line absences favored BYU, returns provisional. The original total rationale left the ML decision unclear. | W | +$4.90 |
| Iowa–Tennessee over 36.5 −110 | Recheck. Met the number and −114 floor. Personnel losses and possession risk remained. | W | +$4.55 |
| FAU ML +112 | Recheck. Price met the target. Staff uncertainty and conflicting margin and winner signals reduced conviction. | L | −$5.00 |
| UConn–FAU under 68.5 −105 | Recheck. Price improved to the floor. One touchdown could consume the 6.52-point cushion. | W | +$4.76 |
| Boise State +19 −108 | Missed +20. Opponent quality and protection concerns justified caution. Even +20 loses by six. | L | −$5.00 |
| Texas Tech +8.5 −110 | Eligibility and forfeit risk blocked both sides. On-field comparison only. | W | +$4.55 |

Cincinnati's JC French played and Cole Tabb ran for 146 yards. BYU's LJ Martin played, and a 100-yard interception return contributed seven points. Both outcomes include events unavailable at decision time. Iowa's winning touchdown came with 2:35 left. [Cincinnati recap](https://gobearcats.com/news/2026/12/18/cincinnati-falls-to-no-13-alabama-in-union-home-mortgage-gasparilla-bowl-37-27) · [BYU recap](https://byucougars.com/news/2026/12/18/no-8-byu-makes-cfp-statement-with-31-21-win-over-no-9-indiana) · [Iowa recap](https://hawkeyesports.com/news/2026/12/19/hawkeyes-hold-off-tennessee-in-cfp-debut)

| 9:19 AM comparison | W–L–P | At risk | Net | Return |
|---|---:|---:|---:|---:|
| Analyst terms met | 2–0–0 | $10 | +$9.45 | +94.5% |
| Recheck | 2–1–0 | $15 | +$4.31 | +28.7% |
| Held or blocked | 1–1–0 | $10 | −$0.45 | −4.5% |
| All seven | 5–2–0 | $35 | +$13.31 | +38.0% |
| Sensitivity excluding Texas Tech | 4–2–0 | $30 | +$8.76 | +29.2% |

The seven rows break down into spreads 2–1 (+$4.10), totals 2–0 (+$9.31) and moneylines 1–1 (−$0.10). The two FAU outcomes share a game. The [9:05 board](operational/bowls_2026/TRIP_B_20261217_0905CT_WINDOWS.json) also went 5–2, +$13.09. Cincinnati moved from +15.5 −108 to +16.5 −110, costing eight cents on a win. The Boca under improved from −112 to −105, adding 30 cents. No outcome flipped. The [9:19 update](operational/bowls_2026/TRIP_B_20261217_0919CT_WINDOWS.json) gained 22 cents overall and lost eight cents on the two in-window rows. All figures use $5 hypothetical singles and individual cent rounding. The official PASS set has zero bets and undefined return. These screens include watch cases and earn zero actual execution credit.

## Trip C comparison fixed before kickoff

The first comparable trip-only board is the [10:57 AM capture](operational/bowls_2026/TRIP_C_20261220_1057CT_TRIP_ONLY_WINDOWS.json), assembled at 11:01. The [11:17 AM deep review](operational/bowls_2026/TRIP_C_20261220_1117CT_DEEP_REVIEW.json) is the last independent trip-only ranking found before 1 PM. Earlier boards mixed in later trips. All 11 games are pending. Both top tens cover the same ten games. Each omitted App State–Middle Tennessee. All numbers are archived observations.

| Matchup | Early rank and bet | Later rank and bet |
|---|---|---|
| Delaware–Miami (OH) | 5 · Miami +3 −118 | 1 · Miami +3 −116 |
| UTSA–Air Force | 1 · Under 54.5 −108 | 2 · UTSA +10 −111 |
| Toledo–Georgia Southern | 4 · Under 53.5 −110 | 3 · Under 54.5 −116 |
| Arizona State–Washington | 3 · ASU +8.5 −108 | 4 · ASU +9 −105 |
| Western Michigan–Texas State | 7 · WMU +13.5 −108 | 5 · WMU +14 −108 |
| Wyoming–Tulane | 2 · Wyoming ML −130 | 6 · Wyoming ML −128 |
| San Diego State–UNLV | 6 · UNLV ML −130 | 7 · UNLV ML −126 |
| Stanford–Oregon State | 8 · Oregon State ML −125 | 8 · Over 64.5 −108 |
| Liberty–New Mexico | 9 · New Mexico +3.5 −120 | 9 · New Mexico +3.5 −118 |
| Louisiana–Jacksonville State | 10 · Louisiana −2.5 −122 | 10 · Louisiana −2.5 −121 |

Eight choices stayed on the same side and market. Of those, five changed price alone and three changed points. A 54 total in Toledo flips loss to win, an ASU loss by nine or WMU loss by 14 flips loss to push. UTSA and Stanford switched markets. Compare those changes separately. UTSA −111 missed the original price limit. Personnel holds and status labels remain attached. The [1:20 PM Monitor card](operational/CFB_MARKET_MONITOR_20261220T190000Z_SLOT_BOWL_CARD_2.md) records the noon-hour observations and subsequent expiries. The three conditionals expired without renewal and UNLV was PASS. The 2 PM changes-only window is still ahead at this checkpoint. Compare any later saved movements as operational information only.

The first 16 example combinations used 49 leg slots but only 11 distinct card rows across eight games. The later 18 used 54 slots but only 13 distinct rows across eight games. Wyoming fell from ten appearances to five. Toledo and UTSA each appear in eight later combinations. Grade an exact selection once per board. A different line is a paired observation. All 34 combinations lack verified combined prices. Leave profit ungraded and keep the two boards separate.

## Next Weekly QA readback

Run the [read-only replay](../qa/cfb_week16_trip_replay.py) from the repository root against the verified current recovery index. Use `PYTHONPATH=scripts python3 qa/cfb_week16_trip_replay.py evidence/CFB_ENGINE_CURRENT_RECOVERY_INDEX_v1_355.md` to reproduce this snapshot. For subsequent games supply the accepted successor index selecting the updated Week 16 rolling scorecard. The replay uses the existing [paired singles grader](../scripts/cfb_grade_paired_straights.py) and exact archived source blobs. I checked the two Trip B populations, the ten matched pairs, missing scores, mismatched outcome identities, duplicate games, changed source bytes and loss-to-push arithmetic. Zero pending Trip C rows received a return.

1. **Decision quality.** Count cases where an analyst term became available despite an earlier PASS. Check whether the exact market got a fresh, timestamped disposition before expiry. Compare all such cases with their holds, including losses. A venue check alone cannot settle an unresolved personnel question. This uses the existing review window.
2. **Rank and market choice.** After matched results, compare top three with ranks four through ten, whole boards and market groups at the saved numbers. Score replacements separately from line and price changes. Keep pending outcomes open. If gains disappear after removing one game or counting overlapping legs once, treat the improvement as inconclusive.
3. **Large disagreements.** In Trip C, Oregon State has the largest opening margin gap. S0 favored it by 13.77, the first CBS home spread implied 1.5 and the archived opponent-adjusted comparison favored it by 2.36. Test the direction against all 11 after finals. A smaller disagreement is no proof of safety, as the Fresno and FAU results show. For future comparable slates recover opponent-adjusted rushing, line availability and conversion evidence before the trip. Evaluate whether it reduces error after separating turnovers, field position and overtime. Retain the existing forecast weights pending prospective evidence.

The [original Weekly QA receipt](run_receipts/CFB_WEEKLY_QA_20261220_0900CT_RUN_CLOSURE.json) remains incomplete. This supplemental review supplies descriptive evidence and a reproducible comparison. The independent Monitor publication, previous trip deadlines and actual ticket results retain their own authority.
