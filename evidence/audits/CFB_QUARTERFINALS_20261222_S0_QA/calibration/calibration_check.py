"""Replay the December 22 historical home-win calibration study from the repository root."""

import hashlib
import json
import math
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from random import Random
from statistics import fmean
from typing import NamedTuple

EARLY_RESULTS = "evidence/audits/CFB_COMPLETED_WEEKS4_8_BASELINE_20261025.json"
LATE_RESULTS = "evidence/audits/CFB_WEEKS9_11_FROZEN_WINNER_CALIBRATION_20261115.json"
LATE_PREDICTIONS = (
    "evidence/scheduler_qa/CFB_WEEK9_ORIGINAL_ANCESTRY_RECOVERY_20261025.json",
    "evidence/scheduler_qa/CFB_WEEK10_ORIGINAL_ANCESTRY_RECOVERY_20261104.json",
    "evidence/audits/CFB_WEEK11_ORIGINAL_ANCESTRY_RECOVERY_20261109.json",
)
INPUT_BLOBS = {
    EARLY_RESULTS: "75b134a3f650eb5075acda5f614ccb6db408df8c",
    LATE_RESULTS: "57ec454e18bc1a2a0d044a8cd2b9d6bfc69f287c",
    LATE_PREDICTIONS[0]: "57afbbbc65d58d9ee739bcb2823685e3fc0a5cb9",
    LATE_PREDICTIONS[1]: "47736c0fd9ff49545db7e46b508805658a1c7a92",
    LATE_PREDICTIONS[2]: "3a337e8bdf5cd732fb76697cf2a87b2d74ba8ce9",
}
EXPECTED_WEEKLY_COUNTS = {4: 53, 5: 47, 6: 49, 7: 51, 8: 49, 9: 45, 10: 55, 11: 59}
EXPECTED_BIN_COUNTS_AND_WINS = [(22, 10), (109, 48), (185, 111), (92, 64)]
BOOTSTRAP_SAMPLES = 20_000
BOOTSTRAP_SEED = 20261222


class Game(NamedTuple):
    week: int
    game_id: str
    baseline: float
    home_won: int
    candidate: float


class WeeklyLoss(NamedTuple):
    week: int
    count: int
    baseline: float
    candidate: float


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def load_bound_file(path):
    raw = Path(path).read_bytes()
    header = b"blob " + str(len(raw)).encode("ascii") + b"\0"
    actual_blob = hashlib.sha1(header + raw).hexdigest()
    require(actual_blob == INPUT_BLOBS[path], f"Changed input: {path}")
    return json.loads(raw)


def linear_percentile(values, probability):
    ordered = sorted(values)
    position = probability * (len(ordered) - 1)
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    return ordered[lower] + (position - lower) * (ordered[upper] - ordered[lower])


def verified_game(week, game_id, probability, away_score, home_score, kickoff, frozen_at, archived_brier):
    require(away_score != home_score, f"Tied final for {game_id}")
    require(datetime.fromisoformat(kickoff) > frozen_at, f"Forecast after kickoff for {game_id}")
    baseline = float(probability)
    home_won = int(home_score > away_score)
    require(0 <= baseline <= 1, f"Invalid home-win probability for {game_id}")
    require(
        math.isclose((baseline - home_won) ** 2, archived_brier, abs_tol=1e-13),
        f"Archived Brier disagrees for {game_id}",
    )
    candidate = 0.5 + 0.9 * (baseline - 0.5)
    return Game(week, game_id, baseline, home_won, candidate)


