"""Run in disposable checkout after collection verification. No remote publication."""
from pathlib import Path
import json, os, shutil, unittest.mock as mock
import cfb_reviewed_monitor_publication as pub
from cfb_monitor_collection import active_profile, inspect
from cfb_neutral_publication_gate import clock
import cfb_week16_publication as wk
from cfb_saved_publication_audit import audit_repository

base = Path(os.environ['RUNNER_TEMP'])
shutil.copytree(base/'monitor-collection',base/'collection')
shutil.copytree(base/'proof',base/'preflight')
m = json.loads((base/'collection/manifest.json').read_text())
p = active_profile(clock(m['recovered_by']))
assert p.name == 'WEEK16' and active_profile(clock('2026-12-14T05:59:59Z')).name == 'WEEK15'
assert active_profile(clock('2026-12-14T06:00:00Z')).name == 'WEEK16'
pages = [(base/f'collection/cbs{i}.html').read_bytes() for i in range(16,20)]
for bad in [pages[:-1],pages+[pages[0]],[pages[0].replace(b'50055083',b'50000000')]+pages[1:], [pages[0]]*4]:
    try: inspect(bad,m['recovered_by'])
    except ValueError: pass
    else: raise AssertionError('malformed board accepted')
run='CFB_MARKET_MONITOR_QA_ROLLOVER'
def fixture(path):
    path.write_text(run)
    return pub.binding(path)
req=dict(run=run,startup=fixture(pub.RECEIPTS/(run+'_RUN_STARTED.json')),
         review=fixture(pub.OPS/(run+'_REVIEW.md')),companion=fixture(pub.OPS/(run+'_BOWL_CARD.md')),
         evening=fixture(pub.OPS/(run+'_EVENING.md')),index=pub.binding(pub.latest_index()),
         decision=pub.binding(pub.DECISION),market=pub.binding(pub.MARKET),
         capture_blob=pub.binding(base/'collection/capture.md')['blob'],
         decision_rows=wk.opening_rows(p.lineage.read_text()),summary='Isolated publication QA')
path=pub.RECEIPTS/(run+'_PUBLICATION_REQUEST.json')
path.write_text(json.dumps(req))
with mock.patch.object(pub,'git',return_value='isolated'):
    pub.publish(path)
receipt=json.loads((pub.RECEIPTS/(run+'_PUBLICATION.json')).read_text())
out=receipt['outputs']
for ref in out.values(): assert pub.binding(Path(ref['path']))==ref
args=[Path(out['sheet']['path']).read_text(),pub.MARKET.read_text(),pub.DECISION.read_text(),pub.EXECUTION.read_text(),pub.SCORECARD.read_text(),p.lineage.read_text(),receipt['at'],Path.cwd(),p.name]
print(audit_repository(*args))
assert args[0].count('PROSPECTIVE S0:')==40
assert 'North Texas @ Buffalo' in args[0]
print('QA verified 40 rows, source guards, boundary, publication, saved audit and navigation')

from cfb_receipt_markets import weekly_offers
from cfb_receipt_research import collect
from cfb_decision_timeliness import summarize
offers=weekly_offers(p,p.lineage,(base/'collection/capture.md').read_text(),m)
assert len(offers)==40 and sum(len(r['markets']) for r in offers.values())==240
print('All 240 market sides accounted for')
assert len(summarize(json.loads(p.lineage.read_text()),{},receipt['at'])['games'])==40
assert pub.research_completion(req)[0]=='RUN_INCOMPLETE'
