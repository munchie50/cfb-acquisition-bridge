"""Finish a scheduled Health handoff after the producer exits."""
import base64
from datetime import datetime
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
                    first = git("log","-1","--diff-filter=A","--format=%cI","--",proof["sheet"]["path"]).decode().strip()
                    start_time = datetime.fromisoformat(row["scheduled_for"].replace("Z","+00:00"))
                    started = datetime.fromisoformat(json.loads(verified["startup"])["started_at"].replace("Z","+00:00"))
                    if first and datetime.fromisoformat(first) >= started and started.astimezone(CT).date() == start_time.astimezone(CT).date():
                        result["status"] = "verified natural publication"
                        result["published_at"] = first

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
    for review in packet.get("scheduled_reviews", []):
        deadline = datetime.fromisoformat(review["deadline_utc"].replace("Z","+00:00"))
        state = "upcoming" if datetime.fromisoformat(at) < deadline else "pickup unresolved"
        source = Path(review["path"])
        if blob(source.read_bytes()) != review["blob"]:
            state = "review binding changed; current pickup requires fresh reconciliation"
        findings.setdefault("scheduled_reviews", []).append(dict(review,status=state))
        if state != "upcoming":
            gaps.append(review["scope"] + ": " + state)
    gaps.extend(packet.get("open_items", []))


def finish(path, packet, audit, ref, branch, prefix="", phase="", audit_day=None, observation=None):
    if not re.fullmatch(r"evidence/run_receipts/CFB_HEALTH_[A-Za-z0-9_]+_RUN_STARTED\.(json|md)",path):
        raise ValueError("unexpected Health startup path")
    run = Path(path).name.rsplit("_RUN_STARTED", 1)[0]
    run += phase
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
    evidence_ref = observation["commit"] if observation else ref
    at = git("show", "-s", "--format=%cI", evidence_ref).decode().strip()
    date = datetime.fromisoformat(at).astimezone(CT)
    facts = {"run": run, "startup": {"path":path,"commit":ref,"blob":blob(Path(path).read_bytes())},
             "audit":audit, "evidence_as_of":at, "health_scheduler":packet.get("health_scheduler")}
    if audit_day:
        date = datetime.fromisoformat(audit_day).replace(tzinfo=CT)
    if observation:
        facts["scheduler_observation"] = observation
    if phase == "_PARTIAL_HISTORY":
        facts["scope"] = "Partial scheduler history. A later bound observation can complete the audit."
    elif phase:
        facts["scope"] = "Startup-only checkpoint. A bound observation produces the canonical closure independently."
    if packet.get("reconciliation"):
        facts["later_manual_recovery"] = packet["reconciliation"]
    gaps = []
    identity = packet.get("health_scheduler") or {}
    if identity.get("task_id") != HEALTH or not identity.get("id") or not identity.get("scheduled_for"):
        gaps.append("Health scheduler identity or slot unverified")
    try:
        facts["monitor_slots"] = slot_checks(packet, date)
        for slot in facts["monitor_slots"]:
            if slot["status"] != "verified natural publication":
                gaps.append(slot["slot"] + " " + slot["status"])
    except (KeyError, ValueError, TypeError, OSError) as error:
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


