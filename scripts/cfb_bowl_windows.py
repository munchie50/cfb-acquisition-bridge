"""Bowl desk only. Compare identical inputs without editing official decisions."""
import json
import math
import sys
from datetime import datetime


def clock(s):
    t = datetime.fromisoformat(s.replace('Z', '+00:00'))
    if t.tzinfo is None:
        raise ValueError('timezone required')
    return t


def cost(p):
    if type(p) not in (int, float) or not math.isfinite(p) or abs(p) < 100:
        raise ValueError('American price required')
    return 100/(100+p) if p > 0 else -p/(100-p)


def compare(r, now):
    m = r['market']
    if m not in ('spread', 'over', 'under', 'ml', 'parlay'):
        raise ValueError(m)
    timed = clock(now)
    expired = timed >= min(clock(r['deadline']), clock(r['kickoff']))
    age = (timed-clock(r['quoted'])).total_seconds()
    points = m in ('spread', 'over', 'under')
    in_range = None
    if points and all(type(r.get(k)) in (int,float) and math.isfinite(r[k])
                      for k in ('line','limit')):
        in_range = r['line'] <= r['limit'] if m == 'over' else r['line'] >= r['limit']
    gap = None
    if r.get('price') is not None and r.get('reference') is not None:
        gap = cost(r['price'])-cost(r['reference'])
    flags = []
    if expired:
        flags.append('expired')
    if not 0 <= age <= 900:
        flags.append('refresh')
    if r.get('cleared') is not True:
        flags.append('review')
    if points and in_range is not True:
        flags.append('points' if in_range is False else 'missing line')
    if gap is None:
        flags.append('missing price')
    if r.get('hard_floor') is not None and gap is not None and cost(r['price']) > cost(r['hard_floor']):
        flags.append('hard price')
    if m == 'parlay' and r.get('legs_verified') is not True:
        flags.append('verify legs')
    if r.get('blocked') is not False:
        flags.append('blocked')
    if any(f in flags for f in ('expired','points','hard price','blocked')):
        old = new = 'PASS'
    elif flags:
        old = new = 'RECHECK'
    elif gap <= 0:
        old = new = 'IN WINDOW'
    else:
        old = 'PASS'
        new = ('IN WINDOW' if gap <= .0125 else 'RECHECK') if points else 'PASS'
    return dict(in_range=in_range, extra_break_even_pp=None if gap is None else round(100*gap,3),
                old=old, pilot=new, flags=flags, price_only=old=='PASS' and new=='IN WINDOW')


def run(data, now):
    seen = set()
    result = []
    for row in data['rows']:
        key = (row['game_id'],row['market'],row['pick'])
        if key in seen:
            raise ValueError('duplicate selection')
        seen.add(key)
        result.append(dict(row, comparison=compare(row,now)))
    return result


if __name__ == '__main__':
    with open(sys.argv[1]) as f:
        print(json.dumps(run(json.load(f),sys.argv[2]),indent=2))
