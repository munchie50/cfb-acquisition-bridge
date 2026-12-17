"""Offline regression against the immutable Dec 16 Evening evidence."""
import json
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch
import cfb_receipt_research as research
from cfb_receipt_delivery import availability_gaps
from cfb_reviewed_monitor_publication import latest_index


class EveningReplay(unittest.TestCase):
    def setUp(self):
        self.packet = json.loads((research.OPS / "CFB_EVENING_AVAILABILITY_20261216_1930CT_WORKER_SOURCE.json").read_text())
        self.clock = datetime.fromisoformat(self.packet["as_of"])
        self.card = Path(self.packet["companion"]["path"])
        self.rows = json.loads(Path("evidence/audits/CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json").read_text())["rows"]

    def test_current_doorway(self):
        self.assertIn("Status: CURRENT RECOVERY DOORWAY", latest_index().read_text().split("```")[0])

    def test_coverage(self):
        gaps = []
        work = list(research.evening_work(self.rows, self.card, self.clock, gaps))
        self.assertFalse(gaps)
        expected = {frozenset((g["away"],g["home"])) for g in self.packet["weekly_markets"].values()
                    if not g.get("exclusion")}
        self.assertEqual(37, len(expected))
        self.assertEqual(expected, {frozenset(pair) for url,pair,ref in work if ref is None})
        self.assertEqual(37, len(availability_gaps(self.packet)))
        leads = {frozenset(pair) for url,pair,ref in work if ref}
        self.assertEqual(leads, {frozenset((g["away"],g["home"])) for g in self.packet["bowl_markets"].values()})
        self.assertFalse(any("reuters.com" in url and "Texas" in pair for url,pair,ref in work))
        self.assertFalse(research.evening_links(self.card, self.clock+timedelta(days=1)))
        self.assertFalse(research.evening_links(self.card, self.clock-timedelta(days=1)))

    def test_empty_and_unrelated_sources(self):
        pair = ("Iowa","Tennessee")
        for body in (b"", b"Iowa and Tennessee kickoff is set for Friday afternoon.",
                     b"Iowa State and Tennessee will start a new quarterback on Friday."):
            with patch.object(research,"fetch",return_value=body):
                with self.assertRaises((ValueError,research.etree.ParserError)):
                    research.inspect_source("https://www.cbssports.com/", pair, True)
        with patch.object(research,"fetch",return_value=b"Iowa will start a new quarterback against Tennessee on Friday."):
            group = research.inspect_source("https://www.cbssports.com/", pair, True)
        self.packet["groups"].append(group)
        self.assertEqual(36, len(availability_gaps(self.packet)))