def role_checkpoint(role, run, ref, branch, audit, prefix=""):
    """Recover independently available work. The task retains research and publication ownership."""
    at = git("show", "-s", "--format=%cI", ref).decode().strip()
    facts = {"role":role, "run":run, "startup_commit":ref, "as_of":at, "audit":audit,
             "status":"PARTIAL", "natural_delivery_credit":False}
    gaps = []
    try:
        inspect({}, at, facts, gaps)
        if role == "WEEKLY_QA":
            index = Path(facts["index"]["path"]).read_text()
            pointers = read(index, at)["frontier"]["pointers"]
            review, data = get_pointer(pointers, lambda k: k == "CURRENT_WEEKLY_REVIEW")
            facts["accepted_weekly_review"] = review
            facts["retained_review"] = data.decode()
            facts["next_operation"] = "Reconcile new official outcomes and original forecast IDs; verify scorecard admission or explicit exclusion."
        else:
            facts["next_operation"] = ("Review fresh markets and supporting football evidence and retain current-run decision before canonical publication."
                                       if role == "MARKET_MONITOR" else
                                       "Verify fresh availability and price changes against the selected publication; deliver typed findings to Monitor.")
            facts["accepted_predecessor"] = Path(facts["handoff"]["path"]).read_text()
            workflow = "cfb_monitor_collection.yml"
            runs = api("actions/workflows/" + workflow + "/runs?event=push&head_sha=" + ref)["workflow_runs"]
            facts["collections"] = []
            for r in runs:
                if r["head_sha"] == ref and r["event"] == "push" and r["path"].endswith("/" + workflow):
                    arts = api("actions/runs/" + str(r["id"]) + "/artifacts")["artifacts"]
                    facts["collections"].append({"run":r["id"], "attempt":r["run_attempt"], "status":r["status"],
                                                 "conclusion":r["conclusion"], "artifacts":[
                            {"id":a["id"],"name":a["name"],"expired":a["expired"]} for a in arts]})
    except (StopIteration, KeyError, ValueError, OSError, AttributeError) as error:
        gaps.append("Partial recovery: " + repr(error))
    facts["unverified"] = gaps + ["Current-run research and complete role-owned delivery require producer verification."]
    path = prefix + OPS + run + "_CONTINUATION.json"
    old = remote(path, branch)
    if old is not None:
        stored = json.loads(old)
        if stored["startup_commit"] != ref or stored["run"] != run or stored["role"] != role:
            raise ValueError("checkpoint collision")
        return {"path":path,"blob":blob(old)}
    return publish(path,facts,branch)


def source_handoff(path, ref, branch, prefix="", input_prefix=""):
    raw = Path(input_prefix+path).read_bytes()
    src = json.loads(raw)
    run,role = src["run"],src["role"]
    if role not in ("MARKET_MONITOR","EVENING_AVAILABILITY","WEEKLY_QA") or path != OPS+run+"_SOURCE_REVIEW.json":
        raise ValueError("source review identity mismatch")
    receipt = src["startup"]
    if receipt["path"] != RECEIPTS+run+"_RUN_STARTED.json":
        raise ValueError("unrelated startup path")
    st = remote(input_prefix+receipt["path"],receipt["commit"])
    if not st or blob(st) != receipt["blob"] or json.loads(st)["run"] != run:
        raise ValueError("source review is not bound to startup")
    out = {"role":role,"run":run,"classification":"PARTIAL","source":{"path":path,"blob":blob(raw),"commit":ref},
           "startup":receipt,"games":src.get("fixtures",[]),"observations":src.get("groups",[]),
           "authority":src.get("index"),"predecessor":src.get("sheet"),
           "gaps":src.get("gaps",[]),"owner":"Market Monitor" if role=="EVENING_AVAILABILITY" else role,
           "delivery_credit":False}
    suffixes = {"MARKET_MONITOR":("MARKET_RESEARCH","Validate the offers and football evidence against current thresholds before the placement deadline."),
                "EVENING_AVAILABILITY":("AVAILABILITY_HANDOFF","Verify source observation clocks and material availability, price and weather changes before Monitor acts."),
                "WEEKLY_QA":("OUTCOME_RESEARCH","Independently reconcile CBS and official scores on fixture identities before scorecard and learning certification.")}
    suffix, pending = suffixes[role]
    out["pending"] = pending
    return publish(prefix + OPS+run+"_"+suffix+".json",out,branch)


