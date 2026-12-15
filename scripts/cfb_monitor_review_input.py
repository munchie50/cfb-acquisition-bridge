"""Persist the exact verified draft input before optional network research."""
import json
import os
from pathlib import Path
from cfb_receipt_delivery import save
from cfb_reviewed_monitor_publication import binding, latest_index, MARKET, DECISION, RECEIPTS
from cfb_recovery_navigation_reader import read
from cfb_monitor_collection import active_profile, utc

def retain(start, verified, proof):
    req = json.loads(start.read_text())
    run = req['run']
    inp = proof / 'review_input.json'
    if not inp.is_file():
        print('Compiler input missing. Continue independent research and inspect preflight job.')
        return
    data = json.loads(inp.read_text())
    m = json.loads((verified / 'manifest.json').read_text())
    if (data['head'],data['run'],data['attempt'],data['capture_blob'],data['source']) != (
            os.environ['GITHUB_SHA'],int(os.environ['GITHUB_RUN_ID']),int(os.environ['GITHUB_RUN_ATTEMPT']),
            binding(verified / 'capture.md')['blob'],m['recovered_by']):
        raise ValueError('unrelated Monitor input')
    profile = active_profile(utc())
    fixtures = json.loads(profile.lineage.read_text())['rows']
    ids = [r['game_id'] for r in data['decision_rows']]
    if len(ids)!=len(set(ids)) or set(ids)!={r['game_id'] for r in fixtures} or profile.name!=data['profile']:
        raise ValueError('Monitor fixture mismatch')
    index = latest_index()
    nav = read(index.read_text(),utc().isoformat())['frontier']['pointers']
    def pointer(kind):
        p, = [v for v in nav if v['purpose'].split(':')[0] == kind]
        ref = binding(Path(p['path']))
        if ref['blob'] != p['blob']:
            raise ValueError('stale '+kind)
        return ref
    evening = None
    for path in sorted(RECEIPTS.glob('CFB_EVENING_AVAILABILITY_*_RUN_CLOSURE.json'), reverse=True):
        closure = json.loads(path.read_text())
        item = closure.get('outputs',{}).get('handoff')
        if item and closure.get('role')=='EVENING_AVAILABILITY' and item['path'].endswith('_REVIEWED_AVAILABILITY_HANDOFF.json'):
            if binding(Path(item['path']))!=item:
                raise ValueError('Evening binding mismatch')
            evening=item
            break
    from cfb_receipt_markets import weekly_offers
    markets = weekly_offers(profile,profile.lineage,(verified/'capture.md').read_text(),m)
    packet=dict(weekly_markets=markets,run=run,role='MARKET_MONITOR',startup=binding(start),index=binding(index),
                market=binding(MARKET),decision=binding(DECISION),evening=evening,
                sheet=pointer('CURRENT_HOT_SHEET'),prior=pointer('CURRENT_BOWL_COMPANION'),
                screen=pointer('CURRENT_'+profile.name+'_SCREEN'),lineage=pointer('ACTIVE_'+profile.name+'_LINEAGE'),
                review_input=data)
    if binding(profile.lineage.relative_to(Path.cwd())) != packet['lineage']:
        raise ValueError('wrong active lineage')
    print('Verified review input',save('evidence/operational/'+run+'_REVIEW_INPUT.json',packet,os.environ['GITHUB_REF_NAME']))
