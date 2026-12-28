"""Offline read-only ledger and dependency replay. From scratch root with pinned checkout under src/."""
from pathlib import Path as P
from decimal import Decimal
from collections import Counter
import os,sys,csv,collections,re,hashlib,json,time
sys.path.insert(0,str(P("src/scripts").resolve()))
from cfb_ticket_intake import position,EXEC,MONEY,INDEX,verify,prepare,blob
from cfb_recovery_consumer_preflight import audit
from test_cfb_ticket_intake import fixture,AT
src=P('src')
t=(src/EXEC).read_text();m=(src/MONEY).read_text()
r={};h=set();conflicts=[]; groups=collections.defaultdict(list);start=None
for k,l in enumerate(t.splitlines(),1):
 if not l.startswith('|'):start=None;continue
 a=[v.strip() for v in l.strip('|').split('|')]
 if a[0]=='Execution ID':
  start=next((i for i,x in enumerate(a) if x.startswith("Stake")),None)
  hdr=l
  continue
 if start is None or not a[0].startswith('CFB_'):continue
 v=Decimal(a[start].replace('$',''))
 if a[0] in r:
  if r[a[0]]!=v:conflicts.append(k)
  continue
 h.add(hdr);r[a[0]]=v;groups[a[0].split('-')[0]].append(v)
print('Tables only, stake, distinct intake headers, conflicts:',len(r),sum(r.values()),len(h),conflicts)
for k,g in groups.items():print(k,len(g),sum(g))
# The supplemental parlay has a prose intake and a leg table, with one stake.
z=re.search(r"Execution ID: (CFB_NOV06-11)\..*?One \$(\d+\.\d+) three-leg parlay",t,re.S)
assert z and z[1] not in r
r[z[1]]=Decimal(z[2])
pos=position(m)
assert not conflicts and len(r)==pos[5] and sum(r.values())==pos[6]
print('Position counts and turnover consistent:',len(r)==pos[5],sum(r.values())==pos[6])
print('Explicitly recorded open tickets:',pos[0])
print('Money sections:',m.count('\n## '),'Execution sections:',t.count('\n## '))
old,tree,b=fixture(); new=prepare(old,tree,b,AT,AT)
print('All-at-once baseline replay and position equal:',verify(old,tree,new,AT),position(new[MONEY])==pos)
paths=Counter()
def get(p):
 paths[p]+=1
 return (src/p).read_bytes().decode()
n=INDEX+'399.md'
index=(src/n).read_text()
print(audit(index,get,'2026-12-28T18:51:09+00:00')['verdict'])
print('Loads, unique, raw bytes, distinct bytes, repeats:',sum(paths.values()),len(paths),sum((src/k).stat().st_size*v for k,v in paths.items()),sum((src/k).stat().st_size for k in paths),{k:v for k,v in paths.items() if v>1})
print('Preparation input bytes (two ledgers and index, before funding and metadata):',sum((src/k).stat().st_size for k in [n,EXEC,MONEY]))
# Bridge Dec 26 settlement and both Dec 28 intakes without relying on later funds.
from decimal import Decimal as D
settled=m[m.index("## December 26 CT • Pinstripe"):m.index("## CFB_DEC28_EQ01")]
for stake,ret in [('20.00','39.60'),('45.00','37.85'),('80.00','74.95')]:
 assert "$"+stake in settled and "$"+ret in settled
assert D("453.00")-D("145.00")+D("152.40")==pos[4]
assert D("40.00")+sum(groups["CFB_DEC28"])==pos[1]
assert pos[2]+sum(groups["CFB_DEC28"])==D("268.00") and pos[3]==D("152.40")
print("Dec 26 settlement and Dec 28 balances reconciled from evidence. No redemption inferred.")
