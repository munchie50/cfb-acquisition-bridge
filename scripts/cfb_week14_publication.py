"""Compile and replay the approved Week 14 neutral publication profile."""
import json
import re
from pathlib import Path

import cfb_neutral_publication_gate as gate
from cfb_cbs_full_board_normalizer import WEEK14_URL, normalize
from cfb_neutral_publication_legacy_replay import packet
from cfb_neutral_weekly_reconciliation import board_offer
from cfb_week8_publication import apply

ROOT = Path(__file__).resolve().parents[1]
PROFILE = 'WEEK14'
SOURCE_TAG = 'cfb-week14-source-v1'
MARKET_PARENT = '17e9513839ba52d57f6d2f5add83470b11a56f65'
DECISION_PARENT = '062e2adaaf542da3eebce68d115fd0e15181235c'
KICKOFF_SOURCES = {
    '401869535': 'https://conferenceusa.com/sports/2026/10/19/fbchamp2026.aspx',
    'CBS-50052289': 'https://themw.com/news/2026/11/29/new-mexico-to-host-north-dakota-state-in-2026-mw-football-championship.aspx',
}


def source_rows(source, lineage, as_of, prior, *, profile=PROFILE):
    cfg = gate.profile_config(profile)
    page = WEEK14_URL if profile == PROFILE else WEEK14_URL.replace('week-14', 'week-15')
    if profile == 'WEEK16':
        page = json.loads(lineage)['urls'][0]
    gate.keys(source, ['path', 'blob', 'recovered_by'])
    path = (ROOT / source['path']).resolve()
    if path.parent != ROOT / 'evidence/operational' or path.suffix != '.md':
        raise ValueError('retained prospective operational capture required')
    capture = path.read_text()
    if gate.blob(capture) != source['blob']:
        raise ValueError('prospective capture blob mismatch')
    observed, now = map(gate.clock, (source['recovered_by'], as_of))
    if not cfg['start'] <= observed < cfg['end'] or not 0 <= (now-observed).total_seconds() <= 900:
        raise ValueError('fresh in-window prospective capture required')
    originals = {r['game_id']: r for r in json.loads(lineage)['rows']}
    elapsed = {gid:r['kickoff_utc'] for gid,r in prior.items() if gate.clock(r['kickoff_utc'])<observed}
    board = normalize(capture, lineage, source['recovered_by'], page,
                      profile=profile, retained_elapsed_kickoffs=elapsed)
    rows = []
    for game in board['games']:
        gid = game['game_id']
        original = originals[gid]
        kickoff = original['operational_kickoff_utc']
        raw_kick = game['source_kickoff_utc']
        if raw_kick is not None and gate.clock(raw_kick) != gate.clock(kickoff):
            raise ValueError('prospective kickoff differs from approved fixture')
        old = prior.get(gid)
        if gate.clock(kickoff) <= now and old is None:
            raise ValueError('elapsed prospective game lacks a prospective predecessor')
        row = dict(old) if old else dict(game_id=gid, first=None, current=None,
             current_availability='UNAVAILABLE', retained=None, diagnostic=None,
             kickoff_utc=kickoff, kickoff_source_url=original.get('kickoff_source_url') or KICKOFF_SOURCES.get(gid, page),
             kickoff_status='QUALIFIED' if gid in KICKOFF_SOURCES or original.get('kickoff_source_url') else 'RETAINED_UNVERIFIED')
        offer = None
        if gate.clock(kickoff) > now:
            offer = board_offer(game, source['recovered_by'])
            offer['source_url'] = page
            if profile == 'WEEK16':
                offer['source_url'] = json.loads(lineage)['urls'][original['source_week']-16]
                offer['event_id'] = original['live_cbs_id']
            if not any(offer[k] is not None for k in ('away_spread','home_spread','away_ml',
                     'home_ml','over_total','under_total')):
                offer = None
        apply(row, offer, as_of)
        rows.append(row)
    return rows


def opening_rows(lineage):
    return [dict(game_id=r['game_id'], state='PASS' if r['status']=='EXCLUSION' else 'INCONCLUSIVE',
                 reason=r.get('reason','Full v5.3 opportunity screening pending').replace('|',', '),
                 reconciliation_utc=None if r['status']=='EXCLUSION' else r['latest_decision_deadline_utc'],
                 planning_cutoff_utc=None, cutoff_authority='UNVERIFIED',
                 acceptable_number=None, execution_window=None)
            for r in json.loads(lineage)['rows']]


