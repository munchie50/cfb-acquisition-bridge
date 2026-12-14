"""Versioned conditional display from immutable prospective review evidence.

This is a presentation validator, not a bet selector, source-truth certifier or
model promotion. No Caesars quote is required or fabricated.
"""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import parse_qs, urlparse
import cfb_neutral_publication_gate as gate
from cfb_consensus_reference import identity_key, reference

SCHEMA = 'CFB_WEEKLY_CONDITIONAL_DECISION_V3'
REVIEW_SCHEMA = 'CFB_PROSPECTIVE_CONDITIONAL_REVIEW_V1'
RETRIEVAL_REVIEW_SCHEMA = 'CFB_PROSPECTIVE_CONDITIONAL_REVIEW_V2'
RECONSIDERATION_REVIEW_SCHEMA = 'CFB_PROSPECTIVE_RECONSIDERATION_REVIEW_V3'
AGGREGATE_REVIEW_SCHEMA = 'CFB_PROSPECTIVE_CONDITIONAL_REVIEW_V4'
ROOT = Path(__file__).resolve().parents[1]


def market_reference(review, as_of):
    packet = review['market_reference']
    if review['schema'] == REVIEW_SCHEMA:
        result = reference(packet, as_of)
        if result['status'] != 'STRUCTURALLY_QUALIFIED_DESCRIPTIVE_REFERENCE':
            raise ValueError('conditional review requires qualified non-Caesars reference constituents/clocks')
        return result
    # Lower-maturity qualitative Beta may use one explicitly identified public
    # benchmark. This never turns unknown update clocks into current consensus.
    allowed = ['game_id', 'market', 'selection', 'period', 'kickoff_utc',
               'kickoff_source_url', 'collection_start', 'collection_end', 'quotes', 'clock_semantics']
    aggregate = (review['schema'] == AGGREGATE_REVIEW_SCHEMA
                 or (review['schema'] == RECONSIDERATION_REVIEW_SCHEMA
                     and 'source_kind' in packet))
    if aggregate: allowed.append('source_kind')
    gate.keys(packet, allowed)
    if packet['clock_semantics'] not in ('EXACT_RETRIEVAL', 'RESPONSE_RECOVERED_BY'):
        raise ValueError('explicit retrieval-only clock semantics required')
    if not isinstance(packet['quotes'], list) or len(packet['quotes']) != 1:
        raise ValueError('one identified benchmark required; do not synthesize consensus')
    q = packet['quotes'][0]
    providers = {'draftkings': ('sportsbook.draftkings.com', 'www.espn.com'),
                 'fanduel': ('sportsbook.fanduel.com',)}
    operator = identity_key(q['operator'])
    if operator not in providers or identity_key(q['book']) != operator:
        raise ValueError('unqualified identified benchmark operator')
    if aggregate:
        source, link = map(urlparse, (q['source_url'], q['operator_evidence_url']))
        query, linked = parse_qs(source.query, keep_blank_values=True), parse_qs(link.query, keep_blank_values=True)
        if (packet['source_kind'] != 'DRAFTKINGS_PUBLIC_AGGREGATE_TABLE' or
                operator != 'draftkings' or source.scheme != 'https' or
                source.netloc != 'dknetwork.draftkings.com' or
                source.path != '/draftkings-sportsbook-betting-splits/' or
                set(query) != {'itm_content', 'tb_edate', 'tb_eg', 'tb_page'} or
                any(len(v) != 1 for v in query.values()) or
                query.get('itm_content') != ['NCAA Football'] or
                query.get('tb_edate') != ['n30days'] or
                query.get('tb_eg') != ['87637'] or
                not re.fullmatch(r'[1-9]\d*', query.get('tb_page', [''])[0]) or
                link.scheme != 'https' or link.netloc != providers[operator][0] or
                not re.fullmatch(r'/event/(?:[^/]+/)?\d+', link.path) or
                linked.get('dkinternal_referrer_source') != ['dknetwork'] or
                len(linked.get('outcomes', [])) != 1 or not linked['outcomes'][0]):
            raise ValueError('unqualified public aggregate table/source-selection link')
    else:
        source, link = map(urlparse, (q['source_url'], q['operator_evidence_url']))
        if source.hostname == 'site.api.espn.com':
            query = parse_qs(source.query, keep_blank_values=True)
            linked = parse_qs(link.query, keep_blank_values=True)
            if (operator != 'draftkings' or source.scheme != 'https' or
                    source.netloc != 'site.api.espn.com' or
                    source.path != '/apis/site/v2/sports/football/college-football/summary' or
                    set(query) != {'event'} or query['event'] != [str(packet['game_id'])] or
                    source.fragment or q.get('offer_updated_at') is not None or
                    link.scheme != 'https' or link.netloc != providers[operator][0] or
                    not re.fullmatch(r'/event/(?:[^/]+/)?\d+', link.path) or
                    len(linked.get('outcomes', [])) != 1 or not linked['outcomes'][0]):
                raise ValueError('unqualified primary ESPN summary benchmark/source-selection link')
        elif (source.hostname not in providers[operator] or
              link.hostname != providers[operator][0]):
            raise ValueError('identified benchmark source/operator evidence mismatch')
    base = {k: v for k, v in packet.items() if k not in ('clock_semantics', 'source_kind')}
    result = reference(base, as_of)
    if set(result['reasons']) - {'FEWER_THAN_THREE_INDEPENDENT_OPERATORS', 'OFFER_UPDATE_UNKNOWN'}:
        raise ValueError('unqualified retrieval-only source chronology')
    if (gate.clock(packet['collection_end']) - gate.clock(packet['collection_start'])).total_seconds() > 900:
        raise ValueError('retrieval-only collection window exceeds fifteen minutes')
    result.update(status='IDENTIFIED_RETRIEVAL_ONLY_BENCHMARK',
                  clock_semantics=packet['clock_semantics'], consensus='CONSENSUS_UNAVAILABLE')
    if aggregate:
        result.update(source_kind=packet['source_kind'],
                      jurisdiction_scope='ALL_JURISDICTIONS_NOT_A_VENUE_OFFER')
    return result


