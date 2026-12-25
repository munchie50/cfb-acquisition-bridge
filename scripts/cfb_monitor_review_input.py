"""Persist the exact verified draft input before optional network research."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from cfb_receipt_delivery import save
from cfb_reviewed_monitor_publication import binding, latest_index, MARKET, DECISION, RECEIPTS, OPS
from cfb_recovery_navigation_reader import read
from cfb_monitor_collection import active_profile, utc


def retain_refresh(marker, req, packet):
    """Attach one new collection to the original scheduled review. Never replace its evidence."""
    from cfb_health_handoff import MONITOR, publish
    run = req['run']
    slot = datetime.fromisoformat(req['scheduled_for'])
    if (slot.tzinfo is None or run != slot.astimezone(timezone.utc).strftime('CFB_MARKET_MONITOR_%Y%m%dT%H%M%SZ_SLOT')
            or req['schema'] != 'CFB_ROLE_HANDOFF_V1' or req['trigger'] != 'scheduled'
            or req['role'] != 'MARKET_MONITOR' or req['task_id'] != MONITOR or not req['id']
            or packet['startup']['path'] != str(RECEIPTS / (run+'_RUN_STARTED.json'))
            or marker != RECEIPTS / (run+'_MARKET_REFRESH.json')):
        raise ValueError('Refresh belongs to another slot')
    source = OPS / (run+'_REVIEW_INPUT.json')
    old = json.loads(source.read_text())
    prior, fresh = old['review_input'], packet['review_input']
    expected = dict(schema='CFB_MONITOR_REFRESH_V1', run=run, role='MARKET_MONITOR',
                    startup=packet['startup'], input=binding(source), expired_capture=prior['capture_blob'])
    if json.loads(marker.read_text()) != expected:
        raise ValueError('Refresh marker does not bind original review')
    if any(any(RECEIPTS.glob(run+suffix)) for suffix in
           ('_PUBLICATION*.json', '_READY.json', '_TERMINAL_CANDIDATE.json', '*_RUN_CLOSURE.*')):
        raise ValueError('Monitor already submitted or closed')
    if (any(old[k] != v for k,v in packet.items() if k not in ('review_input','weekly_markets'))
            or prior['profile'] != fresh['profile'] or prior['decision_rows'] != fresh['decision_rows']):
        raise ValueError('Refresh authority or decision rows changed')
    observed = datetime.fromisoformat(fresh['source'])
    if ((observed - datetime.fromisoformat(prior['source'])).total_seconds() <= 900
            or not 0 <= (utc()-observed).total_seconds() <= 900):
        raise ValueError('Expected expired original and fresh replacement')
    packet['refresh'] = binding(marker)
    return publish(str(OPS / (run+'_REFRESH_INPUT.json')), packet, os.environ['GITHUB_REF_NAME'])


def retain(start, verified, proof, *, refresh=None):
    req = json.loads(start.read_text())
    run = req['run']
    inp = proof / 'review_input.json'
    if not inp.is_file():
        if refresh:
            raise ValueError('Refresh compiler input missing')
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
    if refresh:
        if data['capture'] != (verified/'capture.md').read_text():
            raise ValueError('Refresh capture content mismatch')
        print('Verified refreshed review input',retain_refresh(refresh,req,packet))
        return
    print('Verified review input',save('evidence/operational/'+run+'_REVIEW_INPUT.json',packet,os.environ['GITHUB_REF_NAME']))
