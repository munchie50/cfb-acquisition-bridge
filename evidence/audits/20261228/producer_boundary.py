from pathlib import Path
import hashlib,json
import numpy as np
import pandas as pd
p=Path("scripts/phase4_challenger_b_2026_refresh_predict_v1_246.py")
s=p.read_text()
sh=lambda b:hashlib.sha256(b).hexdigest()
assert sh(s.encode())=="62784e62d49e92b11a069792f8c8c14def0e9e7bc9eb7a00b4793b95f1a8ebfd"
# Replay the isolated adaptation already recorded in the Dec 22 QA README, in memory.
s2=s.replace("E=pd.DataFrame(exclusions);",'E=pd.DataFrame(exclusions) if exclusions else pd.DataFrame(columns=["season","game_id","start_date","home_team","away_team","population_class","venue_state","reasons"]);')
assert sh(s2.encode())=="189098aad336b6c1b4df3dbe438bf9dfd59085829c087f2e2082e41dd8b28af2"
def check(src,d):
 lines=src.splitlines()
 block=lines[30]+'\n'+'\n'.join(lines[85:91])
 try:exec(block,dict(d,pd=pd,np=np))
 except AttributeError as e:return str(e),'X' if not d['rows'] else 'E'
 except SystemExit as e:return 'rejected',str(e)
 return 'passed'
print('pandas',pd.__version__,'numpy',np.__version__)
for path in sorted(Path('evidence/audits').rglob('challenger_b_2026_refresh_exclusions_v1_246.csv')):
 root=path.parent; mf=json.loads((root/'manifest_v1_246.json').read_text())
 hashes=mf['hashes']
 print(root, 'manifest ok',len(hashes),all(sh((root/f).read_bytes())==h for f,h in hashes.items()))
 def read(name):return pd.read_csv(root/('challenger_b_2026_refresh_'+name+'_v1_246.csv'),dtype={'game_id':str})
 def reconstruct(name):
  x=read(name)
  return x.drop(columns=[c for c in x if c.startswith(('snapshot_','pred_'))]).to_dict('records')
 d=dict(rows=reconstruct('fair_predictions'),exclusions=reconstruct('exclusions'),sideledger=reconstruct('feature_eligibility_ledger'),audit=reconstruct('chronology_audit'),S=read('target_ledger'))
 print(len(d['S']),len(d['rows']),len(d['exclusions']),len(d['audit']),check(s,d),check(s2,d))
 if len(d['S'])==1:
  t=dict(d,rows=[],exclusions=[dict(game_id=d['rows'][0]['game_id'])])
  print('all excluded',check(s,t),check(s2,t))
 if len(d['S'])==4:
  for label,arg in [('mixed',dict(rows=d['rows'][1:],exclusions=[dict(game_id=d['rows'][0]['game_id'])])),('overlap',dict(rows=d['rows'][1:],exclusions=[dict(game_id=d['rows'][1]['game_id'])])),('wrong ID',dict(rows=d['rows'][1:],exclusions=[dict(game_id='999999999')])),('chronology',dict(audit=[dict(r,strict_chronology=False) for r in d['audit']])),('duplicated side',dict(sideledger=[d['sideledger'][0]]*8))]:
   t=dict(d,**arg)
   print(label,check(s,t),check(s2,t))
