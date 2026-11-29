# Week 14 census and frozen lineage reconciliation

Status: QA_EVIDENCE_VERIFIED / PRODUCTION_ACTIVATION_HOLD. Manual review began 20261129T202529Z UTC. Pinned main a71b886022046123c6786df4d15e26484d6106f4. Reused the ten directed fixtures and kickoff queue from evidence/operational/CFB_WEEK14_NOV29_MARKET_MONITOR_ROLLOVER_PREP.md (94f2fdd9bd1203f92d180fdbe63a1a1ccea68f47). Fresh CBS scoreboard scrape 01a228fc-5f1c-747c-95c9-219f58f9d43f retained the ten fixtures. Mountain West explicitly confirms North Dakota State at New Mexico on Dec. 4 at 7 p.m. MT / 8 p.m. CT at University Stadium. The dedicated CBS schedule omission is a source-view discrepancy, not a reason to drop the fixture from the observed census. Conference USA and Liberty confirm the first kickoff, Jacksonville State at Liberty, Dec. 4 at 5 p.m. CT.

- https://themw.com/news/2026/11/29/new-mexico-to-host-north-dakota-state-in-2026-mw-football-championship.aspx
- https://conferenceusa.com/sports/2026/10/19/fbchamp2026.aspx
- https://libertyflames.com/game-center/15503
- https://www.cbssports.com/college-football/scoreboard/FBS/2026/regular/14/

Downloaded original artifact 10897612260. Verified ZIP SHA-256 772b8683365ebf62d35fc3813beb138688b84af4172a0b261fd9218691d5adcf and all five manifest member hashes. Scanned all 622 targets. There are zero target rows dated Dec. 4–6 UTC, covering both Central slate dates; consequently zero accepted original championship-slate game IDs and zero frozen matches. Prior games must retain their original identities:

| Observed championship fixture | Earlier archive pair ID | Earlier archive start UTC |
|---|---|---|
| Louisiana Tech at Georgia Southern | 401869954 | Nov. 28 05:00 |
| San Diego State at Boise State | 401860925 | Nov. 22 02:30 |
| North Dakota State at New Mexico | 401864527 | Oct. 25 02:00 |
| Toledo at Buffalo | 401866437 (reversed site) | Oct. 10 04:00 |
| North Texas at UTSA | 401862827 | Nov. 14 05:00 |

The snapshot has no original Week 14 targets for any of the ten. No newer accepted Week 14 authority or profile was found on authenticated main. Week 13's explicit flex-fixture approvals apply to Week 13. Required for Week 14 activation: a week-specific approval for the ten directed fixtures as observation-only, or a separately governed prospective prediction lineage; exact accepted Week 14 fixture bindings and applicable decision windows; tested and approved collector and publication profiles. The existing collector rejects post-Week-13 clocks with NO_ACCEPTED_COLLECTION_PROFILE. No recommendations or live Week 14 publication were issued. Week 13 remains closed and all historical captures and configurations are preserved.