def load_review(ref):
    gate.keys(ref, ['path', 'commit', 'blob'])
    if not isinstance(ref['path'], str) or not re.fullmatch(r'evidence/operational/recommendation_reviews/[A-Za-z0-9_-]+\.json', ref['path']):
        raise ValueError('review must be an append-only governed recommendation-review JSON')
    for key in ('commit', 'blob'):
        if not isinstance(ref[key], str) or not re.fullmatch(r'[0-9a-f]{40}', ref[key]): raise ValueError('invalid immutable review identity')
    def git(*args):
        return subprocess.check_output(['git', '-C', str(ROOT), *args], stderr=subprocess.DEVNULL).decode('utf-8')
    try:
        subprocess.run(['git', '-C', str(ROOT), 'merge-base', '--is-ancestor', ref['commit'], 'HEAD'],
                       check=True, capture_output=True)
        content = git('show', ref['commit'] + ':' + ref['path'])
        committed = git('show', '-s', '--format=%cI', ref['commit']).strip()
    except (subprocess.CalledProcessError, UnicodeDecodeError) as exc:
        raise ValueError('review commit/path not recovered in current accepted ancestry') from exc
    if gate.blob(content) != ref['blob']: raise ValueError('review blob/path binding mismatch')
    return content, committed


def reconsideration(row, previous, as_of):
    """Qualify a new prospective review, never modify the earlier PASS."""
    if previous.get('state') != 'PASS' or row.get('state') != 'CONDITIONAL':
        raise ValueError('closed PASS reopened without qualified conditional reconsideration')
    content, committed_at = load_review(row['review_ref'])
    r = json.loads(content, object_pairs_hook=gate.unique)
    if r.get('schema') != RECONSIDERATION_REVIEW_SCHEMA:
        raise ValueError('closed PASS reopened without explicit reconsideration review')
    evidence = r.get('reconsideration')
    gate.keys(evidence, ['prior_row_blob', 'reason'])
    if evidence['prior_row_blob'] != gate.blob(json.dumps(previous, sort_keys=True, separators=(',', ':'))):
        raise ValueError('reconsideration prior PASS row binding mismatch')
    gate.text(evidence['reason'])
    prior_at = gate.clock(previous['state_recorded_at_utc'])
    recorded, committed, state_at, now = map(gate.clock, (r['recorded_at_utc'], committed_at, row['state_recorded_at_utc'], as_of))
    if not prior_at < recorded <= committed <= state_at <= now:
        raise ValueError('reconsideration must be prospective after prior PASS')
    if gate.clock(r['market_reference']['collection_start']) <= prior_at:
        raise ValueError('reconsideration requires newly acquired benchmark after PASS')
    if not any(gate.clock(s['retrieved_at']) > prior_at for s in r['material_sources']):
        raise ValueError('reconsideration requires new material review after PASS')
    limit = previous.get('acceptable_number')
    if limit is not None and row.get('acceptable_number') != limit:
        raise ValueError('reconsideration cannot change an established original limit')
    cutoff = previous.get('planning_cutoff_utc')
    if cutoff is not None and (now >= gate.clock(cutoff) or row.get('planning_cutoff_utc') is None or gate.clock(row['planning_cutoff_utc']) > gate.clock(cutoff)):
        raise ValueError('reconsideration cannot reopen expired or extend saved cutoff')


