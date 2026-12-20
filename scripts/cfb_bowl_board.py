"""Project the four CBS bowl pages onto the exact retained schedule axis."""
from lxml import html

# Official 2026-27 CFP schedule: https://collegefootballplayoff.com/sports/football/schedule/2026-27
# A listed participant identifies a bracket slot, not a verified final result.
QUARTERFINALS = {
    "50052623": ("20261230", "UTAH", {"TXTECH", "MIAMI"}),
    "50052621": ("20270101", "ND", {"IOWA", "TENN"}),
    "50052622": ("20270101", "UGA", {"IND", "BYU"}),
    "50052619": ("20270101", "WAKE", {"BOISE", "TEXAS"}),
}
TEAM_ALIASES = {"TTU": "TXTECH", "MIA": "MIAMI", "MIA-FL": "MIAMI", "BSU": "BOISE", "TEX": "TEXAS",
                "WF": "WAKE", "WAKEFOREST": "WAKE", "GEORGIA": "UGA", "NDAME": "ND"}


def branch(*ids):
    teams = set()
    for event in ids:
        _, seeded, feeder = QUARTERFINALS[event]
        teams.update(feeder | {seeded})
    return teams

ROSE = branch("50052619")
PEACH = branch("50052622")
COTTON = branch("50052621")
FIESTA = branch("50052623")
LATER_ROUNDS = {
    "20270114": ("Orange", ROSE, PEACH),
    "20270115": ("Sugar", COTTON, FIESTA),
    "20270125": ("Championship", ROSE | PEACH, COTTON | FIESTA),
}


def reserved_slot(key):
    event, label = key
    if not event or not event.isdigit() or not label:
        return None
    prefix, _, pair = label.rpartition("_")
    if not prefix.startswith("NCAAF_") or pair.count("@") != 1:
        return None
    date = prefix.removeprefix("NCAAF_")
    away, home = (TEAM_ALIASES.get(t, t) for t in pair.split("@"))
    if event in QUARTERFINALS:
        when, seeded, feeder = QUARTERFINALS[event]
        if date == when and ((home == seeded and away in feeder | {"TBD"}) or
                             (away == seeded and home in feeder | {"TBD"})):
            return event
    elif date in LATER_ROUNDS:
        name, left, right = LATER_ROUNDS[date]
        left, right = left | {"TBD"}, right | {"TBD"}
        if (away in left and home in right) or (home in left and away in right):
            return name
    return None

def project(pages, lineage):
    from cfb_monitor_collection import board_projection
    expected = {(r['live_cbs_id'], r['cbs_abbrev']): r for r in lineage['rows']}
    # CBS may switch to the exact team-row codes on game day (49846033714).
    # Preserve ID, date, orientation, week and both independent row checks.
    aliases = {}
    for canonical, row in expected.items():
        alias = (canonical[0], canonical[1].rsplit('_', 1)[0] + '_' + '@'.join(row['team_codes']))
        if alias in aliases and aliases[alias] != canonical:
            raise ValueError('ambiguous bowl identity')
        aliases[alias] = canonical
    seen, output = set(), []
    if len(pages) != 4 or len(expected) != 40:
        raise ValueError('incomplete postseason inputs')
    for wk, page in enumerate(pages,16):
        for table in html.fromstring(page).xpath('//table'):
            key = (table.get('data-game-id'),table.get('data-game-abbrev'))
            # CBS changed only the Kennesaw event slug on Dec 15 (run 49621258301).
            # Canonicalize before duplicate detection. Require both team rows below.
            if key == ('50052514', 'NCAAF_20261215_KENNST@TULSA'):
                key = ('50052514', 'NCAAF_20261215_KENSAW@TULSA')
            # Same day's North Texas slug change (49666174245). Retain reversal gate.
            if key == ('50055083', 'NCAAF_20261215_BUFF@NORTX'):
                key = ('50055083', 'NCAAF_20261215_BUFF@NTEXAS')
            slot = reserved_slot(key)
            if slot is not None:
                identity = ("CFP", slot)
                if identity in seen:
                    raise ValueError("duplicate CBS playoff slot " + slot)
                seen.add(identity)
                continue
            key = aliases.get(key, key)
            if key in seen:
                raise ValueError('duplicate CBS fixture')
            seen.add(key)
            r = expected.get(key)
            if not r or wk != r['source_week']:
                raise ValueError('unrecognized CBS bowl identity '+str(key))
            capture = board_projection(html.tostring(table))
            header, *lines = capture.splitlines()
            for j, code in enumerate(r['team_codes']):
                if not lines[j].startswith('| ['+code+']('):
                    raise ValueError('CBS team row mismatch '+str(key))
            if r['cbs_id'] != key[0]:
                if (r['game_id'],r['venue'],key) != ('401874404','NEUTRAL',('50055083','NCAAF_20261215_BUFF@NTEXAS')):
                    raise ValueError('unapproved fixture reversal')
                # Spreads and ML follow teams. Totals follow over/under columns.
                a, h = [line.rsplit(' | ',1) for line in lines]
                lines = [h[0]+' | '+a[1], a[0]+' | '+h[1]]
            output.append(header)
            for team,line in zip((r['away_team'],r['home_team']),lines,strict=True):
                output.append('| ['+team+']('+line.split('](',1)[1])
    if expected.keys() - seen:
        raise ValueError('missing bowl fixture')
    return '\n'.join(output)+'\n'
