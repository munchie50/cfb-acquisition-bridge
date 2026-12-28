from pathlib import Path
import csv,re,collections,hashlib,json
from datetime import datetime
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,'scripts')
from cfb_monitor_collection import active_profile
from cfb_cbs_full_board_normalizer import WEEK16_LINEAGE_PATH
from cfb_receipt_markets import weekly_offers

def load(p):
    return json.loads(p.read_bytes())

def blob(b):
    if isinstance(b,str): b=b.encode()
    return hashlib.sha1(b'blob %d\x00'%len(b)+b).hexdigest()

op=Path('evidence/operational')
for t in ('2027-01-02T23:59:59-06:00','2027-01-03T00:00:00-06:00','2027-01-13T09:00:00-06:00'):
    try: print(t,active_profile(datetime.fromisoformat(t)).name)
    except ValueError as e: print(t,str(e).split(':')[0])

c=collections.Counter()
requests=collections.defaultdict(list)
for path in sorted(Path('evidence/run_receipts').glob('CFB_MARKET_MONITOR_*_PUBLICATION_REQUEST*.json')):
    d=load(path)
    assert re.fullmatch(d['run']+r'_PUBLICATION_REQUEST(?:_\d+)?\.json',path.name)
    requests[d['run']].append(d)
    report=op/path.name.replace('PUBLICATION_REQUEST','SOURCE_REVIEW')
    if not report.exists(): continue
    c['paired_by_name']+=1
    h=(load(report).get('collection') or {}).get('capture')
    if not h: continue
    c['comparable']+=1
    if h!=d['capture_blob']:
        review=Path(d['review']['path'])
        assert blob(review.read_bytes())==d['review']['blob']
        assert blob(report.read_bytes()) in review.read_text()
        print('capture mismatch',report.name,h,d['capture_blob'])
        c['mismatch']+=1
print('source check',c)
c=collections.Counter()
for run,rows in requests.items():
    slot='slot' if run.endswith('_SLOT') else 'other'
    c[slot,'runs']+=1
    c[slot,'requests']+=len(rows)
    c[slot,'multiple']+=len(rows)>1
    for x,y in zip(rows,rows[1:]):
        c[slot,'capture changed']+=x['capture_blob']!=y['capture_blob']
        c[slot,'same decisions']+=x['decision_rows']==y['decision_rows']
    if slot!='slot':continue
    prev=None
    for i,request in enumerate(rows,1):
        if i==1:
            source=load(op/(run+'_REVIEW_INPUT.json'))['review_input']
            text,at=source['capture'],source['source']
        else:
            p=op/(run+'_ASSESSMENT_'+str(i)+'.json')
            worker=load(p)['worker'] if p.exists() else {}
            text=worker.get('weekly_markets',{}).get('capture')
            if not text:
                print('no nested capture',run,i)
                prev=None
                continue
            at=worker['collection']['recovered_by']
        assert blob(text)==request['capture_blob']
        profile=active_profile(datetime.fromisoformat(at))
        assert profile.name=='WEEK16'
        board=weekly_offers(profile,Path(WEEK16_LINEAGE_PATH),text,dict(recovered_by=at))
        assert len(board)==40 and len(text.splitlines())==120
        c['captures']+=1
        if prev is not None:
            lines=[k for k,(a,b) in enumerate(zip(text.splitlines(),prev.splitlines(),strict=True)) if a!=b]
            changes={k//3 for k in lines}
            assert board.keys()==prior.keys()
            diff=sum(v!=prior[k] for k,v in board.items())
            print(run,i,'changed blocks / screens',len(changes),diff)
            c['changed blocks']+=len(changes)
            c['changed screens']+=diff
            c['transitions']+=40
        prev=text
        prior=board
print('requests',c)
wc=collections.defaultdict(collections.Counter)
for p in sorted(op.glob('CFB_*_WORKER_SOURCE.json')):
    if not re.search(r'_202612(1[6-9]|2[0-8])',p.name):continue
    d=load(p)
    urls=[x['url'] for x in d['groups']+d['gaps'] if 'url' in x]
    empty=[x['url'] for x in d['gaps'] if 'url' in x and x.get('error')=='Document is empty']
    wc[d['role']].update(files=1,rows=len(urls),keys=len(set(urls)),empty=len(empty),empty_keys=len(set(empty)))
print('worker rows',dict(wc))
seen={}
for date in (19,20,26,27):
    d=load(op/f'CFB_WEEKLY_QA_202612{date}_0900CT_WORKER_WEEKLY_FINDINGS.json')
    c=collections.Counter()
    urls=set()
    for gid,r in d['report']['fixtures'].items():
        if not isinstance(r,dict):continue
        urls.add(r['cbs_url'])
        record={k:v for k,v in r.items() if k!='retrieved_utc'}
        c['repeat' if seen.get(gid)==record else 'changed' if gid in seen else 'new']+=1
        seen[gid]=record
    print(date,c,len(urls),'CBS URL keys')
