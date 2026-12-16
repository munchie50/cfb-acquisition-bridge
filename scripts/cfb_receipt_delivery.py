"""Retain run-associated findings and close the owning role using its existing verifier."""
import json
import os
from pathlib import Path
import re
import subprocess
from datetime import datetime, timezone, timedelta, time
from zoneinfo import ZoneInfo
from cfb_health_handoff import accept_ready, publish, remote
from cfb_recovery_navigation_reader import read
from cfb_reviewed_monitor_publication import binding
from cfb_monitor_collection import active_profile

OPS = "evidence/operational/"
RECEIPTS = "evidence/run_receipts/"


def save(path, record, branch):
    existing = remote(path, branch)
    if existing:
        old = json.loads(existing)
        if old.get("run") != record["run"] or old.get("startup") != record.get("startup"):
            raise ValueError("Another startup owns "+path)
        from cfb_health_handoff import blob
        return {"path":path,"blob":blob(existing)}
    return publish(path, record, branch)


def next_monitor(clock):
    local=clock.astimezone(ZoneInfo("America/Chicago"))
    slots=[datetime.combine(local.date()+timedelta(days=d),time(hour),tzinfo=local.tzinfo)
           for d in (0,1) for hour in (7,13)]
    return next(slot for slot in slots if slot > local)


def due_monitor_evidence(clock):
    local=clock.astimezone(ZoneInfo("America/Chicago"))
    saturday=local.date()-timedelta(days=(local.weekday()-5)%7)
    result=[]
    for hour in (7,13):
        slot=datetime.combine(saturday,time(hour),tzinfo=local.tzinfo)
        if slot>local:
            continue
        matched=[]
        for path in Path(RECEIPTS).glob("CFB_MARKET_MONITOR_"+slot.strftime("%Y%m%d")+"*_RUN_STARTED.json"):
            data=json.loads(path.read_text())
            if not data.get("id") or not data.get("scheduled_for"):
                continue
            if datetime.fromisoformat(data["scheduled_for"].replace("Z","+00:00"))!=slot:
                continue
            closure=path.with_name(data["run"]+"_RUN_CLOSURE.json")
            if closure.is_file():
                record=json.loads(closure.read_text())
                if record.get("classification")=="RUN_PASS" and record.get("run")==data["run"] and "sheet" in record.get("outputs",{}):
                    matched.append({"receipt":binding(path),"closure":binding(closure),"id":data["id"]})
        result.append({"slot":slot.isoformat(),"verified_delivery":matched if len(matched)==1 else []})
    return result


def weekly_result(packet):
    clock = datetime.fromisoformat(packet["as_of"])
    profile = active_profile(clock)
    games = json.loads(profile.lineage.read_text())["rows"]
    index = Path(packet["index"]["path"])
    if binding(index) != packet["index"]:
        raise ValueError("Weekly source selector changed")
    pointers = read(index.read_text(),clock.isoformat())["frontier"]["pointers"]
    def select(kind):
        candidates=[p for p in pointers if p["purpose"].split(":")[0]==kind]
        if len(candidates)!=1:
            raise ValueError("Weekly authority pointer ambiguous: "+kind)
        item=binding(Path(candidates[0]["path"]))
        if item["blob"]!=candidates[0]["blob"]:
            raise ValueError("Weekly authority pointer differs: "+kind)
        return item
    scorecard=select("CURRENT_FIRST_FROZEN_SCORECARD")
    prior=select("CURRENT_WEEKLY_REVIEW")
    baseline=select("DECISION_TIMELINESS_BASELINE")
    status={}
    gaps=[]
    for game in games:
        kickoff=datetime.fromisoformat(game["operational_kickoff_utc"].replace("Z","+00:00"))
        gid=game["game_id"]
        if kickoff>clock:
            status[gid]="Pregame at review clock; no official final eligible."
        else:
            status[gid]="Kickoff elapsed; reconcile official CBS and NCAA scores by team and game identity."
            from cfb_receipt_outcomes import reconcile
            from lxml import etree
            try:
                status[gid]=reconcile(game,profile.name.removeprefix("WEEK"))
            except (OSError,ValueError,KeyError,etree.ParserError) as exc:
                gaps.append("Official outcome/scorecard reconciliation for "+gid+": "+str(exc))
    scored=[gid for gid,value in status.items() if isinstance(value,dict) and "prospective_s0" in value]
    if scored:
        gaps.append("Current finals calculated; canonical cohort admission and scorecard readback required for "+", ".join(scored))
    learning=Path(prior["path"]).read_text()
    slots=due_monitor_evidence(clock)
    gaps.extend("Unverified natural Saturday Monitor delivery "+s["slot"] for s in slots if not s["verified_delivery"])
    return ({"fixtures":status,"saturday_slots":slots,"previous_learning":prior,"learning_summary":learning.split("## Game-level learning")[0][-850:],
             "prior_timeliness":baseline,"scorecard":scorecard},gaps)


def availability_gaps(packet):
    """Use active-slate team fields. Elapsed results have no availability rows."""
    gaps = []
    teams = {frozenset(g["teams"]) for g in packet.get("groups", [])}
    if not teams:
        gaps.append("No source supplied a dated team-matched finding.")
    if not packet.get("bowl_markets"):
        gaps.append("Current staged bowl offers unavailable.")
    if not packet.get("weekly_markets") or not packet.get("collection"):
        gaps.append("Qualified active-slate offer comparison unavailable")
    for key in ("bowl_markets", "weekly_markets"):
        for gid, game in (packet.get(key) or {}).items():
            if game.get("exclusion") == "KICKOFF_ELAPSED":
                continue
            if game.get("exclusion") or not game.get("away") or not game.get("home"):
                gaps.append("Unverified market identity or exclusion for "+str(gid))
                continue
            pair = (game["away"], game["home"])
            if frozenset(pair) not in teams:
                gaps.append("No dated availability findings for "+" vs. ".join(pair))
    return list(dict.fromkeys(gaps))


