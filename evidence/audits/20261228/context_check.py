"""Run from a scratch directory with now/ at the verified audit cut and out/ at the review checkpoint."""
from pathlib import Path as P
from collections import Counter, defaultdict
import csv,io,zipfile,gzip,base64,re,json,hashlib
def tab(n):return list(csv.DictReader(open('out/'+n+'.tsv'),delimiter='\t'))
t=[{}]+tab('current_tree');q=[{}]+tab('reference_queue')
digest=lambda b:hashlib.sha256(b).hexdigest()
def get(i):
 p=t[i];b=P('now',p['path']).read_bytes()
 assert hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()==p['git_blob']
 return b
def unpack(b):
 if b.startswith(b'PK'):
  with zipfile.ZipFile(io.BytesIO(b)) as z:return '\n'.join(unpack(z.read(n)) for n in z.namelist())
 if b.startswith(b'\x1f\x8b'):b=gzip.decompress(b)
 return b.decode('utf8','ignore')
def source(i):
 b=get(i)
 if t[i]['path'].endswith('.b64'):b=base64.b64decode(b)
 return unpack(b)
lookup={(x['source'],x['literal']):j for j,x in enumerate(q) if j}
assert len(lookup)==6656
checks={}
for k in ['record_review','script_review','yaml_review']:
 for r in tab(k):
  j=int(r['queue_row']) if 'queue_row' in r else lookup[r['source'],r['literal']]
  assert j not in checks and r['source']==q[j]['source']
  checks[j]=(k,int(r.get('first_line',r.get('lines')).split(',')[0]),r.get('context',r.get('disposition')))
assert all(i in checks for i,x in enumerate(q) if i and x['class'] in ['unresolved literal','repository-like','workflow path'])
member=defaultdict(list);pool=defaultdict(list)
for name in ['artifact_members','afternoon_members','members']:
 for r in tab(name):
  key=r.get('artifact','tree-'+r.get('container',''));member[r['member']].append((key,r['sha256']));pool[r['sha256']].append(key)
base=defaultdict(list)
for i,r in enumerate(t[1:],1):base[P(r['path']).name].append(i);pool[digest(get(i))].append(str(i))
def nodes(obj):
 if isinstance(obj,dict):
  yield obj
  for v in obj.values():yield from nodes(v)
 elif isinstance(obj,list):
  for v in obj:yield from nodes(v)
a=base64.b64decode(get(1656));m=json.loads(get(1657));assert digest(a)==m['archive_sha256']
with zipfile.ZipFile(io.BytesIO(a)) as z:
 assert len(z.namelist())==len(m['files'])==55
 for r in m['files']:assert digest(z.read(r['name']))==r['sha256']
names={q[int(v['queue_row'])]['literal'] for v in tab('record_review') if v['context']=='capture-name-not-in-zip'}
support={(r['file'],r.get('sha256','')) for r in nodes(json.loads(get(1659))) if isinstance(r.get('file'),str) and r['file'] in names}
print('week10',len(names),len(support),sum(bool(h) for _,h in support),sum(bool(pool[h]) for _,h in support if h),names-set(k for k,h in support))
health=json.loads(get(2754));assert health['terminal_candidate']['blob']==t[2756]['git_blob'] and health['findings']['blob']==t[1156]['git_blob'] and health['classification']=='RUN_INCOMPLETE'
hist=json.loads(get(1923))
assert any(r['digest']=='sha256:'+hist['zip_sha256'] and r['id']=='11423386216' for r in tab('artifacts'))
fields=dict(re.findall(r'### (\S+)\s+```[^\n]*\n(.*?)\n```',source(855),re.S))
hh=json.loads(fields['manifest_v1_246.json'])['hashes']
assert all(digest((fields[k]+'\n').encode())==v for k,v in hh.items() if k in fields) and len(hh)==6 and len(set(hh.values()))==5
w=csv.writer(open('out/context.tsv','w'),delimiter='\t',lineterminator='\n')
w.writerow(['queue_row','source','first_matching_line','context','evidence_or_candidate_count'])
last=0;counts=Counter();fail=[];disagree=[]
for i,x in enumerate(q[1:],1):
 s=int(x['source']);l=x['literal'];c=x['class']
 if last!=s:body=source(s);last=s
 j=body.find(l);line=body.count('\n',0,j)+1 if j>=0 else 0
 if not line:fail.append(i)
 tag='';note=''
 if i in checks:
  k,y,context=checks[i];tag=k
  if l not in body.split('\n')[y-1]:disagree.append(i)
  note=context
 elif c=='remote-looking':
  tag='URL context' if ('//'+l) in body else 'host-like token';note=l.split('/')[0]
 elif c=='ambiguous basename':
  tag='package scope';note='tree candidates '+','.join(map(str,base[l]))
  if s==1923:
   entry=[h for key,h in member['s0/'+l] if key=='11423386216'];assert len(entry)==1 and entry[0] in body
   tag='Oct 6 ZIP matched';note='11423386216/s0/'+l
  if s==855:
   tag='inline manifest' if l in fields else 'shared digest'
   note=hh.get(l,'embedded JSON')
  if s==626:assert any(key=='tree-626' for key,h in member['candidate/'+l]);tag='internal name';note='candidate/'+l
  if s==4565:assert t[919]['git_blob']==t[2003]['git_blob'] and t[919]['git_blob'] in body;tag='two paths same blob';note='919,2003'
 elif c=='archive member candidate':
  v=member[l];assert v
  tag='archive name only';note=str(len(v))+' parents / '+str(len(set(h for k,h in v)))+' distinct hashes'
  if any(k=='tree-'+str(s) for k,h in v):tag='same archive name'
  elif any(h in body for k,h in v):tag='hash also present'
  elif any(k.isdigit() and k in body for k,h in v):tag='parent also named'
 elif c=='wildcard':tag='glob';note=x['matches']
 elif c=='possible fragment':
  tag='suffix or expression';note=str(sum(len(v) for k,v in base.items() if k.endswith(l)))
 elif c=='runtime path':tag='workspace or job path';note=l.split('/')[0]
 else:assert c=='language token';tag=c
 counts[tag]+=1;w.writerow([i,s,line,tag,note])
print(counts,'not located',len(fail),fail[:12],'line conflicts',len(disagree),disagree[:16])
