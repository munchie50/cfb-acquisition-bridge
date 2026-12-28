"""Check alternate blobs using the complete original Git hash of candidate prefix bytes only."""
import csv,re,hashlib,collections
from pathlib import Path as P
r=list(csv.DictReader(open('out/tree.tsv'),delimiter='\t'))
e=list(csv.DictReader(open('out/pin_exceptions.tsv'),delimiter='\t'))
w=csv.writer(open('out/prefix.tsv','w'),delimiter='\t',lineterminator='\n')
w.writerow(['target_id','other_blob','prefix_length','status'])
for i in sorted(set(int(x['target_id']) for x in e)):
 p=r[i-1]['path'];b=P('src',p).read_bytes()
 targets=set(x['other_blob'] for x in e if int(x['target_id'])==i)
 candidates=set()
 if len(b)<500000:candidates.update(x.end() for x in re.finditer(b'\n',b))
 for m in re.finditer(rb'\n(?=\n|#|```|---)',b):
  candidates.update([m.end(),m.start()])
 h={}
 for j in sorted(candidates):
  if not j:continue
  t=hashlib.sha1(b'blob %d\0'%j);t.update(memoryview(b)[:j]);d=t.hexdigest()
  if d in targets:h[d]=j
  if len(h)==len(targets):break
 for d in sorted(targets):w.writerow([i,d,h.get(d,''),'exact-prefix' if d in h else 'history-needed'])
 print(i,len(targets),len(h),flush=True)
