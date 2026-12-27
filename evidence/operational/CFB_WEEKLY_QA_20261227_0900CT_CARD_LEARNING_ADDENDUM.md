# Sunday Weekly QA — v5.4 card learning addendum — 2026-12-27

Run CFB_WEEKLY_QA_20261227_0900CT. Append-only research, no change to worker closure, accepted forecasts, publication, or execution ledger. Worker closure blob 41e5dda0cf623f0d6a756ef09b9073ec9837be09, findings 2d9ee017250129aa63144e27e5b4e54dfd9f32fb; all four output bindings verified. Worker classification RUN_INCOMPLETE.

## Scope and sources
Only newly resolved Trip D (five Dec 26 games) graded. E/Q/F and later scopes have no newly eligible finals. Used the documented checks of [weekly card grader](../../qa/cfb_weekly_card_qa.py) in authenticated connector JS, not Python execution; reused [Saturday loss review](bowls_2026/TRIP_D_20261226_LOSS_REVIEW.md) and exact immutable card evidence. Directed teams, fixture ID, kickoff, quote/snapshot order, expiration, duplicate selection/rank, price validity, and unique cross-game combinations checked. Finals from [worker findings](CFB_WEEKLY_QA_20261227_0900CT_WORKER_WEEKLY_FINDINGS.json), independently corroborated by [CBS](https://www.cbssports.com/college-football/news/college-football-bowl-games-2026-scores-schedule-live-updates/live/) and [Bowl Season](https://bowlseason.com/sports/bowl/schedule/). Scope binding [Saturday D](bowls_2026/CARD_SCOPES_20261224_SATURDAY_D.json) blob ca7a89167f60badf02e53042a7c0823e789cbca7. Research grade only, not canonical scorecard admission. No verified actual departure or exact qualified recheck of held offers recovered; available holds UNKNOWN, not zero or confirmed misses. No execution evidence used for grading.

## First and last predeparture snapshots (not certified timely official decisions)
Historical lineage deadline Dec 24 19:00 UTC remains unverified for all five; subsequent separate Saturday reader window ends Dec 26 15:00 UTC. Dec 23/24 after-cutoff versions not treated as timely. The first original card, last before original lineage deadline, first rescheduled Saturday research card and final Saturday research card are distinct.

| Snapshot (UTC) | Top 3 W-L | Top 5 / Top 10 W-L | Ranks 11–20 | All singles W-L | Parlay W-L |
|---|---:|---:|---|---:|---:|
| [Dec 21 19:17](bowls_2026/CARD_D_20261221.json) | 1–2 | 1–4 | absent | 3–5 | 0–3 |
| [Dec 24 15:04](bowls_2026/CARD_D_20261224T150451Z.json) | 1–2 | 1–4 | absent | 2–5 | 0–1 |
| [Dec 25 03:31](bowls_2026/CARD_D_20261225T033113Z.json) | 3–0 | 4–1 | absent | 5–4 | 3–0 |
| [Dec 26 14:50](bowls_2026/CARD_D_20261226T145026Z.json) | 2–1 | 2–3 | absent | 6–4 | 2–15 |

Exact respective blobs 87d62e6bcdb194a85da35c2c69279c4e4fbf6dca, 63596b434a759aaa2fb730d10da64754fac44329, 4037fd848ada4b99eaa88326201dc88929a86ad0, ad1c96a1115b49dcfa80e194ed42532a1e9c9f2e. Five primary ranks only; no forced missing ranks. Groups overlap, not independent samples.

## Same-game changes
| Game | Original first | First Saturday | Last Saturday |
|---|---|---|---|
| UCF–Minnesota | UCF -2.5 W | UCF ML W | Over 41.5 L |
| Illinois–UNC | UNC -6.5 L | Illinois +7 W | Illinois +7.5 W |
| Northwestern–Virginia | Over 42.5 L | Over 42.5 L | Northwestern -3 W |
| JMU–Pitt | Pitt +5 L | JMU ML W | Pitt +7.5 L |
| Marshall–CMU | CMU +3.5 L | Marshall ML W | CMU +4.5 L |

No ranked game added/dropped. Four of five first-to-last Saturday primary market/side choices changed, one improved its number without changing direction. Three winning first-Saturday selections switched to losing selections, one loss switched to win. Original first vs final ranks improved from 1–4 to 2–3, but within the rescheduled Saturday window fell from 4–1 to 2–3. This is outcome evidence, not proof that the earlier card was executable or that changing sides is intrinsically bad. Review the previously recorded fragile Minnesota scoring assumption and missed Pitt starter update, not another full research crawl. No model weight changes.

## Market, status, hypothetical return at saved odds
All rows, including alternatives; hypothetical $5 per priced row at saved mixed-book display odds, not qualified venue offers. No actual stake or CLV inference. First original: spreads 2–3, overs 0–2, ML 1–0; 8 WATCH, 3–5; net -$13.67 on $40. Last original deadline: spreads 2–3, overs 0–2; 5 WATCH (2–3), 2 PASS (0–2); net -$15.10 on $35. First Saturday: spreads 2–3, over 0–1, ML 3–0; 5 WATCH (3–2), 4 PASS (2–2); net -$1.85 on $45. Last Saturday: spreads 3–2, overs 1–2, ML 2–0; 10 PASS (6–4); net +$12.47 on $50. No BET/BET IF rows in these snapshots. Top five hypothetical net original -$15.83, last original -$15.00, first Saturday +$8.15, last Saturday -$5.73 (each $25). Top three respectively -$5.83, -$5.00, +$10.14, +$4.27 (each $15). Under rows absent. These amounts are research only; no verified departure, venue availability, or actual missed/avoided wager count. All six winning held final-card rows are score-based hypotheses, not six proven missed bets. No verified same-book combined quotes or parlay returns.

Final Saturday 2-leg 2–5, 3-leg 0–5, 4-leg 0–5, 5-leg absent. ALT and P2 won by score, both restricted. Minnesota–UCF Over 41.5 and Illinois +7.5 each in 12/17 stored combinations; Northwestern spread 9/17, Pitt and CMU spreads each 7/17. Two displayed preferred pairs both relied on Minnesota scoring; overlap from the already saved loss review is not additive. Preserve independent alternatives and carry weak-leg reasoning across all displayed lengths under the new v5.4 amendment. No new recommendations.

## Remaining independent QA
Both Saturday Monitor slot closures independently fetched and matched findings: 07CT b4ffd55b39f5e5d33f7b1700faf792c5e3b84142, 13CT 14a6779215332d226c1761052758860511e62ab6, each RUN_PASS. Timeliness still 16/25 verified on time (all manual), 4 confirmed misses, 5 unverified, 15 pending. No historical deadline renewal.
25 elapsed postseason fixtures; 24 calculated, not yet canonically admitted. Washington–Arizona State 41–23 confirmed by [CBS final](https://www.cbssports.com/college-football/gametracker/playbyplay/NCAAF_20261222_ARIST%40WASH/) and [official bowl results](https://bowlseason.com/sports/bowl/schedule/). Original [binding](../audits/CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json) is 401874411 / CBS 50052516 / ARIZST@WASH, kickoff 2026-12-23T01:30Z. CBS final uses ARIST@WASH while original ARIZST@WASH is scheduled-only in retrieved page; numeric alias equivalence remains unverified. Retain unresolved identity and canonical admission gaps, owner Weekly QA. No replacement identifier guessed.
Startup verified but scheduler history lookup failed with TypeError: Cannot read properties of undefined (reading 'find'); invocation id and scheduled_for null. Do not claim scheduler attribution is independently matched. Worker closure preserved.
