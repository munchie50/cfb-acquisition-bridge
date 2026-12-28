"""Apply a pinned immutable overlay. Work from the audit directory's parent. Provide now/ as fresh main and src/ as base."""
import os, csv, json, hashlib, collections, sys, zipfile, shutil
from pathlib import Path as P
out=P('out')
read=lambda p:list(csv.DictReader(open(p),delimiter='\t'))
r=read(out/'tree.tsv')
ids={e['path']:i+1 for i,e in enumerate(r)};base=dict(ids)
d=read(out/'live_changes.tsv')
q=P('now')
sys.path.insert(0,str(q/'scripts'))
from cfb_recovery_navigation_reader import read as nav
from cfb_recovery_consumer_preflight import audit
ix='evidence/CFB_ENGINE_CURRENT_RECOVERY_INDEX_v1_400.md'
def sha(b):return hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
def get(p):return (q/p).read_bytes().decode()
at='2026-12-28T19:13:25+00:00'
new=nav(get(ix),at)['frontier']['pointers']; lookup={x['path']:x['blob'] for x in new}
print(audit(get(ix),get,at))
v='evidence/run_receipts/CFB_MARKET_MONITOR_20261228T190000Z_SLOT_RUN_CLOSURE.json'
c=json.loads(get(v));assert c['classification']=='RUN_PASS' and not c['gaps']
for ob in [c['terminal_candidate']]+list(c['outputs'].values()):
 assert sha((q/ob['path']).read_bytes())==ob['blob']
candidate=json.loads(get(c['terminal_candidate']['path']))
print('candidate',candidate.keys())
if 'outputs' in candidate:assert candidate['outputs']==c['outputs']
for e in d:
 p=e['path'];i=ids.setdefault(p,len(ids)+1)
 if i>len(r):r.append(e)
 else:
  assert (q/p).read_bytes().startswith(P('src',p).read_bytes())
  r[i-1]=e
changed={ids[x['path']] for x in d}
for e in r:
 p=e['path'];e['v1_400']='Y' if p in lookup else '-'
 if p in lookup:assert e['git_blob']==lookup[p]
 assert (q/p).stat().st_size==int(e['bytes']) and sha((q/p).read_bytes())==e['git_blob']
assert len(r)==len(set(ids))==5194 and len(new)==618
dest=P('overlay');dest.mkdir(exist_ok=True)
w=csv.writer(open(out/'current_tree.tsv','w'),delimiter='\t',lineterminator='\n')
w.writerow(['id','path','git_blob','bytes','mode','v1_400','change'])
for i,e in enumerate(r,1):w.writerow([i]+[e[k] for k in ['path','git_blob','bytes','mode','v1_400']]+['new' if i>len(base) else 'append' if i in changed else 'same'])
scan=(out/'scan.py').read_text()
scan=scan.replace("out=P('out')","out=P('overlay')").replace("files=list(csv.DictReader(open(out/'tree.tsv'),delimiter='\\t'))","files=r").replace("P('src',","P('now',").replace("p=r['path'];i=ids[p];x=", "p=r['path'];i=ids[p]\n if i not in changed:continue\n x=").split("w=tsv('sources.tsv'")[0]
env={'r':r,'changed':changed}
exec(scan,env);del env
assert len(read(dest/'exceptions.tsv'))==0
print('new or amended',len(changed),'new tracked',len(ids)-len(base))
with zipfile.ZipFile(out/'delta_graph.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(dest.glob('*.tsv')):z.write(f,f.name)
print('paths, occurrences',len(read(dest/'edges.tsv')),sum(int(e['instances']) for e in read(dest/'edges.tsv')))
print('sum bytes',sum(int(x['bytes']) for x in r))
print('changed IDs',sorted(changed))
print('delta unbound',len(read(dest/'unbound.tsv')))
print('old previously unresolved candidates now in scope',sum(1 for x in read('out/unbound.tsv') if any(y['path']==x['literal'] or P(y['path']).name==x['literal'] for y in d if y['path'] not in base)))
print('direct inbound',len(set(x['source'] for x in read(out/'edges.tsv') if int(x['target']) in changed)))
