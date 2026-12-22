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

    def test_verified_departure_reads_only_current_exact_observations(self):
        self.rows[0]["status"] = "WATCH"
        departure = dict(at="2020-12-01T11:30Z", verified=True, source="actual departure")
        def check(key, at, available, **extra):
            return dict(id=key, line=-2.5, price=-110, at="2020-12-01T" + at + "Z",
                        source="book A", available=available, verified=True, **extra)
        checks = [
            check("1", "11:31", True), check("1", "11:30", False),
            check("1", "11:00", True, valid_until="2020-12-01T12:00Z"),
            check("2", "11:00", True),
            check("3", "11:00", True, valid_until="2020-12-01T11:31Z"),
            check("4", "11:00", True, valid_until="2020-12-01T11:30Z"),
        ]
        legacy = grade(self.card, self.finals, checks=checks)
        report = grade(self.card, self.finals, checks=checks, departure=departure)
        cutoff = report.pop("availability_at_departure")
        self.assertEqual(report, legacy)
        rows = cutoff["rows"]
        self.assertEqual(rows["1"]["availability"], "UNAVAILABLE_AT_CHECK")
        self.assertEqual(rows["1"]["previous_different_observation"]["at"], "2020-12-01T11:00Z")
        self.assertEqual(rows["2"]["availability"], "UNKNOWN")
        self.assertEqual(rows["3"]["availability"], "OBSERVED")
        self.assertEqual(rows["4"]["availability"], "UNKNOWN")
        self.assertEqual(rows["5"], dict(availability="UNKNOWN", window="OPEN"))
        self.assertNotIn("previous_different_observation", rows["2"])

    def test_departure_clips_source_validity_and_rejects_unusable_clock(self):
        self.card["deadline"] = "2020-12-01T12:00Z"
        self.rows[0]["expires"] = "2020-12-01T11:30Z"
        self.rows[1]["deadline"] = "2020-12-01T11:30Z"
        checks = [dict(id=str(i), line=-2.5, price=-110, at="2020-12-01T11:15Z", verified=True,
                       available=True, source="book A", valid_until="2020-12-02T00:00Z") for i in (1,2,3)]
        departure = dict(at="2020-12-01T11:30Z", verified=True, source="record")
        rows = grade(self.card, {}, checks=checks, departure=departure)["availability_at_departure"]["rows"]
        for key in ("1", "2"):
            self.assertEqual((rows[key]["window"], rows[key]["availability"]), ("EXPIRED", "UNKNOWN"))
        self.assertEqual(rows["3"]["availability"], "OBSERVED")
        departure["at"] = self.card["deadline"]
        expired = grade(self.card, {}, checks=checks, departure=departure)["availability_at_departure"]
        self.assertEqual(expired["counts"], {"UNKNOWN": 11})
        for bad in (dict(verified=False), dict(source=""), dict(at="2020-11-30T12:00Z"),
                    dict(at="2099-12-31T00:00Z")):
            with self.assertRaises(ValueError):
                grade(self.card, {}, departure=dict(departure, **bad))

    def test_conflicting_sources_at_departure_keep_source_evidence(self):
        departure = dict(at="2020-12-01T11:30Z", verified=True, source="actual departure")
        yes = dict(id="1", line=-2.5, price=-110, at="2020-12-01T11:00Z", verified=True,
                   available=True, source="book A", valid_until="2020-12-01T11:31Z")
        no = dict(yes, source="book B", available=False)
        checks = [no, yes]
        with self.assertRaisesRegex(ValueError, "duplicate"):
            grade(self.card, {}, checks=[yes, dict(yes)], departure=departure)
        row = grade(self.card, {}, checks=checks, departure=departure)["availability_at_departure"]["rows"]["1"]
        self.assertEqual(row["availability"], "UNKNOWN")
        self.assertEqual(row["by_source"]["book A"]["availability"], "OBSERVED")
        self.assertEqual(row["by_source"]["book B"]["availability"], "UNAVAILABLE_AT_CHECK")
        self.assertNotIn("previous_different_observation", row["by_source"]["book B"])
        self.assertEqual(grade(self.card, {}, checks=checks)["singles"][0]["availability"], "OBSERVED")
        with self.assertRaisesRegex(ValueError, "invalid recheck validity"):
            grade(self.card, {}, checks=[dict(yes, valid_until=yes["at"]), no], departure=departure)

    def test_market_pairs_use_the_same_priced_finals_on_both_boards(self):
        prior = deepcopy(self.card)
        prior["as_of"] = "2020-11-29T18:00Z"
        self.rows[0].update(market="under", side="under", line=26)
        self.rows[1].update(price=None)
        self.rows[2].update(rank=None)
        report = grade(self.card, self.finals, previous=prior)["comparison"]
        self.assertEqual(report["removed"], ["3"])
        markets = {(r["first_market"], r["last_market"]): r for r in report["by_market_pair"]}
        self.assertEqual(markets["spread", "total"]["priced_pairs"], 1)
        same = markets["spread", "spread"]
        self.assertEqual((same["matched_games"], same["priced_pairs"]), (9, 8))
        self.assertEqual((same["first_net_cents"], same["last_net_cents"]), (8 * 455, 8 * 455))
        pending = grade(self.card, {}, previous=prior)["comparison"]["by_market_pair"]
        self.assertTrue(all(r["priced_pairs"] == 0 and r["first_net_cents"] is None
                            and r["last_net_cents"] is None for r in pending))


if __name__ == "__main__":
    unittest.main()
