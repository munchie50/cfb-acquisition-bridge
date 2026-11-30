# WEEK14 active slate replay terminal candidate

Candidate code e9347aed1f41a7515d8392a4e9cb0895ec44cf45. Isolated replay on retained source clocks and accepted parent ledgers. Original states preserved. The publication was compiled, written, independently read from disk, checked against its capture, audited and selected inside the isolated replay. Shared recovery consumer preflight verified the selected decision binding and all supplied pointers. This represents the shared dependency used by all downstream roles; no actual scheduled downstream runs participated.

{
  "profile": "WEEK14",
  "source": {
    "path": "evidence/operational/CFB_WEEK14_CBS_FBS_TABLES_20261130T130706Z_MANUAL_REPLAY.md",
    "blob": "28b88e781c9932a214e941d78d5d43297beaf2af",
    "recovered_by": "2026-11-30T13:07:06.065Z"
  },
  "coverage": {
    "governed_games": 10,
    "matched_games": 10,
    "source_team_rows": 20,
    "future_games": 10,
    "future_team_rows": 20,
    "past_or_started_games": 0,
    "missing_game_ids": []
  },
  "sheet_blob": "aaa185a6e5b335078e31a8e824002abe9bc98763",
  "audit": "PASS_SAVED_PUBLICATION_INTEGRITY_ONLY",
  "operational_exceptions": [],
  "selector": "PASS_SUPPLIED_CURRENT_DECISION_BINDING_ONLY",
  "shared_consumer_preflight": "PASS_CURRENT_RECOVERY_CONSUMER_BINDINGS_ONLY"
}

Replay Week 14 index fallback used the exact historical evidence verified in diagnostic closure 92219c56a344bc0c54585534a274c76ea08dde7e (empty contents response, complete blob ba874cb487d77835749db1dd25493d4451ec7eb2). Production selection, task configuration, Champion and frozen records were untouched.
