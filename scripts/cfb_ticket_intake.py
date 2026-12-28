"""Prepare or verify a strictly additive Caesars ticket batch. No network or writes to Git."""
import argparse
import json
import os
import re
import subprocess
from datetime import date, datetime, timezone
from decimal import Decimal
from pathlib import Path

from cfb_hot_sheet_current_decision_binding_gate import blob
from cfb_money_ledger_guard import PATH as MONEY, audit as funding, binding
from cfb_recovery_navigation_reader import clock, read, unique

EXEC = 'evidence/operational/CFB_EXECUTION_LEDGER.md'
INDEX = 'evidence/CFB_ENGINE_CURRENT_RECOVERY_INDEX_v1_'
MARK = '## Ticket intake • '
HEADER = ('| Execution ID | Suffix | Issued | Selection or legs in printed order | Odds | Stake | Max win | Max payout | Photo SHA-256 |\n'
          '|---|---|---|---|---:|---:|---:|---:|---|\n')
PRICE = r'\$([0-9,]+\.\d{2})'
POSITION = (rf'Position · (\d+) open at {PRICE} · {PRICE} outside · {PRICE} awaiting collection · '
            rf'{PRICE} estimated bankroll · (\d+) tickets at {PRICE} turnover\.')


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def usd(n):
    return f'${n:,.2f}'


def position(money):
    """Read only an explicit prior close. Do not infer deposits or redemption from a stake."""
    last = money.rsplit('\n## ', 1)[-1].strip()
    match = re.fullmatch(POSITION, last.splitlines()[-1])
    if match:
        values = match.groups()
    else:
        # Original December ledgers put the same six balances in two sentences.
        totals = re.findall(rf'(?i:turnover)(?: remains)? (?:\$[\d,.]+ \+ \$[\d,.]+ = )?{PRICE} across (\d+) tickets', last)
        counts = re.findall(r'(?:Open cost [^\n]+? across (\d+) tickets|(\d+) open tickets carry)', last)
        sums = re.findall(rf'(?:Estimated bankroll |Cross-check ){PRICE}[^+\n]*\+ {PRICE}[^+\n]*\+ {PRICE}[^=\n]*= {PRICE}', last)
        require(len(totals) == len(counts) == len(sums) == 1, 'ambiguous prior balance, use full reconciliation')
        outside, pending, opened, total = sums[0]
        values = (''.join(counts[0]), opened, outside, pending, total, totals[0][1], totals[0][0])
    n, opened, outside, pending, total, count, turnover = [Decimal(x.replace(',', '')) for x in values]
    require(opened + outside + pending == total and count >= n and turnover >= opened,
            'prior balance does not reconcile')
    return int(n), opened, outside, pending, total, int(count), turnover


def newest(tree):
    versions = [int(p[len(INDEX):-3]) for p in tree if p.startswith(INDEX) and p.endswith('.md')]
    return max(versions)