def close(packet, branch):
    run,role=packet["run"],packet["role"]
    startup=packet["startup"]
    if not re.fullmatch(r"CFB_"+role+r"_[A-Za-z0-9_]+",run):
        raise ValueError("Invalid run")
    audit=dict(run=int(os.environ["GITHUB_RUN_ID"]),attempt=int(os.environ["GITHUB_RUN_ATTEMPT"]),
               head=os.environ["GITHUB_SHA"],status="success",basis="Receipt and qualified collection readback")
    receipt=Path(startup["path"])
    if json.loads(receipt.read_bytes())["run"]!=run or binding(receipt)["blob"]!=startup["blob"]:
        raise ValueError("Worker/startup identity differs")
    base={"run":run,"role":role,"startup":startup}
    packet_ref=save(OPS+run+"_WORKER_SOURCE.json",packet,branch)
    packet=json.loads(remote(packet_ref["path"],branch))
    outputs={"review":packet_ref}
    gaps=[]
    if role=="EVENING_AVAILABILITY":
        gaps = availability_gaps(packet)
        profile=active_profile(datetime.fromisoformat(packet["as_of"]))
        next_slot=next_monitor(datetime.fromisoformat(packet["as_of"]))
        collisions=[{"game":r["game_id"],"deadline":r["latest_decision_deadline_utc"]}
                    for r in json.loads(profile.lineage.read_text())["rows"]
                    if datetime.fromisoformat(r["operational_kickoff_utc"].replace("Z","+00:00")) > datetime.fromisoformat(packet["as_of"])
                    and datetime.fromisoformat(r["latest_decision_deadline_utc"].replace("Z","+00:00"))<=next_slot]
        report={**base,"as_of":packet["as_of"],"owner":"Market Monitor","review":packet_ref,
                "next_monitor_ct":next_slot.isoformat(),"deadline_collisions":collisions,
                "selector":packet["index"],"predecessor_sheet":packet["sheet"],"qualified_collection":packet.get("collection"),
                "observations":packet["groups"],"source_errors":packet["gaps"],"gaps":gaps,
                "weekly_markets":packet.get("weekly_markets"),"bowl_markets":packet.get("bowl_markets")}
        outputs["handoff"]=save(OPS+run+"_REVIEWED_AVAILABILITY_HANDOFF.json",report,branch)
    elif role=="WEEKLY_QA":
        findings,gaps=weekly_result(packet)
        outputs["scorecard"]=findings["scorecard"]
        # Compute timeliness as of this receipt through the same audit as Health.
        from cfb_health_handoff import inspect
        current={}
        audit_gaps=[]
        inspect({},packet["as_of"],current,audit_gaps)
        gaps.extend(audit_gaps)
        if "decision_timeliness" not in current:
            gaps.append("Current deadline classifications unavailable")
        timing={**base,"as_of":packet["as_of"],"current":current.get("decision_timeliness"),
                "historical":current.get("historical_counts"),"audit_observations":audit_gaps}
        outputs["timeliness"]=save(OPS+run+"_WORKER_TIMELINESS.json",timing,branch)
        report={**base,"as_of":packet["as_of"],"review":packet_ref,"report":findings,
                "timeliness":outputs["timeliness"],"gaps":gaps}
        outputs["findings"]=save(OPS+run+"_WORKER_WEEKLY_FINDINGS.json",report,branch)
    else:
        raise ValueError("Market Monitor uses the reviewed publication writer")
    return terminal(base,branch,audit,outputs,gaps)


def terminal(base,branch,audit,outputs,gaps):
    run=base["run"]
    state="RUN_INCOMPLETE" if gaps else "RUN_PASS"
    candidate=save(RECEIPTS+run+"_TERMINAL_CANDIDATE.json",
                   {**base,"classification":state,"outputs":outputs,"gaps":gaps},branch)
    path=RECEIPTS+run+"_READY.json"
    save(path,{**base,"classification":state,"outputs":outputs,"terminal_candidate":candidate,"gaps":gaps},branch)
    subprocess.run(["git","fetch","origin",branch],check=True)
    ref=subprocess.check_output(["git","log","-1","--format=%H","--diff-filter=A","origin/"+branch,"--",path],text=True).strip()
    subprocess.run(["git","checkout","--detach",ref],check=True)
    print("Independent closure:",accept_ready(path,ref,branch,audit))


def close_gap(packet, branch, error):
    run=packet["run"]
    base={"run":run,"role":packet["role"],"startup":packet["startup"]}
    ref=save(OPS+run+"_WORKER_SOURCE.json",packet,branch)
    import subprocess
    subprocess.run(["git","fetch","origin",branch],check=True)
    pending=subprocess.check_output(["git","ls-tree","-r","--name-only","origin/"+branch,"--",RECEIPTS],text=True).splitlines()
    if any(path.startswith(RECEIPTS+run+"_PUBLICATION_REQUEST") or path==RECEIPTS+run+"_PUBLICATION.json" for path in pending):
        raise ValueError("A reviewed request already owns the terminal")
    audit=dict(run=int(os.environ["GITHUB_RUN_ID"]),attempt=int(os.environ["GITHUB_RUN_ATTEMPT"]),
               head=os.environ["GITHUB_SHA"],status="success",basis="Verified receipt and retained partial research")
    return terminal(base,branch,audit,{"review":ref},[str(error)])


if __name__=="__main__":
    import sys
    close(json.loads(Path(sys.argv[1]).read_text()),os.environ["GITHUB_REF_NAME"])
