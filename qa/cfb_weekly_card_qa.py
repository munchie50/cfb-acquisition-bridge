"""Offline research replay of one immutable cfb-card-v1 board. From repo root:

PYTHONPATH=scripts python3 qa/cfb_weekly_card_qa.py CARD FINALS [--previous PRIOR] [--checks CHECKS] [--departure DEPARTURE]

Use the published pregame snapshots and independently qualified outcomes. FINALS
is a JSON object keyed by game_id. Each QUALIFIED_FINAL has source, kickoff,
retrieved, integer away and home scores, and teams [away, home] matching the card.
Missing outcomes stay pending. CHECKS is an optional array of exact quote rechecks
{id, verified:true, source, at, available:bool, line, price} for this card.
DEPARTURE is a verified actual departure record {at, verified:true, source}.
A recheck is a point observation unless its source supplies valid_until.
All clocks require offsets. Combined prices require price_kind BOOK_OFFER, book
and source. Inputs exclude slips. Results are hypothetical at $5 per priced row.
"""

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path

from cfb_grade_paired_straights import compare_graded_pair
from cfb_parlay_matrix import grade_leg, identity, scenario_returns, timestamp
from cfb_recovery_navigation_reader import unique


HOLDS = {"WATCH", "PASS", "EXPIRED"}
STATES = HOLDS | {"BET", "BET IF"}


def summary(rows):
    counts = Counter(row["grade"] for row in rows)
    priced = [row["net_cents"] for row in rows if row["net_cents"] is not None]
    stake = 500 * len(priced)
    decided = counts["WIN"] + counts["LOSS"]
    return dict(rows=len(rows), games=len({g for row in rows for g in row["games"]}),
                results=dict(counts), win_rate=counts["WIN"] / decided if decided else None,
                priced_finals=len(priced), stake_cents=stake,
                net_cents=sum(priced) if priced else None,
                roi=sum(priced) / stake if stake else None)


def grouped(rows, key):
    return {value: summary([row for row in rows if row[key] == value])
            for value in sorted({row[key] for row in rows})}


def note(row, field):
    value = row.get(field)
    return value.strip() if isinstance(value, str) else ""


def judgment(card, ranked):
    """One ranked call per game per freeze. Never infer confidence from rank or stakes."""
    at = timestamp(card["as_of"])
    groups = {"active": {}, "research": {}}
    missing = {key: [] for key in ("confidence", "why", "other")}
    for row in ranked:
        for field in missing:
            if not note(row, field):
                missing[field].append(row["id"])
        live = (row["active"] and row["status"] in {"BET", "BET IF"} and not row.get("restricted")
                and row.get("official") not in HOLDS | {"INCONCLUSIVE"}
                and row["price"] is not None and row.get("quoted")
                and at < timestamp(row["quoted"]) + timedelta(minutes=15)
                and all(at < timestamp(d) for d in (row.get("deadline"), card.get("deadline")) if d))
        lane = groups["active" if live else "research"]
        label = note(row, "confidence").casefold() or "unlabeled"
        lane.setdefault(label, []).append(row)
    for lane in groups.values():
        for label, rows in lane.items():
            counts = Counter(row["grade"] for row in rows)
            decided = counts["WIN"] + counts["LOSS"]
            lane[label] = dict(rows=len(rows), results=dict(counts), decided=decided,
                               win_rate=counts["WIN"] / decided if decided else None)
    return dict(as_of=card["as_of"], ranked_games=len(ranked), by_confidence=groups,
                missing_fields=missing)


def net(grade, price):
    if price is None:
        return None
    result = "ALL_PUSH" if grade == "PUSH" else grade
    return scenario_returns(result, price)["500"]["net_cents"]


def validate_row(row, ids, at):
    key, price = row["id"], row["price"]
    if not isinstance(key, str) or not key.strip() or key in ids:
        raise ValueError("missing or duplicate row ID")
    ids.add(key)
    if price is not None and (type(price) is not int or abs(price) < 100):
        raise ValueError(f"invalid American price for {key}")
    if row["status"] not in STATES:
        raise ValueError(f"invalid status for {key}")
    if row.get("quoted") and timestamp(row["quoted"]) > at:
        raise ValueError(f"quote after snapshot for {key}")


