"""Read-only reconstruction from exact historical prefix hashes. Run with pinned checkout as cwd."""
import hashlib,sys,subprocess,unittest
from unittest.mock import patch
from pathlib import Path
sys.path[:0]=['scripts','qa']
import test_cfb_week13_reassessment_replay as tests
ref='6620ef3ad0e67e60dae020544897fd630e0497e3'
hist={'CFB_DECISION_WAIT_LEDGER.md':(3973337,'c6214c77b41d447696e3c9c7956b85019f6e4432'),
      'CFB_MARKET_MONITOR_STATE.md':(7819856,'a34ee848311b8bf87a9d4b0edab4671b6a776690')}
def get(args,*other,**params):
 name=args[-1].split('/')[-1]
 assert args==['git','show',ref+':evidence/operational/'+name] and name in hist
 n,sha=hist[name];b=Path('evidence/operational',name).read_bytes()[:n]
 assert hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()==sha
 return b
with patch.object(subprocess,'check_output',get):
 r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(tests))
 assert r.wasSuccessful()
