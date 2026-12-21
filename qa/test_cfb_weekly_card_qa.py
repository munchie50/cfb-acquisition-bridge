"""Run with PYTHONPATH=scripts python3 -m unittest discover -s qa -p test_cfb_weekly_card_qa.py"""

from copy import deepcopy
import unittest

from cfb_weekly_card_qa import grade


class WeeklyCardTest(unittest.TestCase):
    def setUp(self):
        self.card = dict(schema="cfb-card-v1", scope="demo", as_of="2020-12-01T10:00Z",
                         singles=[], parlays=[])
        self.finals = {}
        for i in range(1, 12):
            teams = [f"A{i}", f"B{i}"]
            game = str(i)
            kickoff = "2020-12-02T20:00Z"
            self.card["singles"].append(dict(
                id=game, game_id=game, teams=teams, rank=i, status="BET", market="spread",
                side="home", line=-2.5, price=-110, kickoff=kickoff, expires="2020-12-02T12:00Z"))
            self.finals[game] = dict(
                teams=teams, status="QUALIFIED_FINAL", away=10, home=13, kickoff=kickoff,
                source="fixture", retrieved="2020-12-03T00:00Z")
        self.rows = self.card["singles"]
        self.combo = dict(id="a", legs=["1", "2"], status="BET IF", price=250,
                          group="short", expires="2020-12-02T12:00Z")
        self.card["parlays"].append(self.combo)

    def test_rank_bands_missing_quotes_and_outcomes(self):
        self.rows[0].update(market="over", side="over", line=23)
        self.rows[1].update(market="ml", side="away", line=None)
        self.rows[2].update(price=None)
        self.rows[3].update(market="first-half")
        self.rows[4].update(line=None)
        del self.finals["6"]
        result = grade(self.card, self.finals)
        groups = result["groups"]
        self.assertEqual([groups[k]["rows"] for k in ("top3", "top5", "top10", "reserve")],
                         [3, 5, 10, 1])
        self.assertEqual(groups["top3"]["net_cents"], -500)
        self.assertEqual(groups["top3"]["priced_finals"], 2)
        self.assertEqual([r["grade"] for r in result["singles"][:6]],
                         ["PUSH", "LOSS", "WIN", "UNSUPPORTED", "NO_LINE", "PENDING"])
        self.assertIsNone(grade(self.card, {})["groups"]["top3"]["roi"])

    def test_parlay_provenance_and_pushes(self):
        self.assertIsNone(grade(self.card, self.finals)["parlays"][0]["net_cents"])
        self.combo.update(price_kind="BOOK_OFFER", source="fixture", book="B")
        result = grade(self.card, self.finals)
        self.assertEqual(result["parlay_by_group"]["short"]["net_cents"], 1250)
        self.rows[1].update(line=-3)
        self.assertEqual(grade(self.card, self.finals)["parlays"][0]["grade"], "PUSH_REPRICE_REQUIRED")
        self.finals["1"]["status"] = "UNVERIFIED"
        self.assertEqual(grade(self.card, self.finals)["parlays"][0]["grade"], "PENDING")

    def test_status_rechecks_and_switches(self):
        previous = deepcopy(self.card)
        previous["as_of"] = "2020-11-29T18:00Z"
        self.rows[0].update(line=-3, status="PASS")
        self.rows[1].update(market="under", side="under", line=26)
        self.rows[2].update(rank=None, status="WATCH")
        checks = [dict(id="1", line=-3, price=-110, at="2020-12-01T12:00Z",
                       source="fixture", available=True, verified=True)]
        result = grade(self.card, self.finals, previous, checks)
        self.assertEqual(result["groups"]["available_holds"]["rows"], 1)
        self.assertEqual(result["possible_missed_ids"], ["1"])
        self.assertEqual(result["groups"]["holds"]["rows"], 2)
        self.assertEqual(result["comparison"]["removed"], ["3"])
        first = result["comparison"]["pairs"][0]
        self.assertEqual(first["effects"]["line_effect_cents"], -455)
        switch = next(p for p in result["comparison"]["pairs"] if p["game_id"] == "2")
        self.assertTrue(switch["switched"])
        self.assertIsNone(switch["effects"])
        checks[0]["price"] = -115
        with self.assertRaises(ValueError):
            grade(self.card, self.finals, checks=checks)

    def test_invalid_bindings_and_duplicates(self):
        for change in (dict(price=0), dict(rank=2), dict(teams=["B1", "A1"]),
                       dict(kickoff=self.card["as_of"]), dict(id="2"),
                       dict(quoted="2020-12-02T10:00Z")):
            card = deepcopy(self.card)
            card["singles"][0].update(change)
            with self.assertRaises(ValueError):
                grade(card, self.finals)
        self.card["parlays"].append(dict(self.combo, id="b", legs=["2", "1"]))
        with self.assertRaises(ValueError):
            grade(self.card, self.finals)


if __name__ == "__main__":
    unittest.main()
