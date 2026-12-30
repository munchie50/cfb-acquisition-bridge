"""Build the reader and frozen QA snapshot from the same football review.
No predictions, ledger writes, automatic approvals or placement. Python 3.11+.
"""
import argparse
import json
import math
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from cfb_recovery_navigation_reader import clock, unique

CT = ZoneInfo("America/Chicago")
SIDES = {"home_spread", "away_spread", "home_ml", "away_ml", "under", "over"}
LIVE = {"BET", "BET IF"}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf8"), object_pairs_hook=unique)


def valid_price(p):
    return type(p) is int and abs(p) >= 100


def points(n):
    return type(n) in (int, float) and math.isfinite(n)


def earlier(*dates):
    return min(clock(d) for d in dates if d)


def calendar_scope(calendar, scope):
    trip = calendar["trips"][scope]
    games, pending = [], []
    for row in trip["games"]:
        if row.get("excluded") or not row["away_team"] or not row["home_team"]:
            pending.append(row)
            continue
        gid = row["game_id"] or "CBS-" + row["cbs_id"]
        games.append(dict(game_id=gid, teams=[row["away_team"], row["home_team"]],
                          kickoff=row["kickoff_utc"]))
    return dict(scope=scope, trip=trip["trip_date"], deadline=trip["decision_deadline_utc"],
                first=trip["first_card_date"], recovery=trip["recovery_date"],
                games=games, pending=pending)


def terms(key, teams, line, limit, floor, label=None):
    if key not in SIDES:
        check(label and key.startswith("extra_"), "unidentified extra market")
        return key, "other", label, "Check specific offer"
    if key in ("under", "over"):
        check(points(line), "missing total")
        market = side = key
        pick = f"{key.title()} {line:g}"
        window = ("No limit yet" if limit is None else
                  f"{limit:g} or " + ("lower" if key == "over" else "higher"))
    else:
        side, market = key.split("_")
        check(line is None if market == "ml" else points(line), "bad spread or ML")
        team = teams[int(side == "home")]
        pick = team + (" ML" if market == "ml" else f" {line:+g}")
        window = ("" if floor is not None else "No limit yet") if market == "ml" else (
            "No limit yet" if limit is None else f"{limit:+g} or better")
    if floor is not None:
        window += (" at " if window else "") + f"{floor:+d} or better"
    return market, side, pick, window


def point_state(market, line, limit):
    if market == "ml":
        return "N/A"
    if not points(limit) or not points(line):
        return "unset"
    hit = line <= limit if market == "over" else line >= limit
    return "met" if hit else "miss"


def price_state(price, floor):
    if not valid_price(price):
        return "unavailable"
    if floor is None:
        return "unset"
    return "met" if price >= floor else "miss"


def assessment(row):
    """Recompute from frozen fields for older cards. Never infer a football pass."""
    pts = point_state(row["market"], row["line"], row.get("limit"))
    odds = price_state(row["price"], row.get("floor"))
    return f"Points {pts} / odds floor {odds}"


def book_rows(card, row):
    """Named, timestamped, directional observations only. These cannot approve a bet."""
    src = card.get("source")
    checks = src.get("book_checks") if isinstance(src, dict) else None
    if not isinstance(checks, dict):
        return
    raw = checks.get(row["game_id"])
    if (not isinstance(raw, dict) or not raw.get("url") or not raw.get("at")
            or not isinstance(raw.get("rows"), list)):
        return
    key = row["market"]
    if key in ("ml", "spread"):
        key = row["side"] + "_" + key
    if key not in SIDES:
        return
    col = ("away_ml", "home_ml", "away_spread", "home_spread", "over", "under").index(key) + 1
    try:
        at = clock(raw["at"].replace(" UTC", "+00:00"))
    except (ValueError, TypeError, AttributeError):
        return
    end = min(at + timedelta(minutes=15), earlier(card["deadline"], row["expires"], row["kickoff"]))
    if not at <= clock(card["as_of"]) < end:
        return
    for offer in raw["rows"]:
        if not isinstance(offer, list) or len(offer) != 7 or not isinstance(offer[0], str) or not offer[0].strip():
            continue
        cells = str(offer[col]).split()
        if len(cells) != (1 if key.endswith("_ml") else 2):
            continue
        try:
            value = None if len(cells) == 1 else float(cells[0])
            price = int(cells[-1])
        except ValueError:
            continue
        if not valid_price(price) or (value is not None and not points(value)):
            continue
        yield offer[0], value, price, end


def ct_time(t):
    return t.astimezone(CT).strftime("%b %d %H:%M:%S")


def display_line(row, value):
    if row["market"] in ("over", "under"):
        return f"{row['market']} {value:g}"
    return f"{value:+g}"


