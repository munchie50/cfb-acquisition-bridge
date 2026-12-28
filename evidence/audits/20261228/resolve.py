"""Classify dependency exceptions against the pinned files and existing static tables."""
import ast,collections,csv,re,sys,os,json,zipfile,hashlib
from pathlib import Path as P
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
def read(k):return list(csv.DictReader(open('out/'+k+'.tsv'),delimiter='\t'))
def wr(k,h):
 w=csv.writer(open('out/'+k+'.tsv','w'),delimiter='\t',lineterminator='\n');w.writerow(h.split());return w
r=read('tree'); paths=['']+[v['path'] for v in r]; ids={p:i for i,p in enumerate(paths)};hashes={v['path']:v['git_blob'] for v in r}
a=wr('link_review','source target fragment result')
for q in read('links'):
 p=q['target_path'];status=q['disposition']
 if status=='target-exists':continue
 if p.startswith('/books-icons/'):st='saved-site-asset'
 elif '<Base64-Image-Removed>' in p:st='redacted-placeholder'
 elif P('src',p).is_dir():st='directory'
 elif re.fullmatch(r'L\d+-L\d+',q['fragment']) and int(q['fragment'].split('-L')[-1])<=len(P('src',p).read_text().splitlines()):st='valid-range-check-semantic-drift'
 else:st='open'
 a.writerow([q['from_id'],p,q['fragment'],st])
mods={P(p).stem:i for i,p in enumerate(paths) if p.endswith('.py')}
z=wr('import_review','from_id to_id line at_module_root'); ii=[];jj=[]
for p in paths:
 if not p.endswith('.py'):continue
 tree=ast.parse(P('src',p).read_text())
 for node in ast.walk(tree):
  names=([n.name for n in node.names] if isinstance(node,ast.Import) else [node.module] if isinstance(node,ast.ImportFrom) and node.module else [])
  for n in names:
   if n.split('.')[-1] not in mods:continue
   i=ids[p];j=mods[n.split('.')[-1]]
   z.writerow([i,j,node.lineno,node in tree.body])
   if node in tree.body:ii.append(i);jj.append(j)
n=len(paths)
c,v=connected_components(csr_matrix(([1]*len(ii),(ii,jj)),shape=(n,n)),directed=True,connection='strong')
print('top-level SCC sizes',[k for k in collections.Counter(v).values() if k>1])
a=wr('offtree','source target blob classification')
for i,p in enumerate(paths):
 if not p.endswith(('.json','.md','.py','.js','.yml','.txt')):continue
 for q,h in set(re.findall(r'"path"\s*:\s*"([^"\n]+)"\s*,\s*"(?:blob|sha|blob_sha)"\s*:\s*"([a-f0-9]{40})"',P('src',p).read_text())):
  if q in ids:continue
  a.writerow([i,q,h,'requires-branch-or-provenance'])
nh=collections.defaultdict(list)
for x in read('pins'):
 if x['comparison']=='different-version':nh[int(x['to_id'])].append(x)
print('different',len(nh),sum(len(set(r['bound_blob'] for r in z)) for z in nh.values()),[(paths[k],len(nh[k])) for k in sorted(nh,key=lambda k:-len(nh[k]))[:8]])
d=wr('pin_exceptions','target_id other_blob source_count examples')
for k in sorted(nh):
 for h in sorted({r['bound_blob'] for r in nh[k]}):
  ls=[r['from_id'] for r in nh[k] if r['bound_blob']==h]
  d.writerow([k,h,len(ls),','.join(ls[:4])])
a=wr('index_history','id version bytes frontiers last_pointers same_path_blob_as_baseline broken_json top_heading_matches')
for i,p in enumerate(paths):
 if 'CFB_ENGINE_CURRENT_RECOVERY_INDEX_v' not in p:continue
 s=P('src',p).read_text();f=re.findall(r'^```cfb-frontier-json\s*\n(.*?)^```',s,re.S|re.M)
 v=p.split('_')[-1].split('.')[0]
 k=0;pp=[]
 for x in f:
  try:pp=json.loads(x)['pointers']
  except Exception:k+=1
 a.writerow([i,v,len(s.encode()),len(f),len(pp),sum(hashes.get(e.get('path'))==e.get('blob') for e in pp),k,'1.'+v in s.splitlines()[0]])
