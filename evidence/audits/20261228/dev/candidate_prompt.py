"""Emit a local candidate for the existing offline controller harness. No scheduler API."""
from pathlib import Path
import hashlib, json
src=Path('scripts/cfb_monitor_task.js').read_bytes()
pin=hashlib.sha1(b'blob %d\0'%len(src)+src).hexdigest()
prompt=json.loads(Path('evidence/scheduler_qa/20261215_recovery/dec25_monitor_repair.json').read_bytes())['candidate_prompt']
assert hashlib.sha256(prompt.encode()).hexdigest()=='fc4c7c14c5aa2174e1eeb5e2076667f883c2722ccfbd52a42a1525f639694a6a'
prompt=prompt.replace('eacdbaa7db198b84aa54a0bad24644e900b778bf',pin)
if b'function reviewOrder(' in src:
    token='.sort((a,b)=>Date.parse(a[4])-Date.parse(b[4]))'
    assert prompt.count(token)==1
    prompt=prompt.replace(token,'').replace('Complete live checks on every due game',
    'Work the earliest binding deadlines first, preserving the returned order. At LAST_REVIEW finish the six-way review and explicitly resolve each pending game or record the named unmet evidence in gaps and on the card. Keep a missed deadline visible. Record a separately supported late pregame PASS with an incomplete delivery gap, or use gap if no disposition is supported. Where a verified departure is earlier include earlier rows {game_id,at,observed,source} on submission and every reprice. Use offset times and apply the earliest limit. Complete live checks on every due game')
print(prompt,end='')
