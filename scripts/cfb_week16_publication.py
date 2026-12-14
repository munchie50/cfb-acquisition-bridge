"""Week 16 entry point for the registered prospective publication compiler."""
from functools import partial

from cfb_week14_publication import bootstrap_check as _bootstrap_check
from cfb_week14_publication import compile as _compile
from cfb_week14_publication import opening_rows as _opening_rows

PROFILE = "WEEK16"
bootstrap_check = partial(_bootstrap_check, profile=PROFILE)
compile = partial(_compile, profile=PROFILE)

def opening_rows(lineage):
    import json
    from pathlib import Path
    import cfb_neutral_publication_gate as gate
    # Preserve the actual dated late reviews. No backdated decisions.
    card = Path('evidence/operational/CFB_MARKET_MONITOR_20261214T233535Z_MANUAL_BOWL_CARD.md')
    if gate.blob(card.read_text()) != '65b9862d3df8e29994825dc16d1fb2415ed733fe':
        raise ValueError('unverified opening bowl review')
    rows = _opening_rows(lineage)
    for row, r in zip(rows, json.loads(lineage)['rows'], strict=True):
        if r['batch'] == 'A':
            row.update(state='PASS', reconciliation_utc=None,
                       reason='Late manual review, original window missed. '+{
                           '401874403':'Tulsa QB transition and line uncertainty.',
                           '401874404':'Expired Buffalo limit. Center out and RB uncertain.',
                           '401932016':'Line losses and coordinator turnover. Watch threshold missed.'
                       }[row['game_id']])
    return rows
