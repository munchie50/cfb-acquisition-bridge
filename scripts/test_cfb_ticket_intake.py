"""Offline replay of the Dec 28 purchases. Tests never post or settle tickets."""
import copy
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import cfb_ticket_intake as gate
from cfb_ticket_intake import EXEC, MONEY, INDEX, blob

ROOT = Path(__file__).resolve().parents[1]
AT = '2026-12-28T18:30:25+00:00'


def fixture():
    # Recover the immutable prefix, not an estimate of the previous money or ticket state.
    ex = (ROOT/EXEC).read_text()
    money = (ROOT/MONEY).read_text()
    day = ex.index('## December 28, 2026 • Caesars Sportsbook')
    prior = ex[:day].removesuffix('\n')
    money = money.split('## CFB_DEC28_EQ01 •')[0].removesuffix('\n')
    path = INDEX+'396.md'
    old = {EXEC: prior, MONEY: money, path: (ROOT/path).read_text()}
    pointers = gate.read(old[path], AT)['frontier']['pointers']
    tree = {p['path']:p['blob'] for p in pointers}
    tree[path] = blob(old[path])
    rows = []
    for line in ex[day:].splitlines():
        if line.startswith('| CFB_DEC28-'):
            _, suffix, issued, legs, odds, cost, win, gross, photo = line.strip('| ').split(' | ')
            rows.append([suffix, issued, legs, odds, cost[1:], win[1:], gross[1:], photo])
            if len(rows) == 14:
                break
    return old, tree, dict(date='2026-12-28', context='December 28 pregame replay, issued locally.', rows=rows)


class TicketTests(unittest.TestCase):
    def setUp(self):
        self.base, self.tree, self.batch = fixture()

    def make(self):
        return gate.prepare(self.base, self.tree, self.batch, AT, AT)

    def test_real_batches_and_one_upload(self):
        all_rows = self.batch['rows']
        self.assertEqual(len(all_rows), 14)
        together = self.make()
        self.assertEqual(gate.verify(self.base, self.tree, together, AT), 14)
        self.assertIn('14 tickets added for $177.70', together[MONEY])
        self.batch['rows'] = all_rows[:10]
        first = self.make()
        self.assertIn('13 open at $182.70', first[MONEY])
        tree = {**self.tree, **{p:blob(s) for p,s in first.items()}}
        later = '2026-12-28T18:30:26+00:00'
        second = gate.prepare(first, tree, dict(self.batch, rows=all_rows[10:]), later, later)
        self.assertEqual(gate.verify(first, tree, second, later), 4)
        self.assertIn('4 tickets added for $35.00', second[MONEY])
        self.assertIn('17 open at $217.70 · $90.30 outside · $152.40 awaiting collection · $460.40 estimated bankroll · 153 tickets at $1,168.35 turnover.', second[MONEY])
        self.assertEqual(gate.position(together[MONEY]), gate.position(second[MONEY]))
        for value in ('Duke +10.5', 'Duke +12 ', '+259 | $10.00 | $25.85 | $35.85', '0080', '11:53?'):
            self.assertIn(value, second[EXEC])
        with self.assertRaises(ValueError):
            gate.prepare(first, tree, self.batch, later, later)

    def test_bad_tickets(self):
        rows = self.batch['rows']
        for field, value in [(0, rows[1][0]), (7, rows[1][7]), (1,'25:12'), (2,''), (2,'bad | row'),
                             (3,'107'), (4,'0.00'), (5,'16.555'), (6,'34.26'), (7,'bad')]:
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                data = copy.deepcopy(self.batch)
                data['rows'][0][field] = value
                gate.prepare(self.base, self.tree, data, AT, AT)

    def test_drift_and_mutation(self):
        saved = self.make()
        for path, changed in [(EXEC,'X'+saved[EXEC][1:]), (EXEC,saved[EXEC]+'another line'),
                              (MONEY,saved[MONEY].replace('$217.70','$217.71')),
                              (MONEY,saved[MONEY]+'deposit'), (MONEY,saved[MONEY].replace(blob(saved[EXEC]),'0'*40)),
                              (INDEX+'397.md', saved[INDEX+'397.md'].replace('CURRENT_HOT_SHEET:', 'OTHER:'))]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                gate.verify(self.base, self.tree, {**saved, path:changed}, AT)
        with self.assertRaises(ValueError):
            gate.verify(self.base, self.tree, {**saved,'other':'x'}, AT)
        for name in [EXEC, MONEY, INDEX+'396.md', 'evidence/operational/CFB_DECISION_WAIT_LEDGER.md']:
            with self.subTest(name=name), self.assertRaises(ValueError):
                gate.verify(self.base, {**self.tree,name:'0'*40}, saved, AT)
        with self.assertRaises(ValueError):
            gate.position('No last balance')

    def test_isolated_git_push(self):
        # Small disposable Git history exercises the real route without replaying a purchase on main.
        with tempfile.TemporaryDirectory() as tmp:
            cwd = os.getcwd()
            self.addCleanup(os.chdir, cwd)
            os.chdir(tmp)
            def commit(files):
                for p, data in files.items():
                    Path(p).parent.mkdir(exist_ok=True, parents=True)
                    Path(p).write_text(data)
                gate.git('add', '.')
                gate.git('-c', 'user.name=test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'test')
                return gate.git('rev-parse','HEAD').strip()
            gate.git('init','-q')
            old, tree = self.base, self.tree
            # Include small local stand-ins for unrelated sources. The real checkout runs
            # the unchanged full consumer audit separately on every push.
            prior = gate.read(old[INDEX+'396.md'], AT)['frontier']
            extras = {}
            prior['pointers'] = [p for p in prior['pointers'] if p['path'] in old or p['purpose'].startswith('CURRENT_HOT_SHEET:')]
            tree.clear()
            tree.update({p:blob(s) for p,s in old.items()})
            for p in prior['pointers']:
                if p['path'] not in old:
                    extras[p['path']] = p['path']
                    tree[p['path']] = p['blob'] = blob(p['path'])
            name = INDEX+'396.md'
            old[name] = 'Status: CURRENT RECOVERY DOORWAY\n```cfb-frontier-json\n'+gate.json.dumps(prior)+'\n```\n'
            tree[name] = blob(old[name])
            before = commit({**old, **extras})
            proposal = self.make()
            after = commit(proposal)
            env = dict(GITHUB_EVENT_NAME='push', GITHUB_REF='refs/heads/main', GITHUB_SHA=after, BEFORE=before)
            with patch.dict(os.environ, env):
                self.assertEqual(gate.route(AT),'tickets')
                for change in [dict(GITHUB_EVENT_NAME='pull_request'),dict(GITHUB_EVENT_NAME='workflow_dispatch'),
                               dict(GITHUB_REF='refs/heads/other'),dict(BEFORE='0'*40),dict(BEFORE=after)]:
                    with patch.dict(os.environ,change):
                        self.assertEqual(gate.route(AT),'full')
                os.environ['GITHUB_SHA'] = commit({'scripts/extra.py':'pass'})
                self.assertEqual(gate.route(AT),'full')
                gate.git('checkout','-q','--detach',before)
                os.environ['GITHUB_SHA'] = commit({**proposal, 'scripts/extra.py':'pass'})
                self.assertEqual(gate.route(AT),'full')


if __name__ == '__main__':
    unittest.main()
