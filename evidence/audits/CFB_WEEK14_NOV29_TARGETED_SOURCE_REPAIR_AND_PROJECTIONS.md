# Week 14 targeted source repair

Manual start 20261129T203208Z. Reused six unaffected projections from e0055d209c23f160d60d4634a39d025ecc62af4f. Ran the unchanged producer and independent auditor on four affected targets only. Audit PASS for two projections and two exclusions at cutoff 2026-11-29T20:33:03Z. Eight of ten games now have independently reproduced QA projections. The seven schedule-feed-bound rows and the separately CBS-bound candidate are pending production admission.

- Jacksonville State–Liberty 401869535: corrected kickoff to Dec. 4 23:00Z (5 p.m. CT), verified against CBS, Conference USA and Liberty. Recomputed both rest inputs and projection. Liberty margin 11.10204379832059, total 52.57265566268895, home probability 0.7493960433393065.
- North Dakota State–New Mexico: source event NCAAF_20261204_NDST@NMEX, CBS card 50052289, directed teams and University Stadium, Albuquerque independently recovered from CBS scoreboard HTML SHA-256 f2a162ee5ed6f523c1b3d2b49b8cb9e97eb1668198c779344dfbacea810e081b. Mountain West confirms New Mexico hosts Friday Dec. 4 at 8 p.m. CT (Dec. 5 02:00Z). Used explicit CBS-50052289 as an isolated QA target, kept regular-season 401864527 untouched. New Mexico margin 6.956133533806505, total 45.43121139711515, home probability 0.6679753839901551. Existing schedule feed still lacks the championship row; require governed admission of this alternate identity before canonical use.
- San Diego State–Boise State and Indiana–UCLA: fresh governed RDS download matched prior SHA-256 byte for byte (2639589dd83a0cd1fe61ef6f09208334fa6f7d4582bff4e824e019ca28b9dbf4). Rerun reproduced exclusions. Required compatible PBP still absent for 401860929, 401860926 and 401858538. Public game trackers provide corroboration but the governed producer requires source-schema-compatible PBP and no accepted conversion for these rows was found.
- Independently re-extracted all ten CBS card IDs. Collector still returns NO_ACCEPTED_COLLECTION_PROFILE at earliest Dec. 4 17:00 CT kickoff. No accepted Week 14 collection/publication profiles, deadline bindings, or authorized partial-slate activation found. No canonical Week 14 Hot Sheet or recommendations. Week 13 closeout and original pregame history preserved.

Official kickoff sources: https://conferenceusa.com/sports/2026/10/19/fbchamp2026.aspx and https://themw.com/news/2026/11/29/new-mexico-to-host-north-dakota-state-in-2026-mw-football-championship.aspx. CBS board https://www.cbssports.com/college-football/scoreboard/FBS/2026/regular/14/.

## Exact persisted outputs

### challenger_b_2026_refresh_chronology_audit_v1_246.csv

```csv
game_id,side,team,prior_games,max_prior_kickoff,target_kickoff,own_game_excluded,strict_chronology,snapshot_type,snapshot_cutoff_utc
401869535,home,Liberty,12,2026-11-28T19:00:00+00:00,2026-12-04T23:00:00+00:00,True,True,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869535,away,Jacksonville State,12,2026-11-28T20:30:00+00:00,2026-12-04T23:00:00+00:00,True,True,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869542,home,Boise State,12,2026-11-28T23:00:00+00:00,2026-12-05T01:00:00+00:00,True,True,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869542,away,San Diego State,12,2026-11-28T23:30:00+00:00,2026-12-05T01:00:00+00:00,True,True,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
CBS-50052289,home,New Mexico,12,2026-11-27T21:30:00+00:00,2026-12-05T02:00:00+00:00,True,True,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
CBS-50052289,away,North Dakota State,12,2026-11-27T20:30:00+00:00,2026-12-05T02:00:00+00:00,True,True,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869534,home,UCLA,12,2026-11-28T20:30:00+00:00,2026-12-06T01:00:00+00:00,True,True,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869534,away,Indiana,12,2026-11-29T00:00:00+00:00,2026-12-06T01:00:00+00:00,True,True,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
```

### challenger_b_2026_refresh_exclusions_v1_246.csv

```csv
season,game_id,start_date,home_team,away_team,population_class,venue_state,reasons,snapshot_type,snapshot_cutoff_utc
2026,401869542,2026-12-05T01:00:00+00:00,Boise State,San Diego State,FBS_VS_FBS,HOME,away_prior_pbp_missing|home_prior_pbp_missing,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
2026,401869534,2026-12-06T01:00:00+00:00,UCLA,Indiana,FBS_VS_FBS,NEUTRAL,away_prior_pbp_missing,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
```

### challenger_b_2026_refresh_fair_predictions_v1_246.csv

