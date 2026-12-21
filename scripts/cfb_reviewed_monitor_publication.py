"""Publish a reviewed Monitor decision after the collection and preflight jobs finish."""
import hashlib
import importlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import zipfile

import cfb_neutral_publication_gate as gate
from cfb_monitor_collection import active_profile, verify
from cfb_recovery_navigation_reader import read

OPS = Path("evidence/operational")
RECEIPTS = Path("evidence/run_receipts")
MARKET = OPS / "CFB_MARKET_MONITOR_STATE.md"
DECISION = OPS / "CFB_DECISION_WAIT_LEDGER.md"
EXECUTION = OPS / "CFB_EXECUTION_LEDGER.md"
SCORECARD = OPS / "CFB_POSTGAME_FIRST_FROZEN_SCORECARD.md"


def git(*args):
    return subprocess.check_output(["git", *map(str, args)], text=True).strip()


def binding(path):
    return {"path": str(path), "blob": gate.blob(path.read_text())}


def bound(item, root):
    path = Path(item["path"])
    if path.parent != root or binding(path) != item:
        raise ValueError(f"Unverified {root} input: {path}")
    return path


def latest_index():
    def version(p):
        return tuple(map(int, p.stem.split("_v")[-1].split("_")))
    return max(Path("evidence").glob("CFB_ENGINE_CURRENT_RECOVERY_INDEX_v*_*.md"), key=version)


def create(path, content):
    with path.open("x") as f:
        f.write(content)
    return path


def reprice_input(request_path, req, capture, manifest):
    """Bind changed prices to the invocation's accepted rows. Never a draft."""
    name = req["run"]
    if not re.fullmatch(r"CFB_MARKET_MONITOR_[A-Za-z0-9_]+", name):
        raise ValueError("Invalid reprice invocation")
    packet = json.loads((OPS / (name + "_REVIEW_INPUT.json")).read_text(), object_pairs_hook=gate.unique)
    prior = packet["review_input"]
    if (packet["run"] != name or packet["role"] != "MARKET_MONITOR"
            or prior["profile"] != manifest["profile"]
            or any(packet[k] != req[k] for k in ("startup", "index", "market", "decision", "evening"))
            or gate.blob(capture) == req["capture_blob"]):
        raise ValueError("Invalid changed-price evidence")
    return dict(request=binding(Path(request_path)), capture=capture,
                capture_blob=gate.blob(capture), source=manifest["recovered_by"],
                run=manifest["run_id"], attempt=manifest["run_attempt"],
                head=manifest["producer_head"], profile=manifest["profile"],
                decision_rows=prior["decision_rows"])