def point_review(card):
    """Compare points before price, keeping the preferred quote and its clock intact."""
    from collections import defaultdict
    books = defaultdict(dict)
    notes = []
    for row in card["singles"]:
        obs = list(book_rows(card, row))
        if not obs:
            continue
        market, line = row["market"], row["line"]
        if market != "ml":
            sign = -1 if market == "over" else 1
            book, value, price, end = max(obs, key=lambda q: (sign * q[1], q[2]))
            if sign * (value - line) > 0:
                notes.append(f"{describe(row)} / better points at {book}: {display_line(row, value)} "
                             f"({price:+}) until {ct_time(end)} CT")
            if market == "spread" and min([line] + [q[1] for q in obs]) < 0 < max([line] + [q[1] for q in obs]):
                notes.append(f"{describe(row)} / books disagree on the favorite. Verify the side.")
        if valid_price(row.get("floor")):
            missed = [(b, p) for b, v, p, _ in obs if v == line and p < row["floor"]]
            if missed:
                notes.append(f"{describe(row)} / same selection, price below {row['floor']:+}: " +
                             ", ".join(f"{b} {p:+}" for b,p in missed))
        if row["status"] not in LIVE | {"WATCH"} or market == "ml" or row.get("limit") is None:
            continue
        for book, value, price, end in obs:
            if point_state(market, value, row["limit"]) == "met":
                books[book][row["id"]] = (row, value, price, end)
    # Group identical point sets even when one or more odds floors miss.
    # Suppress duplicate lists of book rows, never different missed-price patterns.
    groups = {}
    for book, matches in books.items():
        games = frozenset(v[0]["game_id"] for v in matches.values())
        if len(games) < 2:
            continue
        key = tuple((k, v, price_state(p, r.get("floor"))) for k, (r,v,p,_) in matches.items())
        groups.setdefault(key, []).append((book, matches))

    def coverage(group):
        return len({v[0]["game_id"] for v in group[0][1].values()})

    for group in sorted(groups.values(), key=coverage, reverse=True):
        book, hits = group[0]
        labels = []
        for row, value, price, end in hits.values():
            name = ("–".join(row["teams"]) if row["market"] != "spread" else
                    row["teams"][int(row["side"] == "home")])
            flag = " (price miss)" if price_state(price, row.get("floor")) == "miss" else ""
            labels.append(f"{name} {display_line(row, value)} {price:+}{flag}")
        until = min(x[3] for x in hits.values())
        others = ", ".join(x[0] for x in group[1:])
        notes.append(f"{book} / {coverage(group)} games / {ct_time(until)} CT / " + ", ".join(labels) +
                     (f". Same points, check prices: {others}" if others else ""))
    return notes


def select(data, game, choice, now, cutoff):
    key = choice["market"]
    offers = {v["side"]: v for v in game["screen"]}
    q = offers[key]
    line, price = q.get("line"), q.get("price")
    check(price is None or valid_price(price), "bad quote")
    limit, floor = choice.get("limit"), choice.get("floor")
    check(floor is None or valid_price(floor), "bad floor")
    check(limit is None or points(limit), "bad limit")
    market, side, pick, window = terms(key, game["teams"], line, limit, floor, q.get("label"))
    quote = q.get("quoted", data["quoted"])
    check(clock(quote) <= now, "future quote")
    dec = game.get("decision", {})
    check(dec.get("game_id", game["game_id"]) == game["game_id"], "wrong decision")
    state, pair = dec.get("state", "UNVERIFIED"), dec.get("acceptable_number") or {}
    ex = dec.get("execution_window") or {}
    stop = earlier(cutoff.isoformat(), game["kickoff"], game.get("cutoff"),
                   dec.get("reconciliation_utc"), dec.get("planning_cutoff_utc"),
                   ex.get("end_utc"), choice.get("expires"))
    expires = min(stop, clock(quote) + timedelta(minutes=15))
    status = "PASS" if state == "PASS" or choice.get("blocked") else "WATCH"
    official_market = {"over":"TOTAL", "under":"TOTAL", "spread":"SPREAD", "ml":"MONEYLINE"}.get(market)
    same = (official_market and pair.get("market") == official_market and pair.get("selection") == side)
    if same:
        hard = pair.get("minimum_price")
        bound = pair.get("line")
        if valid_price(hard):
            floor = max(hard, floor) if floor is not None else hard
        if market != "ml" and points(bound):
            strict = min if market == "over" else max
            limit = strict(bound, limit) if limit is not None else bound
        window = terms(key, game["teams"], line, limit, floor)[3]
    within = point_state(market, line, limit) in {"met", "N/A"}
    price_ok = price_state(price, floor) == "met"
    # Mirror a published decision only. Reader ranking is never a source of eligibility.
    direction = "PRICE_ONLY" if market == "ml" else ("AT_MOST" if market == "over" else "AT_LEAST")
    allowed = (same and state == "CONDITIONAL" and dec.get("review_ref") and
               data.get("verified_publication") and choice.get("reviewed") is True and
               pair.get("direction") == direction and valid_price(pair.get("minimum_price")) and
               (market == "ml" or points(pair.get("line"))) and
               ex.get("start_utc") and ex.get("end_utc") and clock(ex["start_utc"]) <= now and
               now < expires and within and price_ok and status == "WATCH" and not game.get("gap"))
    restricted = choice.get("restricted", False)
    check(type(restricted) is bool, "explicit true or false restriction required")
    restricted = restricted or bool(choice.get("blocked"))
    if allowed and not restricted:
        status = "BET IF"
        if (choice.get("conditions_met") is True and q.get("verified_book") and
                q.get("book_source") and q.get("venue_verified") is True):
            status = "BET"
    if now >= stop:
        status = "EXPIRED"
    elif now >= expires and status != "PASS":
        status = "WATCH"
    # Keep the analyst's actual pregame labels. Never backfill from rank or outcomes.
    review = {}
    for field in ("confidence", "why", "other", "change_reason"):
        if choice.get(field) is not None:
            value = choice[field]
            check(isinstance(value, str) and value.strip(), "invalid " + field)
            review[field] = value.strip()
    return dict(id=choice["id"], game_id=game["game_id"], teams=game["teams"],
                market=market, side=side, pick=pick, line=line, price=price, window=window,
                limit=limit, floor=floor, terms_met=within and price_ok, official=state,
                point_state=point_state(market, line, limit), price_state=price_state(price, floor),
                risk=game.get("gap") or choice["risk"], status=status, kickoff=game["kickoff"],
                quoted=quote, expires=expires.isoformat(), deadline=stop.isoformat(),
                book=q.get("verified_book"), book_source=q.get("book_source"),
                restricted=restricted, **review)


