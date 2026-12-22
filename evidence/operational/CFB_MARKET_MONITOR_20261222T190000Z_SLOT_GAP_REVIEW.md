# December 22 afternoon Market Monitor • incomplete research handoff
Run CFB_MARKET_MONITOR_20261222T190000Z_SLOT. Observations collected in this invocation and recorded 2026-12-22T19:00:31.452Z. Not a new official decision or replacement card.
 
First failed operation: startup workflow 51142579381, collect job 157941924169 at 18:58:12.848631Z. scripts/cfb_bowl_board.py:92 raised ValueError: unrecognized CBS bowl identity ('50052516', 'NCAAF_20261222_ARIST@WASH'). No CFB_REVIEW_INPUT log line. No REVIEW_INPUT file on main. Publication and verification jobs skipped. Worker source exists but lacks a bound collection/capture; therefore not an official six-market snapshot. Prior Evening 2026-12-22T01:29:06Z bound blob 7c9d5a87c2854a84b367209ffa9cb94f3970003c independently retrieved; confirms event 50052516 is Arizona State–Washington. Official bowl and both school sites confirm Dec22 19:30 CT. Board parser at 89cba65fb13a74b2460a507538a0450f9d0d5286 already has exact Kennesaw/North Texas slug exceptions, row-code aliases, CFP reserved-slot handling and strict two-row validation. This is a known-game alias mismatch, not a new CFP participant or an execution timeout. Proposed separate repair: verify raw CBS team row codes and same event/date/orientation; allow only the proven slug alias, retain all existing gates and fixture identities, test on the captured source, then recover through authorized production route. No code mutation or duplicate run.
 
## Current independent football checks (not a compiled market review)
Morning assessment and card read; v5.4 handoff and TRIP_PLAN read. Trip C 11 official PASS remain closed for additional placement. App State/MTSU and WMU/Texas State prior finals unchanged; Delaware/Miami OH scheduled kickoff 12:30 CT elapsed, no retrospective decision or assumed final (CBS page still marked scheduled). Miami WR Isom, C Manu and defensive starters absent per current tracker. Toledo/GASO: Toledo Blade today reports Robinson and Moses splitting QB duty after Richter and OC departure; reinforces concern with Toledo offense, team total under 20.5 -110 reported by BettingPros, not a new recommendation. ASU/UW: Fette expected, WR Harris/Miller and RT Klemm unavailable, Washington QB continuity; rain risk 80%, prior ASU spread direction weakened, no reopening. Louisiana/JSU: Creel departure limits JSU dual-threat offense, Louisiana personnel losses, indoor; frozen JSU edge is not adjusted. UTSA/AF: Traylor departure, UTSA LT Breland, AF linebacker Fletcher/guard Ashford concerns; option and wind compress possessions; prior under expired. Stanford/ORST: Atkinson portal/availability uncertainty, Dahlen stays for game, Stanford coordinator departure, conflicting retention reports; no renewed ML. Liberty/UNM: coaching losses and center injury, Liberty continuity countercase to prior UNM points. Wyoming/Tulane: Hughes reportedly ready, Jenkins/Harris and defensive departures, Holman uncertain, Tulane OL injury; old ML/over analysis not renewed. SDSU/UNLV: SDSU receiving/CB attrition, UNLV defensive departures; Arnold/Thomas still expected rather than verified, windy venue.
 
Trip D five watches, next morning review before Dec23 09:00 CT desk and departure; original Dec24 13:00 CT ceiling remains. No fresh qualified capture or authorization. Prior morning targets (not afternoon quotes):
- UCF -2.5 or better: named Barnett starter supported by direct Dec16 press conference and Dec19 report; today's Minnesota preview adds strong run-game countercase and UCF pass-defense/OL concerns. Covers today notes Minnesota +3 countercase and argues QB loss may be overpriced. Compare UCF spread versus ML and total once fresh numbers available.
- Virginia–Northwestern over 42.5 or lower: Chiles practicing but no confirmed bowl participation in today's tracker; Virginia OL concerns and Northwestern OC change. Consider NW spread and under if QB/pace deteriorate.
- CMU +3.5 or better: Beamon start and LT Booth portal reiterated; run-game matchup provides case, Marshall near full roster and QB uncertainty temper confidence. Compare ML and total, no renewed quote.
- UNC -6.5 or better: Illinois QB/OL/WR absences, UNC coordinator departure and QB uncertainty; Jordan Shipp reportedly playing. Compare opposing points and under.
- Pitt +5.5 or better: Pitt C/RG losses, QB uncertain; JMU LT and WR losses, RB potential return. Prior +4.5 misses research target. Compare JMU ML and total.
No qualified new parlay; previously listed research combinations remain unquoted and not authorized. No binding number/price limits changed. E/F/Q pending separate scope; no new bracket assignments. Public source pages consulted, but no verified afternoon full slate capture, no combined venue offers and no authoritative publication request. Do not advance canonical pointers or claim fresh market review.
 
Sources checked this run (Dec22):
https://www.actionnetwork.com/ncaaf/2026-college-football-bowl-news-tracker-opt-outs-transfer-portal-injuries-coaching-changes-updates
https://www.sportsbookreview.com/picks/college-football/opt-out-tracker-injuries-transfers-coaching-changes-bowl-games-2026-27/
https://www.toledoblade.com/sports/ut/2026/12/22/cure-bowl-gameday-preview-toledo-football-vs-georgia-southern/stories/20261221007
https://www.bettingpros.com/articles/college-football-bowl-picks-predictions-tuesday-12-22-2026/
https://www.covers.com/ncaaf/moneyline-picks-for-bowl-games-dec-21-to-26-2026
https://www.covers.com/ncaaf/against-the-spread-picks-for-bowl-games-dec-21-to-26-2026
https://www.covers.com/ncaaf/college-football-predictions-bowl-games-dec-22-to-27-week-2026
https://www.weatherscoreboard.com/college-football/
https://www.on3.com/sites/ucf-sports/news/scott-frost-talks-cactus-bowl-preparation-roster-retention-and-more/
https://www.sonsofucf.com/alonza-barnett-iii-is-up-and-ready-to-go-to-start-against-minnesota-in-cactus-bowl/
https://www.thedailygopher.com/minnesota-golden-gophers-football/42310/minnesota-football-rowing-to-ucf-opponent-preview
https://www.ncaa.com/news/football/article/2026-12-22/2026-27-college-football-bowl-game-schedule-scores-tv-channels-times
https://www.radiancetechnologiesindependencebowl.com/arizona-state-to-face-no-22-washington-in-50th-radiance-technologies-independence-bowl/
https://thesundevils.com/news/2026/12/05/sun-devils-earn-third-straight-bowl-bid
https://gohuskies.com/news/2026/12/6/football-uw-to-face-asu-in-50th-annual-radiance-technologies-independence-bowl
https://www.cbssports.com/college-football/odds/FBS/2026/postseason/bowls-17/ (public page readable; not bound to failed worker)
https://www.cbssports.com/college-football/gametracker/preview/NCAAF_20261222_ARIST@WASH/ (direct open inaccessible)
https://github.com/munchie50/cfb-acquisition-bridge/actions/runs/51142579381
