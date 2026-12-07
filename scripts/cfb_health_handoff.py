"""Finish a scheduled Health handoff after the producer exits."""
import base64
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

from cfb_decision_timeliness import summarize
from cfb_recovery_navigation_reader import read

RECEIPTS = "evidence/run_receipts/"
OPS = "evidence/operational/"
CT = ZoneInfo("America/Chicago")
MONITOR = "6ae766e788d881919726d0eeb44450dd"
HEALTH = "6ae76df2ece4819197f91fb10076dea7"


def git(*args):
    return subprocess.check_output(["git", *args])


def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def dump(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def api(route, body=None):
    request = urllib.request.Request(
        "https://api.github.com/repos/" + os.environ["GITHUB_REPOSITORY"] + "/" + route,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                 "Content-Type": "application/json", "Accept": "application/vnd.github+json"},
        method="GET" if body is None else "PUT")
    with urllib.request.urlopen(request, timeout=40) as response:
        return json.load(response)


def remote(path, ref):
    try:
        result = api("contents/" + path + "?ref=" + urllib.parse.quote(ref, safe=""))
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise
    data = base64.b64decode(result["content"])
    if blob(data) != result["sha"]:
        raise ValueError("readback identity mismatch: " + path)
    return data


def publish(path, obj, branch):
    import time
    data = dump(obj)
    for attempt in range(4):
        existing = remote(path, branch)
        if existing is not None:
            if existing != data:
                raise ValueError("existing immutable output differs: " + path)
            return {"path": path, "blob": blob(data)}
        try:
            result = api("contents/" + path, {"branch": branch, "message": "Record " + path.split("/")[-1],
                                             "content": base64.b64encode(data).decode()})
        except urllib.error.HTTPError as error:
            if error.code not in (409, 422) or attempt == 3:
                raise
            time.sleep(2 ** attempt)
            continue
        if remote(path, result["commit"]["sha"]) != data:
            raise ValueError("write commit readback failed: " + path)
        return {"path": path, "blob": blob(data)}


def get_pointer(pointers, predicate):
    entries = [p for p in pointers if predicate(p["purpose"].split(":")[0])]
    if len(entries) != 1:
        raise ValueError("ambiguous or missing pointer: " + str(entries))
    p = entries[0]
    data = Path(p["path"]).read_bytes()
    if blob(data) != p["blob"]:
        raise ValueError("stale binding: " + p["path"])
    return p, data


def slot_checks(packet, date):
    slots = []
    for hour in (7, 13):
        when = date.replace(hour=hour, minute=0, second=0, microsecond=0)
        rows = [r for r in packet.get("monitor_slots", []) if r.get("task_id") == MONITOR
                and datetime.fromisoformat(r["scheduled_for"].replace("Z", "+00:00")) == when]
        result = {"slot": when.isoformat(), "status": "unverified"}
        if len(rows) == 1 and rows[0].get("id"):
            row = rows[0]
            result["scheduler"] = row
            result["original_receipts"] = []
            # Receipt references come from the scheduler result or a prior, signed-off reconciliation.
            # Never substitute a nearby manual receipt when no original record is available.
            for path in row.get("receipt_paths", []):
                if re.fullmatch(r"evidence/run_receipts/CFB_MARKET_MONITOR_[A-Za-z0-9_]+\.(?:md|json)", path):
                    file = Path(path)
                    if file.is_file():
                        result["original_receipts"].append({"path": path, "blob": blob(file.read_bytes())})
            result["status"] = "scheduler record recovered; natural delivery requires matched owned output and closure"
            proof = row.get("verified_delivery", {})
            if proof:
                verified = {}
                for key in ("startup", "sheet", "candidate", "closure"):
                    item = proof[key]
                    p = item["path"]
                    if not re.fullmatch(r"evidence/(?:operational|run_receipts)/[A-Za-z0-9_.-]+", p):
                        raise ValueError("unexpected delivery path")
                    data = Path(p).read_bytes()
                    if blob(data) != item["blob"]:
                        raise ValueError("delivery proof blob mismatch")
                    verified[key] = data.decode()
                stem = Path(proof["startup"]["path"]).name.split("_RUN_STARTED")[0]
                if (stem.startswith("CFB_MARKET_MONITOR_") and "MANUAL" not in stem.upper()
                    and stem in proof["candidate"]["path"] and stem in proof["closure"]["path"]
                    and "HOT_SHEET_" in proof["sheet"]["path"]
                    and row["id"] in verified["startup"] and "RUN_PASS" in verified["closure"]
                    and proof["candidate"]["blob"] in verified["closure"]
                    and proof["sheet"]["blob"] in verified["candidate"]
                    and "RUN_INCOMPLETE" not in verified["closure"]):
                    result["status"] = "verified natural publication"

        else:
            result["gap"] = "Missing or ambiguous original Monitor scheduler record"
        slots.append(result)
    return slots


