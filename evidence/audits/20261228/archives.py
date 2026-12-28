"""Read-only Actions artifact validation. Supply original archive/<numeric ID>.zip and out/artifacts.tsv."""
from pathlib import Path
from collections import Counter
import csv,hashlib,zipfile,io,sys,json
def digest(b):return hashlib.sha256(b).hexdigest()
q=list(csv.DictReader(open('out/artifacts.tsv'),delimiter='\t'))
match={line.split()[0] for line in ['3a2cabfcd37e0bcf0cae85efc77eaa6755ffb12734d1e48c4c582ed1de375587','bf15ce41180bfb4e250d311df279e98c13b65432756ae07f7a30264cbae0e221','68fb5193ccb8828ac8d34dfe820101181c2bde078a04a6d5afd4c08bcf0cab45']}
out=csv.writer(open('out/artifact_members.tsv','w'),delimiter='\t',lineterminator='\n')
out.writerow(['artifact','member','bytes','sha256','validation'])
counts=Counter();objects=Counter();sz={};bad=[]
for row in q:
 p=Path('archive',row['id']+'.zip')
 if not p.exists():bad.append(row['id']);continue
 assert p.stat().st_size==int(row['bytes']) and 'sha256:'+digest(p.read_bytes())==row['digest'],p
 counts['archives']+=1
 with zipfile.ZipFile(p) as z:
  for e in z.infolist():
   if e.is_dir():continue
   h=hashlib.sha256();n=0
   with z.open(e) as f:
    while data:=f.read(2**20):
     n+=len(data);h.update(data)
   assert n==e.file_size
   x=h.hexdigest();objects[x]+=1;sz[x]=n
   test='CRC+size'
   if e.filename.lower().endswith('.json'):
    try:json.loads(z.read(e));test+='+JSON'
    except Exception:test+='+JSON-exception'
   counts[test]+=1
   out.writerow([row['id'],e.filename,n,x,test])
print(counts,'missing',bad[:8],len(bad),'members',sum(objects.values()),'unique',len(objects),'fit hashes',match & objects.keys())
print('logical',sum(sz[x]*n for x,n in objects.items()),'unique',sum(sz.values()))