def accept_ready(path, ref, branch, audit, prefix=""):
    """A task may delegate terminal writes only after its verified output transaction."""
    r = json.loads(Path(path).read_bytes())
    match = re.fullmatch(r"evidence/run_receipts/(CFB_(MARKET_MONITOR|EVENING_AVAILABILITY|WEEKLY_QA)_[A-Za-z0-9_]+)_READY.json", path)
    if not match or r["run"] != match[1] or r["role"] != match[2]:
        raise ValueError("invalid role or run")
    run, role = match.groups()
    startup = r["startup"]
    if (startup["path"] not in (RECEIPTS+run+"_RUN_STARTED.md", RECEIPTS+run+"_RUN_STARTED.json")
        or blob(Path(startup["path"]).read_bytes()) != startup["blob"]):
        raise ValueError("missing exact startup")
    # Only delegate final persistence for a verified terminal candidate. Full role controls run upstream.
    candidate = r["terminal_candidate"]
    if candidate["path"] not in (RECEIPTS+run+"_TERMINAL_CANDIDATE.md", RECEIPTS+run+"_TERMINAL_CANDIDATE.json"):
        raise ValueError("candidate not owned by run")
    content = Path(candidate["path"]).read_bytes()
    state = r["classification"]
    if (blob(content) != candidate["blob"] or run.encode() not in content or state.encode() not in content
        or state not in ("RUN_PASS","RUN_INCOMPLETE","RUN_FAIL")):
        raise ValueError("candidate invalid")
    verified = {}
    for kind, item in r["outputs"].items():
        p = item["path"]
        if not re.fullmatch(r"evidence/[A-Za-z0-9_./-]+",p) or ".." in p.split("/"):
            raise ValueError("invalid output path")
        if blob(Path(p).read_bytes()) != item["blob"] or item["blob"].encode() not in content:
            raise ValueError("output not independently bound by terminal candidate: "+p)
        verified[kind] = item
    required = {"MARKET_MONITOR":{"sheet","decision","handoff","index"},
                "EVENING_AVAILABILITY":{"handoff"}, "WEEKLY_QA":{"findings","scorecard","timeliness"}}[role]
    gaps = list(r["gaps"])
    if state == "RUN_PASS":
        review = verified.get("review")
        if not review or run not in Path(review["path"]).read_text():
            gaps.append("Fresh run-owned reviewed evidence unverified")
        if role == "MARKET_MONITOR" and required <= verified.keys():
            navigation = read(Path(verified["index"]["path"]).read_text(), git("show","-s","--format=%cI",ref).decode().strip())
            selected, data = get_pointer(navigation["frontier"]["pointers"],lambda k:k=="CURRENT_HOT_SHEET")
            if selected["blob"] != verified["sheet"]["blob"] or verified["decision"]["blob"].encode() not in data:
                gaps.append("Canonical selected sheet or decision mismatch")
    missing = required - verified.keys()
    if missing:
        gaps.append("Missing role outputs: " + ", ".join(sorted(missing)))
    if audit["status"] != "success":
        gaps.append("integration audit " + audit["status"])
    if state == "RUN_PASS" and gaps:
        state = "RUN_INCOMPLETE"
    result = dict(run=run,role=role,classification=state,outputs=verified,terminal_candidate=candidate,
                  gaps=gaps,audit=audit,scientific_effect="none",champion_effect="none",
                  closure_basis="Independent readback of prior immutable candidate and output bytes")
    # External readback at the event SHA is independent of checkout and binds the candidate.
    if remote(candidate["path"],ref) != content:
        raise ValueError("candidate readback mismatch")
    for kind,item in verified.items():
        saved = remote(item["path"],ref) if Path(item["path"]).stat().st_size < 950000 else git("show",ref+":"+item["path"])
        if saved is None or blob(saved) != item["blob"]:
            raise ValueError("output readback failed: "+kind)
    target = prefix + RECEIPTS + run + "_RUN_CLOSURE.json"
    prior = remote(target,branch)
    if prior is not None:
        old = json.loads(prior)
        if old["terminal_candidate"] != candidate or old["outputs"] != verified:
            raise ValueError("incompatible previous terminal")
        return {"path":target,"blob":blob(prior)}
    return publish(target,result,branch)


def matched_start(role, task, row, began, when):
    """Resolve both retained UUID names and current scheduled slot names."""
    prefix = "CFB_"+role+"_"
    legacy = prefix+began.strftime("%Y%m%dT%H%M%SZ")+"_"+row["id"].replace("-","")
    slot = (when.astimezone(ZoneInfo("UTC")).strftime("%Y%m%dT%H%M%SZ_SLOT")
            if role == "MARKET_MONITOR" else when.astimezone(CT).strftime("%Y%m%d_%H%MCT"))
    hits = []
    for rid in (legacy, prefix+slot):
        path = Path(RECEIPTS+rid+"_RUN_STARTED.json")
        if not path.is_file():
            continue
        src = json.loads(path.read_bytes())
        if (src.get("run")==rid and src.get("role")==role and src.get("task_id")==task
                and src.get("id")==row["id"] and src.get("scheduled_for")==row["scheduled_for"]
                and src.get("schema")=="CFB_ROLE_HANDOFF_V1" and src.get("trigger")=="scheduled"):
            hits.append(rid)
    return hits[0] if len(hits)==1 else None


