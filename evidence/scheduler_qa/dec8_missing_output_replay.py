"""Exercise actual READY validation on retained candidate bytes, without production writes."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

import cfb_health_handoff as worker

req = json.loads(Path(sys.argv[1]).read_text())
run = req["run"]
ready = Path(worker.RECEIPTS + run + "_READY.json")
packet = json.loads(ready.read_text())
del packet["outputs"]["sheet"]
ready.write_text(json.dumps(packet))
ref = worker.git("rev-parse","HEAD").decode().strip()
audit = dict(head=ref,status="success",run=0,attempt=1)
prefix = "evidence/scheduler_qa/negative/"
original = worker.remote
def retrieve(path, ref):
    return None if path.startswith(prefix) else original(path,ref)
with patch.object(worker,"remote",retrieve), patch.object(worker,"publish",side_effect=lambda path,obj,branch: obj):
    result = worker.accept_ready(str(ready),ref,"cfb-monitor-dec8-delivery",audit,prefix)
assert result["classification"] == "RUN_INCOMPLETE"
assert "Missing role outputs: sheet" in result["gaps"]
print("Missing sheet correctly closed RUN_INCOMPLETE",result["gaps"])
