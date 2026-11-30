# WEEK13 active slate replay terminal candidate

Candidate code e9347aed1f41a7515d8392a4e9cb0895ec44cf45. Isolated replay on retained source clocks and accepted parent ledgers. Original states preserved. The publication was compiled, written, independently read from disk, checked against its capture, audited and selected inside the isolated replay. Shared recovery consumer preflight verified the selected decision binding and all supplied pointers. This represents the shared dependency used by all downstream roles; no actual scheduled downstream runs participated.

{
  "profile": "WEEK13",
  "source": {
    "path": "evidence/operational/CFB_WEEK13_CBS_FBS_TABLES_20261128T143135Z_MANUAL.md",
    "blob": "7c42c5a5a0988aeb81c85a2629235364fc98d566",
    "recovered_by": "2026-11-28T14:31:35Z"
  },
  "coverage": {
    "governed_games": 69,
    "matched_games": 69,
    "source_team_rows": 138,
    "future_games": 53,
    "future_team_rows": 106,
    "past_or_started_games": 16,
    "missing_game_ids": []
  },
  "sheet_blob": "7cbc5313aa0d886c3f317c2a1ba03f4a431ed422",
  "audit": "PASS_SAVED_PUBLICATION_INTEGRITY_ONLY",
  "operational_exceptions": [],
  "selector": "PASS_SUPPLIED_CURRENT_DECISION_BINDING_ONLY",
  "shared_consumer_preflight": "PASS_CURRENT_RECOVERY_CONSUMER_BINDINGS_ONLY"
}

Replay Week 14 index fallback used the exact historical evidence verified in diagnostic closure 92219c56a344bc0c54585534a274c76ea08dde7e (empty contents response, complete blob ba874cb487d77835749db1dd25493d4451ec7eb2). Production selection, task configuration, Champion and frozen records were untouched.