def publish(request_path):
    req = json.loads(request_path.read_text())
    run = req["run"]
    if not re.fullmatch(r"CFB_MARKET_MONITOR_[A-Za-z0-9_]+", run) or not re.fullmatch(re.escape(run)+r"_PUBLICATION_REQUEST(?:_[0-9]+)?\.json", request_path.name) or request_path.parent != RECEIPTS:
        raise ValueError("Invalid Monitor request identity")
    branch = os.environ["GITHUB_REF_NAME"]
    git("fetch", "origin", branch)
    git("checkout", "--detach", "origin/" + branch)
    if subprocess.run(["git","merge-base","--is-ancestor",os.environ["GITHUB_SHA"],"HEAD"]).returncode:
        raise ValueError("Request event outside active branch history")
    delivery_path = RECEIPTS / (run + "_PUBLICATION.json")
    if delivery_path.exists():
        saved = json.loads(delivery_path.read_text())
        if saved["request"]["blob"] != binding(request_path)["blob"]:
            raise ValueError("Conflicting request for a delivered run")
        print("Previously delivered", delivery_path)
        return
    start = bound(req["startup"], RECEIPTS)
    if start.name not in (run+"_RUN_STARTED.json", run+"_RUN_STARTED.md"):
        raise ValueError("Different invocation")
    review = bound(req["review"], OPS)
    if run not in review.read_text():
        raise ValueError("Review must identify the producing run")
    handoff = bound(req["evening"], OPS)
    bowl = bound(req["companion"], OPS)
    now = datetime.now(timezone.utc)
    at = now.isoformat()
    index = latest_index()
    if binding(index) != req["index"] or binding(MARKET) != req["market"] or binding(DECISION) != req["decision"]:
        raise ValueError("Authority advanced; reconcile before publication")
    nav = read(index.read_text(), at)["frontier"]
    pointers = nav["pointers"]
    def pointer(kind):
        matches = [p for p in pointers if p["purpose"].split(":")[0] == kind]
        if len(matches) != 1:
            raise ValueError("Expected unique " + kind)
        return matches[0]
    tmp = Path(os.environ["RUNNER_TEMP"])
    collection = tmp / "collection"
    proof = tmp / "preflight"
    manifest = json.loads((collection/"manifest.json").read_text())
    retry = proof / "reprice.json"
    if retry.exists():
        if (proof / "draft.md").exists() or (proof / "receipt.json").exists():
            raise ValueError("Ambiguous changed-price evidence")
    else:
        receipt = json.loads((proof/"receipt.json").read_text())
        draft = (proof/"draft.md").read_bytes()
        if (receipt["run_id"],receipt["attempt"],receipt["head"],receipt["status"],receipt["draft_sha256"]) != (int(os.environ["GITHUB_RUN_ID"]),int(os.environ["GITHUB_RUN_ATTEMPT"]),os.environ["GITHUB_SHA"],"READ_ONLY_PREFLIGHT_VERIFIED",hashlib.sha256(draft).hexdigest()):
            raise ValueError("Preflight belongs to another collection or draft")
    archive = tmp / "recheck.zip"
    with zipfile.ZipFile(archive,"w") as z:
        for member in collection.iterdir():
            z.write(member, member.name)
    verified = tmp / "publication-source"
    verify(archive, verified, int(os.environ["GITHUB_RUN_ID"]), int(os.environ["GITHUB_RUN_ATTEMPT"]),
           os.environ["GITHUB_SHA"], "push")
    capture = (verified/"capture.md").read_text()
    if retry.exists():
        payload = json.loads(retry.read_text(), object_pairs_hook=gate.unique)
        if payload != reprice_input(request_path, req, capture, manifest):
            raise ValueError("Changed-price packet does not match verified evidence")
        raise ValueError("CBS offers changed after review; inspect the new artifact before resubmitting")
    if gate.blob(capture) != req["capture_blob"]:
        raise ValueError("CBS offers changed after review; inspect the new artifact before resubmitting")
    profile = active_profile(now)
    lineage = profile.lineage.read_text()
    selected = pointer("CURRENT_HOT_SHEET")
    opening = profile.name == "WEEK16" and not any(p['purpose'].startswith('ACTIVE_WEEK16_LINEAGE:') for p in pointers)
    if opening:
        if selected["blob"] != "4cce2fda644c765cc463bf0f023f83deec6b2086" or gate.blob(lineage) != profile.lineage_blob:
            raise ValueError("Postseason requires exact Week 15 predecessor and verified bowl census")
        pointers.append(dict(binding(profile.lineage.relative_to(Path.cwd())),purpose="ACTIVE_WEEK16_LINEAGE: postseason prospective S0"))
    if gate.blob(Path(selected["path"]).read_text()) != selected["blob"] or pointer("ACTIVE_"+profile.name+"_LINEAGE")["blob"] != gate.blob(lineage):
        raise ValueError("Selected sheet or lineage mismatch")
    compiler = importlib.import_module("cfb_"+profile.name.lower()+"_publication")
    week = profile.name
    source = create(OPS/(run+"_CBS_CAPTURE.md"),capture)
    rows = req["decision_rows"]
    if len(rows) != len({r["game_id"] for r in rows}) or {r["game_id"] for r in rows} != {g["game_id"] for g in json.loads(lineage)["rows"]}:
        raise ValueError("Decision population mismatch")
    cycle = now.strftime("CFB_MARKET_MONITOR_%Y%m%dT%H%M%SZ")
    retained = dict(binding(source), recovered_by=manifest["recovered_by"])
    market, decision = compiler.compile(MARKET.read_text(),DECISION.read_text(),retained,lineage,cycle,at,rows)
    args = (market,decision,EXECUTION.read_text(),SCORECARD.read_text(),lineage,at,week)
    rendered = gate.render(*args)
    gate.audit(rendered,*args)
    local = now.astimezone(ZoneInfo("America/Chicago"))
    sheet = create(OPS/(f"CFB_{week}_HOT_SHEET_"+local.strftime("%Y-%m-%d_%H%MCT.md")),rendered)
    MARKET.write_text(market)
    DECISION.write_text(decision)
    next_handoff = create(OPS/(run+"_MONITOR_HANDOFF.md"),
        f"# {week} Market Monitor handoff\n\n{run} at {at}. Read the [selected sheet]({sheet.name}), [decision review]({review.name}) and [postseason card]({bowl.name}). Latest reviewed Evening evidence [{handoff.name}]({handoff.name}).\n\n"+req["summary"]+"\n")
    for kind, path in [("CURRENT_HOT_SHEET",sheet),("CURRENT_"+week+"_CBS_SOURCE",source),("ACTIVE_"+week+"_MONITOR_HANDOFF",next_handoff),("CURRENT_"+week+"_SCREEN",review)]:
        if opening and kind != "CURRENT_HOT_SHEET":
            pointers.append(dict(binding(path),purpose=kind+": "+run))
            continue
        p = pointer(kind)
        p.update(binding(path),purpose=kind+": "+run)
    for p in pointers:
        if p["path"] in (str(MARKET),str(DECISION)):
            p.update(binding(Path(p["path"])))
    pointers[:] = [p for p in pointers if p["purpose"].split(":")[0] != "CURRENT_BOWL_COMPANION" and p["path"] != str(bowl)]
    pointers.append(dict(binding(bowl),purpose="CURRENT_BOWL_COMPANION: staged decisions"))
    nav["as_of_utc"] = at
    nav["claims"].append(run+" "+req["summary"])
    major, minor = index.stem.split("_v")[-1].split("_")
    successor = create(index.with_name(f"CFB_ENGINE_CURRENT_RECOVERY_INDEX_v{major}_{int(minor)+1}.md"), index.read_text().rstrip()+"\n\n```cfb-frontier-json\n"+json.dumps(nav,ensure_ascii=False)+"\n```\n")
    read(successor.read_text(),at)
    if week == "WEEK16":
        from cfb_recovery_consumer_preflight import audit as preflight
        print(preflight(successor.read_text(),lambda p: Path(p).read_bytes().decode('utf-8'),at))
    outputs = {k:binding(p) for k,p in dict(sheet=sheet,decision=DECISION,handoff=next_handoff,index=successor,review=review,companion=bowl,market=MARKET,source=source).items()}
    create(delivery_path,json.dumps(dict(run=run,request=binding(request_path),collection=receipt,outputs=outputs,at=at),indent=2)+"\n")
    git("add","--",source,MARKET,DECISION,sheet,next_handoff,successor,delivery_path)
    git("commit","-m","Deliver reviewed Market Monitor "+run)
    git("push","origin","HEAD:refs/heads/"+branch)
    print("Verified publication transaction",git("rev-parse","HEAD"),delivery_path)