def grade_single(row, finals, now):
    game, market, side = row["game_id"], row["market"], row["side"]
    if market not in ("spread", "ml", "over", "under"):
        return "UNSUPPORTED"
    if market in ("over", "under"):
        if side != market:
            raise ValueError(f"total direction mismatch for {game}")
        market = "total"
    if row["line"] is None and market != "ml":
        return "NO_LINE"
    key = identity(dict(row, market=market.upper()))
    final = finals.get(game)
    if final and final["status"] == "QUALIFIED_FINAL":
        kickoff = timestamp(row["kickoff"])
        if (timestamp(final["kickoff"]) != kickoff
                or not kickoff < timestamp(final["retrieved"]) <= now
                or final["away"] == final["home"]
                or final["teams"] != row["teams"]):
            raise ValueError(f"check directed final or chronology for {game}")
    return grade_leg(key, finals)


def grade_combo(legs):
    outcomes = {leg["grade"] for leg in legs}
    if outcomes & {"UNSUPPORTED", "NO_LINE"}:
        return "UNGRADABLE"
    if "PENDING" in outcomes:
        return "PENDING"
    if "LOSS" in outcomes:
        return "LOSS"
    if outcomes == {"PUSH"}:
        return "ALL_PUSH"
    return "PUSH_REPRICE_REQUIRED" if "PUSH" in outcomes else "WIN"


def replay(card, finals, now):
    at = timestamp(card["as_of"])
    if (card["schema"] != "cfb-card-v1" or not isinstance(card["scope"], str)
            or not card["scope"].strip() or at > now):
        raise ValueError("invalid card or future snapshot")
    singles, parlays, fixtures = {}, [], {}
    ids, markets, ranks, ranked_games, builds = set(), {}, set(), set(), set()
    for row in card["singles"]:
        validate_row(row, ids, at)
        game, rank = row["game_id"], row["rank"]
        if not isinstance(game, str) or not game.strip():
            raise ValueError("missing game ID")
        kickoff, expires = timestamp(row["kickoff"]), timestamp(row["expires"])
        teams = row["teams"]
        if (not isinstance(teams, list) or len(teams) != 2 or teams[0] == teams[1]
                or not all(isinstance(team, str) and team.strip() for team in teams)):
            raise ValueError(f"invalid ordered teams for {game}")
        fixture = (kickoff, teams)
        key = (game, row["market"], row["side"], row["line"])
        # A research parlay may reference a second book's quote for the exact
        # ranked selection. Require an explicit link and count the call once.
        books = markets.setdefault(key, {})
        book = note(row, "comparison_book").casefold()
        original = next(iter(books.values()), None)
        duplicate = original and not (
            rank is None and row.get("role") == "alternate" and row["status"] in HOLDS
            and row.get("alternate_of") == original and singles[original]["rank"] is not None
            and book and "" not in books and book not in books)
        if duplicate or fixtures.setdefault(game, fixture) != fixture:
            raise ValueError(f"duplicate selection or conflicting game {game}")
        books[book] = row["id"]
        if at >= kickoff or expires > kickoff:
            raise ValueError(f"post-kickoff window for {game}")
        if rank is not None:
            if type(rank) is not int or rank < 1 or rank in ranks or game in ranked_games:
                raise ValueError(f"duplicate ranked fixture or invalid rank for {game}")
            ranks.add(rank)
            ranked_games.add(game)
        grade = singles[original]["grade"] if original else grade_single(row, finals, now)
        active = at < expires and row["status"] != "EXPIRED"
        singles[row["id"]] = dict(row, games=[game], grade=grade, active=active,
                                  net_cents=net(grade, row["price"]) if active else None)
        singles[row["id"]].pop("quote_only_for", None)
        if original:
            singles[row["id"]]["quote_only_for"] = original

    for row in card["parlays"]:
        validate_row(row, ids, at)
        if not isinstance(row["legs"], list) or any(key not in singles for key in row["legs"]):
            raise ValueError("invalid parlay leg list")
        legs = [singles[key] for key in row["legs"]]
        games = [leg["game_id"] for leg in legs]
        build = tuple(sorted(row["legs"]))
        if len(legs) < 2 or len(set(games)) != len(legs) or build in builds:
            raise ValueError("duplicate build, same-game legs or short parlay")
        builds.add(build)
        grade = grade_combo(legs)
        expires = timestamp(row["expires"])
        quoted = (row.get("price_kind") == "BOOK_OFFER" and (row.get("book") or "").strip()
                  and (row.get("source") or "").strip() and row["status"] != "EXPIRED"
                  and at < expires and all(leg["active"] for leg in legs))
        parlays.append(dict(row, games=games, length=len(legs), grade=grade,
                            group=row.get("group") or "unspecified",
                            net_cents=net(grade, row["price"]) if quoted else None))
    return singles, parlays


