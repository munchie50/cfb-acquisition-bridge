"""Independently read back embedded Health observations and their published audit."""
import json
import os
from pathlib import Path

from cfb_health_handoff import RECEIPTS, blob, git, publish, remote


def verify(start_path, head, branch):
    start_data = remote(start_path, head)
    start = json.loads(start_data)
    if start.get("schema") != "CFB_HEALTH_START_V2" or "histories" not in start:
        return
    run = start["run"]
    roles = ("HEALTH", "MARKET_MONITOR", "EVENING_AVAILABILITY", "WEEKLY_QA")
    missing = [role for role in roles if not start["histories"].get(role, {}).get("runs")]
    stem = run + ("_PARTIAL_HISTORY" if missing else "")
    closure_path = RECEIPTS + stem + "_RUN_CLOSURE.json"
    closure_bytes = remote(closure_path, branch)
    closure = json.loads(closure_bytes)
    bound = {}
    for key in ("findings", "terminal_candidate"):
        item = closure[key]
        data = remote(item["path"], branch)
        if blob(data) != item["blob"]:
            raise ValueError("Closure readback mismatch for " + key)
        bound[key] = json.loads(data)
    facts = bound["findings"]
    candidate = bound["terminal_candidate"]
    expected = {"path": start_path, "blob": blob(start_data), "commit": head}
    if (facts["startup"] != expected or facts["scheduler_observation"] != expected
            or facts["audit"]["head"] != head or facts["audit"]["status"] != "success"
            or candidate["findings"] != closure["findings"] or candidate["run"] != stem
            or closure["run"] != stem or facts["run"] != stem
            or candidate["classification"] != facts["classification"]
            or closure["classification"] != facts["classification"]):
        raise ValueError("Health audit attribution or classification mismatch")
    if not missing:
        for key in ("ledgers", "selected_sheet", "decision_timeliness", "seasonal_handoffs"):
            if key not in facts:
                raise ValueError("Missing Health audit section " + key)
        if len(facts["monitor_slots"]) != 2:
            raise ValueError("Both Monitor slots must be reconciled")
    identity = facts.get("health_scheduler") or {}
    active = any(row["id"] == identity.get("id") and row["recorded_status"] == "in_progress"
                 for row in start["histories"].get("HEALTH", {}).get("runs", []))
    evidence = {"run": run, "workflow": int(os.environ["GITHUB_RUN_ID"]),
                "trigger": "startup push", "startup": expected,
                "closure": {"path": closure_path, "blob": blob(closure_bytes)},
                "classification": closure["classification"], "missing_roles": missing,
                "scheduler": identity, "active_scheduler_matched_at_start": active,
                "complete_audit_from_first_write": not missing,
                "natural_delivery_verified": branch == "main" and active and not missing
                    and run == "CFB_HEALTH_" + start["audit_day"].replace("-", "") + "_1630CT"
                    and start["mode"] == "scheduled"}
    print(publish(RECEIPTS + stem + "_DELIVERY_VERIFICATION.json", evidence, branch))


if __name__ == "__main__":
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())
    head = os.environ["GITHUB_SHA"]
    files = git("diff", "--diff-filter=A", "--name-only", event["before"], head, "--",
                RECEIPTS + "CFB_HEALTH_*_RUN_STARTED.json").decode().splitlines()
    for path in files:
        verify(path, head, os.environ["GITHUB_REF_NAME"])
