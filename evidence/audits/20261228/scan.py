"""Run from scratch containing src/ pinned tree and out/ audit bundle. No network or repository writes."""
import csv,json,ast,hashlib,base64,zipfile,gzip,io,posixpath,re,collections,itertools,sys,os,fnmatch,urllib.parse
from pathlib import Path as P
from collections import Counter, defaultdict
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
import yaml
out=P('out')
def tsv(f,h):
 w=csv.writer(open(out/f,'w'),delimiter='\t',lineterminator='\n');w.writerow(h.split());return w
files=list(csv.DictReader(open(out/'tree.tsv'),delimiter='\t'))
paths=[r['path'] for r in files]
ids={p:i+1 for i,p in enumerate(paths)}
base=defaultdict(list);hashes=defaultdict(list);same=Counter()
for r in files:
 p=r['path'];base[P(p).name].append(p);hashes[r['git_blob']].append(p);same[r['git_blob']]+=1
sha=lambda b:hashlib.sha256(b).hexdigest()
git=lambda b:hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
archive=tsv('members.tsv','container member decoded_bytes sha256 disposition')
issues=tsv('exceptions.tsv','id layer detail')
dyn=tsv('interfaces.tsv','id python_imports callsite_io function_count dynamic_paths status')
links=tsv('links.tsv','from_id target_path fragment occurrences disposition')
pin=tsv('pins.tsv','from_id to_id bound_blob instances comparison')
pat=re.compile(r'(?<![\w.-])(?:[.\w@*-]+/)*[.\w@*-]+\.(?:md|json|py|csv|ya?ml|R|js|cjs|sh|txt|html|patch|b64|zip|rds|parquet|pdf|png|ipynb)(?![\w.])',re.I|re.ASCII)
url=re.compile(r'https?://[^\s\x00"\'<>\\\]\)]+',re.I)
md=re.compile(r'\]\(([^)\s]+)\)')
oid=re.compile(r'(?<![a-fA-F\d])(?:[a-fA-F0-9]{64}|[a-fA-F0-9]{40})(?![a-fA-F\d])')
pair=re.compile(r'"path"\s*:\s*"([^"\n]+)"\s*,\s*"(?:blob|sha|blob_sha)"\s*:\s*"([a-f0-9]{40})"')
tmpl=re.compile(r'''["']([^"'\r\n]{0,140}(?:\*|\{[^{}\n]{1,50}\}|%s)[^"'\r\n]{0,130}\.(?:py|json|md|csv|yml|b64|txt|zip))["']''')
external=Counter();host_count=Counter();edges=Counter(); misses=Counter(); tokens=Counter();fps=Counter();patterns=Counter();data={};memo={};inbound=defaultdict(set);outbound=defaultdict(set)
def edge(p,q,kind,n):
 edges[ids[p],ids[q],kind]+=n
 inbound[q].add(p);outbound[p].add(q)
def unpack(i,p,b):
 buf=[]
 def record(name,u,mode):
  archive.writerow([i,name,len(u),sha(u),mode])
  if b'\0' not in u and len(u)<100_000_000:buf.append(u.decode('utf-8','replace'))
 if p.endswith('.b64'):b=base64.b64decode(b''.join(b.split()),validate=True)
 if b.startswith(b'PK'):
  z=zipfile.ZipFile(io.BytesIO(b));assert z.testzip() is None
  for n in z.infolist():
   if not n.is_dir():record(n.filename,z.read(n),'zip-CRC-ok')
 elif b.startswith(b'\x1f\x8b'):record(P(p).name[:-7],gzip.decompress(b),'gzip-CRC-ok')
 elif b.startswith(b'\x89PNG'):
  from PIL import Image
  im=Image.open(io.BytesIO(b));im.verify();record(P(p).stem,b,'PNG-verified')
 else:record(P(p).stem,b,'inner-format-review')
 return '\n'.join(buf)
def find(p,q):
 if q in ids:return q,'root'
 y=posixpath.normpath(posixpath.join(posixpath.dirname(p),q))
 if y in ids:return y,'relative'
 if '/' not in q and len(base.get(q,()))==1:return base[q][0],'basename'
 if q.strip('/') in ids:return q.strip('/'),'stripped'
 return '',('glob' if '*' in q else 'ambiguous' if len(base.get(q,()))>1 else 'unbound')