def recover_ended(row, ref, branch, audit, prefix=""):
    """The scheduler observer certifies the producer has returned before recovering its terminal."""
    role_ids = {"MARKET_MONITOR":"6ae766e788d881919726d0eeb44450dd",
                "WEEKLY_QA":"6ae76c7a6d38819190b5cae3bdd6cc53",
                "EVENING_AVAILABILITY":"6ae76df60e0c819182e2cfab1b83846a"}
    role = row["role"]
    sid = row["id"]
    if (row["task_id"] != role_ids[role] or not re.fullmatch(r"[a-f0-9-]{36}",sid)
        or row["recorded_status"] not in ("completed","failed","no_update")
        or not row["completed_at"] or row.get("latest_result_run_id") not in (None,sid)):
        raise ValueError("missing matched producer termination")
    run = row["run"]
    if not re.fullmatch(r"CFB_"+role+r"_[A-Za-z0-9_]+",run) or "MANUAL" in run.upper():
        raise ValueError("invalid scheduled receipt")
    path = RECEIPTS+run+"_RUN_STARTED.json"
    start = json.loads(Path(path).read_bytes())
    if (start["schema"] != "CFB_ROLE_HANDOFF_V1" or start["task_id"] != row["task_id"]
        or start["id"] != sid or start["scheduled_for"] != row["scheduled_for"]):
        raise ValueError("original scheduler-to-receipt binding mismatch")
    # Never replace a producer's terminal or close over a pending finalization transaction.
    for suffix in ("_RUN_CLOSURE.md","_RUN_CLOSURE.json","_READY.json"):
        if remote(prefix+RECEIPTS+run+suffix,branch) is not None:
            return
    checkpoint = OPS+run+"_CONTINUATION.json"
    saved = remote(prefix+checkpoint,branch)
    if not saved:
        raise ValueError("independent checkpoint pending")
    facts = json.loads(saved)
    if facts["run"] != run or facts["role"] != role:
        raise ValueError("checkpoint role mismatch")
    prior_path = prefix+RECEIPTS+run+"_ENDED_RECOVERY_RUN_CLOSURE.json"
    prior = remote(prior_path,branch)
    if prior:
        terminal = json.loads(prior)
        for name in ("terminal_candidate","findings"):
            item = terminal[name]
            content = remote(item["path"],branch)
            if content is None or blob(content) != item["blob"]:
                raise ValueError("prior recovery readback failed")
        return {"path":prior_path,"blob":blob(prior)}
    report = {"role":role,"run":run,"scheduler":row,"closure_mode":"later scheduler reconciliation",
              "original_startup":path,"research_checkpoint":{"path":prefix+checkpoint,"blob":blob(saved)},
              "gaps":["Original producer ended without verified role-owned delivery; no natural delivery credit."],
              "observed":ref,"natural_delivery_credit":False}
    # Dedicated recovery names keep the failed original and its real completion time intact.
    stem = run+"_ENDED_RECOVERY"
    report_path = prefix+OPS+stem+"_FINDINGS.json"
    partial = remote(report_path,branch)
    if partial:
        earlier = json.loads(partial)
        if earlier["scheduler"]["id"] != sid or earlier["run"] != run:
            raise ValueError("partial recovery conflict")
        report = earlier
    out = publish(report_path,report,branch)
    terminal = {"run":stem,"original":run,"classification":"RUN_INCOMPLETE","findings":out,"gaps":report["gaps"]}
    cand = publish(prefix+RECEIPTS+stem+"_TERMINAL_CANDIDATE.json",terminal,branch)
    return publish(prefix+RECEIPTS+stem+"_RUN_CLOSURE.json",dict(terminal,terminal_candidate=cand,
                   closure_basis="issued after independent readback",scientific_effect="none",champion_effect="none"),branch)