def validate(row, market_row, model, as_of, lineage_sha=gate.LINEAGE_SHA):
    if lineage_sha not in tuple(gate.profile_config(p)['lineage'] for p in ('WEEK7','WEEK8','WEEK9','WEEK10','WEEK11','WEEK12','WEEK13','WEEK15','WEEK16')):raise ValueError('unqualified conditional lineage profile')
    content, committed_at = load_review(row['review_ref'])
    r = json.loads(content, object_pairs_hook=gate.unique)
    gate.keys(r, ['schema', 'game_id', 'state', 'recorded_at_utc', 'original_lineage_blob',
                  'maturity', 'market', 'selection', 'rationale', 'model_review',
                  'material_sources', 'uncertainty', 'decision_rule', 'source_qualification',
                  'market_reference', 'acceptable_number', 'reconciliation_utc',
                  'planning_cutoff_utc', 'cutoff_basis', 'execution_window'] +
                  (['reconsideration'] if r.get('schema') == RECONSIDERATION_REVIEW_SCHEMA else []))
    if r['schema'] not in (REVIEW_SCHEMA, RETRIEVAL_REVIEW_SCHEMA, RECONSIDERATION_REVIEW_SCHEMA, AGGREGATE_REVIEW_SCHEMA) or r['state'] != 'CONDITIONAL': raise ValueError('unsupported recommendation review/state')
    if r['schema'] == RECONSIDERATION_REVIEW_SCHEMA:
        gate.keys(r['reconsideration'], ['prior_row_blob', 'reason'])
        gate.text(r['reconsideration']['reason'])
        if not re.fullmatch(r'[0-9a-f]{40}', r['reconsideration']['prior_row_blob']):
            raise ValueError('invalid reconsideration prior-row digest')
    if r['game_id'] != row['game_id'] or r['original_lineage_blob'] != lineage_sha:
        raise ValueError('review game/original-model lineage mismatch')
    status = model['status'] if lineage_sha in (gate.profile_config('WEEK15')['lineage'],gate.profile_config('WEEK16')['lineage']) else model['first_frozen_status']
    if status != 'PREDICTION': raise ValueError('conditional review cannot replace original model exclusion')
    now = gate.clock(as_of)
    recorded, committed, state_at = map(gate.clock, (r['recorded_at_utc'], committed_at, row['state_recorded_at_utc']))
    if not recorded <= committed <= state_at <= now: raise ValueError('review must pre-exist prospective decision boundary')
    kickoff = gate.clock(market_row['kickoff_utc']) if market_row['kickoff_utc'] else None
    if kickoff is None or now >= kickoff or market_row['kickoff_status'] != 'QUALIFIED':
        raise ValueError('conditional recommendation requires qualified future kickoff')
    if r['maturity'] != 'CONTROLLED_BETA_RECOMMENDATION': raise ValueError('unsupported/unearned recommendation maturity')
    for field in ('rationale', 'model_review', 'uncertainty', 'decision_rule', 'source_qualification', 'cutoff_basis'):
        gate.text(r[field])
    if not isinstance(r['material_sources'], list) or not r['material_sources']:
        raise ValueError('material availability review sources required')
    for source in r['material_sources']:
        gate.keys(source, ['url', 'retrieved_at', 'finding'])
        gate.url(source['url']); gate.text(source['finding'])
        if gate.clock(source['retrieved_at']) > recorded: raise ValueError('material source acquired after review')
    if r['market'] not in ('SPREAD', 'TOTAL', 'MONEYLINE'): raise ValueError('unknown recommendation market')
    selections = ('over', 'under') if r['market'] == 'TOTAL' else ('away', 'home')
    if r['selection'] not in selections: raise ValueError('invalid recommendation selection')
    packet = r['market_reference']
    if any(packet.get(k) != r[k] for k in ('game_id', 'market', 'selection')):
        raise ValueError('review reference game/market/selection mismatch')
    if packet.get('kickoff_utc') != market_row['kickoff_utc'] or packet.get('kickoff_source_url') != market_row['kickoff_source_url']:
        raise ValueError('review/canonical kickoff binding mismatch')
    if gate.clock(packet['collection_end']) > recorded: raise ValueError('market source acquired after review')
    benchmark = market_reference(r, as_of)
    limit = r['acceptable_number']
    gate.keys(limit, ['market', 'selection', 'line', 'minimum_price', 'direction'])
    if any(limit[k] != r[k] for k in ('market', 'selection')): raise ValueError('limit selection mismatch')
    gate.number(limit['minimum_price'], True)
    if limit['minimum_price'] is None: raise ValueError('minimum acceptable price required')
    expected_direction = 'PRICE_ONLY' if r['market'] == 'MONEYLINE' else 'AT_MOST' if r['selection'] == 'over' else 'AT_LEAST'
    if limit['direction'] != expected_direction: raise ValueError('incorrect line-limit direction')
    if r['market'] == 'MONEYLINE':
        if limit['line'] is not None: raise ValueError('moneyline has no points line')
    else:
        gate.number(limit['line'])
        if limit['line'] is None or (r['market'] == 'TOTAL' and limit['line'] <= 0): raise ValueError('acceptable points limit required')
    for key in ('acceptable_number', 'reconciliation_utc', 'planning_cutoff_utc', 'execution_window'):
        if row[key] != r[key]: raise ValueError('canonical decision differs from immutable review ' + key)
    if row['reason'] != r['rationale'] or row['cutoff_authority'] != 'REVIEW_EVIDENCED':
        raise ValueError('review rationale/cutoff authority mismatch')
    review_at, cutoff = map(gate.clock, (r['reconciliation_utc'], r['planning_cutoff_utc']))
    window = r['execution_window']; gate.keys(window, ['start_utc', 'end_utc'])
    start, end = map(gate.clock, (window['start_utc'], window['end_utc']))
    if not recorded <= start < end == cutoff < kickoff or not now < review_at <= cutoff or not now < end:
        raise ValueError('conditional review/validity cutoff expired or inconsistent')
    return r, benchmark


