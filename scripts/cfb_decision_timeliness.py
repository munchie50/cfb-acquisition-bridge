"""Count delivery against the approved game deadline from role-verified evidence."""
from datetime import datetime
import argparse
import json
from pathlib import Path


def clock(value):
    when = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if when.tzinfo is None:
        raise ValueError('a timezone is required')
    return when


def summarize(lineage, evidence, as_of):
    now = clock(as_of)
    ids = [game['game_id'] for game in lineage['rows']]
    if len(ids) != len(set(ids)) or set(evidence) - set(ids):
        raise ValueError('duplicate or unknown game identity')
    totals = dict(due=0, due_on_time=0, missed=0, due_unverified=0, early_on_time=0,
                  pending=0, exclusions=0, timely_manual=0, timely_natural=0,
                  later_manual_reconciliations=0)
    results = []
    for game in lineage['rows']:
        gid = game['game_id']
        record = evidence.get(gid, {})
        if game['status'] == 'EXCLUSION':
            if record:
                raise ValueError('an exclusion cannot receive a decision')
            totals['exclusions'] += 1
            results.append(dict(game_id=gid, status='EXCLUDED'))
            continue
        if game['status'] != 'PREDICTION':
            raise ValueError('unqualified game status')
        deadline = clock(game['latest_decision_deadline_utc'])
        if record.get('verified_earlier_cutoff'):
            deadline = min(deadline, clock(record['verified_earlier_cutoff']))
        due = deadline <= now
        totals['due'] += int(due)
        event = record.get('delivery')
        timely = False
        if event:
            if event['decision'] not in ('PASS', 'CONDITIONAL') or event['mode'] not in ('manual', 'natural') or not event['receipt']:
                raise ValueError('qualified decision, delivery mode and receipt required')
            delivered = clock(event['published_utc'])
            if delivered > now:
                raise ValueError('future delivery')
            timely = delivered <= deadline
        if timely:
            group = 'due_on_time' if due else 'early_on_time'
            totals['timely_' + event['mode']] += 1
        elif due:
            group = 'missed' if record.get('verified_miss') else 'due_unverified'
            if group == 'missed' and not record.get('first_missing_step'):
                raise ValueError('first evidenced gap required for a miss')
        else:
            group = 'pending'
        totals[group] += 1
        recovery = record.get('manual_reconciliation')
        if recovery:
            if not deadline < clock(recovery['at']) <= now or not recovery['receipt']:
                raise ValueError('later manual evidence requires a dated post-deadline receipt')
            totals['later_manual_reconciliations'] += 1
        results.append(dict(game_id=gid, deadline=deadline.isoformat(), status=group, **record))
    return dict(as_of=as_of, totals=totals, games=results)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lineage', type=Path, required=True)
    parser.add_argument('--evidence', type=Path, required=True)
    parser.add_argument('--as-of', required=True)
    args = parser.parse_args()
    print(json.dumps(summarize(json.loads(args.lineage.read_text()),json.loads(args.evidence.read_text()),args.as_of),indent=2))