def inspect(packet, at, findings, gaps):
    candidates = Path("evidence").glob("CFB_ENGINE_CURRENT_RECOVERY_INDEX_v*_*.md")
    def version(p):
        return tuple(map(int, re.fullmatch(r".*_v(\d+)_(\d+).md", p.name).groups()))
    index = max(candidates, key=version)
    raw = index.read_text()
    if "Status: CURRENT RECOVERY DOORWAY" not in raw:
        raise ValueError("current doorway missing")
    nav = read(raw, at)
    pts = nav["frontier"]["pointers"]
    findings["index"] = {"path": str(index), "blob": nav["index_blob"]}
    sheet, sheet_data = get_pointer(pts, lambda k: k == "CURRENT_HOT_SHEET")
    findings["selected_sheet"] = sheet
    line = next(x for x in sheet_data.decode().splitlines() if "Canonical inputs:" in x)
    bindings = {}
    for label, name in (("market", "MARKET_MONITOR_STATE"), ("decision", "DECISION_WAIT_LEDGER"),
                        ("execution", "EXECUTION_LEDGER"), ("scorecard", "POSTGAME_FIRST_FROZEN_SCORECARD")):
        path = OPS + "CFB_" + name + ".md"
        actual = blob(Path(path).read_bytes())
        bindings[path] = actual
        if label + " " + actual not in line:
            gaps.append("selected sheet binding differs: " + path)
    findings["ledgers"] = bindings
    for key, test in (("handoff", lambda k: k.startswith("ACTIVE_") and k.endswith("_MONITOR_HANDOFF")),
                      ("timeliness", lambda k: k == "DECISION_TIMELINESS_BASELINE"),
                      ("lineage", lambda k: k.startswith("ACTIVE_") and k.endswith("_LINEAGE"))):
        if key != "timeliness":
            # Use pointers for the selected weekly profile only.
            week = re.search(r"CFB_(WEEK\d+)_HOT_SHEET", sheet["path"]).group(1)
            previous = test
            test = lambda k: previous(k) and week + "_" in k
        p, data = get_pointer(pts, test)
        findings[key] = p
        if key == "timeliness":
            baseline = json.loads(data)
        if key == "lineage":
            lineage = json.loads(data)
    findings["historical_counts"] = {k: v["totals"] for k,v in baseline.items()
                                     if isinstance(v,dict) and "totals" in v}
    key = week.lower()
    evidence = {row["game_id"]: {k:v for k,v in row.items() if k in
                ("delivery","verified_miss","first_missing_step","manual_reconciliation","verified_earlier_cutoff")}
                for row in baseline.get(key,{}).get("games",[]) if row["status"] != "EXCLUDED"}
    findings["decision_timeliness"] = summarize(lineage, evidence, at)
    for path in packet.get("seasonal_handoffs", []):
        if not re.fullmatch(r"evidence/operational/CFB_[A-Za-z0-9_]+\.md", path):
            raise ValueError("invalid handoff path")
        data = Path(path).read_bytes()
        findings.setdefault("seasonal_handoffs", []).append({"path": path, "blob": blob(data),
                                                            "instructions": data.decode()})
    gaps.extend(packet.get("open_items", []))