def display(row, market_row, model, as_of, lineage_sha=gate.LINEAGE_SHA):
    r, benchmark = validate(row, market_row, model, as_of, lineage_sha)
    limit = r['acceptable_number']
    number = '' if limit['line'] is None else f"{limit['direction']} {limit['line']:g}; "
    conditions = f"{r['selection']} {r['market']}; {number}minimum price {limit['minimum_price']:+d}; valid until {r['planning_cutoff_utc']}; VENUE_CONFIRMATION_PENDING; not a placed bet"
    conditions += '; uncertainty: '+r['uncertainty']
    if benchmark['status'] == 'IDENTIFIED_RETRIEVAL_ONLY_BENCHMARK':
        context = (f"IDENTIFIED_RETRIEVAL_ONLY_BENCHMARK; CONSENSUS_UNAVAILABLE; "
                   f"{benchmark['clock_semantics']}; boundary {r['market_reference']['collection_end']}; "
                   "offer-update UNKNOWN unless explicitly supplied; execution UNVERIFIED; "
                   "source truth independently reviewed, not certified by renderer")
        if 'source_kind' in benchmark:
            context += '; '+benchmark['source_kind']+'; '+benchmark['jurisdiction_scope']
    else:
        context = f"REVIEW-EVIDENCED non-Caesars reference: {benchmark['operator_count']} operators; points {benchmark['reference_points']}; dispersion {benchmark['points_range']}; boundary {r['market_reference']['collection_end']}; source truth independently reviewed, not certified by renderer"
    context += '; prices at reference line '+str(benchmark['exact_reference_line_price_range'])+'; '+benchmark['price_comparison']
    for q in benchmark['constituents']:
        exclusion=' [EXCLUDED FROM REFERENCE]' if any(identity_key(s).startswith('caesars') for s in (q['book'],q['operator'])) else ''
        context += f"; {q['book']}{exclusion}: line {q['line']}, price {q['price']:+d}, retrieved {q['retrieved_at']}, updated {q['offer_updated_at']}, {q['source_url']}"
    return conditions, context