def research_completion(req):
    """Fail closed on missing or inconsistent producer completion evidence."""
    evidence = req.get("research_completion")
    fallback = ("RUN_INCOMPLETE", ["Required research completion evidence missing or inconsistent"])
    if not isinstance(evidence, dict) or evidence.get("review") != req.get("review") or evidence.get("companion") != req.get("companion"):
        return fallback
    gaps = evidence.get("gaps")
    if not isinstance(gaps, list) or any(not isinstance(g, str) or not g.strip() for g in gaps):
        return fallback
    # Require a concrete, current-run account of each owned research responsibility.
    required = {"six_market_review", "personnel_review", "venue_price_review", "opportunity_screen", "postseason_review"}
    stages = evidence.get("stages")
    if evidence.get("run") != req.get("run") or not isinstance(stages, dict) or set(stages) != required:
        return fallback
    for name, stage in stages.items():
        if not isinstance(stage, dict) or stage.get("status") not in ("COMPLETE", "NOT_APPLICABLE", "INCOMPLETE") or not isinstance(stage.get("basis"), str) or not stage["basis"].strip():
            return fallback
        if stage["status"] == "NOT_APPLICABLE" and name != "postseason_review":
            return fallback
        if stage["status"] == "INCOMPLETE" and not gaps:
            return fallback
    state = evidence.get("classification")
    if state == "RUN_PASS" and not gaps:
        return state, gaps
    if state == "RUN_INCOMPLETE" and gaps:
        return state, gaps
    return fallback