def availability(singles, checks, at, now):
    seen, available, checked = set(), set(), set()
    observations = {}
    for check in checks:
        key = check["id"]
        if key not in singles:
            raise ValueError(f"unknown recheck row {key}")
        row = singles[key]
        observed = timestamp(check["at"])
        check_key = (key, observed, check["source"].strip())
        if (check["verified"] is not True or not check["source"].strip()
                or type(check["available"]) is not bool or check_key in seen
                or not at <= observed <= now or observed >= timestamp(row["expires"])
                or not row["active"] or row["price"] is None
                or (row["line"], row["price"]) != (check["line"], check["price"])):
            raise ValueError(f"unverified, duplicate, late or changed quote for {key}")
        seen.add(check_key)
        checked.add(key)
        observations.setdefault(key, []).append((observed, check))
        if check["available"]:
            available.add(key)
    for key, row in singles.items():
        row["availability"] = "UNKNOWN"
        if key in checked:
            row["availability"] = "OBSERVED" if key in available else "UNAVAILABLE_AT_CHECK"
    return observations


def at_departure(card, singles, observations, departure, at, now):
    if (not isinstance(departure, dict) or departure.get("verified") is not True
            or not isinstance(departure.get("source"), str) or not departure["source"].strip()):
        raise ValueError("verified actual departure and source required")
    clock = timestamp(departure["at"])
    if not at <= clock <= now:
        raise ValueError("departure precedes this card or is in the future")
    rows = {}
    for key, row in singles.items():
        cutoff = min(timestamp(value) for value in (
            row["expires"], row["kickoff"], row.get("deadline"), card.get("deadline")) if value)
        open_window = row["status"] != "EXPIRED" and clock < cutoff
        checks = [(when, check) for when, check in observations.get(key, [])
                  if when <= clock and when < cutoff]
        checks.sort(key=lambda observation: observation[0])
        item = dict(availability="UNKNOWN", window="OPEN" if open_window else "EXPIRED")
        by_source = {}
        for when, check in checks:
            bound = timestamp(check["valid_until"]) if check.get("valid_until") else None
            if bound is not None and bound <= when:
                raise ValueError(f"invalid recheck validity for {key}")
            source = check["source"].strip()
            observation = {k: check[k] for k in ("at", "source", "available")}
            if bound is not None:
                observation["valid_until"] = check["valid_until"]
            vendor = by_source.setdefault(source, {})
            prior = vendor.get("last_check")
            if prior is not None and prior["available"] != check["available"]:
                vendor["previous_different_observation"] = prior
            vendor["last_check"] = observation
            vendor["availability"] = "UNKNOWN"
            if open_window and (when == clock or (bound is not None and clock < bound)):
                vendor["availability"] = "OBSERVED" if check["available"] else "UNAVAILABLE_AT_CHECK"
        if len(by_source) == 1:
            item.update(next(iter(by_source.values())))
        elif by_source:
            states = {record["availability"] for record in by_source.values()}
            item["by_source"] = by_source
            if len(states) == 1:
                item["availability"] = states.pop()
        rows[key] = item
    return dict(at=departure["at"], source=departure["source"], rows=rows,
                counts=dict(Counter(r["availability"] for r in rows.values())))


