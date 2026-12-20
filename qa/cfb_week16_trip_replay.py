"""Read-only Week 16 research replay. Use the verified current index from the repository root.

PYTHONPATH=scripts python3 qa/cfb_week16_trip_replay.py <index path>
The existing grader uses $5 hypothetical singles. Every board stands on its own.
"""
import argparse
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from cfb_grade_paired_straights import compare_graded_pair, summary, ticket
from cfb_hot_sheet_current_decision_binding_gate import blob
from cfb_recovery_navigation_reader import clock, read, unique


BOARDS = {
    "TRIP_B_20261217_0905CT_WINDOWS.json": "64a327ab533d4e7a58bf5ac780fa60699dfb8ea9",
    "TRIP_B_20261217_0919CT_WINDOWS.json": "6276890c56989e32d1eb2def3d19dd4e6a4a040c",
    "TRIP_C_20261220_1057CT_TRIP_ONLY_WINDOWS.json": "4f5df342bcc41a5b6fae3dd8bab1bee141c277db",
    "TRIP_C_20261220_1117CT_DEEP_REVIEW.json": "9715a3aca31c55359dcf1cc44024b4465cae9c52",
}
# Exact labels used on these four archived boards. Reject unknown teams.
SIDES = {
    "FAU": "Florida Atlantic", "CIN": "Cincinnati", "BSU": "Boise State",
    "TTU": "Texas Tech", "Miami OH": "Miami (OH)",
}


def bound_json(path, expected):
    text = Path(path).read_bytes().decode("utf-8")
    if blob(text) != expected:
        raise ValueError(f"Input differs from the saved binding for {path}")
    return json.loads(text, object_pairs_hook=unique)


def selected(pointers, purpose):
    item, = [p for p in pointers if p["purpose"].startswith(purpose + ":")]
    return bound_json(item["path"], item["blob"])


def directed_finals(scorecard, census, now):
    finals = {}
    for row in scorecard["games"]:
        game = row["game_id"]
        original = census[game]
        kickoff = clock(original["operational_kickoff_utc"])
        if (game in finals or row["teams"] != [original["away_team"], original["home_team"]]
                or row["original"] != original["numeric"] or row["cbs_id"] != original["live_cbs_id"]
                or clock(row["kickoff"]) != kickoff or not kickoff < clock(row["retrieved"]) <= now
                or not row["ncaa_game"] or not row["cbs"] or not row["ncaa"]):
            raise ValueError(f"Check directed outcome evidence for {game}")
        away, home = row["final"]
        if (any(type(score) is not int or score < 0 for score in (away, home))
                or away == home or home - away != row["actual_home_margin"]
                or home + away != row["actual_total"]):
            raise ValueError(f"Check final score for {game}")
        finals[game] = dict(status="QUALIFIED_FINAL", away=away, home=home,
                            source=row["cbs"] + " " + row["ncaa_game"])
    return finals


def replay(board, census, finals):
    rows = []
    for position, row in enumerate(board["rows"], 1):
        game = row["game_id"]
        original = census[game]
        market = row["market"]
        if market in ("over", "under"):
            side, market = market, "TOTAL"
        else:
            team = SIDES.get(row["pick"], row["pick"])
            side, = [key for key in ("away", "home") if original[key + "_team"] == team]
            market = market.upper()
        result = ticket(game, market, side, row["line"], row["price"], finals)
        rows.append(dict(game_id=game, pick=row["pick"], market=market, side=side,
                         position=position, status=row["comparison"]["old"],
                         official_selection=row.get("official_selection"), **result))
    # The B list is a screen, not a rank order. C alternatives follow its top ten.
    groups = {"all_rows": rows}
    if "parlays" in board:
        groups = {"top_three": rows[:3], "four_to_ten": rows[3:10],
                  "top_ten": rows[:10], "alternates": rows[10:]}
        pool = rows[:10]
    else:
        pool = rows
        for state in ("IN WINDOW", "RECHECK", "PASS"):
            groups[state] = [r for r in rows if r["status"] == state]
    for market in ("ML", "SPREAD", "TOTAL"):
        groups[market] = [r for r in pool if r["market"] == market]
    # An index can appear in several combinations. It is graded once above.
    mentions = Counter(i for p in board.get("parlays", []) for i in p["legs"])
    return dict(as_of=board["as_of"], rows=rows, leg_mentions=dict(mentions),
                groups={name: summary(group) for name, group in groups.items()})


def compare_top_ten(early, late):
    """Match primary rows by event. Changed markets earn a separate comparison."""
    first = {row["game_id"]: row for row in early["rows"][:10]}
    comparisons = []
    for row in late["rows"][:10]:
        previous = first.pop(row["game_id"])
        same = (previous["market"], previous["side"]) == (row["market"], row["side"])
        delta = None
        if row["grade"] != "PENDING":
            delta = row["net_cents"] - previous["net_cents"]
        comparisons.append(dict(
            game_id=row["game_id"], first_rank=previous["position"], later_rank=row["position"],
            same_selection=same, net_change_cents=delta,
            line_and_price_effect=compare_graded_pair(previous, row) if same else None,
        ))
    return comparisons


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path)
    args = parser.parse_args()
    now = datetime.now(timezone.utc)
    pointers = read(args.index.read_text(), now.isoformat())["frontier"]["pointers"]
    census = {g["game_id"]: g for g in selected(pointers, "ACTIVE_WEEK16_LINEAGE")["rows"]}
    if len(census) != 40:
        raise ValueError("Reconcile the original Week 16 census before replay")
    scorecard = selected(pointers, "WEEK16_ROLLING_S0_SCORECARD")
    finals = directed_finals(scorecard, census, now)
    output = {}
    for name, expected in BOARDS.items():
        board = bound_json(Path("evidence/operational/bowls_2026") / name, expected)
        output[name] = replay(board, census, finals)
    earlier, later = [result for name, result in output.items() if name.startswith("TRIP_C_")]
    print(json.dumps(dict(scope="Hypothetical singles only", boards=output,
                          trip_c_pairs=compare_top_ten(earlier, later)), indent=2))


if __name__ == "__main__":
    main()