```csv
season,game_id,start_date,home_team,away_team,population_class,venue_state,home_points_for_per_game,away_points_for_per_game,home_points_against_per_game,away_points_against_per_game,home_offensive_scrimmage_plays_per_game,away_offensive_scrimmage_plays_per_game,home_defensive_scrimmage_plays_per_game,away_defensive_scrimmage_plays_per_game,home_offensive_yards_per_play,away_offensive_yards_per_play,home_defensive_yards_per_play,away_defensive_yards_per_play,home_rush_play_rate,away_rush_play_rate,home_pass_play_rate,away_pass_play_rate,home_rush_yards_per_play,away_rush_yards_per_play,home_pass_yards_per_play,away_pass_yards_per_play,home_interception_rate,away_interception_rate,home_rest_days,away_rest_days,home_offensive_explosive_play_rate,away_offensive_explosive_play_rate,home_defensive_explosive_play_rate,away_defensive_explosive_play_rate,home_offensive_success_rate,away_offensive_success_rate,home_defensive_success_rate_allowed,away_defensive_success_rate_allowed,home_average_starting_yards_to_goal,away_average_starting_yards_to_goal,pred_margin,pred_total,pred_win,snapshot_type,snapshot_cutoff_utc
2026,401869535,2026-12-04T23:00:00+00:00,Liberty,Jacksonville State,FBS_VS_FBS,HOME,35.416666666666664,28.25,15.666666666666666,20.083333333333332,63.333333333333336,60.5,60.166666666666664,64.58333333333333,7.140789473684211,6.590909090909091,5.1689750692520775,5.24,0.6210526315789474,0.5261707988980716,0.37894736842105264,0.4738292011019284,6.101694915254237,5.0863874345549736,8.84375,8.261627906976743,0.0037174721189591076,0.02727272727272727,6.166666666666667,6.104166666666667,0.07894736842105263,0.0743801652892562,0.060941828254847646,0.04516129032258064,0.5263157894736842,0.4696969696969697,0.36426592797783935,0.4129032258064516,63.77852348993289,66.03521126760563,11.10204379832059,52.57265566268895,0.7493960433393065,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
2026,CBS-50052289,2026-12-05T02:00:00+00:00,New Mexico,North Dakota State,FBS_VS_FBS,HOME,32.833333333333336,28.583333333333332,12.916666666666666,14.666666666666666,63.333333333333336,63.75,58.0,60.083333333333336,6.001315789473685,5.766013071895425,4.989942528735632,5.06380027739251,0.6421052631578947,0.5830065359477125,0.35789473684210527,0.4169934640522876,5.348360655737705,4.311659192825112,7.172794117647059,7.799373040752351,0.03643724696356275,0.03278688524590164,7.1875,7.229166666666667,0.07763157894736843,0.06535947712418301,0.0617816091954023,0.05409153952843273,0.43157894736842106,0.4117647058823529,0.3290229885057471,0.3841886269070735,60.5,66.11612903225806,6.956133533806505,45.43121139711515,0.6679753839901551,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
```

### challenger_b_2026_refresh_feature_eligibility_ledger_v1_246.csv

```csv
game_id,side,team,target_kickoff,qualified_prior_games,eligible,reason,points_for_per_game,points_against_per_game,offensive_scrimmage_plays_per_game,defensive_scrimmage_plays_per_game,offensive_yards_per_play,defensive_yards_per_play,rush_play_rate,pass_play_rate,rush_yards_per_play,pass_yards_per_play,interception_rate,rest_days,offensive_explosive_play_rate,defensive_explosive_play_rate,offensive_success_rate,defensive_success_rate_allowed,average_starting_yards_to_goal,snapshot_type,snapshot_cutoff_utc
401869535,home,Liberty,2026-12-04T23:00:00+00:00,12,True,,35.416666666666664,15.666666666666666,63.333333333333336,60.166666666666664,7.140789473684211,5.1689750692520775,0.6210526315789474,0.37894736842105264,6.101694915254237,8.84375,0.0037174721189591076,6.166666666666667,0.07894736842105263,0.060941828254847646,0.5263157894736842,0.36426592797783935,63.77852348993289,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869535,away,Jacksonville State,2026-12-04T23:00:00+00:00,12,True,,28.25,20.083333333333332,60.5,64.58333333333333,6.590909090909091,5.24,0.5261707988980716,0.4738292011019284,5.0863874345549736,8.261627906976743,0.02727272727272727,6.104166666666667,0.0743801652892562,0.04516129032258064,0.4696969696969697,0.4129032258064516,66.03521126760563,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869542,home,Boise State,2026-12-05T01:00:00+00:00,12,False,prior_pbp_missing,,,,,,,,,,,,,,,,,,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869542,away,San Diego State,2026-12-05T01:00:00+00:00,12,False,prior_pbp_missing,,,,,,,,,,,,,,,,,,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
CBS-50052289,home,New Mexico,2026-12-05T02:00:00+00:00,12,True,,32.833333333333336,12.916666666666666,63.333333333333336,58.0,6.001315789473685,4.989942528735632,0.6421052631578947,0.35789473684210527,5.348360655737705,7.172794117647059,0.03643724696356275,7.1875,0.07763157894736843,0.0617816091954023,0.43157894736842106,0.3290229885057471,60.5,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
CBS-50052289,away,North Dakota State,2026-12-05T02:00:00+00:00,12,True,,28.583333333333332,14.666666666666666,63.75,60.083333333333336,5.766013071895425,5.06380027739251,0.5830065359477125,0.4169934640522876,4.311659192825112,7.799373040752351,0.03278688524590164,7.229166666666667,0.06535947712418301,0.05409153952843273,0.4117647058823529,0.3841886269070735,66.11612903225806,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869534,home,UCLA,2026-12-06T01:00:00+00:00,12,True,,29.166666666666668,17.0,65.0,63.25,6.114102564102564,4.815546772068511,0.5564102564102564,0.44358974358974357,5.2626728110599075,7.182080924855492,0.036585365853658534,7.1875,0.0782051282051282,0.05401844532279315,0.43846153846153846,0.35046113306982873,61.68125,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
401869534,away,Indiana,2026-12-06T01:00:00+00:00,12,False,prior_pbp_missing,,,,,,,,,,,,,,,,,,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
```

