import json,sys
sys.path.insert(0,'scripts')
from cfb_monitor_collection import acquire,board_projection,html
s=json.load(open('evidence/audits/CFB_BOWL_OPENING_20261207/opening_markets.json'))
for u in s['sources']:
    raw,at=acquire(u)
    print(u,at,flush=True)
    for t in html.fromstring(raw).xpath('//table'):
        print('EVENT',t.get('data-game-id'),t.get('data-game-abbrev'),[' '.join(a.text_content().split()) for a in t.xpath('.//tr/td[1]//a') if a.text_content().strip()],flush=True)
    if '16/' in u:print(board_projection(raw))