def stream(content, tag, parent, source_tag=SOURCE_TAG):
    source_pattern = r'^\x60\x60\x60'+source_tag+r'\n(.*?)^\x60\x60\x60[ \t]*$'
    packet_pattern = r'^\x60\x60\x60'+tag+r'\n(.*?)^\x60\x60\x60[ \t]*$'
    sources = list(re.finditer(source_pattern, content, re.M|re.S))
    packets = list(re.finditer(packet_pattern, content, re.M|re.S))
    if not sources or len(sources) != len(packets):
        raise ValueError('prospective source and packet history mismatch')
    prefix = content[:sources[0].start()]
    if gate.blob(prefix) != parent and (not prefix.endswith('\n') or gate.blob(prefix[:-1]) != parent):
        raise ValueError('prospective opening does not bind the approved prior publication')
    for source, saved in zip(sources, packets, strict=True):
        if not source.end() < saved.start() or content[source.end():saved.start()].strip():
            raise ValueError('prospective source packet order mismatch')
        yield json.loads(source[1]), json.loads(saved[1]), saved.end()


def publication_boundary(profile):
    if profile == PROFILE:
        return SOURCE_TAG, MARKET_PARENT, DECISION_PARENT
    if profile == 'WEEK15':
        return 'cfb-week15-source-v1', 'fd203f82e15266aa1a87bc23a2a6778a3ba7f783', '0eda3a81e97c7e9c178f4fbf563c62b6dfabe504'
    if profile == 'WEEK16':
        return 'cfb-week16-source-v1', 'd372d6690480bd6c06560c6c3003714073864fcc', '39539ed3d5d3d4029f58cf6abfe6834ee04efec8'
    raise ValueError('unsupported prospective publication profile')


def bootstrap_check(market, decision, lineage, *, profile=PROFILE):
    cfg = gate.profile_config(profile)
    source_tag, market_parent, decision_parent = publication_boundary(profile)
    previous = None
    for (source,m,mi),(other,d,di) in zip(stream(market,cfg['market_tag'],market_parent,source_tag),
                                          stream(decision,cfg['decision_tag'],decision_parent,source_tag),strict=True):
        if source != other or (m['cycle_id'],m['as_of_utc']) != (d['cycle_id'],d['as_of_utc']):
            raise ValueError('prospective source and cycle mismatch')
        if previous and gate.clock(source['recovered_by']) <= gate.clock(previous[0]['as_of_utc']):
            raise ValueError('prospective refresh must use a later capture')
        expected = source_rows(source,lineage,m['as_of_utc'],previous[3] if previous else {}, profile=profile)
        if m['rows'] != expected:
            raise ValueError('prospective market rows differ from retained capture')
        previous = gate.inputs(market[:mi],decision[:di],lineage,m['as_of_utc'],profile)
    return previous


def compile(market, decision, source, lineage, cycle, as_of, decision_rows, *, profile=PROFILE):
    cfg = gate.profile_config(profile)
    source_tag, _, _ = publication_boundary(profile)
    existing = f'\x60\x60\x60{source_tag}\n' in market
    prior = bootstrap_check(market,decision,lineage,profile=profile) if existing else None
    rows = source_rows(source,lineage,as_of,prior[3] if prior else {}, profile=profile)
    conditional = profile in ('WEEK15','WEEK16') and (
        any(row['state'] == 'CONDITIONAL' for row in decision_rows)
        or (prior and prior[1]['schema'] == gate.CONDITIONAL_DECISION_SCHEMA)
    )
    decisions = []
    for row in decision_rows:
        old = prior[4].get(row['game_id']) if prior else None
        same = old and all(old.get(k)==v for k,v in row.items())
        if row['state'] not in ('PASS','INCONCLUSIVE') and not (conditional and row['state'] == 'CONDITIONAL'):
            raise ValueError('prospective neutral compiler requires separate conditional qualification')
        decisions.append(old if same else dict(row,state_recorded_at_utc=as_of,state_evidence=cycle))
    if conditional:
        decisions = [dict(row, review_ref=row.get('review_ref')) for row in decisions]
    origin = packet(source,source_tag)
    m = dict(schema=gate.WEEKLY_MARKET_SCHEMA,cycle_id=cycle,as_of_utc=as_of,rows=rows)
    d = dict(schema=gate.CONDITIONAL_DECISION_SCHEMA if conditional else gate.WEEKLY_DECISION_SCHEMA,cycle_id=cycle,as_of_utc=as_of,rows=decisions)
    proposal = market+origin+packet(m,cfg['market_tag']), decision+origin+packet(d,cfg['decision_tag'])
    bootstrap_check(*proposal,lineage,profile=profile)
    return proposal