def receipt_first(path, head, branch, audit):
    """Immutable startup and observation transactions have disjoint terminal names."""
    match = re.fullmatch(r"(evidence/run_receipts/(CFB_HEALTH_[A-Za-z0-9_]+)_RUN_STARTED)\.(json|observation\.json)", path)
    if not match:
        return False
    base, run, suffix = match.groups()
    start_path = base + ".json"
    start = json.loads(Path(start_path).read_bytes())
    if start.get("schema") != "CFB_HEALTH_START_V2":
        return False
    if start.get("task_id") != HEALTH or start.get("run") != run or start.get("mode") not in ("scheduled","manual"):
        raise ValueError("Health start identity mismatch")
    day = start["audit_day"]
    stamp = datetime.fromisoformat(start["started_at"].replace("Z","+00:00"))
    if start["mode"] == "scheduled" and day != stamp.astimezone(CT).date().isoformat():
        raise ValueError("Health slot date mismatch")
    control = json.loads(Path("evidence/scheduler_qa/health_followup.json").read_text())
    embedded = suffix == "json" and "histories" in start
    if suffix == "json" and not embedded:
        finish(path,control,audit,head,branch,phase="_STARTUP_ONLY",audit_day=day)
        return True
    observed = start if embedded else json.loads(Path(path).read_bytes())
    original = git("log","-1","--diff-filter=A","--format=%H",head,"--",start_path).decode().strip()
    binding = {"path":start_path,"blob":blob(Path(start_path).read_bytes()),"commit":original}
    if observed.get("run") != run or (not embedded and observed.get("startup") != binding):
        raise ValueError("Observation belongs to another start")
    ids = {"HEALTH":HEALTH,"MARKET_MONITOR":MONITOR,"EVENING_AVAILABILITY":"6ae76df60e0c819182e2cfab1b83846a","WEEKLY_QA":"6ae76c7a6d38819190b5cae3bdd6cc53"}
    packet = dict(control, monitor_slots=[], completed_producers=[])
    incomplete_history = False
    for role, task in ids.items():
        batch = observed.get("histories",{}).get(role,{})
        if batch.get("task_id") != task or not batch.get("runs"):
            incomplete_history = True
            packet["open_items"].append(role+" scheduler history unverified")
            continue
        for row in batch.get("runs",[]):
            sid = row["id"]
            if not re.fullmatch(r"[a-f0-9-]{36}",sid):
                raise ValueError("Invalid scheduler ID")
            when = datetime.fromisoformat(row["scheduled_for"].replace("Z","+00:00")).astimezone(CT)
            began = datetime.fromisoformat(row["started_at"].replace("Z","+00:00"))
            if role == "HEALTH":
                if when.date().isoformat() == day and when.hour == 16 and when.minute == 30:
                    end = row.get("completed_at")
                    if start["mode"] == "manual" or (began <= stamp and (not end or stamp <= datetime.fromisoformat(end.replace("Z","+00:00")))):
                        if "health_scheduler" in packet:
                            raise ValueError("Ambiguous Health invocation")
                        packet["health_scheduler"] = dict(task_id=task,id=sid,scheduled_for=row["scheduled_for"],mode=start["mode"])
                continue
            rid = matched_start(role, task, row, began, when)
            entry = dict(row,task_id=task,receipt_paths=[])
            if rid:
                st = Path(RECEIPTS+rid+"_RUN_STARTED.json")
                src = json.loads(st.read_bytes())
                if src.get("id")==sid and src.get("task_id")==task and src.get("scheduled_for")==row["scheduled_for"]:
                    entry["receipt_paths"].append(str(st))
                    if row.get("completed_at") and row["recorded_status"] in ("completed","failed","no_update"):
                        packet["completed_producers"].append(dict(row,task_id=task,run=rid,role=role))
                    closure = Path(RECEIPTS+rid+"_RUN_CLOSURE.json")
                    if role=="MARKET_MONITOR" and closure.is_file():
                        end = json.loads(closure.read_bytes())
                        if end.get("classification")=="RUN_PASS" and end.get("run")==rid:
                            entry["verified_delivery"] = dict(startup={"path":str(st),"blob":blob(st.read_bytes())},sheet=end["outputs"]["sheet"],candidate=end["terminal_candidate"],closure={"path":str(closure),"blob":blob(closure.read_bytes())})
            if role=="MARKET_MONITOR":
                packet["monitor_slots"].append(entry)
    for item in observed.get("reconciliation",[]):
        for proof in item["references"]:
            p = Path(proof["path"])
            if not re.fullmatch(r"evidence/(run_receipts|operational|scheduler_qa)/[A-Za-z0-9_.-]+",str(p)) or blob(p.read_bytes())!=proof["blob"]:
                raise ValueError("Unverified catch-up reference")
    packet["reconciliation"] = observed.get("reconciliation",[])
    phase = "_PARTIAL_HISTORY" if embedded and incomplete_history else ""
    finish(start_path,packet,audit,original,branch,phase=phase,audit_day=day,observation={"path":path,"blob":blob(Path(path).read_bytes()),"commit":head})
    for row in packet["completed_producers"]:
        recover_ended(row,head,branch,audit)
    return True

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
                prefix = "evidence/scheduler_qa/health_replay/" + fixture.get("revision","initial") + "/" + case + "/"
                finish(path,packet,result,ref,branch,prefix)
                finish(path,packet,result,ref,branch,prefix)
            os.chdir(os.environ["GITHUB_WORKSPACE"])
        for item in fixture.get("first_research",[]):
            source = item["review"]
            raw = Path(item["prefix"]+source["path"]).read_bytes()
            if blob(raw) != source["blob"]:
                raise ValueError("producer replay blob differs")
            target = source_handoff(source["path"],head,branch,"evidence/scheduler_qa/source_readback/"+fixture["revision"]+"/",item["prefix"])
            result = json.loads(remote(target["path"],branch))
            if result["source"]["blob"] != source["blob"] or result["delivery_credit"] or not result["predecessor"]:
                raise ValueError("role source handoff verification failed")
        if "role_cases" in fixture:
            for item in fixture["role_cases"]:
                run,role = item["run"],item["role"]
                prefix = "evidence/scheduler_qa/role_replay/"+fixture["revision"]+"/"
                test_audit = {"head":head,"run":int(os.environ["GITHUB_RUN_ID"]),"attempt":int(os.environ["GITHUB_RUN_ATTEMPT"]),"status":os.environ["AUDIT_STATUS"]}
                role_checkpoint(role,run,head,branch,test_audit,prefix)
                ready = RECEIPTS+run+"_READY.json"
                outcome = accept_ready(ready,head,branch,test_audit,prefix)
                assert outcome == accept_ready(ready,head,branch,test_audit,prefix)
                # Delayed collector or missing review can never create a qualified delivery.
                saved = json.loads(remote(outcome["path"],branch))
                assert saved["classification"] == item["expected"]
                # Independent exit-recovery path, isolated from the positive READY output.
                alternate = prefix + "early_exit/"
                role_checkpoint(role,run,head,branch,test_audit,alternate)
                recovery = recover_ended(item["ended"],head,branch,test_audit,alternate)
                assert json.loads(remote(recovery["path"],branch))["classification"] == "RUN_INCOMPLETE"
                assert recovery == recover_ended(item["ended"],head,branch,test_audit,alternate)
        return
    # Only newly added scheduled starts are eligible. Manual recoveries retain their own writer.
    paths = git("diff","--name-only","--diff-filter=A",event["before"],head).decode().splitlines()
    for path in paths:
        audit = {"head":head,"run":int(os.environ["GITHUB_RUN_ID"]),
                 "attempt":int(os.environ["GITHUB_RUN_ATTEMPT"]), "status":os.environ["AUDIT_STATUS"]}
        if re.fullmatch(r"evidence/operational/CFB_(MARKET_MONITOR|EVENING_AVAILABILITY|WEEKLY_QA)_[A-Za-z0-9_]+_SOURCE_REVIEW\.json",path):
            source_handoff(path,head,branch)
            continue
        if receipt_first(path,head,branch,audit):
            continue
        if "MANUAL" in path.upper():
            continue
        role_start = re.fullmatch(r"evidence/run_receipts/(CFB_(MARKET_MONITOR|EVENING_AVAILABILITY|WEEKLY_QA)_[A-Za-z0-9_]+)_RUN_STARTED\.(?:md|json)", path)
        if role_start:
            role_checkpoint(role_start[2],role_start[1],head,branch,audit)
            continue
        if re.fullmatch(r"evidence/run_receipts/CFB_(MARKET_MONITOR|EVENING_AVAILABILITY|WEEKLY_QA)_[A-Za-z0-9_]+_READY\.json", path):
            accept_ready(path,head,branch,audit)
            continue
        if not re.fullmatch(r"evidence/run_receipts/CFB_HEALTH_[A-Za-z0-9_]+_RUN_STARTED\.(?:md|json)",path):
            continue
        if path.endswith(".md"):
            if "scheduled" in Path(path).read_text().lower() or "AUTO" in path:
                finish(path,{},audit,head,branch)
            continue
        packet = json.loads(Path(path).read_text())
        if packet.get("schema") != "CFB_HEALTH_HANDOFF_V1" or packet.get("trigger") != "scheduled":
            continue
        audit = {"head":head,"run":int(os.environ["GITHUB_RUN_ID"]),
                 "attempt":int(os.environ["GITHUB_RUN_ATTEMPT"]), "status":os.environ["AUDIT_STATUS"]}
        finish(path,packet,audit,head,branch)
        for row in packet.get("completed_producers", []):
            recover_ended(row,head,branch,audit)


if __name__ == "__main__":
    health_jobs()
