"""Project the four CBS bowl pages onto the exact retained schedule axis."""
import json
from lxml import html

RESERVED = {
    ('50052623','NCAAF_20261230_TBD@UTAH'),
    ('50052621','NCAAF_20270101_TBD@ND'),
    ('50052622','NCAAF_20270101_TBD@UGA'),
    ('50052619','NCAAF_20270101_TBD@WAKE'),
}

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
            # The reserved Peach Bowl now has its first-round winner. It remains outside the frozen 40.
            if key == ('50052622', 'NCAAF_20270101_BYU@UGA'):
                key = ('50052622', 'NCAAF_20270101_TBD@UGA')
            key = aliases.get(key, key)
            if key in seen:
                raise ValueError('duplicate CBS fixture')
            seen.add(key)
            if key in RESERVED:
                continue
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