def held_legs(rows):
    """An unresolved football objection follows that side across books and lines."""
    def key(row):
        return row["game_id"], row["market"], row["side"]
    held = {key(r) for r in rows if r.get("restricted")}
    return {r["id"] for r in rows if key(r) in held}


def combination(p, lookup, now):
    legs = [lookup[k] for k in p["legs"]]
    check(2 <= len(legs) <= 5 and len({x["game_id"] for x in legs}) == len(legs),
          "unsupported build or repeated game")
    price, floor = p.get("price"), p.get("floor")
    check(price is None or valid_price(price), "bad combined price")
    check(floor is None or valid_price(floor), "bad parlay floor")
    end = earlier(*(x["expires"] for x in legs), p.get("expires"))
    actual = (price is not None and p.get("book") and p.get("source") and p.get("quoted") and
              p.get("price_kind") == "BOOK_OFFER" and clock(p["quoted"]) <= now and
              p.get("offer") == [[x["id"], x["line"], x["price"]] for x in legs] and
              all(x.get("book") == p["book"] for x in legs))
    if actual:
        end = min(end, clock(p["quoted"]) + timedelta(minutes=15))
    status = "WATCH"
    if any(x["status"] in ("PASS", "EXPIRED") for x in legs):
        status = "PASS"
    elif (actual and now < end and p.get("approved_review") and p.get("dependence_checked") is True
          and floor is not None and price >= floor and all(x["status"] in LIVE for x in legs)):
        status = "BET" if all(x["status"] == "BET" for x in legs) else "BET IF"
    restricted = bool(p.get("restricted") or any(x.get("restricted") for x in legs))
    if restricted and status in LIVE:
        status = "WATCH"
    if now >= end:
        status = "EXPIRED"
    return dict(id=p["id"], legs=p["legs"], price=price if actual else None,
                restricted=restricted, comparison_book=p.get("comparison_book"),
                floor=floor, price_kind="BOOK_OFFER" if actual else "UNQUOTED",
                book=p.get("book"), source=p.get("source"), expires=end.isoformat(),
                group=p.get("group", f"{len(legs)} legs"), note=p["note"], status=status)

def captured_markets(text):
    """Extract directed six-way pairs. Preserve asymmetric quotes after repricing."""
    import re
    result = {}
    for block in re.split(r"(?m)^\|[^\n]*\| Final \| Open \|", text):
        rows = []
        for line in block.splitlines():
            m = re.match(r"^\| \[([^\]]+)\]\(", line)
            if m:
                parts = [x.split(" Remove ")[0].strip() for x in line.split("|")]
                rows.append((m[1],parts[4:7]))
        if len(rows) != 2:
            continue
        pair = tuple(v[0] for v in rows)
        quotes = {}
        for prefix, (_,cells) in zip(("away","home"), rows):
            if len(cells) != 3:
                continue
            for side, cell in zip((prefix + "_spread", prefix + "_ml", "total"),cells):
                if side == "total":
                    if not cell or cell[0] not in "ou":
                        continue
                    side = "over" if cell[0] == "o" else "under"
                    cell = cell[1:]
                try:
                    terms = cell.split()
                    ml = side.endswith("_ml")
                    if len(terms) != (1 if ml else 2):
                        continue
                    value = (None if ml else float(terms[0]), int(terms[-1]))
                except ValueError:
                    continue
                quotes[side] = value
        result[pair] = quotes if pair not in result else {}
    return result


