"""Match live CBS bowl and weekly offers to frozen projections on the receipt event."""
import csv
import json
from pathlib import Path
from lxml import html
from cfb_monitor_collection import acquire, board_projection
from cfb_cbs_full_board_normalizer import cells, market, normalize
from cfb_neutral_weekly_reconciliation import board_offer

BOWL = Path("evidence/audits/CFB_BOWL_OPENING_20261207")
CALENDAR = Path("evidence/operational/CFB_2026_27_BOWL_CALENDAR.md")


def six(quote, margin, total, win):
    results = []
    for side, sign in (("away", -1), ("home", 1)):
        line, price = quote[side+"_spread"], quote[side+"_spread_price"]
        results.append(dict(side=side+"_spread", line=line, price=price,
                            point_cushion=None if line is None else round(sign*margin+line,2)))
        odds = quote[side+"_ml"]
        threshold = None if not odds else 100/(100+odds) if odds>0 else -odds/(100-odds)
        probability = win if sign == 1 else 1-win
        results.append(dict(side=side+"_ml", price=odds, model_probability=round(probability,5),
                            breakeven=None if threshold is None else round(threshold,5)))
    for direction, sign in (("over",1), ("under",-1)):
        line = quote[direction+"_total"]
        results.append(dict(side=direction, line=line, price=quote[direction+"_price"],
                            point_cushion=None if line is None else round(sign*(total-line),2)))
    return results


def stages_fixture(pair, companion):
    return all(team in companion or (team.endswith(" State") and team[:-6] in companion) for team in pair)


def bowl_offers(companion):
    archive = json.loads((BOWL/"opening_markets.json").read_text())
    with (BOWL/"challenger_b_2026_refresh_fair_predictions_v1_246.csv").open() as f:
        models = {r["game_id"]:r for r in csv.DictReader(f)}
    pages = {}
    results = {}
    for line in CALENDAR.read_text().splitlines():
        fields = [x.strip() for x in line.strip("|").split("|")]
        if len(fields)!=7 or " / " not in fields[-1] or " vs. " not in fields[3]:
            continue
        if not stages_fixture(fields[3].split(" vs. "), companion):
            continue
        cbs_id, game = fields[-1].split(" / ")
        model = models[game]
        old = archive["games"][cbs_id]
        url = next(u for u in archive["sources"] if u.endswith(f"bowls-{old['week']}/"))
        if url not in pages:
            data, stamp = acquire(url)
            pages[url] = html.fromstring(data), stamp
        root, at = pages[url]
        tables = root.xpath("//table[@data-game-id=$id and @data-game-abbrev=$abbr]",id=cbs_id,abbr=old["abbr"])
        if len(tables) != 1:
            raise ValueError("Bowl fixture identity mismatch "+cbs_id)
        capture = board_projection(html.tostring(tables[0]))
        teams = []
        for row in capture.splitlines()[1:]:
            col = cells(row)
            teams.append(dict(team=col[0],spread=market(col[3],"spread"),moneyline=market(col[4],"moneyline"),total=market(col[5],"total")))
        # The approved opening CBS row order is not necessarily the model home/away axis.
        import re
        aliases = {"Kennesaw St.":"Kennesaw State", "Fresno St.":"Fresno State", "S. Alabama":"South Alabama",
                   "Kennesaw St":"Kennesaw State", "Fresno St":"Fresno State", "N. Texas":"North Texas"}
        keyed = {}
        for row in teams:
            raw = re.match(r"\[([^]]+)\]",row["team"])[1]
            keyed[aliases.get(raw,raw)] = row
        if set(keyed) != {model["away_team"],model["home_team"]}:
            raise ValueError("Bowl team identity mismatch "+str(list(keyed))+" vs "+fields[3])
        q = {}
        for direction in ("away","home"):
            row=keyed[model[direction+"_team"]]
            q[direction+"_spread"] = row["spread"]["line"]
            q[direction+"_spread_price"] = row["spread"]["price"]
            q[direction+"_ml"] = row["moneyline"]["price"]
        for row in teams:
            t = row["total"]
            if t["side"] in ("o","u"):
                key = {"o":"over","u":"under"}[t["side"]]
                q[key+"_total"], q[key+"_price"] = t["line"], t["price"]
        for k in ("over","under"):
            q.setdefault(k+"_total",None)
            q.setdefault(k+"_price",None)
        results[game] = dict(cbs_id=cbs_id,fixture=fields[3],away=model["away_team"],home=model["home_team"],
                             url=url,recovered_by=at,capture=capture,markets=six(q,float(model["pred_margin"]),float(model["pred_total"]),float(model["pred_win"])))
    if not results:
        raise ValueError("No staged fixture matched dated companion")
    return results


def weekly_offers(profile,lineage,capture,manifest):
    context = {}
    if profile.name == 'WEEK16':
        from datetime import datetime
        at = datetime.fromisoformat(manifest['recovered_by'])
        context = {r['game_id']:r['kickoff_utc'] for r in json.loads(lineage.read_text())['rows']
                   if datetime.fromisoformat(r['kickoff_utc']) < at}
    board=normalize(capture,lineage.read_text(),manifest["recovered_by"],profile.url,
                    profile=profile.name,retained_elapsed_kickoffs=context)
    models={r["game_id"]:r for r in json.loads(lineage.read_text())["rows"]}
    result={}
    for game in board["games"]:
        row=models[game["game_id"]]
        if profile.name == 'WEEK16' and game['temporal_status'] != 'FUTURE_AT_CAPTURE':
            result[game['game_id']]={'exclusion':'KICKOFF_ELAPSED'}
            continue
        if row["status"]!="PREDICTION":
            result[game["game_id"]]={"exclusion":row["status"]}
            continue
        model=row["numeric"]
        quote=board_offer(game,manifest["recovered_by"])
        result[game["game_id"]]=dict(away=row["away_team"],home=row["home_team"],deadline=row["latest_decision_deadline_utc"],
                markets=six(quote,float(model["pred_margin"]),float(model["pred_total"]),float(model["pred_win"])))
    return result
