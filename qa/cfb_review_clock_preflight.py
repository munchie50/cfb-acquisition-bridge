"""Check new conditional review clocks before a manual Monitor submission.

From a pinned checkout: PYTHONPATH=scripts python3 qa/cfb_review_clock_preflight.py < draft.json
Read-only diagnostic. The compiler still owns admission, prior PASS ordering,
cutoffs and all football, market and publication checks.
"""
import json
import sys
from datetime import datetime, timezone

from cfb_conditional_recommendation_profile import load_review
from cfb_neutral_publication_gate import blob, clock, unique


def check_clock(row, content, committed_at, observed_at):
    """Check bytes already recovered from the named immutable review commit."""
    ref = row['review_ref']
    if blob(content) != ref['blob']:
        raise ValueError('review bytes differ from the bound blob')
    evidence = json.loads(content, object_pairs_hook=unique)
    gid = row['game_id']
    if evidence['game_id'] != gid or evidence['state'] != 'CONDITIONAL' or row['state'] != 'CONDITIONAL':
        raise ValueError(f'{gid}: mismatched review game or state')
    recorded = clock(evidence['recorded_at_utc'])
    committed, observed = clock(committed_at), clock(observed_at)
    if recorded > committed:
        raise ValueError(f'{gid}: commit precedes recorded review by {recorded-committed}')
    # New draft rows do not yet have a compiler-assigned decision time.
    upper = clock(row['state_recorded_at_utc']) if 'state_recorded_at_utc' in row else observed
    if not committed <= upper <= observed:
        raise ValueError(f'{gid}: commit or decision exceeds its time boundary')
    return gid


def check_request(request, observed_at):
    rows = request['decision_rows']
    if not isinstance(rows, list) or not rows:
        raise ValueError('expected nonempty decision rows')
    checked = []
    for row in rows:
        if row['state'] != 'CONDITIONAL':
            continue
        if not row.get('review_ref'):
            raise ValueError(f"{row['game_id']}: missing conditional review reference")
        content, committed = load_review(row['review_ref'])
        checked.append(check_clock(row, content, committed, observed_at))
    return checked


if __name__ == '__main__':
    try:
        draft = json.load(sys.stdin, object_pairs_hook=unique)
        games = check_request(draft, datetime.now(timezone.utc).isoformat())
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        sys.exit(f'Clock check incomplete: {exc}')
    print(json.dumps({'scope': 'review clocks only', 'checked': games,
                      'status': 'CLOCKS_CHECKED' if games else 'NO_CONDITIONAL_ROWS'}))
