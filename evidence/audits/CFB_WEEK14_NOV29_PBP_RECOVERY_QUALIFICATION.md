# Week 14 PBP recovery qualification

Actual start 20261129T203435Z. Authenticated prior closure 108e4fa69912e641038e5aff4c15d91198224c3b and targeted source repair eba4ed7bc31bbbd4501aa8d6c3959a5f54e9c00d reused. No newer verified production profile was found on main. Eight independently reproduced QA projections retained, including corrected Liberty kickoff and CBS-50052289 New Mexico championship candidate. Zero canonical Week 14 activations.

Retrieved all three missing prior games as raw ESPN summary JSON by exact event ID during this run. Each returned HTTP 200 with the requested header ID and previous-drive plays. Endpoint: https://site.api.espn.com/apis/site/v2/sports/football/college-football/summary?event={id}.

| Game ID | Drives | Raw plays | SHA-256 |
|---|---:|---:|---|
| 401860929 | 23 | 166 | 7906ab5294e9d4fae3f2e38a1583cfce772ae21875c3a294c7c6b647557e3407 |
| 401860926 | 21 | 183 | 23527a31758064db57bc7e79f2df14906816b4bd95544423e2892b3a75a0c853 |
| 401858538 | 23 | 175 | e94543144ebfcaccddd84596b83ab92340a2d17774ca5b7ddef344b63d5c4a4c |

Recovered raw evidence is not a compatible cfbfastR feed. Raw plays contain nested start/clock/type/team data, and do not directly provide the frozen model's normalized rush, pass, pass_attempt, punt, interception_stat, interception_thrown_stat, pos_team and def_pos_team fields. The checked-in production predictor requires those fields, and the existing workflow ingests the normalized RDS. No accepted direct ESPN-to-RDS recovery transform was identified. A fresh normalized feed that includes these IDs, or a separately validated equivalent transform, is required before recomputing these two exclusions. No unchanged projections rerun and no raw JSON substituted.

Production activation still requires an accepted Week 14 collector and publication profile, applicable approved deadlines and a documented disposition for the two exclusions and the alternate CBS championship identity. No partial-slate authorization was found. Week 13 scorecard, prior scheduled dispositions and historic Hot Sheet were preserved.
