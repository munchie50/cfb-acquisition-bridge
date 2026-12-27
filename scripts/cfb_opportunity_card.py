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
    within = market == "ml" or (points(limit) and points(line) and
                                (line <= limit if market == "over" else line >= limit))
    price_ok = price is not None and floor is not None and price >= floor
    # Mirror a published decision only. Reader ranking is never a source of eligibility.
    direction = "PRICE_ONLY" if market == "ml" else ("AT_MOST" if market == "over" else "AT_LEAST")
    allowed = (same and state == "CONDITIONAL" and dec.get("review_ref") and
               data.get("verified_publication") and choice.get("reviewed") is True and
               pair.get("direction") == direction and valid_price(pair.get("minimum_price")) and
               (market == "ml" or points(pair.get("line"))) and
               ex.get("start_utc") and ex.get("end_utc") and clock(ex["start_utc"]) <= now and
               now < expires and within and price_ok and status == "WATCH" and not game.get("gap"))
    if allowed:
        status = "BET IF"
        if (choice.get("conditions_met") is True and q.get("verified_book") and
                q.get("book_source") and q.get("venue_verified") is True):
            status = "BET"
    if now >= stop:
        status = "EXPIRED"
    elif now >= expires and status != "PASS":
        status = "WATCH"
    return dict(id=choice["id"], game_id=game["game_id"], teams=game["teams"],
                market=market, side=side, pick=pick, line=line, price=price, window=window,
                limit=limit, floor=floor, terms_met=within and price_ok, official=state,
                risk=game.get("gap") or choice["risk"], status=status, kickoff=game["kickoff"],
                quoted=quote, expires=expires.isoformat(), deadline=stop.isoformat(),
                book=q.get("verified_book"), book_source=q.get("book_source"))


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
    if now >= end:
        status = "EXPIRED"
    return dict(id=p["id"], legs=p["legs"], price=price if actual else None,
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
    if data.get("verified_publication"):
        card["verified_publication"] = data["verified_publication"]
    return card


def describe(row):
    name = row["pick"]
    if row["market"] in ("over","under"):
        name = " vs ".join(row["teams"]) + " " + name
    return name


def parlay_pairs(card):
    """Pick two distinct game mixes per length from already reviewed offers only.

    Card order breaks ties. Keep original ranks, prices and statuses intact.
    Never replace a missing offer by recombining legs.
    """
    from collections import Counter
    from itertools import combinations
    lookup = {s["id"]: s["game_id"] for s in card["singles"]}
    result = {n: [] for n in range(2, 6)}
    pools = {n: {} for n in result}
    for item in card["parlays"]:
        if item.get("status") not in LIVE:
            continue
        legs = item["legs"]
        games = frozenset(lookup[k] for k in legs)
        check(len(legs) in pools and len(games) == len(legs), "invalid ticket mix")
        # Swapping a book, side or total within the same games adds no new mix.
        pools[len(legs)].setdefault(games, item)
    used, earlier = Counter(), []
    for n, pool in pools.items():
        if not pool:
            continue

        def cost(pair):
            a, b = pair
            # Avoid a shared game first, then copying a shorter ticket and
            # concentrating the rest of the menu on the same few games.
            return (len(a & b),
                    sum(s <= g for g in pair for s in earlier),
                    sum(used[k] for g in pair for k in g),
                    sum(pool[g]["status"] == "BET IF" for g in pair))

        choice = min(combinations(pool, 2), key=cost) if len(pool) > 1 else tuple(pool)
        for games in choice:
            result[n].append(pool[games])
            used.update(games)
            earlier.append(games)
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


def markdown(card):
    def ct(t):
        return clock(t).astimezone(CT).strftime("%b %d %H:%M")
    out = [f"# {card['title']} · {card['subtitle']}", "",
           f"As of {ct(card['as_of'])} CT · Decide by {ct(card['deadline'])} CT or earlier expiry.",
           "",card["notice"],"", "## Singles", "",
           "Rank | Kickoff CT | Selection | Price | Window | Status | Refresh by CT | Main risk",
           "---|---|---|---|---|---|---|---"]
    lookup = {x["id"]:x for x in card["singles"]}
    for r in lookup.values():
        if r["role"] == "reserve":
            continue
        price = f'{r["price"]:+}' if r["price"] is not None else "unverified"
        rank = r["rank"] or "Alt"
        if r["rank"] and r["rank"] <= 3:
            rank = f"**{rank}**"
        out.append(f"{rank} | {ct(r['kickoff'])} | {describe(r)} | {price} | {r['window']} | "
                   f"{r['status']} ({r['official']}) | {ct(r['expires'])} | {r['risk']}")
    out += ["", "## Parlays", ""]
    remaining = card["parlays"]
    if card.get("parlay_layout") == "pairs-v1":
        pairs = parlay_pairs(card)
        out += pair_summary(card, pairs)
        shown = {t["id"] for group in pairs.values() for t in group}
        remaining = [t for t in remaining if t["id"] not in shown]
        if remaining:
            out += ["", "### Other reviews · Outside the displayed pairs", ""]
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
    args = cli.parse_args()
    data = read(args.input)
    if args.plan:
        result = [calendar_scope(data, k) for k in data["trips"]]
    else:
        result = build(data, read(args.calendar) if args.calendar else None, args.publication, args.root)
    print(markdown(result) if args.markdown else json.dumps(result, ensure_ascii=False, indent=2))