def finish(path, packet, audit, ref, branch, prefix=""):
    if not re.fullmatch(r"evidence/run_receipts/CFB_HEALTH_[A-Za-z0-9_]+_RUN_STARTED\.(json|md)",path):
        raise ValueError("unexpected Health startup path")
    run = Path(path).name.rsplit("_RUN_STARTED", 1)[0]
    closure_path = prefix + RECEIPTS + run + "_RUN_CLOSURE.json"
    prior = remote(closure_path, branch)
    if prior is not None:
        closed = json.loads(prior)
        if closed["run"] != run:
            raise ValueError("conflicting closure identity")
        for key in ("findings","terminal_candidate"):
            item = closed[key]
            saved = remote(item["path"], branch)
            if saved is None or blob(saved) != item["blob"]:
                raise ValueError("existing closure dependency mismatch")
            if key == "findings" and json.loads(saved)["startup"]["commit"] != ref:
                raise ValueError("different startup commit for existing closure")
        return {"path":closure_path,"blob":blob(prior)}
    at = git("show", "-s", "--format=%cI", ref).decode().strip()
    date = datetime.fromisoformat(at).astimezone(CT)
    facts = {"run": run, "startup": {"path":path,"commit":ref,"blob":blob(Path(path).read_bytes())},
             "audit":audit, "evidence_as_of":at, "health_scheduler":packet.get("health_scheduler")}
    gaps = []
    identity = packet.get("health_scheduler") or {}
    if identity.get("task_id") != HEALTH or not identity.get("id") or not identity.get("scheduled_for"):
        gaps.append("Health scheduler identity or slot unverified")
    try:
        facts["monitor_slots"] = slot_checks(packet, date)
        for slot in facts["monitor_slots"]:
            if slot["status"] != "verified natural publication":
                gaps.append(slot["slot"] + " " + slot["status"])
    except (KeyError, ValueError, TypeError) as error:
        gaps.append("Monitor evidence: " + str(error))
    try:
        inspect(packet, at, facts, gaps)
    except (IndexError, StopIteration, AttributeError, KeyError, ValueError, OSError) as error:
        gaps.append("Authority audit: " + repr(error))
    if audit["status"] != "success":
        gaps.append("selected publication audit " + audit["status"])
    if "open_items" not in packet or "seasonal_handoffs" not in packet:
        gaps.append("Historical coverage and seasonal handoff review were not attested by the producer")
    facts["gaps"] = gaps
    facts["classification"] = "RUN_INCOMPLETE" if gaps else "RUN_PASS"
    # A retry after an interrupted terminal write must reuse the first persisted findings.
    finding_path = prefix + OPS + run + "_FINDINGS.json"
    existing = remote(finding_path, branch)
    if existing is not None:
        earlier = json.loads(existing)
        if earlier.get("startup") != facts["startup"]:
            raise ValueError("different startup for partial recovery")
        facts = earlier
        gaps = facts["gaps"]
    finding = publish(prefix + OPS + run + "_FINDINGS.json", facts, branch)
    terminal = {"run":run,"classification":facts["classification"],"findings":finding,"gaps":gaps}
    candidate = publish(prefix + RECEIPTS + run + "_TERMINAL_CANDIDATE.json", terminal, branch)
    return publish(prefix + RECEIPTS + run + "_RUN_CLOSURE.json",
                   dict(terminal, terminal_candidate=candidate, closure_basis="Issued after independent candidate and findings readback", scientific_effect="none", champion_effect="none"), branch)


def health_jobs():
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    branch = os.environ["GITHUB_REF_NAME"]
    head = os.environ["GITHUB_SHA"]
    if branch != "main":
        replay = "evidence/scheduler_qa/health_handoff_replay.json"
        if branch != "cfb-health-handoff-dec7" or not Path(replay).exists():
            return
        fixture = json.loads(Path(replay).read_text())
        path, ref = fixture["path"], fixture["source"]
        record = api("actions/runs/" + str(fixture["audit_id"]))
        if (record["head_sha"], record["event"], record["path"], record["run_attempt"]) != (
                ref, "push", ".github/workflows/cfb_qa_hot_sheet_kickoff_section_static_gate.yml", 1):
            raise ValueError("replay audit mismatch")
        audit = {"head": ref, "run":record["id"], "attempt":1,"status":record["conclusion"]}
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as directory:
            subprocess.run(["git","worktree","add","--detach",directory,ref], check=True)
            os.chdir(directory)
            for case in ("original", "missing", "failed"):
                packet = dict(fixture["packet"])
                result = dict(audit)
                if case == "missing":
                    packet["monitor_slots"] = []
                if case == "failed":
                    result["status"] = "simulated_failure"
                prefix = "evidence/scheduler_qa/health_replay/" + case + "/"
                finish(path,packet,result,ref,branch,prefix)
                finish(path,packet,result,ref,branch,prefix)
            os.chdir(os.environ["GITHUB_WORKSPACE"])
        return
    # Only newly added scheduled starts are eligible. Manual recoveries retain their own writer.
    paths = git("diff","--name-only","--diff-filter=A",event["before"],head).decode().splitlines()
    for path in paths:
        if not re.fullmatch(r"evidence/run_receipts/CFB_HEALTH_[A-Za-z0-9_]+_RUN_STARTED\.json",path):
            continue
        packet = json.loads(Path(path).read_text())
        if packet.get("schema") != "CFB_HEALTH_HANDOFF_V1" or packet.get("trigger") != "scheduled":
            continue
        audit = {"head":head,"run":int(os.environ["GITHUB_RUN_ID"]),
                 "attempt":int(os.environ["GITHUB_RUN_ATTEMPT"]), "status":os.environ["AUDIT_STATUS"]}
        finish(path,packet,audit,head,branch)


if __name__ == "__main__":
    health_jobs()
