"""Read GitHub audit tables in out/ and create joined current row ledger. IDs remain stable."""
import csv,collections,zipfile,io,hashlib
from pathlib import Path as P
out=P('out')
def read(n):return list(csv.DictReader(open(out/(n+'.tsv')),delimiter='\t'))
def data(archive,name):
 with zipfile.ZipFile(out/(archive+'.zip')) as z:
  yield from csv.DictReader(io.StringIO(z.read(name+'.tsv').decode()),delimiter='\t')
t=read('current_tree'); ids={x['path']:int(x['id']) for x in t}
layers=collections.defaultdict(list)
for n,k in [('governance','tree_row'),('operational','tree_row'),('scheduler','id'),('receipts','tree_row'),('index_history','id'),('code','path'),('workflows','path')]:
 pairs=read(n); assert len(pairs)==len(set(x[k] for x in pairs))
 for x in pairs:
  i=ids[x[k]] if k=='path' else int(x[k])
  if n=='scheduler':assert t[i-1]['path']==x['path'] and x['git_blob']==t[i-1]['git_blob']
  layers[i].append(n)
assert set(range(1,5177))-layers.keys()=={131,132}
for i in (131,132):layers[i].append('control-read')
cov={int(x['id']):x for x in read('coverage')}
changed={int(e['id']) for e in t if e['change']!='same'}
for i in changed:layers[i].append('live-delta')
g=collections.defaultdict(set);h=collections.defaultdict(set)
for label in ('path_graph','delta_graph'):
 for x in data(label,'edges'):
  i,j=int(x['source']),int(x['target'])
  if (i in changed)!=(label=='delta_graph'):continue
  g[i].add(j);h[j].add(i)
f=csv.writer(open(out/'review.tsv','w'),delimiter='\t',lineterminator='\n')
f.writerow(['id','path','role','review_tables','targeted_sources','incoming','outgoing','v1_400','retention','unresolved'])
for x in t:
 i=int(x['id']);p=x['path'];n=P(p).name
 assert layers[i]
 role=cov[i]['family'] if i in cov else 'new Monitor '+('receipt' if '/run_receipts/' in p else 'index' if 'INDEX_v' in p else 'input/output')
 fields=cov[i]['deep_review'] if i in cov else 'afternoon'
 if i in changed and i in cov:fields+=',afternoon'
 if fields=='unassigned':fields='family pass'
 gap='runtime reachability' if not h[i] else 'semantic depth varies'
 if i in [161,2980]:gap='v1.245 alternate blob unavailable'
 if i==4817:gap='private rehearsal source'
 if i==ids['qa/test_cfb_week13_opening.py']:gap='opening ZIP unavailable'
 if n=='cfb_weekly_tuesday_candidate_freeze.yml':gap='fit unavailable and empty frame'
 f.writerow([i,p,role,','.join(layers[i]),fields,len(h[i]),len(g[i]),x['v1_400'],'retain',gap])
print('rows',len(t),'no explicit inbound',sum(not h[i] for i in range(1,len(t)+1)),'distinct directed path pairs',sum(map(len,g.values())))
print('selected',sum(x['v1_400']=='Y' for x in t))
