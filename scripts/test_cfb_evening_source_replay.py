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

    def test_monitor_keeps_context_and_rejects_other_schools(self):
        url = "https://www.cbssports.com/"
        cases = [(("Cincinnati","Alabama"), b"Cincinnati kickoff is Friday. South Alabama quarterback will miss the next game."),
                 (("Boise State","Texas"), b"Boise State kickoff is Friday. North Texas quarterback will miss the next game."),
                 (("Iowa","Tennessee"), b"Tennessee plays Iowa. Iowa tickets available online starting Tuesday.")]
        for pair, body in cases:
            with patch.object(research, "fetch", return_value=body):
                for evening in (True,False):
                    with self.assertRaises(ValueError):
                        research.inspect_source(url, pair, evening, not evening)
        body = b"Iowa will face Tennessee with wind reaching twenty miles per hour."
        with patch.object(research, "fetch", return_value=body):
            self.assertTrue(research.inspect_source(url, ("Iowa","Tennessee"), monitor=True)["observations"])
            with self.assertRaises(ValueError):
                research.inspect_source(url, ("Iowa","Tennessee"), evening=True)

    def test_monitor_replay(self):
        from http.client import IncompleteRead
        import os
        # Use the historical index and snapshot, never a later week's pointers.
        run = "CFB_MARKET_MONITOR_OFFLINE_REPLAY"
        receipt = Path("evidence/run_receipts") / (run+"_RUN_STARTED.json")
        original = Path.read_text
        def read(path, *args, **kwargs):
            if path == receipt:
                return json.dumps(dict(role="MARKET_MONITOR", run=run))
            return original(path,*args,**kwargs)
        clock = self.clock
        class Frozen(datetime):
            @classmethod
            def now(cls,tz=None):
                return clock
        def offline(url,*args):
            if "actionnetwork" in url:
                raise IncompleteRead(b"")
            return b""
        with patch.dict(os.environ, GITHUB_SHA=self.packet["startup"]["commit"]), \
             patch.object(Path,"read_text",read), patch.object(research,"datetime",Frozen), \
             patch.object(research,"latest_index",return_value=Path(self.packet["index"]["path"])), \
             patch.object(research,"fetch",side_effect=offline):
            packet = research.collect(receipt,None)
        self.assertFalse(packet["groups"])
        requests = [(row["url"], frozenset(row["teams"])) for row in packet["gaps"] if "url" in row]
        self.assertEqual(len(requests),len(set(requests)))
        self.assertEqual(37,len({pair for url,pair in requests if "/gametracker/preview/" in url}))
        self.assertTrue(any("IncompleteRead" in g["error"] for g in packet["gaps"]))
        self.assertEqual(6,len({pair for url,pair in requests if research.urlparse(url).hostname in research.EVENING_HOSTS}))