def get_slugs(q):
 if q not in memo:
  memo[q]=set(re.sub(r'[^\w -]','',h.lower()).replace(' ','-') for h in re.findall(r'^#+\s+(.+)$',P('src',q).read_text(errors='replace'),re.M))
 return memo[q]
def scan(p,s,i):
 code=p.endswith(('.py','.js','.cjs','.sh','.yml','.R'))
 for u,n in Counter(url.findall(s)).items():
  u=u.rstrip('.,:;');host=u.split('/')[2].lower().split('@')[-1]
  if len(host)>140 or not re.fullmatch(r'[a-z0-9._:-]+',host):host='template'
  external[i,host,sha(u.encode())]+=n;host_count[host]+=n
 for x,n in Counter(oid.findall(s)).items():
  kind='object-in-tree' if x in hashes else 'historical-or-other' if len(x)==40 else 'digest'
  tokens[i,kind,x]+=n
 for (q,h),n in Counter(pair.findall(s)).items():
  pin.writerow([i,ids.get(q,0),h,n,'current-bytes' if q in hashes.get(h,[]) else 'different-version' if q in ids else 'off-tree'])
 for q,n in Counter(pat.findall(s)).items():
  y,k=find(p,q)
  if y:edge(p,y,k,n)
  else:misses[i,q,k]+=n
 if p.endswith('.md'):
  for q,n in Counter(md.findall(s)).items():
   if ':' in q:continue
   a,_,frag=urllib.parse.unquote(q).partition('#')
   y=posixpath.normpath(posixpath.join(posixpath.dirname(p),a)) if a else p
   status='missing-relative' if y not in ids else 'anchor-review' if frag and frag not in get_slugs(y) else 'target-exists'
   links.writerow([i,y,frag,n,status])
 if code:
  imports=set();fs=[];io_calls=[];strings=Counter(tmpl.findall(s))
  for q,n in strings.items():
   glob=re.sub(r'\{[^{}]+\}|%s','*',q)
   targets=[y for y in paths if fnmatch.fnmatchcase(y if '/' in glob else y.rsplit('/',1)[-1],glob)]
   patterns[i,q,len(targets)]+=n
  if p.endswith('.py'):
   tree=ast.parse(s)
   for node in ast.walk(tree):
    if isinstance(node,ast.Import):imports.update(a.name for a in node.names)
    if isinstance(node,ast.ImportFrom) and node.module:imports.add(node.module)
    if isinstance(node,(ast.AsyncFunctionDef,ast.FunctionDef)):fs.append(node.name)
    if isinstance(node,ast.Call):
     k=getattr(node.func,'attr',None) or getattr(node.func,'id',None)
     if k in ['open','read_csv','read_bytes','read_text','write_text','write_bytes','urlopen','subprocess','run','check_output','read_parquet','glob','rglob','download','read_rds','get','post','load','loads']:
      io_calls.append(k)
     if k in ['open','Path','glob','rglob','urlopen','read_csv','read_parquet','write_text','write_bytes'] and node.args and not isinstance(node.args[0],ast.Constant):
      strings['call:'+k]+=1
   for x in imports:
    for y in (x.replace('.','/')+'.py',x.split('.')[-1]+'.py'):
     z,k=find(p,y)
     if z:edge(p,z,'import',1);break
  dyn.writerow([i,','.join(sorted(imports)),json.dumps(dict(Counter(io_calls)),separators=(',',':')),len(fs),sum(strings.values()),'AST' if p.endswith('.py') else 'static literals'])
def role(p):
 n=P(p).name
 for test,kind,producer in [
 ('RECOVERY_INDEX' in n,'recovery','governed checkpoint'),
 ('/run_receipts/' in p,'run evidence','role or closure worker'),
 ('/workflows/' in p,'workflow','Actions configuration'),
 (n.startswith('test_'),'regression','test author'),
 ('/bowls_2026/' in p,'trip desk','trip research or Monitor'),
 ('/recommendation_reviews/' in p,'recommendation','reviewer'),
 ('/scheduler_qa/' in p,'scheduler QA','QA or recovery'),
 ('/audits/' in p,'audit evidence','review or replay'),
 ('LEDGER' in n,'ledger','role depends on ledger'),
 ('HOT_SHEET' in n,'reader','publication or QA'),
 ('/operational/' in p,'operational','role inferred from stem'),
 (p.startswith(('qa/','analytics/','evidence/qa_')),'analytical QA','analysis'),
 (p.startswith('scripts/'),'executable','source author'),
 ('LEARNING' in n,'learning','weekly review or governance')]:
  if test:return kind,producer
 return 'controls or evidence','document owner unresolved'