def bind_publication(data, receipt, root):
    """Replay only a successfully closed Monitor request from the same run.
    Working from independent analysis alone never sets verified_publication.
    """
    import hashlib
    def bound(ref):
        path = (root / ref["path"]).resolve()
        check(path.is_relative_to(root.resolve()), "binding outside repository")
        raw = path.read_bytes()
        digest = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
        check(digest == ref["blob"], "changed " + ref["path"])
        return raw.decode("utf8")
    pub = read(receipt)
    run = pub["run"]
    check(run.startswith("CFB_MARKET_MONITOR_") and receipt.name == run + "_PUBLICATION.json",
          "wrong receipt")
    end = read(receipt.with_name(run + "_RUN_CLOSURE.json"))
    outputs = pub["outputs"]
    check(end["role"] == "MARKET_MONITOR" and end["run"] == run and
          end["classification"] == "RUN_PASS" and end["audit"]["status"] == "success"
          and not end["gaps"] and end["outputs"] == outputs, "unverified publication")
    req = json.loads(bound(pub["request"]), object_pairs_hook=unique)
    check(req["run"] == run and req["companion"] == outputs["companion"] and
          req["review"] == outputs["review"] and req["capture_blob"] == outputs["source"]["blob"]
          and req["capture_blob"] == data["source"]["capture"], "wrong request or market")
    for k in ("review","sheet"):
        bound(outputs[k])
    companion = bound(outputs["companion"])
    capture = captured_markets(bound(outputs["source"]))
    import re
    times = re.findall(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)", companion)
    check(times and clock(data["quoted"]) == clock(times[0]), "wrong source clock")
    check(clock(pub["at"]) <= clock(data["as_of"]), "decision after card")
    decisions = {v["game_id"]:v for v in req["decision_rows"]}
    check(len(decisions) == len(req["decision_rows"]), "duplicate decision")
    for game in data["games"]:
        game["decision"] = decisions[game["game_id"]]
        verified = capture.get(tuple(game["teams"]), {})
        for q in game["screen"]:
            if q["side"] in SIDES and (q["side"] not in verified or
                    (q.get("line"),q.get("price")) != verified[q["side"]] or
                    clock(q.get("quoted", data["quoted"])) != clock(data["quoted"])):
                game["gap"] = "Reconcile directed quote, names and source time"
                break
    data["verified_publication"] = dict(run=run, request=pub["request"], at=pub["at"])
    return data


def build(data, calendar=None, receipt=None, root=Path(".")):
    import copy
    data = copy.deepcopy(data)
    data.pop("verified_publication", None)
    if receipt is not None:
        bind_publication(data, receipt, root)
    now = clock(data["as_of"])
    stop = earlier(data["deadline"], data.get("departure"))
    check(bool(data.get("source")), "missing pregame source")
    check(now <= datetime.now(CT), "future freeze")
    games = {g["game_id"]: g for g in data["games"]}
    check(len(games) == len(data["games"]), "duplicate game")
    check(not data.get("scope") in ("D","E","F","Q","SF","Final") or calendar, "missing trip scope")
    if calendar:
        expected = calendar_scope(calendar, data["scope"])
        check(data["trip"] == expected["trip"], "wrong trip")
        stop = min(stop, clock(expected["deadline"]))
        check(set(games) == {g["game_id"] for g in expected["games"]}, "trip coverage")
        for g in expected["games"]:
            saved = games[g["game_id"]]
            check(saved["teams"] == g["teams"] and clock(saved["kickoff"]) == clock(g["kickoff"]),
                  "unbound game or kickoff")
    for gid, game in games.items():
        keys = [v["side"] for v in game["screen"]]
        check(len(keys) == len(set(keys)), "duplicate market")
        check(SIDES.issubset(keys) or game.get("gap"), "incomplete six-side screen")
        check(len(game["teams"]) == 2 and all(game["teams"]) and len(set(game["teams"])) == 2,
              "unknown teams")
    picks, seen, ids = [], set(), set()
    for p in data["picks"]:
        key = p["game_id"], p["market"]
        check(key not in seen and p["id"] and p["id"] not in ids and p["risk"], "duplicate or incomplete pick")
        seen.add(key)
        ids.add(p["id"])
        game = games[p["game_id"]]
        if now >= clock(game["kickoff"]):
            continue
        picks.append(select(data, game, p, now, stop))
    held = held_legs(picks)
    for row in picks:
        if row["id"] in held:
            row["restricted"] = True
            if row["status"] in LIVE:
                row["status"] = "WATCH"
    # The analyst orders comparable tickets across markets. Availability breaks
    # ties between groups. Preserve analyst order within a group.
    order = {"BET": 0, "BET IF": 1, "WATCH": 2, "PASS": 3, "EXPIRED": 4}
    picks.sort(key=lambda r: order[r["status"]])
    used = set()
    for row in picks:
        if row["game_id"] in used:
            row.update(rank=None, role="alternate")
        else:
            used.add(row["game_id"])
            row.update(rank=len(used), role="primary" if len(used) <= 10 else "reserve")
    lookup = {s["id"]: s for s in picks}
    combos, builds = [], set()
    for p in data.get("parlays", []):
        key = tuple(sorted(p["legs"]))
        check(key not in builds and p["id"] and p["id"] not in ids, "duplicate parlay")
        builds.add(key)
        ids.add(p["id"])
        check(set(key) <= ids and set(key).issubset({s["id"] for s in data["picks"]}), "unknown leg")
        if all(k in lookup for k in key):
            combos.append(combination(p, lookup, now))
    combos.sort(key=lambda p: order[p["status"]])
    card = {k: data[k] for k in ("scope","title","subtitle","trip","notice","as_of","source") if k in data}
    card.update(schema="cfb-card-v1", parlay_layout="pairs-v1",
                deadline=stop.isoformat(), singles=picks, parlays=combos,
                screened=list(games), omitted={k:g.get("gap") or g.get("omit") or "no ranked play"
                                               for k,g in games.items() if k not in used})
    # Retain the directed observations even when no ranked pick survives.
    card["review_screen"] = [dict(game_id=k, teams=g["teams"], screen=g["screen"])
                             for k, g in games.items() if now < clock(g["kickoff"])]
    if data.get("verified_publication"):
        card["verified_publication"] = data["verified_publication"]
    if isinstance(card.get("source"), dict):
        for entry in card["source"].get("cross_block") or []:
            if isinstance(entry, dict) and held.intersection(entry.get("legs", [])):
                entry["restricted"] = True
    return card