def close(request_path):
    from cfb_health_handoff import accept_ready, publish as persist
    from cfb_saved_publication_audit import audit_repository

    branch = os.environ["GITHUB_REF_NAME"]
    git("fetch","origin",branch)
    git("checkout","--detach","origin/"+branch)
    req = json.loads(request_path.read_text())
    run = req["run"]
    delivery_path = RECEIPTS / (run+"_PUBLICATION.json")
    delivery = json.loads(delivery_path.read_text())
    if delivery["request"]["blob"] != binding(request_path)["blob"] or delivery["run"] != run:
        raise ValueError("Receipt and publication request differ")
    outputs = delivery["outputs"]
    publication = git("log","-1","--format=%H","--diff-filter=A","--",delivery_path)
    git("checkout","--detach",publication)
    for item in outputs.values():
        if binding(Path(item["path"])) != item:
            raise ValueError("Publication output readback mismatch")
    profile = active_profile(gate.clock(delivery["at"]))
    sheet = Path(outputs["sheet"]["path"]).read_text()
    result = audit_repository(sheet,MARKET.read_text(),DECISION.read_text(),EXECUTION.read_text(),
                              SCORECARD.read_text(),profile.lineage.read_text(),datetime.now(timezone.utc).isoformat(),
                              Path.cwd(),profile.name)
    if result["verdict"] != "PASS_SAVED_PUBLICATION_INTEGRITY_ONLY":
        raise ValueError("Saved publication audit failed")
    nav = read(Path(outputs["index"]["path"]).read_text(),delivery["at"])["frontier"]
    for key,kind in (("sheet","CURRENT_HOT_SHEET"),("handoff","ACTIVE_"+profile.name+"_MONITOR_HANDOFF"),("review","CURRENT_"+profile.name+"_SCREEN"),("companion","CURRENT_BOWL_COMPANION")):
        if [dict(path=i["path"],blob=i["blob"]) for i in nav["pointers"] if i["purpose"].split(":")[0]==kind] != [outputs[key]]:
            raise ValueError("Reader pointer mismatch: "+key)
    classification, gaps = research_completion(req)
    candidate = dict(run=run,role="MARKET_MONITOR",classification=classification,outputs=outputs,
                     publication=publication,publication_receipt=binding(delivery_path),
                     saved_audit=result["verdict"],gaps=gaps)
    terminal = persist(str(RECEIPTS/(run+"_TERMINAL_CANDIDATE.json")),candidate,branch)
    ready = dict(run=run,role="MARKET_MONITOR",startup=req["startup"],classification=classification,
                 terminal_candidate=terminal,outputs=outputs,gaps=gaps)
    path = str(RECEIPTS/(run+"_READY.json"))
    persist(path,ready,branch)
    git("fetch","origin",branch)
    ref = git("log","-1","--format=%H","--diff-filter=A","origin/"+branch,"--",path)
    git("checkout","--detach",ref)
    audit = dict(head=publication,run=int(os.environ["GITHUB_RUN_ID"]),attempt=int(os.environ["GITHUB_RUN_ATTEMPT"]),
                 status="success",basis="Independent saved publication audit and reader pointer readback")
    outcome = accept_ready(path,ref,branch,audit)
    print("Verified Monitor closure",outcome)


if __name__ == "__main__":
    if sys.argv[1] == "--close":
        close(Path(sys.argv[2]))
    else:
        publish(Path(sys.argv[1]))