def prepare(base, tree, batch, at, now):
    """Tree maps paths to blob IDs from one complete pinned Git tree. Only three base files are needed."""
    version = newest(tree)
    prev = f'{INDEX}{version}.md'
    path = f'{INDEX}{version + 1}.md'
    require(set(base) == {EXEC, MONEY, prev} and path not in tree, 'wrong base files')
    for name, source in base.items():
        require(tree[name] == blob(source), 'base changed: ' + name)
    require('Status: CURRENT RECOVERY DOORWAY' in base[prev], 'unaccepted prior index')
    frontier = read(base[prev], now)['frontier']
    require(clock(frontier['as_of_utc']) < clock(at) <= clock(now), 'invalid intake clock')
    pointers = frontier['pointers']
    for p in pointers:
        require(tree.get(p['path']) == p['blob'], 'stale prior pointer: ' + p['path'])
    old, money = base[EXEC], base[MONEY]
    n, opened, outside, pending, total, count, turnover = position(money)
    require(set(batch) == {'date', 'context', 'rows'} and batch['rows'], 'expected dated ticket rows')
    day = date.fromisoformat(batch['date'])
    require(day <= clock(at).date(), 'future issue date')
    prefix = 'CFB_' + 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()[day.month-1] + f'{day.day:02d}-'
    prior = re.findall(r'^\| ' + prefix + r'(\d+) \| (\d{4}) \|', old, re.M)
    serial = max([int(x) for x, _ in prior], default=0)
    suffixes = {s for _, s in prior}
    photos = set(re.findall(r'[a-f0-9]{64}', old))
    context = batch['context']
    require(isinstance(context, str) and context.strip() and len(context.splitlines()) == 1,
            'include trip, timing and pre-event references on one line')
    rows = []
    stake = Decimal(0)
    for i, fields in enumerate(batch['rows'], serial + 1):
        suffix, issued, pick, odds, cost, win, gross, photo = fields
        ticket = prefix + f'{i:02d}'
        require(ticket not in old and suffix not in suffixes and photo not in photos,
                'duplicate ticket, suffix collision or repeated photo: ' + ticket)
        require(re.fullmatch(r'\d{4}', suffix) and re.fullmatch(r'[0-9a-f]{64}', photo), 'ticket evidence')
        require(re.fullmatch(r'(?:[01]\d|2[0-3]):[0-5]\d\??', issued), 'issue time')
        require(pick.strip() and '|' not in pick and len(pick.splitlines()) == 1 and
                re.fullmatch(r'[+-][1-9]\d{2,}', odds), 'missing selection or price')
        require(all(re.fullmatch(r'\d+\.\d{2}', x) for x in (cost, win, gross)), 'exact printed cents required')
        require(Decimal(cost) > 0 and Decimal(win) > 0 and Decimal(cost)+Decimal(win) == Decimal(gross),
                'printed stake + win must equal gross: ' + ticket)
        stake += Decimal(cost)
        suffixes.add(suffix)
        photos.add(photo)
        rows.append('| ' + ' | '.join([ticket, suffix, issued, pick, odds, '$'+cost, '$'+win, '$'+gross, photo]) + ' |')
    require(outside >= stake, 'outside funds insufficient, reconcile separately')
    require(not re.search(r'\d{6}-\d{4}-\d{4}-\d{4}|\x00|`{3}', context + '\n'.join(rows)), 'unsafe public evidence')
    k = len(rows)
    title = f'{MARK}{day.isoformat()} • {prefix}{serial+1:02d} through {serial+k:02d}'
    status = 'Caesars Sportsbook, Harrah’s Columbus. Real money, OPEN, ungraded, allocation UNASSIGNED. Local times as printed. Execution evidence only.'
    execution = old + f'\n{title}\n\n{status}\n{context}\n\n' + HEADER + '\n'.join(rows) + '\n'
    closing = (f'Position · {n+k} open at {usd(opened+stake)} · {usd(outside-stake)} outside · '
               f'{usd(pending)} awaiting collection · {usd(total)} estimated bankroll · '
               f'{count+k} tickets at {usd(turnover+stake)} turnover.')
    summary = f'{k} tickets added for {usd(stake)}. {n+k} open at {usd(opened+stake)}. Next {prefix}{serial+k+1:02d}.'
    money += (f'\n{title}\n\n[Execution ledger](CFB_EXECUTION_LEDGER.md) blob {blob(execution)}. '
              f'{summary} No funding, settlement or collection posted.\n\n{closing}\n')
    for name, role, text, note in [(EXEC, 'EXECUTION', execution, summary), (MONEY, 'MONEY', money, closing)]:
        label = f'CURRENT_{role}_LEDGER:'
        selected = [p for p in pointers if p['purpose'].startswith(label)]
        require(len(selected) == 1 and selected[0]['path'] == name, 'ambiguous ' + role)
        selected[0].update(blob=blob(text), purpose=label + ' ' + note)
    frontier['claims'].append(f'{day.isoformat()} ticket intake. {summary}')
    frontier['as_of_utc'] = at
    index = (f'# CFB Engine Current Recovery Index v1.{version+1}\n\nStatus: CURRENT RECOVERY DOORWAY\n\n'
             f'Continue [v1.{version}]({Path(prev).name}). Only the execution and money ledger references change.\n\n'
             '```cfb-frontier-json\n' + json.dumps(frontier, ensure_ascii=False, separators=(',', ':')) + '\n```\n')
    binding(index, money, now)
    return {EXEC: execution, MONEY: money, path: index}


