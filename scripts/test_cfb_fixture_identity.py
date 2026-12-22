"""Regressions for CBS odds-table identifiers at both collection entry points."""
import json
import unittest
from html import escape

from cfb_bowl_board import project
from cfb_monitor_collection import ROOT, WEEK16_LINEAGE_PATH, board_projection


def odds_table(identity, teams):
    event, label = identity
    headings = ("Game", "Final", "Open", "Spread", "ML Moneyline", "Total")
    header = "<tr>" + "".join(f"<th>{field}</th>" for field in headings) + "</tr>"
    rows = []
    for side, team in enumerate(teams):
        rows.append(
            f'<tr><td><a href="/team/{escape(team)}">{escape(team)}</a></td>'
            f'<td></td><td></td><td>spread{side}</td><td>ml{side}</td>'
            f'<td>total{side}</td></tr>'
        )
    return (f'<table data-game-id="{escape(event)}" data-game-abbrev="{escape(label)}">'
            + header + "".join(rows) + "</table>")


class RegularBoardIdentityTests(unittest.TestCase):
    canonical = ("50028947", "NCAAF_20261128_WASH@OREG")
    teams = ["Washington", "Oregon"]
    expected = {canonical: teams}

    def test_known_and_new_spellings_preserve_projected_bytes(self):
        reference = board_projection(odds_table(self.canonical, self.teams), self.expected)
        for spelling in ("OREGON", "OREGN"):
            with self.subTest(spelling=spelling):
                alias = (self.canonical[0], "NCAAF_20261128_WASH@" + spelling)
                self.assertEqual(board_projection(odds_table(alias, self.teams), self.expected), reference)

    def test_unmatched_event_and_inconsistent_rows_fail(self):
        event = self.canonical[0]
        alias = "NCAAF_20261128_WASH@OREGN"
        for identity, rows in (
            (("99999999", alias), self.teams),
            ((event, "NCAAF_20261127_WASH@OREGN"), self.teams),
            ((event, "NCAAF_20261128_OREG@WASH"), self.teams),
            ((event, "NCAAF_20261128_TBD@OREG"), self.teams),
            ((event, "WASH@OREGN"), self.teams),
            ((event, alias), self.teams[::-1]),
            ((event, alias), ["Washington", "Oregon State"]),
            ((event, alias), ["WASH", "ORE"]),
        ):
            with self.subTest(identity=identity, rows=rows), self.assertRaises(ValueError):
                board_projection(odds_table(identity, rows), self.expected)

    def test_missing_and_duplicate_events_fail(self):
        first = odds_table(self.canonical, self.teams)
        alias = (self.canonical[0], "NCAAF_20261128_WASH@OREGN")
        duplicate = odds_table(alias, self.teams)
        for tables in ("", first + duplicate):
            with self.subTest(tables=len(tables)), self.assertRaises(ValueError):
                board_projection("<html>" + tables + "</html>", self.expected)

    def test_ambiguous_retained_event_id_fails(self):
        alias = (self.canonical[0], "NCAAF_20261128_WASH@OREGN")
        expected = {self.canonical: self.teams, alias: self.teams}
        with self.assertRaises(ValueError):
            board_projection(odds_table(self.canonical, self.teams), expected)


class BowlBoardIdentityTests(unittest.TestCase):
    asu = "50052516"
    alias = "NCAAF_20261222_ARIST@WASH"

    @classmethod
    def setUpClass(cls):
        cls.lineage = json.loads((ROOT / WEEK16_LINEAGE_PATH).read_text())

    def board(self, event, *, label=None, teams=None, event_id=None, week=None, copies=1, playoff_table=None):
        """Build four synthetic CBS pages on the unchanged retained 40-game axis."""
        pages = {source_week: [] for source_week in range(16, 20)}
        for row in self.lineage["rows"]:
            original = row["live_cbs_id"]
            identity = (original, row["cbs_abbrev"])
            rows = row["team_codes"]
            source_week = row["source_week"]
            if original == event:
                identity = (event_id or original, label or identity[1])
                rows = teams if teams is not None else rows
                source_week = week if week is not None else source_week
                pages[source_week].extend([odds_table(identity, rows)] * copies)
            else:
                pages[source_week].append(odds_table(identity, rows))
        if playoff_table is not None:
            pages[18].append(playoff_table)
        return project(["<html>" + "".join(page) + "</html>" for page in pages.values()],
                       self.lineage)

    def test_game_day_spelling_preserves_full_bowl_board(self):
        self.assertEqual(self.board(self.asu, label=self.alias), self.board(self.asu))

    def test_fallback_preserves_rejections(self):
        for changed in (
            {"event_id": "99999999"},
            {"label": "NCAAF_20261221_ARIST@WASH"},
            {"label": "NCAAF_20261222_ARIST@TULSA"},
            {"label": "NCAAF_20270114_WAKE@BYU"},
            {"teams": ["WASH", "ASU"]},
            {"teams": ["ARIZ", "WASH"]},
            {"week": 16},
            {"copies": 0},
            {"copies": 2},
        ):
            kwargs = {"label": self.alias, **changed}
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                self.board(self.asu, **kwargs)

    def test_playoff_slot_keeps_its_participant_rules(self):
        correct = ("50052622", "NCAAF_20270101_BYU@UGA")
        self.assertEqual(self.board(self.asu, playoff_table=odds_table(correct, ["BYU", "UGA"])),
                         self.board(self.asu))
        wrong_team = ("50052622", "NCAAF_20270101_OREG@UGA")
        with self.assertRaises(ValueError):
            self.board(self.asu, playoff_table=odds_table(wrong_team, ["OREG", "UGA"]))

    def test_buffalo_reversal_preserves_sides_and_total_columns(self):
        fixture = "50055083"
        capture = self.board(fixture, label="NCAAF_20261215_BUFF@NORTX")
        self.assertEqual(capture, self.board(fixture))
        lines = capture.splitlines()
        north_texas = next(i for i, row in enumerate(lines) if row.startswith("| [North Texas]("))
        self.assertIn("spread1 | ml1 | total0 |", lines[north_texas])
        self.assertTrue(lines[north_texas + 1].startswith("| [Buffalo]("))
        self.assertIn("spread0 | ml0 | total1 |", lines[north_texas + 1])


if __name__ == "__main__":
    unittest.main()
