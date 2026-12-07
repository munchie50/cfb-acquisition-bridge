import json
import unittest
from pathlib import Path
from cfb_decision_timeliness import summarize

class TimelinessTests(unittest.TestCase):
    def test_week14_recovery_preserves_missed_windows(self):
        saved = json.loads(Path('evidence/operational/CFB_HEALTH_WEEKLY_QA_20261207_DECISION_TIMELINESS.json').read_text())['week14']
        lineage = json.loads(Path('evidence/audits/CFB_WEEK14_APPROVED_PROSPECTIVE_BINDINGS_20261129.json').read_text())
        evidence = {r['game_id']: {k:r[k] for k in ('verified_miss','first_missing_step','manual_reconciliation')}
                    for r in saved['games'] if r['status']=='missed'}
        for recovered in (True,False):
            totals=summarize(lineage,evidence,saved['as_of'])['totals']
            self.assertEqual((totals['due'],totals['due_on_time'],totals['missed'],totals['exclusions']),(8,0,8,2))
            self.assertEqual(totals['later_manual_reconciliations'],8 if recovered else 0)
            if recovered:
                for record in evidence.values():
                    del record['manual_reconciliation']

    def test_delivery_time_and_mode(self):
        game={'game_id':'1','status':'PREDICTION','latest_decision_deadline_utc':'2026-12-11T19:00:00Z'}
        event={'decision':'PASS','mode':'manual','receipt':'verified publication','published_utc':'2026-12-11T18:55:00Z'}
        lineage={'rows':[game]}
        self.assertEqual(summarize(lineage,{'1':{'delivery':event}},'2026-12-11T18:59:00Z')['totals']['early_on_time'],1)
        totals=summarize(lineage,{'1':{'delivery':event}},game['latest_decision_deadline_utc'])['totals']
        self.assertEqual((totals['due_on_time'],totals['timely_manual'],totals['timely_natural']),(1,1,0))
        self.assertEqual(summarize(lineage,{},game['latest_decision_deadline_utc'])['totals']['due_unverified'],1)