def cohort():
    earlier = load_bound_file(EARLY_RESULTS)
    later = load_bound_file(LATE_RESULTS)
    frozen_at = datetime.fromisoformat(earlier["original_cutoff_utc"])
    games = []
    for row in earlier["rows"]:
        games.append(verified_game(
            row["week"], row["game_id"], row["original_numeric_strings"]["pred_win"],
            row["final_away"], row["final_home"], row["original_start_date"], frozen_at,
            row["home_win_brier_component"],
        ))

    original_by_id = {}
    for path in LATE_PREDICTIONS:
        document = load_bound_file(path)
        require(
            document["original_artifact_id"] == earlier["original_artifact_id"]
            and document["original_zip_sha256"] == earlier["original_archive_sha256"]
            and document["original_cutoff_utc"] == earlier["original_cutoff_utc"],
            f"Different forecast freeze in {path}",
        )
        for row in document["rows"]:
            game_id = row["game_id"]
            require(game_id not in original_by_id, f"Duplicate prediction source for {game_id}")
            original_by_id[game_id] = row

    excluded = 0
    for result in later["z"]:
        game_id = result["id"]
        original = original_by_id.pop(game_id)
        matchup = original["away_team"] + " @ " + original["home_team"]
        require(result["team"] == matchup, f"Directed teams disagree for {game_id}")
        if original["first_frozen_status"] == "EXCLUDED":
            require(result["p"] is None and result["b"] is None, f"Scored exclusion {game_id}")
            excluded += 1
            continue
        require(original["first_frozen_status"] == "PREDICTION", f"Unknown status for {game_id}")
        probability = original["original_numeric_strings"]["pred_win"]
        away_score, home_score = result["final"]
        require(float(probability) == result["p"], f"Changed forecast for {game_id}")
        require(result["y"] == int(home_score > away_score), f"Changed outcome for {game_id}")
        games.append(verified_game(
            result["week"], game_id, probability, away_score, home_score,
            original["first_frozen_start"], frozen_at, result["b"],
        ))

    require(not original_by_id, "Unmatched late forecasts")
    require(excluded == 27, "Wrong count of late exclusions")
    require(Counter(game.week for game in games) == EXPECTED_WEEKLY_COUNTS, "Wrong weekly populations")
    require(len({game.game_id for game in games}) == 408, "Wrong unique game population")
    baseline_order = sorted(games, key=lambda game: game.baseline)
    require(
        [game.candidate for game in baseline_order] == sorted(game.candidate for game in games),
        "Candidate changed forecast rankings",
    )
    for game in games:
        require(
            (game.baseline > 0.5) == (game.candidate > 0.5)
            and (game.baseline == 0.5) == (game.candidate == 0.5),
            f"Winner direction changed for {game.game_id}",
        )
    return games


def paired_difference(weeks):
    return sum(week.candidate - week.baseline for week in weeks) / sum(week.count for week in weeks)


def score(games):
    by_week = defaultdict(list)
    by_original_bin = defaultdict(list)
    bin_transitions = Counter()
    for game in games:
        by_week[game.week].append(game)
        original_bin = min(3, int(4 * game.baseline))
        shadow_bin = min(3, int(4 * game.candidate))
        by_original_bin[original_bin].append(game)
        bin_transitions[original_bin, shadow_bin] += 1

    weeks = []
    for number, rows in sorted(by_week.items()):
        baseline_loss = sum((game.baseline - game.home_won) ** 2 for game in rows)
        candidate_loss = sum((game.candidate - game.home_won) ** 2 for game in rows)
        weeks.append(WeeklyLoss(number, len(rows), baseline_loss, candidate_loss))

    random = Random(BOOTSTRAP_SEED)
    bootstrap = [
        paired_difference(random.choices(weeks, k=len(weeks)))
        for _ in range(BOOTSTRAP_SAMPLES)
    ]
    bins = [
        [
            index, len(rows), sum(game.home_won for game in rows),
            fmean(game.baseline for game in rows), fmean(game.candidate for game in rows),
        ]
        for index, rows in sorted(by_original_bin.items())
    ]
    require([(row[1], row[2]) for row in bins] == EXPECTED_BIN_COUNTS_AND_WINS, "Archived bins differ")
    difference = paired_difference(weeks)

    # Verify the paired loss from the independent algebraic expansion of the two squares.
    independent_difference = fmean(
        2 * (game.baseline - game.home_won) * (game.candidate - game.baseline)
        + (game.candidate - game.baseline) ** 2
        for game in games
    )
    require(abs(independent_difference - difference) < 1e-12, "Paired Brier calculations disagree")
    return {
        "count": len(games),
        "baseline_brier": sum(week.baseline for week in weeks) / len(games),
        "candidate_brier": sum(week.candidate for week in weeks) / len(games),
        "paired_difference": difference,
        "weeks": [
            [
                week.week, week.count, week.baseline / week.count, week.candidate / week.count,
                (week.candidate - week.baseline) / week.count,
            ]
            for week in weeks
        ],
        "fixed_bins_index_n_wins_mean_base_mean_candidate": bins,
        "leave_one_week_out_sensitivity": [
            paired_difference(weeks[:index] + weeks[index + 1:]) for index in range(len(weeks))
        ],
        "descriptive_week_cluster_interval": [
            linear_percentile(bootstrap, 0.025), linear_percentile(bootstrap, 0.975),
        ],
        "original_to_new_bin_counts": {str(pair): count for pair, count in sorted(bin_transitions.items())},
        "changed_direction": 0,
    }


if __name__ == "__main__":
    print(json.dumps(score(cohort()), indent=2))