def compare(old, current):
    first = {r["game_id"]: r for r in old.values() if r["rank"] is not None}
    later = {r["game_id"]: r for r in current.values() if r["rank"] is not None}
    changes = []
    for game in sorted(first.keys() & later.keys()):
        a, b = first[game], later[game]
        if a["teams"] != b["teams"] or timestamp(a["kickoff"]) != timestamp(b["kickoff"]):
            raise ValueError(f"previous game binding changed for {game}")
        switch = (a["market"], a["side"]) != (b["market"], b["side"])
        priced = a["net_cents"] is not None and b["net_cents"] is not None
        fields = ("market", "side", "line", "limit", "floor", "official", "status")
        changed = [key for key in fields if a.get(key) != b.get(key)]
        if bool(a.get("restricted")) != bool(b.get("restricted")):
            changed.append("restricted")
        if note(a, "confidence").casefold() != note(b, "confidence").casefold():
            changed.append("confidence")
        changes.append(dict(game_id=game, switched=switch, before=a, after=b,
                            changed_fields=changed,
                            missing_change_reason=bool(changed) and not note(b, "change_reason"),
                            delta_cents=b["net_cents"] - a["net_cents"] if priced else None,
                            effects=compare_graded_pair(a, b) if priced and not switch else None))
    # Group by both markets so switching from a spread to a total remains visible.
    # Only matched, priced finals contribute to the hypothetical return comparison.
    market_pairs = {}
    for pair in changes:
        before, after = pair["before"], pair["after"]
        market_path = tuple("total" if row["market"] in ("over", "under") else row["market"]
                            for row in (before, after))
        batch = market_pairs.setdefault(market_path, [])
        batch.append(pair)

    results = []
    for (first_market, last_market), batch in sorted(market_pairs.items()):
        priced = [pair for pair in batch if pair["delta_cents"] is not None]
        results.append(dict(first_market=first_market, last_market=last_market,
                            matched_games=len(batch), priced_pairs=len(priced),
                            first_net_cents=sum(p["before"]["net_cents"] for p in priced) if priced else None,
                            last_net_cents=sum(p["after"]["net_cents"] for p in priced) if priced else None))
    removed = sorted(first.keys() - later.keys())
    return dict(added=sorted(later.keys() - first.keys()), removed=removed,
                removed_rows=[first[key] for key in removed],
                pairs=changes, by_market_pair=results)


def grade(card, finals, previous=None, checks=(), departure=None):
    now = datetime.now(timezone.utc)
    singles, parlays = replay(card, finals, now)
    at = timestamp(card["as_of"])
    observations = availability(singles, checks, at, now)
    rows = [row for row in singles.values() if not row.get("quote_only_for")]
    ranked = [row for row in rows if row["rank"] is not None]
    holds = [row for row in rows if row["status"] in HOLDS]
    groups = {name: summary([r for r in ranked if low <= r["rank"] <= high])
              for name, low, high in (("top3", 1, 3), ("top5", 1, 5), ("top10", 1, 10),
                                      ("reserve", 11, 20))}
    groups["holds"] = summary(holds)
    possible_misses = [r for r in holds if r["availability"] == "OBSERVED"]
    groups["available_holds"] = summary(possible_misses)
    result = dict(scope=card["scope"], as_of=card["as_of"], singles=list(singles.values()), groups=groups,
                  judgment=judgment(card, ranked),
                  by_market=grouped(rows, "market"), by_status=grouped(rows, "status"),
                  by_availability=grouped(rows, "availability"), parlays=parlays,
                  possible_missed_ids=[row["id"] for row in possible_misses],
                  parlay_by_group=grouped(parlays, "group"),
                  parlay_by_legs=grouped(parlays, "length"), parlay_by_status=grouped(parlays, "status"),
                  parlay_game_counts=dict(Counter(game for p in parlays for game in p["games"])),
                  basis="Hypothetical $5 per priced final. Groups overlap. Available holds are possible misses. Placement unassessed.")
    if departure is not None:
        result["availability_at_departure"] = at_departure(card, singles, observations, departure, at, now)
    if previous is not None:
        if previous["scope"] != card["scope"] or timestamp(previous["as_of"]) >= at:
            raise ValueError("previous card must precede current card in the same scope")
        old, _ = replay(previous, finals, now)
        result["comparison"] = compare(old, singles)
        result["comparison"]["previous_judgment"] = judgment(
            previous, [r for r in old.values() if r["rank"] is not None])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("card", type=Path)
    parser.add_argument("finals", type=Path)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--checks", type=Path)
    parser.add_argument("--departure", type=Path, help="verified actual departure record")
    args = parser.parse_args()

    def load(path):
        return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)

    result = grade(load(args.card), load(args.finals),
                   load(args.previous) if args.previous else None,
                   load(args.checks) if args.checks else [],
                   load(args.departure) if args.departure else None)
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