def describe(row):
    name = row["pick"]
    if row["market"] in ("over","under"):
        name = " vs ".join(row["teams"]) + " " + name
    return name


def parlay_pairs(card, *, research=False):
    """Pick two distinct game mixes per length from already reviewed offers only.

    Card order breaks ties. Keep original ranks, prices and statuses intact.
    Never replace a missing offer by recombining legs.
    """
    from collections import Counter
    from itertools import combinations
    lookup = {s["id"]: s["game_id"] for s in card["singles"]}
    result = {n: [] for n in range(2, 6)}
    pools = {n: {} for n in result}
    held = held_legs(card["singles"])
    if research:
        eligible = {r["id"] for r in card["singles"]
                    if r["status"] in LIVE | {"WATCH"} and
                    point_state(r["market"], r["line"], r.get("limit")) != "miss" and
                    clock(card["as_of"]) < earlier(r["expires"], r["kickoff"], card["deadline"])}
    for item in card["parlays"]:
        if item.get("restricted") or held.intersection(item["legs"]):
            continue
        if research:
            if (item.get("status") != "WATCH" or
                    clock(item["expires"]) <= clock(card["as_of"])):
                continue
            if any(k not in eligible for k in item["legs"]):
                continue
        elif item.get("status") not in LIVE:
            continue
        legs = item["legs"]
        games = frozenset(lookup[k] for k in legs)
        check(len(legs) in pools and len(games) == len(legs), "invalid ticket mix")
        # Swapping a book, side or total within the same games adds no new mix.
        pools[len(legs)].setdefault(games, item)
    used, prior_mixes = Counter(), []
    for n, pool in pools.items():
        if not pool:
            continue

        def cost(pair):
            a, b = pair
            # Prefer distinct games, then avoid copying shorter tickets.
            return (len(a & b),
                    sum(s <= g for g in pair for s in prior_mixes),
                    sum(used[k] for g in pair for k in g),
                    sum(pool[g]["status"] == "BET IF" for g in pair))

        choice = min(combinations(pool, 2), key=cost) if len(pool) > 1 else tuple(pool)
        for games in choice:
            result[n].append(pool[games])
            used.update(games)
            prior_mixes.append(games)
    if any(len(pool) > 2 for pool in pools.values()):
        # Earlier choices can concentrate later, less flexible groups. Revisit
        # each pair against the full menu, retaining the first equal solution.
        chosen = {n: [frozenset(lookup[k] for k in t["legs"]) for t in group]
                  for n, group in result.items()}
        for n, pool in pools.items():
            if len(pool) <= 2:
                continue
            rest = [g for m, group in chosen.items() if m != n for g in group]

            def exposure(pair):
                a, b = pair
                counts = Counter(k for g in [*rest, a, b] for k in g)
                return (len(a & b), sum(pool[g]["status"] == "BET IF" for g in pair),
                        max(counts.values()),
                        sum(g < h or h < g for g in pair for h in rest),
                        sum(v*v for v in counts.values()))

            candidate = min(combinations(pool, 2), key=exposure)
            if exposure(candidate) < exposure(chosen[n]):
                chosen[n] = candidate
                result[n] = [pool[g] for g in candidate]
    return result


def parlay_counts(card, pairs):
    """Count actual displayed tickets. A shared matchup need not be the same bet."""
    from collections import Counter
    lookup = {s["id"]: s for s in card["singles"]}
    rows = [t for group in pairs.values() for t in group]
    picks = [lookup[k] for t in rows for k in t["legs"]]
    return (Counter((s["game_id"], describe(s)) for s in picks),
            Counter(s["game_id"] for s in picks), len(rows))


def pair_summary(card, pairs):
    """Use the PDF's ticket IDs, order, exact numbers and overlap in chat."""
    lookup = {r["id"]: r for r in card["singles"]}
    exact, games, total = parlay_counts(card, pairs)
    if not total:
        return ["**No parlay cleared.** No current eligible combined offer."]
    out, seen = [], {}
    for n, group in pairs.items():
        out.append(f"### {n} legs · {len(group)} of 2 options" +
                   (" · Higher risk" if n > 2 else ""))
        if len(group) < 2:
            out.append("No further distinct game mix cleared at this length.")
        if len(group) == 2:
            same = set.intersection(*({lookup[k]["game_id"] for k in t["legs"]} for t in group))
            out.append(f"Shared games between {n}A and {n}B — {len(same)}.")
        for letter, ticket in zip("AB", group):
            name = f"{n}{letter}"
            rows = [lookup[k] for k in ticket["legs"]]
            game_ids = {s["game_id"] for s in rows}
            expiry = min(clock(t) for t in [ticket["expires"], card["deadline"]] +
                         [s[f] for s in rows for f in ("kickoff", "expires")])
            out.append(f"**{name} · {ticket['status']}** · {ticket['book']} "
                       f"{ticket['price']:+} · Minimum {ticket['floor']:+} · "
                       f"{expiry.astimezone(CT):%b %d %H:%M} CT")
            for i, s in enumerate(rows, 1):
                label, gid = describe(s), s["game_id"]
                hits = exact[gid, label]
                note = f" · Pick {hits}/{total}" if hits > 1 else ""
                if games[gid] > hits:
                    note += f" · Game {games[gid]}/{total}"
                out.append(f"{i}. **{label}** · {s['price']:+} · {s['window']}{note}")
            for other, prior in seen.items():
                if prior < game_ids:
                    out.append(f"Shares all games with {other}.")
            seen[name] = game_ids
            out.append(ticket["note"])
    return out


