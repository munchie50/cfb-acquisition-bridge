"""Replay the frozen judgment independently of slips and parlay appearances."""

from copy import deepcopy
import unittest

from cfb_weekly_card_qa import grade


class JudgmentTest(unittest.TestCase):
    def setUp(self):
        self.rows, self.finals = [], {}
        self.card = dict(schema="cfb-card-v1", scope="demo", as_of="2020-12-01T10:00Z",
                         singles=self.rows, parlays=[])
        for i in range(1, 5):
            game = str(i)
            binding = dict(kickoff="2020-12-02T20:00Z", teams=["A"+game, "B"+game])
            self.rows.append(dict(id=game, game_id=game, rank=i, market="spread", side="home",
                                  status="BET", price=-110, line=-i, confidence="High",
                                  quoted="2020-12-01T09:59Z", expires="2020-12-01T10:14Z", **binding))
            self.finals[game] = dict(status="QUALIFIED_FINAL", source="fixture", away=10, home=13,
                                     retrieved="2020-12-03T00:00Z", **binding)

    def test_forecasts_once_and_decided_denominator(self):
        del self.finals["2"]
        self.rows[3].update(confidence="HIGH")
        self.card["parlays"] = [dict(id="p", legs=["1", "2"], price=None, status="WATCH",
                                     expires=self.rows[0]["expires"])]
        report = grade(self.card, self.finals)["judgment"]
        self.assertEqual(report["by_confidence"]["active"]["high"], dict(
            rows=4, decided=2, win_rate=0.5, results=dict(WIN=1, LOSS=1, PUSH=1, PENDING=1)))
        self.assertEqual(report["by_confidence"]["research"], {})

    def test_no_confidence_inference_or_stale_promotion(self):
        self.rows[0].update(quoted="2020-12-01T09:45Z")
        self.rows[1].update(restricted=True)
        self.rows[2].update(status="WATCH", confidence=None, risk="High.")
        self.rows[3].update(deadline=self.card["as_of"])
        report = grade(self.card, {})["judgment"]
        self.assertEqual(report["by_confidence"]["active"], {})
        self.assertEqual(report["missing_fields"]["confidence"], ["3"])
        self.assertIsNone(report["by_confidence"]["research"]["unlabeled"]["win_rate"])

    def test_linked_research_quote_is_not_a_second_call(self):
        self.rows[0].update(comparison_book="A")
        alt = dict(self.rows[0], id="other", status="WATCH", comparison_book="B", rank=None,
                   role="alternate", alternate_of="1")
        self.rows.append(alt)
        result = grade(self.card, self.finals)
        self.assertEqual(result["singles"][-1]["quote_only_for"], "1")
        self.assertEqual(result["by_market"]["spread"]["rows"], 4)
        self.assertEqual(result["judgment"]["ranked_games"], 4)
        for bad in (dict(comparison_book="a"), dict(comparison_book=""), dict(rank=5),
                    dict(status="BET"), dict(alternate_of="2"), dict(role=None)):
            self.rows[-1] = dict(alt, **bad)
            with self.assertRaisesRegex(ValueError, "duplicate selection"):
                grade(self.card, self.finals)

    def test_change_reason_and_prior_freeze(self):
        previous = deepcopy(self.card)
        previous["as_of"] = "2020-12-01T09:59Z"
        self.rows[0].update(status="WATCH", confidence="Low", why="New absence")
        self.rows[1].update(side="away", change_reason="Lineup changed")
        self.rows[2].update(rank=None)
        frozen = deepcopy(previous)
        comparison = grade(self.card, self.finals, previous)["comparison"]
        self.assertEqual(previous, frozen)
        self.assertEqual(comparison["previous_judgment"]["ranked_games"], 4)
        self.assertEqual(comparison["removed_rows"][0]["id"], "3")
        first, second = comparison["pairs"][:2]
        self.assertEqual(first["changed_fields"], ["status", "confidence"])
        self.assertTrue(first["missing_change_reason"])
        self.assertTrue(second["switched"])
        self.assertFalse(second["missing_change_reason"])
