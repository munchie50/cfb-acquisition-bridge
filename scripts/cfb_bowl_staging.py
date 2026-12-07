"""Candidate-only postseason opening replay. The retained board is a dated observation."""
import csv
import json
import re
from pathlib import Path
from zoneinfo import ZoneInfo

from cfb_cbs_full_board_normalizer import (
    BOWL16_LINEAGE_PATH, BOWL16_URL, at, blob, market, normalize,
)
from cfb_monitor_collection import active_profile
from cfb_neutral_publication_gate import closed_conditional

ROOT = Path(__file__).resolve().parents[1]
OP = ROOT / "evidence/operational"
DATA = ROOT / "evidence/audits/CFB_BOWL_OPENING_20261207"
CARD = OP / "CFB_BOWL_BATCH_A_20261207_PRETRIP_CARD.md"
EXPIRY = "2026-12-08T13:00:00Z"
ISSUED = "2026-12-07T21:59:01.344Z"


def read_csv(label):
    path = DATA / f"challenger_b_2026_refresh_{label}_v1_246.csv"
    expected = {"fair_predictions": "fb067d964484f8e4fe59df3bb97b27d523c389bc",
                "target_ledger": "0b19405710b75ae6779da700a44a69416559c183"}
    if blob(path.read_bytes().decode()) != expected[label]:
        raise ValueError("unrecognized frozen forecast source")
    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    indexed = {r["game_id"]: r for r in rows}
    if len(indexed) != 40 or len(rows) != 40:
        raise ValueError("expected forty unique schedule identities")
    return indexed


def collect_opening():
    raw = (DATA / "opening_markets.json").read_text()
    calendar = (OP / "CFB_2026_27_BOWL_CALENDAR.md").read_text()
    if blob(raw) != "ac6e54a8bdb1834a9170cfff2e9c31c960e1eefb":
        raise ValueError("opening source mismatch")
    if blob(calendar) != "6964a275c9582435120234e497fb743b7f941f15":
        raise ValueError("staged calendar changed")
    games = json.loads(raw)["games"]
    forecasts = read_csv("fair_predictions")
    targets = read_csv("target_ledger")
    result = {}
    for line in calendar.splitlines():
        cells = [s.strip() for s in line.strip("|").split("|")]
        if len(cells) != 7 or not re.fullmatch(r"[0-9]+ / [0-9]+", cells[-1]):
            continue
        cbs, gid = cells[-1].split(" / ")
        target, forecast, game = targets[gid], forecasts[gid], games[cbs]
        if cbs in result or at(target["start_date"]) != at(forecast["start_date"]):
            raise ValueError("duplicate event or mismatched forecast kickoff")
        kick = at(target["start_date"]).astimezone(ZoneInfo("America/Chicago"))
        if kick.strftime("%A, %b. %d %H:%M").replace(". 0", ". ") != cells[1]:
            raise ValueError("calendar kickoff differs from frozen target: " + cbs)
        if len(game["rows"]) != 2 or game["week"] not in (16, 17, 18):
            raise ValueError("incomplete opening source")
        pairs = [[market(c, kind) for c, kind in zip(r[2:], ("spread","moneyline","total"), strict=True)] for r in game["rows"]]
        result[cbs] = dict(schedule_id=gid, batch=cells[0], kickoff=target["start_date"],
                           event=game["abbr"], source_week=game["week"], offers=pairs)
    if set(result) != set(games) or {r["schedule_id"] for r in result.values()} != set(targets) or "50028953" in result:
        raise ValueError("crosswalk does not match the bowl census")
    return result


def compile_opening(as_of, capture, recovered_by):
    if at(recovered_by) > at(as_of):
        raise ValueError("future market capture")
    lineage = (ROOT / BOWL16_LINEAGE_PATH).read_text()
    board = normalize(capture, lineage, recovered_by, BOWL16_URL, profile="BOWL16")
    fixture = {r["game_id"]: r for r in json.loads(lineage)["rows"]}
    for game in board["games"]:
        if at(game["source_kickoff_utc"]) != at(fixture[game["game_id"]]["operational_kickoff_utc"]):
            raise ValueError("market kickoff differs from the staged calendar")

    if at(as_of) < at(ISSUED):
        raise ValueError("opening decision unavailable at reader clock")
    games = collect_opening()
    batch = [k for k, r in games.items() if r["batch"] == "A"]
    if batch != ["50052514", "50052503", "50052530"]:
        raise ValueError("opening batch identity mismatch")
    source = CARD.read_text()
    if blob(source) != "b148bd69f4be373be3978357460f1beda38a662e":
        raise ValueError("different decision requires a newly bound review")
    if active_profile(at(ISSUED)).name != "WEEK15":
        raise ValueError("Week 15 opening selector mismatch")
    if closed_conditional(dict(state="CONDITIONAL", planning_cutoff_utc=EXPIRY), as_of):
        return ("# Candidate replay • first bowl trip\n\n## Singles\n\nBuffalo opening review expired. "
                "Market Monitor renewal required.\n\n## Parlays\n\nNone.\n\n## Counter price checks\n\nNone active."
                "\n\n## Closest passes\n\nTulsa and San Juan require fresh review.\n")
    buffalo = next(game for game in board["games"] if game["game_id"] == "401874404")
    offer = buffalo["team_offers"][1]["spread"]
    if (offer["availability"] != "DISPLAYED" or offer["line"] < 11.5 or offer["price"] < -112):
        return ("# Candidate replay • first bowl trip\n\n## Singles\n\nNo qualifying Buffalo pair in this capture.\n"
                "\n## Parlays\n\nNone.\n\n## Counter price checks\n\nVerify Buffalo +11.5 or more "
                "at −112 or better at the book before expiry.\n\n## Closest passes\n\nTulsa and San Juan.\n")
    source = source.replace("](CFB_WEEK15_", "](../../operational/CFB_WEEK15_")
    return "# Candidate replay • dated opening decision\n\n" + source


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("as_of")
    parser.add_argument("capture", type=Path)
    parser.add_argument("recovered_by")
    args = parser.parse_args()
    print(compile_opening(args.as_of, args.capture.read_text(), args.recovered_by), end="")