def shared_selections(card):
    """Keep the five-build convention only for archived cards."""
    if card.get("parlay_layout") == "pairs-v1":
        counts, _, total = parlay_counts(card, parlay_pairs(card))
        return [f"{label} on {n} of {total}"
                for (_, label), n in counts.most_common() if n > 1]
    from collections import Counter
    preferred = card["parlays"][:5]
    lookup = {row["id"]: row for row in card["singles"]}
    counts = Counter((lookup[key]["game_id"], describe(lookup[key]))
                     for ticket in preferred for key in ticket["legs"])
    return [f"{label} on {count} of {len(preferred)}"
            for (_, label), count in counts.most_common() if count > 1]


def market_review(card):
    src = card.get("source")
    src = src if isinstance(src, dict) else {}
    rows = card.get("review_screen", src.get("screen"))
    if not isinstance(rows, list):
        yield "Six-way reference screen unavailable in this archive."
        return
    for game in rows:
        if not isinstance(game, dict) or not game.get("teams") or not game.get("game_id"):
            continue
        gid = game["game_id"]
        quotes = {q["side"]: q for q in game.get("screen", []) if isinstance(q, dict) and "side" in q}
        def show(key):
            q = quotes.get(key, {})
            line, price = q.get("line"), q.get("price")
            if not valid_price(price):
                return "unavailable"
            if key.endswith("_ml"):
                return f"{price:+}"
            if not points(line):
                return "unavailable"
            label = f"{line:+g}" if key.endswith("_spread") else f"{line:g}"
            return f"{label} ({price:+})"
        summary = [f"{team} {show(side+'_spread')} ML {show(side+'_ml')}"
                   for team, side in zip(game["teams"], ("away", "home"))]
        summary += ["Over " + show("over"), "Under " + show("under")]
        summary.extend(str(q.get("label", k)) + " " + show(k)
                       for k,q in quotes.items() if k.startswith("extra_"))
        yield " / ".join(summary)
        model = src.get("directions")
        if isinstance(model, dict) and model.get(gid):
            yield "Model only / " + str(model[gid])
        ml = src.get("ml")
        if isinstance(ml, dict) and isinstance(ml.get(gid), list):
            for data in ml[gid]:
                if (isinstance(data, list) and len(data) >= 4 and
                        points(data[2]) and points(data[3]) and valid_price(data[1])):
                    yield f"{data[0]} ML {data[1]:+} / model {data[2]:.1%}, break-even {data[3]:.1%}"


def with_exposure(card, mapping, root):
    """Post-review display only. Bind an open-leg reconciliation to both actual ledgers."""
    import re
    from decimal import Decimal
    from cfb_ticket_intake import EXEC, MONEY, blob, position, usd
    execution, money = [(root / p).read_bytes().decode("utf-8") for p in (EXEC, MONEY)]
    check(blob(execution) == mapping["execution_blob"] and blob(money) == mapping["money_blob"],
          "ledger changed, reconcile the remaining legs")
    n, opened, outside, pending, total, _, _ = position(money)
    tickets = mapping["tickets"]
    check(isinstance(tickets, dict) and len(tickets) == n, "open count mismatch")
    # Only explicit remaining selections from the reconciliation. Never parse results
    # from team names, count the printed payout, or add a parlay stake per leg.
    costs, groups = {}, {}
    for tid, legs in tickets.items():
        check(re.fullmatch(r"CFB_[A-Z]{3}\d{2}-\d{2,}", tid) and
              isinstance(legs, list) and legs, "unverified ticket or empty remaining legs")
        printed = re.findall(r"^\| " + tid + r" \| \d{4} \| [^|\n]+ \| ([^|\n]+) \| [+-]\d+ \| "
                             r"\$([0-9,]+\.\d\d) \|", execution, re.M)
        check(len(printed) == 1, "missing or ambiguous printed stake")
        text, stake = printed[0]
        costs[tid] = Decimal(stake.replace(",", ""))
        check(costs[tid] > 0, "nonpositive stake")
        for gid, selection in legs:
            check(isinstance(gid, str) and gid.strip() and isinstance(selection, str)
                  and selection.strip() and re.search(r"(?<!\w)" + re.escape(selection) +
                                                      r"(?!\w|\.\d)", text),
                  "verify the exact printed selection and game")
            group = groups.setdefault((gid, selection), set())
            check(tid not in group, "duplicate remaining leg")
            group.add(tid)

    def amount(ids):
        return sum((costs[k] for k in ids), Decimal(0))
    check(amount(costs) == opened, "open cost mismatch")
    rows = [f"Estimate only / {usd(outside)} outside bets / {usd(pending)} awaiting collection.",
            f"{n} open at {usd(opened)} / {usd(total)} estimated total including open stakes."]
    scope = set(card["screened"])
    touched, games = set(), set()
    for (gid, selection), ids in groups.items():
        if gid in scope:
            touched.update(ids)
            games.add(gid)
            rows.append(f"{selection} / {len(ids)} open / {usd(amount(ids))}")
    rows.append(f"In scope / {len(games)} games / {len(touched)} distinct tickets / {usd(amount(touched))}. "
                "Each ticket counts once in this total. Lines and markets may differ.")
    return dict(card, _exposure=(rows, games))