seen={}
for r in files:
 p=r['path'];i=ids[p];x=P('src',p);state='text';lines=0;rows='';flag=[]
 if not x.is_file():data[p]=['absent',0,''];issues.writerow([i,'missing',p]);continue
 b=x.read_bytes();assert git(b)==r['git_blob'] and len(b)==int(r['bytes']),p
 try:
  if p.endswith(('.b64','.zip')):s=unpack(i,p,b);state='container'
  else:s=b.decode('utf-8-sig')
  lines=s.count('\n')+int(not s.endswith('\n'))
  if p.endswith('.json'):
   dup=[]
   def unique(kv):
    if len(kv)!=len(dict(kv)):dup.append(1)
    return dict(kv)
   v=json.loads(s,object_pairs_hook=unique);state='JSON';rows=len(v) if isinstance(v,(dict,list)) else '-'
   if dup:issues.writerow([i,'duplicate-JSON-keys',len(dup)]);state+='-duplicate'
  if p.endswith('.csv'):
   d=list(csv.reader(io.StringIO(s)));state='CSV';rows=len(d)-1
   if len(set(map(len,d)))>1:issues.writerow([i,'ragged-table',dict(Counter(map(len,d)))])
  if p.endswith('.yml'):v=yaml.load(s,Loader=yaml.BaseLoader);state='YAML';rows=len(v.get('jobs',{}))
  if p.endswith('.py'):state='Python'
 except Exception as e:
  issues.writerow([i,'decode/structure',type(e).__name__]);state='review';s=b.decode(errors='replace')
 try:scan(p,s,i)
 except Exception as e:issues.writerow([i,'scan',type(e).__name__]);state='scan-error'
 data[p]=[state,lines,rows]
 if i%500==0:print('scanned',i,flush=True)
for f,keys,c in [('edges','source target resolution',edges),('unbound','source literal class',misses),('external','source host url_sha256',external),('identities','source kind token',tokens),('patterns','source template candidates',patterns)]:
 w=tsv(f+'.tsv',keys+' instances')
 for k,v in c.items():w.writerow([*k,v])
w=tsv('sources.tsv','host mentions source_files distinct_urls')
ss=defaultdict(set);uu=defaultdict(set)
for i,h,u in external:ss[h].add(i);uu[h].add(u)
for h,n in host_count.most_common():w.writerow([h,n,len(ss[h]),len(uu[h])])
w=tsv('cycles.tsv','mode component size path_id')
for mode in ['all-mentions','python-import']:
 pairs=[(i,j) for i,j,k in edges if mode=='all-mentions' or k=='import']
 if not pairs:continue
 ii,jj=zip(*pairs);nn=len(files)+1
 cnt,l=connected_components(csr_matrix(([1]*len(ii),(ii,jj)),shape=(nn,nn)),directed=True,connection='strong')
 siz=Counter(l)
 for i in range(1,nn):
  if siz[l[i]]>1:w.writerow([mode,l[i],siz[l[i]],i])
d=tsv('coverage.tsv','id path family producer_class disposition check lines rows_or_keys duplicate_paths incoming outgoing deep_review')
sets={f.stem.replace('_paths',''):set(f.read_text().splitlines()) for f in out.glob('*_paths.txt')}
for r in files:
 p=r['path'];i=ids[p];kind,prod=role(p)
 disp='selected-reference' if r['v1_399']=='Y' else 'current-index' if p.endswith('INDEX_v1_399.md') else 'prior-index' if kind=='recovery' else 'historical-evidence' if kind in ('run evidence','audit evidence') else 'shared-candidate' if inbound[p] else 'unresolved-use'
 d.writerow([i,p,kind,prod,disp,*data[p],same[r['git_blob']]-1,len(inbound[p]),len(outbound[p]),','.join(k for k,v in sets.items() if p in v) or 'unassigned'])
print('formats',Counter(v[0] for v in data.values()))
for n,c in [('paths',edges),('unbound',misses),('external',external),('identity',tokens),('patterns',patterns)]:print(n,len(c),sum(c.values()))