def verify(base, tree, saved, now):
    """Rebuild independently from the appended table. No commit message or author shortcuts."""
    path = f'{INDEX}{newest(tree)+1}.md'
    require(set(saved) == {EXEC, MONEY, path}, 'mixed change')
    delta = saved[EXEC][len(base[EXEC]):]
    lines = delta.lstrip('\n').splitlines()
    require(len(lines) >= 8 and lines[0].startswith(MARK) and delta.count(HEADER) == 1, 'invalid intake table')
    rows = []
    for line in delta.split(HEADER, 1)[1].splitlines():
        fields = line.split(' | ')
        require(len(fields) == 9 and line.startswith('| ') and line.endswith(' |'), 'invalid ticket row')
        rows.append(fields[1:5] + [f[1:] for f in fields[5:8]] + [fields[8].removesuffix(' |')])
    batch = dict(date=lines[0][len(MARK):].split(' • ')[0], context=lines[3], rows=rows)
    at = read(saved[path], now)['frontier']['as_of_utc']
    require(prepare(base, tree, batch, at, now) == saved, 'intake differs from exact ledger or index calculation')
    return len(rows)


def git(*args):
    return subprocess.check_output(['git', *args]).decode()


def route(now):
    before = os.getenv('BEFORE', '')
    if (os.getenv('GITHUB_EVENT_NAME') != 'push' or os.getenv('GITHUB_REF') != 'refs/heads/main'
            or not re.fullmatch('[0-9a-f]{40}', before) or before == '0'*40
            or git('rev-list', '--parents', '-1', 'HEAD').split() != [os.getenv('GITHUB_SHA'), before]):
        return 'full'
    paths = set(git('diff', '--name-only', '--no-renames', '-z', before, 'HEAD').rstrip('\0').split('\0'))
    if len(paths) != 3 or not {EXEC, MONEY} <= paths:
        return 'full'
    delta = Path(EXEC).read_bytes().decode()
    prior = git('show', before + ':' + EXEC)
    if delta.count('\n'+MARK) <= prior.count('\n'+MARK):
        return 'full'
    tree = {}
    for row in git('ls-tree', '-r', '-z', before, '--', 'evidence').rstrip('\0').split('\0'):
        metadata, name = row.split('\t', 1)
        if metadata.startswith('100644 blob '):
            tree[name] = metadata.split()[2]
    prev = f'{INDEX}{newest(tree)}.md'
    base = {EXEC: prior, MONEY: git('show', before+':'+MONEY), prev: git('show', before+':'+prev)}
    require(paths == {EXEC, MONEY, f'{INDEX}{newest(tree)+1}.md'}, 'unexpected intake path')
    require(all(row.startswith('100644 blob ') for row in git('ls-tree', 'HEAD', '--', *paths).splitlines()),
            'unexpected file mode')
    saved = {p: git('show', 'HEAD:'+p) for p in paths}
    require(all(Path(p).read_bytes() == s.encode() for p, s in saved.items()), 'dirty ledger or index')
    print('Reconciled tickets:', verify(base, tree, saved, now))
    return 'tickets'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['prepare', 'route'])
    parser.add_argument('--input', type=Path, help='Private local directory for preparation')
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    now = datetime.now(timezone.utc).isoformat()
    if args.mode == 'route':
        mode = route(now)
        print('Validation scope:', mode)
        with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
            print('scope='+mode, file=output)
        return
    def load(name):
        return (args.input / name).read_bytes().decode()
    tree = json.loads(load('tree.json'), object_pairs_hook=unique)
    prev = f'{INDEX}{newest(tree)}.md'
    base = {p: load(Path(p).name) for p in (prev, EXEC, MONEY)}
    result = prepare(base, tree, json.loads(load('tickets.json'), object_pairs_hook=unique), now, now)
    verify(base, tree, result, now)
    funding(result[MONEY], load('historical.md'), now)
    args.out.mkdir(parents=True, exist_ok=False)
    for name, source in result.items():
        (args.out / Path(name).name).write_bytes(source.encode())
        print(blob(source), name)


if __name__ == '__main__':
    main()