def menu_review(card, active, research):
    """Count only the displayed pairs in each lane. Linked examples are a separate menu."""
    lookup = {r["id"]: r["game_id"] for r in card["singles"]}
    src = card.get("source")
    linked = (src.get("cross_block") or []) if isinstance(src, dict) else []
    exposure = card.get("_exposure")
    lines = list(exposure[0]) if exposure else ["Open ticket amounts unverified. Do not assume zero."]
    for label, offers in (("Active", [t for v in active.values() for t in v]),
                          ("Research", [t for v in research.values() for t in v]),
                          ("Linked research", linked)):
        if not offers:
            continue
        mixes = []
        for item in offers:
            keys = item.get("legs") if isinstance(item, dict) else None
            if not keys or any(k not in lookup for k in keys):
                break
            mixes.append({lookup[k] for k in keys})
        if len(mixes) != len(offers):
            lines.append(label + " / incomplete game binding. Check overlap separately.")
            continue
        nested = sum(any(a < b for a in mixes) for b in mixes)
        counts = f"{label} / {nested} of {len(mixes)} contain a shorter mix."
        if exposure:
            hits = sum(bool(g & exposure[1]) for g in mixes)
            counts += f" {hits} of {len(mixes)} repeat an open game."
        lines.append(counts)
    return lines


def review_sections(card, active):
    """The text and PDF must use the same comparisons, counts and exclusions."""
    by_id = {r["id"]: r for r in card["singles"]}
    featured = parlay_pairs(card, research=True)
    held = held_legs(card["singles"])
    yield "Open tickets and overlap", menu_review(card, active, featured)
    decisions = []
    for row in card["singles"]:
        if not row.get("rank"):
            continue
        notes = [f"{label} / {row[k]}" for k, label in
                 (("why", "For"), ("other", "Against"), ("change_reason", "Change"))
                 if row.get(k)]
        if notes or row.get("confidence") or row["id"] in held:
            flag = " / restricted" if row["id"] in held else ""
            decisions.append(f"{describe(row)} / {row.get('confidence') or 'unlabeled'}{flag}")
            decisions.extend(notes)
    if decisions:
        yield "Pregame judgment", decisions
    shown = {t["id"] for group in active.values() for t in group}
    exact, games, total = parlay_counts(card, featured)
    earlier = {}
    for n, group in featured.items():
        if not group:
            continue
        rows = ["Individual terms only. No approved ticket." + (" Higher risk." if n > 2 else "")]
        for letter, ticket in zip("AB", group):
            name = f"R{n}{letter}"
            shown.add(ticket["id"])
            picks = [by_id[k] for k in ticket["legs"]]
            mix = {r["game_id"] for r in picks}
            end = min([clock(ticket["expires"]), clock(card["deadline"])] +
                                     [clock(r["expires"]) for r in picks])
            rows.append(f"{name} / {ticket.get('comparison_book') or 'Check book'} / "
                        f"{ct_time(end)} CT")
            for pos, r in enumerate(picks, 1):
                label = describe(r)
                hits = exact[r["game_id"], label]
                count = games[r["game_id"]]
                flag = f" / pick {hits}/{total}" if hits > 1 else ""
                if count > hits:
                    flag += f" / game {count}/{total}"
                # Comparison-book prices can differ from the baseline single.
                quote = None
                if ticket.get("comparison_book"):
                    quote = next((p for b,v,p,_ in book_rows(card, r)
                                  if b == ticket["comparison_book"] and v == r["line"]), None)
                price = f"{quote:+}" if quote is not None else "check price"
                if quote is not None and price_state(quote, r.get("floor")) == "miss":
                    price += " (price miss)"
                rows.append(f"{pos}. {label} / {price}{flag}")
            for other, prior in earlier.items():
                if prior < mix:
                    rows.append(f"Includes every game in {other}.")
                elif len(prior) == n:
                    rows.append(f"Shared games with {other} / {len(mix & prior)}")
            earlier[name] = mix
            rows.append(ticket["note"])
        yield f"Research / {n} legs", rows
    remaining = ["Research pairs shown separately from active and restricted tickets.",
                 " · ".join(f"{n} legs {len(group)}/2" for n, group in featured.items())]
    if any(len(group) < 2 for group in featured.values()):
        remaining.append("No further distinct eligible research mix supplied for the gaps shown.")
    for item in card["parlays"]:
        if item["id"] in shown:
            continue
        rows = [by_id[k] for k in item["legs"]]
        reason = " / restricted" if item.get("restricted") or held.intersection(item["legs"]) else ""
        remaining.append(f"{item['id']} / {item['status']}{reason} / {ct_time(clock(item['expires']))} CT")
        for i, row in enumerate(rows, 1):
            odds = f"{row['price']:+}" if valid_price(row.get("price")) else "unavailable"
            remaining.append(f"{i}. {describe(row)} ({odds}) / {row['window']} / {assessment(row)}")
        remaining.append(item["note"])
    yield "Coverage / other tickets", remaining
    src = card.get("source")
    src = src if isinstance(src, dict) else {}
    linked = []
    for i, entry in enumerate(src.get("cross_block") or [], 1):
        if not isinstance(entry, dict):
            continue
        flag = " / restricted" if entry.get("restricted") or held.intersection(entry.get("legs", [])) else ""
        linked.append(f"{entry.get('id', i)}{flag} / {entry.get('comparison_book') or entry.get('book') or 'check book'}"
                      + (f" / {ct_time(clock(entry['expires']))} CT" if entry.get('expires') else ""))
        linked.extend(str(v) for v in entry.get("numbered") or entry.get("legs", []))
        linked.append(entry.get("note", "Check scope and quote"))
    if linked:
        from collections import Counter
        # Historical linked rows may lack bound game IDs. Never count a display
        # string or a team nickname as an independent matchup.
        counts = Counter()
        for entry in src["cross_block"]:
            if isinstance(entry, dict):
                counts.update(entry.get("legs", []))
        repeats = [f"{k} {v}/{len(src['cross_block'])}" for k, v in counts.items() if v > 1]
        if repeats:
            linked.append("Repeated leg IDs / " + ", ".join(repeats))
        linked.append("Separate from the scope pairs. Verify shared games before combining menus.")
        yield "Linked / research only", linked
    notes = point_review(card)
    if notes:
        yield "Point comparisons", ["Individual screens only. Same-game alternatives cannot be combined."] + notes
    elif not isinstance(src.get("book_checks"), dict) or not any(
            list(book_rows(card, row)) for row in card["singles"]):
        yield "Point comparisons", ["No fresh named-book comparison supplied. Joint availability unknown."]
    markets = list(market_review(card))
    if markets:
        yield "Markets / reference", markets
    detail = [src[k] for k in ("conflict", "exposure_note", "recheck") if isinstance(src.get(k), str)]
    if detail:
        yield "Checks / research", detail


