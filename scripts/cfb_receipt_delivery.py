"""Retain run-associated findings and close the owning role using its existing verifier."""
import json
import os
from pathlib import Path
import re
import subprocess
from datetime import datetime, timezone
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
            gaps.append("Official outcome/scorecard reconciliation pending for "+gid)
    learning=Path(prior["path"]).read_text()
    return ({"fixtures":status,"previous_learning":prior,"learning_summary":learning.split("## Game-level learning")[0][-850:],
             "prior_timeliness":baseline,"scorecard":scorecard},gaps)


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
    outputs={"review":packet_ref}
    gaps=[]
    if role=="EVENING_AVAILABILITY":
        if not packet.get("groups"):
            gaps.append("No source supplied a dated team-matched finding.")
        if not packet.get("bowl_markets"):
            gaps.append("Current staged bowl offers unavailable.")
        teams={tuple(g["teams"]) for g in packet["groups"]}
        for g in packet.get("bowl_markets",{}).values():
            if not any(set(pair)==set(g["fixture"].split(" vs. ")) for pair in teams):
                gaps.append("No dated availability findings for "+g["fixture"])
        report={**base,"as_of":packet["as_of"],"owner":"Market Monitor","review":packet_ref,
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
    state="RUN_INCOMPLETE" if gaps else "RUN_PASS"
    candidate=save(RECEIPTS+run+"_TERMINAL_CANDIDATE.json",
                   {**base,"classification":state,"outputs":outputs,"gaps":gaps},branch)
    path=RECEIPTS+run+"_READY.json"
    save(path,{**base,"classification":state,"outputs":outputs,"terminal_candidate":candidate,"gaps":gaps},branch)
    subprocess.run(["git","fetch","origin",branch],check=True)
    ref=subprocess.check_output(["git","log","-1","--format=%H","--diff-filter=A","origin/"+branch,"--",path],text=True).strip()
    subprocess.run(["git","checkout","--detach",ref],check=True)
    print("Independent closure:",accept_ready(path,ref,branch,audit))


if __name__=="__main__":
    import sys
    close(json.loads(Path(sys.argv[1]).read_text()),os.environ["GITHUB_REF_NAME"])
