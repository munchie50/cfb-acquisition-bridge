"""Isolated replay from the real Week 15 undecided opening with the current review input."""
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

import cfb_neutral_publication_gate as gate
import cfb_week15_publication as week
from cfb_receipt_monitor import build
from cfb_reviewed_monitor_publication import MARKET, DECISION, EXECUTION, SCORECARD
from cfb_monitor_collection import active_profile

OPENING="da3f099630f232b633d7a637b0382a81104fb2ff"


def replay(packet, source, checks):
    previous=lambda path:subprocess.check_output(["git","show",OPENING+":"+str(path)],text=True)
    market,decision=previous(MARKET),previous(DECISION)
    profile=active_profile(datetime.now(timezone.utc))
    lineage=profile.lineage.read_text()
    _,_,_,_,accepted=week.bootstrap_check(market,decision,lineage)
    retained=[{k:v for k,v in r.items() if k not in ("state_recorded_at_utc","state_evidence")} for r in accepted.values()]
    assert [r["state"] for r in retained]==["INCONCLUSIVE"]
    _,_,rows=build(packet,dict(source,decision_rows=retained),checks)
    assert [r["state"] for r in rows]==["PASS"]
    at=datetime.now(timezone.utc)
    with NamedTemporaryFile(mode="w",suffix=".md",dir=MARKET.parent) as f:
        f.write(source["capture"])
        f.flush()
        pointer=dict(path=str(Path(f.name).resolve().relative_to(Path.cwd())),blob=source["capture_blob"],recovered_by=source["source"])
        m,d=week.compile(market,decision,pointer,lineage,at.strftime("CFB_MARKET_MONITOR_%Y%m%dT%H%M%SZ"),at.isoformat(),rows)
        args=(m,d,EXECUTION.read_text(),SCORECARD.read_text(),lineage,at.isoformat(),profile.name)
        sheet=gate.render(*args)
        gate.audit(sheet,*args)
        assert "1 PASS" in sheet
    print("Historical INCONCLUSIVE became PASS from current six-market findings; isolated compiled sheet audit passed")
