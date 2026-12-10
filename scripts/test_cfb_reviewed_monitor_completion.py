"""Regression tests for reviewed Monitor operational classification."""
import copy
import unittest
from cfb_reviewed_monitor_publication import research_completion

class CompletionTests(unittest.TestCase):
    def setUp(self):
        self.req = {"run":"CFB_MARKET_MONITOR_TEST","review":{"path":"review","blob":"a"},"companion":{"path":"bowl","blob":"b"}}
        self.req["research_completion"] = dict(self.req, classification="RUN_PASS", gaps=[], stages={
            name: {"status":"COMPLETE","basis":"Required sources checked; uncertainty retained where appropriate"}
            for name in ("six_market_review","personnel_review","venue_price_review","opportunity_screen","postseason_review")})

    def test_complete(self):
        self.assertEqual(research_completion(self.req), ("RUN_PASS", []))

    def test_partial(self):
        e = self.req["research_completion"]
        e["classification"] = "RUN_INCOMPLETE"
        e["gaps"] = ["Required personnel research not performed"]
        e["stages"]["personnel_review"]["status"] = "INCOMPLETE"
        self.assertEqual(research_completion(self.req), ("RUN_INCOMPLETE", e["gaps"]))

    def test_legacy_missing(self):
        del self.req["research_completion"]
        self.assertEqual(research_completion(self.req)[0], "RUN_INCOMPLETE")

    def test_inconsistent(self):
        for key, value in (("run","other"),("review",{}),("gaps",["unfinished"]),("stages",{})):
            with self.subTest(key=key):
                req = copy.deepcopy(self.req)
                req["research_completion"][key] = value
                self.assertEqual(research_completion(req)[0], "RUN_INCOMPLETE")

    def test_incomplete_stage_without_gap(self):
        self.req["research_completion"]["stages"]["personnel_review"]["status"] = "INCOMPLETE"
        self.assertEqual(research_completion(self.req)[0], "RUN_INCOMPLETE")

    def test_uncertainty_after_review(self):
        self.req["research_completion"]["stages"]["personnel_review"]["basis"] = "Primary sources checked; starter remains unconfirmed; PASS retained"
        self.assertEqual(research_completion(self.req), ("RUN_PASS", []))

if __name__ == "__main__":
    unittest.main()