### challenger_b_2026_refresh_target_ledger_v1_246.csv

```csv
season,game_id,start_date,home_team,away_team,neutral_site,population_class,snapshot_type,snapshot_cutoff_utc
2026,401869535,2026-12-04 23:00:00+00:00,Liberty,Jacksonville State,False,FBS_VS_FBS,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
2026,CBS-50052289,2026-12-05 02:00:00+00:00,New Mexico,North Dakota State,False,FBS_VS_FBS,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
2026,401869542,2026-12-05 01:00:00+00:00,Boise State,San Diego State,False,FBS_VS_FBS,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
2026,401869534,2026-12-06 01:00:00+00:00,UCLA,Indiana,True,FBS_VS_FBS,REFRESH_SNAPSHOT,2026-11-29T20:33:03+00:00
```

### manifest_v1_246.json

```json
{
  "cutoff_utc": "2026-11-29T20:33:03+00:00",
  "eligible_predictions": 2,
  "excluded_games": 2,
  "fit_or_optimization_performed": false,
  "hashes": {
    "challenger_b_2026_refresh_chronology_audit_v1_246.csv": "e2a2ad93e18c1c7fcbffabbe92d5ffd9a027453ebd3cfce97aef01da6282317d",
    "challenger_b_2026_refresh_exclusions_v1_246.csv": "20157397e321a737e37a66744dd0bcfcc7a9dfc347200e70a1909ba412adbe1a",
    "challenger_b_2026_refresh_fair_predictions_v1_246.csv": "1635acea1f435fd1db3e0d90c5c70be702534ed619d9c684f490cc1f006ae0bf",
    "challenger_b_2026_refresh_feature_eligibility_ledger_v1_246.csv": "1251265381dc0a1f3a17f22a08368c42976cd46560f6b690a3aae4f800e5f659",
    "challenger_b_2026_refresh_target_ledger_v1_246.csv": "9d7b7be93596f89983cb901c987a4e1079aa9c2f4a923b9cfb54c5ccdcd9b108",
    "challenger_b_2026_refresh_team_side_substrate_v1_246.csv": "1251265381dc0a1f3a17f22a08368c42976cd46560f6b690a3aae4f800e5f659"
  },
  "market_joined": false,
  "parent_lineage": "v1.216",
  "predictor_count": 34,
  "snapshot_type": "REFRESH_SNAPSHOT",
  "source_chronology": "strictly before frozen execution cutoff and target kickoff",
  "status": "EXECUTED_NOT_ACCEPTED",
  "target_games": 4,
  "target_outcomes_joined": false,
  "target_population": {
    "FBS_VS_FBS": 4
  }
}
```

### acceptance

```json
{
  "artifact_hashes_reproduced": true,
  "chronology_rows": 8,
  "cutoff_utc": "2026-11-29T20:33:03+00:00",
  "eligible_predictions": 2,
  "excluded_games": 2,
  "fit_or_optimization_performed": false,
  "market_joined": false,
  "pbp_sha256": "2639589dd83a0cd1fe61ef6f09208334fa6f7d4582bff4e824e019ca28b9dbf4",
  "predictions_independently_recomputed": true,
  "schedule_sha256": "9a22ea7a564fab4124ddd2427a0135a769567c125f4f57b5a9e3f2a85276da83",
  "snapshot_type": "REFRESH_SNAPSHOT",
  "status": "PASS_WEEKLY_REFRESH_ACCEPTANCE",
  "strict_chronology": true,
  "target_games": 4,
  "target_outcomes_opened": false,
  "team_side_ledger_rows": 8
}
```
