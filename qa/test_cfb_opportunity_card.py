"""Offline, no ticket data. Run with PYTHONPATH=scripts from repository root."""
from copy import deepcopy
from pathlib import Path
import unittest

from cfb_opportunity_card import build, calendar_scope, clock, markdown, read, shared_selections
from cfb_weekly_card_qa import grade

ROOT = Path(__file__).resolve().parents[1]
C = ROOT / "evidence/run_receipts/CFB_MARKET_MONITOR_20261220T163326Z_MANUAL_PUBLICATION.json"


def archive():
    # Three exact December 20 observations from the verified morning publication.
    games, picks = [], []
    refs = read(ROOT / "evidence/audits/CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json")["rows"]
    offers = [
        ("401874413","under",[(10,-112),(None,290),(-9.5,-110),(None,-334),(54.5,-110),(54.5,-108)]),
        ("401874415","away_ml",[(-2,-111),(None,-128),(2.5,-114),(None,110),(45.5,-104),(45.5,-111)]),
        ("401874411","away_spread",[(9,-108),(None,270),(-7.5,-120),(None,-319),(49.5,-112),(50.5,-110)])]
    for gid,market,prices in offers:
        row = next(r for r in refs if r["game_id"] == gid)
        sides = "away_spread away_ml home_spread home_ml over under".split()
        games.append(dict(game_id=gid,teams=[row["away_team"],row["home_team"]],
                          kickoff=row["operational_kickoff_utc"],
                          screen=[dict(side=k,line=v,price=p) for k,(v,p) in zip(sides,prices)]))
        picks.append(dict(id=gid[-3:],game_id=gid,market=market,reviewed=True,risk="Recheck"))
    return dict(scope="Trip C replay",title="Trip C",subtitle="Retrospective QA",
                quoted="2026-12-20T16:39:11.190926Z",as_of=read(C)["at"],
                deadline="2026-12-20T21:00:00Z",source=dict(capture=read(C)["outputs"]["source"]["blob"]),
                notice="Replay only",games=games,picks=picks,parlays=[dict(
                    id="pair",legs=["413","415"],note="No verified combination")])


class CardTest(unittest.TestCase):
    def setUp(self):
        self.d = archive()

    def publish(self):
        return build(self.d, receipt=C, root=ROOT)

    def test_preferred_parlays_count_exact_selection(self):
        card = build(self.d)
        card["singles"].append(dict(card["singles"][2], id="wash", side="home",
                                    pick="Washington -7.5", line=-7.5))
        card["parlays"] = [{"legs": legs} for legs in
                           (["413", "415"], ["413", "411"], ["415", "411"],
                            ["413", "415", "411"], ["415", "wash"], ["413", "wash"])]
        labels = shared_selections(card)
        self.assertIn(card["singles"][2]["pick"] + " on 3 of 5", labels)
        self.assertFalse(shared_selections(dict(card, parlays=[])))

    def test_verified_then_cutoff(self):
        card = self.publish()
        self.assertEqual([x["status"] for x in card["singles"]], ["BET IF"]*3)
        self.assertEqual(card["singles"][2]["floor"], -110)
        self.assertEqual(card["parlays"][0]["status"], "WATCH")
        self.assertIn("UTSA vs Air Force Under 54.5", markdown(card))
        self.assertEqual(grade(card,{})["groups"]["top3"]["results"], {"PENDING":3})
        self.d["as_of"] = "2026-12-20T17:00:00Z"
        self.assertEqual([x["status"] for x in self.publish()["singles"]], ["WATCH"]*3)
        self.d["as_of"] = "2026-12-20T19:00:00Z"
        self.assertEqual([x["status"] for x in self.publish()["singles"]], ["EXPIRED"]*3)

    def test_no_self_approval_wrong_side_departure(self):
        self.d["verified_publication"] = "self"
        self.assertTrue(all(x["status"] == "WATCH" for x in build(self.d)["singles"]))
        self.d["picks"][0]["market"] = "over"
        self.assertEqual(self.publish()["singles"][-1]["status"], "WATCH")
        self.d["departure"] = self.d["as_of"]
        self.assertTrue(all(x["status"] == "EXPIRED" for x in self.publish()["singles"]))

    def test_stricter_limit_and_bad_source(self):
        self.d["picks"][2].update(limit=9.5,floor=-115)
        r = self.publish()["singles"][-1]
        self.assertEqual((r["status"],r["limit"],r["floor"]), ("WATCH",9.5,-110))
        self.d["source"]["capture"] = "wrong"
        with self.assertRaises(ValueError):
            self.publish()

    def test_full_week_alternates_reserves_extra(self):
        d = self.d
        d.update(scope="Week",parlays=[])
        for n in range(4,22):
            g = deepcopy(d["games"][0])
            g.update(game_id=str(n),teams=[f"A{n}",f"B{n}"])
            d["games"].append(g)
            d["picks"].append(dict(game_id=str(n),id=str(n),market="home_ml",risk="Test"))
        d["picks"].append(dict(game_id="4",id="alt",market="away_spread",risk="Test"))
        d["games"][3]["screen"].append(dict(side="extra_first",line=1,price=-110,label="First half"))
        d["picks"].append(dict(game_id="4",id="half",market="extra_first",risk="Test"))
        c = build(d)
        a = grade(c, {})
        self.assertEqual([a["groups"][k]["rows"] for k in ("top3","top5","top10","reserve")],[3,5,10,10])
        self.assertEqual(sum(r["role"]=="alternate" for r in c["singles"]),2)
        self.assertEqual(a["by_market"]["extra_first"]["results"],{"UNSUPPORTED":1})

    def test_missing_market_and_combo(self):
        self.d["parlays"][0]["legs"] = ["413","413"]
        with self.assertRaises(ValueError):
            build(self.d)
        self.d["parlays"] = []
        self.d["games"][0]["screen"].pop(0)
        with self.assertRaises(ValueError):
            build(self.d)

    def test_trip_inventory(self):
        calendar = read(ROOT/"evidence/operational/bowls_2026/CARD_SCOPES_20261221.json")
        counts = {}
        for scope in ("D","E","Q","F","SF","Final"):
            view = calendar_scope(calendar,scope)
            counts[scope] = (len(view["games"]),len(view["pending"]))
            self.assertTrue(all(clock(g["kickoff"])>clock(view["deadline"]) for g in view["games"]))
        self.assertEqual(counts,dict(D=(5,0),E=(7,0),Q=(4,0),F=(8,0),SF=(0,2),Final=(0,1)))
        self.d.update(scope="D",trip="2026-12-23")
        with self.assertRaises(ValueError):
            build(self.d,calendar)
