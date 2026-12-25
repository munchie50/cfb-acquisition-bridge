"""Bind closed-slate ZIP tests to unchanged, previously exercised inputs only."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

PROOF = Path("evidence/scheduler_qa/20261215_recovery/dec25_health_repair.json")
DIGEST = "6b5eb7d91e32208c78ac816cf1a23ea2eb991ab290d6f4948dbbd05911081154"

# Live ledgers are checked separately. Legacy fixture readers use the original
# Git objects, never today's ledger in place of those snapshots.
PROTECTED = [
    "scripts/cfb_hot_sheet_current_decision_binding_gate.py", "scripts/cfb_hot_sheet_readiness.py",
    "scripts/cfb_hot_sheet_production_section_gate.py", "scripts/cfb_hot_sheet_frozen_values_audit.py",
    "scripts/cfb_cbs_full_board_normalizer.py", "scripts/cfb_consensus_reference.py",
    "scripts/cfb_neutral_publication_gate.py", "scripts/cfb_neutral_publication_legacy_replay.py",
    "scripts/cfb_neutral_weekly_reconciliation.py", "scripts/cfb_accepted_refresh_field_adapter.py",
    "scripts/cfb_recovery_navigation_reader.py", "scripts/cfb_postseason_calendar.py",
    "scripts/cfb_conditional_recommendation_profile.py", "scripts/cfb_expired_unpublished_review.py",
    "scripts/test_cfb_accepted_refresh_field_adapter.py",
    "evidence/CFB_QA_WEEKLY_REFRESH_ACCEPTANCE_2026-10-07.md",
    "evidence/CFB_ENGINE_PHASE4_CHALLENGER_B_2026_FIRST_LIVE_SHADOW_FREEZE_ACCEPTANCE_v1_208.md",
]
for week in range(6, 11):
    PROTECTED += [f"scripts/cfb_week{week}_*.py", f"evidence/*WEEK{week}_*"]
PROTECTED += ["scripts/test_cfb_week6_production_frozen_gate.py",
              "scripts/test_cfb_week7_first_frozen_projection_gate.py",
              "scripts/test_cfb_week7_frozen_field_invariant.py",
              "scripts/test_cfb_week7_opening_display_gate.py",
              "scripts/test_cfb_week8_publication.py", "scripts/test_cfb_week9_publication.py",
              "scripts/test_cfb_week10_publication.py", "evidence/*WEEK11_HOT_SHEET_*",
              "evidence/*WEEK12_HOT_SHEET_*", "evidence/*WEEK11_ORIGINAL_ANCESTRY_*",
              "evidence/*WEEK12_CBS_ORIGINAL_LINEAGE_*"]
MIXED = {
    "test_cfb_week8_publication.Week8Tests.test_original_archive_independent147numeric_fields",
    "test_cfb_week8_publication.Week8Tests.test_recovery_renderer_and_readiness_never_call_gap_pass",
    "test_cfb_week9_publication.Week9Tests.test_original_archive_field_invariant",
    "test_cfb_week10_publication.Week10Tests.test_original_archive_field_invariant",
}
ARCHIVE_CLASSES = (
    "test_cfb_week7_first_frozen_projection_gate.ProjectionTests.",
    "test_cfb_week7_frozen_field_invariant.InvariantTests.",
    "test_cfb_accepted_refresh_field_adapter.RefreshTests.",
    "test_cfb_week6_production_frozen_gate.FrozenDisplayTests.",
)


def proof():
    raw = PROOF.read_bytes()
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError("Historical proof changed")
    return json.loads(raw)["last_good"]


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def route(sheet, good):
    if not re.fullmatch(r"evidence/operational/CFB_WEEK1[3-6]_HOT_SHEET_\d{4}-\d{2}-\d{2}_\d{4}CT\.md", sheet):
        return "full"
    base = good["head"]
    git("merge-base", "--is-ancestor", base, "HEAD")
    if git("rev-parse", base + ":" + good["workflow_path"]) != good["workflow_blob"]:
        raise ValueError("Unexpected original workflow")
    changed = git("diff", "--name-only", "--no-renames", base, "--", *PROTECTED)
    if changed:
        print("Archive dependencies changed. Full archive validation required.", changed)
        return "full"
    return "retained"


def cases(suite):
    for t in suite:
        if isinstance(t, unittest.TestSuite):
            yield from cases(t)
        else:
            yield t


def live_regressions(good):
    retained = set()
    for group in good["suites"]:
        tests = list(cases(unittest.TestLoader().discover("scripts", pattern=group["pattern"])))
        if len(tests) < group["tests"] or group["result"] != "OK":
            raise ValueError("Historical suite changed: " + group["pattern"])
        live = unittest.TestSuite()
        for test in tests:
            name = test.id()
            if (name in MIXED or name.startswith(ARCHIVE_CLASSES)) and not name.endswith(".test_wrong_archive"):
                retained.add(name)
            else:
                live.addTest(test)
        if live.countTestCases():
            result = unittest.TextTestRunner().run(live)
            if not result.wasSuccessful() or result.skipped:
                raise ValueError("Incomplete live regression: " + group["pattern"])
    if len(retained) != 83 or not MIXED <= retained:
        raise ValueError("Unexpected archive test membership")
    print(f"Retained 83 unchanged ZIP tests and October 6 adapter from job {good['job']}. "
          "No fresh archive retrieval or scientific acceptance.", flush=True)


def check_week6(selection, good):
    selected = [json.loads(line) for line in Path(selection).read_text().splitlines() if line.strip()]
    old = good["week6"]
    if (len(selected) != 1 or selected[0]["path"] != old["path"]
            or selected[0]["verdict"] != "PASS_WEEK6_PRODUCTION_SECTION_PRESENTATION"
            or selected[0]["modeled"] != old["matched_rows"]
            or git("hash-object", old["path"]) != old["sheet_blob"]):
        raise ValueError("Week 6 selection requires a new original archive audit")
    print("Retained Week 6 check on identical sheet only", old)


if __name__ == "__main__":
    command, filename = sys.argv[1:]
    good = proof()
    if command == "route":
        mode = route(json.loads(Path(filename).read_text())["sheet_path"], good)
        print("Archive mode", mode, "last verified by", good["run"])
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            print("mode=" + mode, file=out)
    elif command == "live":
        if route(json.loads(Path(filename).read_text())["sheet_path"], good) != "retained":
            raise ValueError("Full archive replay required")
        live_regressions(good)
    elif command == "week6":
        check_week6(filename, good)
    else:
        raise ValueError("Unknown archive check")
