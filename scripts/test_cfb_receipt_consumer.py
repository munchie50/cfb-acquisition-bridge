import json
import unittest
from datetime import datetime
from pathlib import Path

from cfb_receipt_limits import conditional_status
from cfb_receipt_monitor import decide_weekly


class ReceiptRegression(unittest.TestCase):
    def test_real_changed_conditional_and_expiry(self):
        p=Path('evidence/operational/recommendation_reviews/CFB_JMU_TROY_UNDER_RECONSIDERATION_20261029T223446Z.json')
        review=json.loads(p.read_text())
        quote=review['market_reference']['quotes'][0]
        at=datetime.fromisoformat(review['recorded_at_utc'].replace('Z','+00:00'))
        self.assertEqual(conditional_status(review,quote,at),'WITHIN_TERMS')
        self.assertEqual(conditional_status(review,dict(quote,line=quote['line']-1),at),'OUTSIDE_TERMS')
        self.assertEqual(conditional_status(review,dict(quote,price=-120),at),'OUTSIDE_TERMS')
        self.assertEqual(conditional_status(review,dict(quote,book=None),at),'REVIEW_REQUIRED')
        self.assertEqual(conditional_status(review,quote,datetime.fromisoformat(review['planning_cutoff_utc'].replace('Z','+00:00'))),'EXPIRED')

    def test_unpriced_market_cannot_earn_pass(self):
        with self.assertRaisesRegex(ValueError,"priced market"):
            decide_weekly({"markets":[]},[])


if __name__=="__main__":
    unittest.main()
