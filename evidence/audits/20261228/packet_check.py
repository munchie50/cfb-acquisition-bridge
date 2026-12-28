"""Reconcile paired observation and source packets. Supply a pinned checkout."""
import collections,sys,json,re,hashlib
from pathlib import Path as P
root=P(sys.argv[1]);o=root/'evidence/operational'
def load(name):
 s=(o/name).read_text()
 return [json.loads(t) for t in re.findall(r'^```cfb-[^\n]+\n(.*?)^\x60\x60\x60',s,re.S|re.M)]
markets=load('CFB_MARKET_MONITOR_STATE.md');decisions=load('CFB_DECISION_WAIT_LEDGER.md')
assert len(markets)==len(decisions)
c=collections.Counter();pm={};pd={};logs=[]
for m,d in zip(markets,decisions):
 if 'rows' not in m:
  assert m==d;c['sources']+=1;continue
 assert m['cycle_id']==d['cycle_id'] and m['as_of_utc']==d['as_of_utc']
 get=lambda j:{r['game_id']:r for r in j['rows']}
 q=get(d);v=get(m);assert set(q)==set(v) and len(q)==len(d['rows'])==len(m['rows'])
 c['packets']+=1;c['rows']+=len(q)
 changed=sum(q[k]!=pd.get(k) for k in q)
 c['repeated_decisions']+=len(q)-changed;c['equal_decision_maps']+=int(q==pd)
 c['repeated_market']+=sum(v[k]==pm.get(k) for k in v);c['equal_market_maps']+=int(v==pm)
 logs.append((m['as_of_utc'],len(q),changed,q==pd,v==pm))
 pm,pd=v,q
print(dict(c));print('last_observation',logs[-1])