def decision_cutoff(card):
    return earlier(card["deadline"], *(r.get("deadline") for r in card["singles"]))


def markdown(card):
    def ct(t):
        return clock(t).astimezone(CT).strftime("%b %d %H:%M")
    out = [f"# {card['title']} · {card['subtitle']}", "",
           f"As of {ct(card['as_of'])} CT · First decision cutoff {ct_time(decision_cutoff(card))} CT or earlier expiry.",
           "",card["notice"],"", "## Singles", "",
           "Rank | Kickoff CT | Selection | Price | Window | Status | Refresh by CT | Main risk",
           "---|---|---|---|---|---|---|---"]
    lookup = {x["id"]:x for x in card["singles"]}
    for r in lookup.values():
        price = f'{r["price"]:+}' if r["price"] is not None else "unverified"
        rank = r["rank"] or "Alt"
        if r["rank"] and r["rank"] <= 3:
            rank = f"**{rank}**"
        out.append(f"{rank} | {ct(r['kickoff'])} | {describe(r)} | {price} | {r['window']} | "
                   f"{assessment(r)} / {r['status']} ({r['official']}) | {ct(r['expires'])} | {r['risk']}")
    for gid, reason in card.get("omitted", {}).items():
        out.append(f"- {gid} / {reason}")
    out += ["", "## Parlays", ""]
    remaining = card["parlays"]
    if card.get("parlay_layout") == "pairs-v1":
        pairs = parlay_pairs(card)
        out += pair_summary(card, pairs)
        for title, rows in review_sections(card, pairs):
            out += ["", "### " + title, ""] + [line + "  " for line in rows]
        remaining = []
    else:
        shared = shared_selections(card)
        if shared:
            out.append("Shared selections in the leading parlays: " + "; ".join(shared) + ".")
    for p in remaining:
        price = f'{p["price"]:+}' if p["price"] is not None else "no combined quote"
        legs = " / ".join(describe(lookup[k]) for k in p["legs"])
        out.append(f"- **{p['status']}** · {legs} · {price} · {ct(p['expires'])} CT · {p['note']}")
    if not card["parlays"] and not card.get("parlay_layout"):
        out.append("No supported combination within this scope.")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", type=Path)
    cli.add_argument("--calendar", type=Path)
    cli.add_argument("--publication", type=Path, help="Closed Monitor publication at the reviewed revision")
    cli.add_argument("--root", type=Path, default=Path("."))
    cli.add_argument("--plan", action="store_true", help="Show scope and pending participants only")
    cli.add_argument("--markdown", action="store_true")
    cli.add_argument("--exposure", type=Path, help="Private reconciled open legs for snapshot display only")
    cli.add_argument("--snapshot", action="store_true",
                     help="Render Markdown directly from frozen card JSON without rebuilding it")
    args = cli.parse_args()
    data = read(args.input)
    if args.exposure and not args.snapshot:
        cli.error("--exposure is only for rendering a frozen snapshot")
    if args.snapshot:
        if args.plan or args.calendar or args.publication or data.get("schema") != "cfb-card-v1":
            cli.error("--snapshot takes only a frozen card")
        if args.exposure:
            data = with_exposure(data, read(args.exposure), args.root)
        print(markdown(data), end="")
        raise SystemExit(0)
    if args.plan:
        result = [calendar_scope(data, k) for k in data["trips"]]
    else:
        result = build(data, read(args.calendar) if args.calendar else None, args.publication, args.root)
    print(markdown(result) if args.markdown else json.dumps(result, ensure_ascii=False, indent=2))
