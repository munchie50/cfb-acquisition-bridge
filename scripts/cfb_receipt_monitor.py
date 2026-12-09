"""Screen the registered Week 15 markets using the published football sensitivities."""
import json
import os
from pathlib import Path
import subprocess
from datetime import datetime, timezone

from cfb_reviewed_monitor_publication import binding, latest_index, MARKET, DECISION
from cfb_recovery_navigation_reader import read

OPS = Path("evidence/operational")
RECEIPTS = Path("evidence/run_receipts")
SENSITIVITY = OPS / "CFB_WEEK15_DEC07_SIX_MARKET_REVIEW.md"
TRIP = OPS / "CFB_BOWL_BATCH_A_20261207_PRETRIP_CARD.md"


def decide_weekly(game, groups):
    """Return reasons that independently sustain or invalidate the prior review's objections."""
    terms = {m["side"]:m for m in game["markets"]}
    if len(terms)!=6 or any(m["price"] is None for m in terms.values()):
        raise ValueError("Missing a priced market")
    if (game["away"],game["home"]) != ("Navy","Army"):
        raise ValueError("No registered matchup sensitivity for this fixture")
    findings = [o for group in groups if set(group["teams"])=={"Navy","Army"} for o in group["observations"]]
    if not findings or not any("rush" in line.lower() or "quarterback" in line.lower() for line in findings):
        raise ValueError("No verified current football input for matchup")
    if not (terms["away_spread"]["point_cushion"] <= 0 and terms["home_spread"]["line"] < 3
            and terms["away_ml"]["model_probability"] <= terms["away_ml"]["breakeven"]
            and 36 <= terms["over"]["line"] and terms["under"]["line"] <= 50):
        raise ValueError("An offer crossed the bounds of the accepted matchup analysis; reassess it")
    if terms["home_ml"]["price"] > 114 or terms["over"]["price"] > 100:
        raise ValueError("Improved offer outside Dec 9 independently reviewed prices")
    return [
        "Navy spread: the live price lays points against the neutral Army projection.",
        "Army spread: a touchdown swing consumes the displayed cushion; the live line falls short of +3.",
        "Navy ML: the frozen win estimate is below the live break-even.",
        "Army ML: the nominal advantage remains sensitive to a single field goal reversing the projected winner.",
        "Over: nine drives each at two points per drive produce 36.",
        "Under: ten drives each at 2.5 points per drive produce 50."
    ]


def review_bowls(rows):
    if set(rows)!={"401874403","401874404","401932016"}:
        raise ValueError("Opening trip population changed")
    if any(len(game["markets"])!=6 for game in rows.values()):
        raise ValueError("Incomplete bowl screen")
    def side(gid,name):
        return next(m for m in rows[gid]["markets"] if m["side"]==name)
    buffalo=side("401874404","home_spread")
    usa=side("401932016","away_spread")
    tulsa=side("401874403","home_spread")
    vet_total=side("401874403","over")
    if any(m["line"] is None for m in (buffalo,usa,tulsa,vet_total)):
        raise ValueError("Opening trip markets unavailable")
    if usa["line"]>=7.5 or tulsa["point_cushion"]>=3 or vet_total["point_cushion"]>=3:
        raise ValueError("A staged price crosses an existing review trigger")
    if buffalo["line"]>11.5:
        raise ValueError("Material Buffalo spread improvement requires a new decision")
    return ("Buffalo's original single expired Dec 8. Its price alone cannot renew it while the QB and line-unit questions remain. "
            "South Alabama remains below the priced +7.5 review point. Tulsa spread and Veterans over each have less than one field goal of model cushion.")


def market_table(g):
    labels={"away_spread":g["away"]+" spread","home_spread":g["home"]+" spread",
            "away_ml":g["away"]+" ML","home_ml":g["home"]+" ML","over":"Over","under":"Under"}
    lines=["| Market | Line | Price | S0 comparison |","|---|---:|---:|---|"]
    for m in g["markets"]:
        edge=m.get("point_cushion")
        metric=(f"{edge:+.2f} pts" if edge is not None else
                f'{100*m["model_probability"]:.1f}% vs {100*m["breakeven"]:.1f}% break-even' if m.get("breakeven") is not None else "unavailable")
        lines.append(f'| {labels[m["side"]]} | {m.get("line") if m.get("line") is not None else "—"} | {m["price"]} | {metric} |')
    return "\n".join(lines)


def build(packet, review_input, news_checks):
    run=packet["run"]
    if packet["role"]!="MARKET_MONITOR" or set(packet["weekly_markets"])!={"401862844"}:
        raise ValueError("Unregistered Monitor review population")
    if not news_checks or any(c["needs_review"] for c in news_checks):
        raise ValueError("A football news update needs substantive reassessment")
    if any(not c["observed"] for c in news_checks):
        raise ValueError("A current team news feed could not be read")
    game=packet["weekly_markets"]["401862844"]
    if datetime.now(timezone.utc)>=datetime.fromisoformat(game["deadline"].replace("Z","+00:00")):
        raise ValueError("Week 15 review deadline elapsed")
    c=packet["collection"]
    if (str(c["run"]),str(c["attempt"]),c["head"],c["capture"])!=(str(review_input["run"]),str(review_input["attempt"]),review_input["head"],review_input["capture_blob"]):
        raise ValueError("Review input does not match startup collection")
    findings=decide_weekly(game,packet["groups"])
    bowls=review_bowls(packet["bowl_markets"])
    review=f"# Six-market review\n\n{run}. Observed {packet['as_of']}. CBS mixed-book comparison; offer update and local execution unknown.\n\n"
    review+=market_table(game)+"\n\n"+"\n".join("- "+r for r in findings)
    review+="\n\nPASS at observed terms. Watch Army +3 and QB/OL continuity, Army ML and improved possession evidence, and the total on verified pace changes. No qualified derivative or parlay. Friday Dec 11, 1 p.m. CT deadline.\n"
    companion=f"# First bowl trip\n\n{run}. {packet['as_of']}. {bowls} No active legs. Next trip review Dec 14 at 7 a.m. CT or earlier on material news.\n"
    for game_data in packet["bowl_markets"].values():
        companion+="\n## "+game_data["fixture"]+"\n\n"+market_table(game_data)+"\n"
    for group in packet["groups"]:
        note="\n- "+group["retrieved_utc"]+" "+group["url"]+" — "+" ".join(group["observations"][:2])+"\n"
        if set(group["teams"])=={"Navy","Army"}:
            review+=note
        else:
            companion+=note
    updates=" ".join(line for g in packet["groups"] for line in g["observations"]).lower()
    if "dexter williams" in updates and "expected to start" in updates:
        companion+="\nTulsa has a reported QB change to Dexter Williams. The small Tulsa spread advantage can disappear with a single stalled scoring drive. Cross-check Kennesaw QB status before assigning the opposite side an edge.\n"
    if "hubbard" in updates or "siler" in updates:
        companion+="\nReported South Alabama line departures weaken the case for sustained rushing efficiency at the current number.\n"
    if "tyre" in updates or "jackson" in updates:
        companion+="\nThe North Texas QB question changes passing volume and field position. Buffalo's moneyline and the total remain sensitive to that distinction.\n"
    row=review_input["decision_rows"][0].copy()
    if row["state"]=="CONDITIONAL":
        from cfb_conditional_recommendation_profile import load_review
        from cfb_receipt_limits import conditional_status
        signed=json.loads(load_review(row["review_ref"])[0])
        # Unidentified CBS mixed-book rows cannot renew a named-book condition.
        status=conditional_status(signed,{"game_id":signed["game_id"],"market":signed["market"],
                                  "selection":signed["selection"]},datetime.fromisoformat(packet["as_of"]))
        if status!="EXPIRED":
            raise ValueError("Existing conditional needs fresh qualified named-book review")
        row.update(state="PASS",reason="Original conditional expired at its verified cutoff; six current markets reviewed.")
        row.pop("review_ref",None)
    elif row["state"]!="PASS":
        if row["state"]!="INCONCLUSIVE":
            raise ValueError("Unrecognized starting decision")
        row.update(state="PASS",reason="No six-market opportunity survived the current pace and margin review.",
                   reconciliation_utc=None)
    return review,companion,[row]


def team_updates(packet, last_review):
    from email.utils import parsedate_to_datetime
    from lxml import etree, html
    import re
    from urllib.parse import urljoin, urlparse
    from cfb_receipt_research import fetch
    from concurrent.futures import ThreadPoolExecutor
    feeds = {"Navy":"navysports.com", "Army":"goarmywestpoint.com", "Buffalo":"ubbulls.com",
             "Tulsa":"tulsahurricane.com", "Kennesaw State":"ksuowls.com",
             "South Alabama":"usajaguars.com","Fresno State":"gobulldogs.com","North Texas":"meangreensports.com"}
    def check(item):
        team,host=item
        url="https://"+host+"/rss.aspx?path=football"
        result=dict(team=team,url=url,observed=False,needs_review=[],retrieved_utc=datetime.now(timezone.utc).isoformat())
        try:
            root=etree.fromstring(fetch(url),etree.XMLParser(resolve_entities=False,no_network=True))
            items=root.xpath("//channel/item")
            if not items:
                raise ValueError("No dated football feed entries")
            for story in items:
                when=parsedate_to_datetime(story.findtext("pubDate"))
                if when<=last_review:
                    continue
                title=story.findtext("title","")
                result["needs_review"].append({"title":title,"published":when.isoformat(),"url":story.findtext("link")})
            result["observed"]=True
        except (ValueError,TypeError,OSError,etree.XMLSyntaxError) as exc:
            result["feed_error"]=str(exc)
            # Sidearm and WMT use different feed APIs. Read the team's ordinary football archive.
            for route in ("/sports/football/archives", "/sports/football"):
                archive="https://"+host+route
                try:
                    root=html.fromstring(fetch(archive))
                    dated={}
                    for link in root.xpath("//a[@href]"):
                        url=urljoin(archive,link.get("href"))
                        if urlparse(url).hostname!=host:
                            continue
                        match=re.search(r"/news/(\d{4})/(\d{1,2})/(\d{1,2})/([^/?#]+)",url)
                        if not match:
                            continue
                        year,month,day=map(int,match.groups()[:3])
                        date=datetime(year,month,day,tzinfo=timezone.utc).date()
                        if "football" not in match[4].lower() and route!="/sports/football/archives":
                            continue
                        dated[url]=(date," ".join(link.text_content().split()) or match[4])
                    if not dated:
                        raise ValueError("No dated official stories in archive")
                    result.update(url=archive,observed=True,latest_archive_date=str(max(v[0] for v in dated.values())))
                    for url,(day,title) in dated.items():
                        if day>=last_review.date():
                            result["needs_review"].append({"title":title,"published":str(day),"url":url})
                    break
                except (ValueError,OSError,etree.ParserError) as archive_error:
                    result["archive_error"]=str(archive_error)
        relevant=re.compile(r"ruled out|questionable|doubtful|will (?:start|miss)|opt(?:s|ed)?[ -]out|injur(?:ed|y|ies)|transfer portal|starting quarterback|offensive line|play.call|pace changes|wind gust",re.I)
        result["reviewed_stories"]=[]
        pending=[]
        for story in result["needs_review"]:
            try:
                page=html.fromstring(fetch(story["url"]))
                main=page.xpath("//article|//*[@itemprop='articleBody']|//main") or [page]
                body=" ".join(main[0].text_content().split())
                if not body:
                    raise ValueError("Empty football story")
                matches=[body[max(0,m.start()-45):m.end()+85] for m in relevant.finditer(body)]
                result["reviewed_stories"].append({**story,"material_excerpts":matches[:5]})
                if matches:
                    pending.append(story)
                elif not re.search(r"tickets?|uniforms?|all.america|academic|award|fan guide|on sale",story["title"],re.I):
                    pending.append(story)
            except (ValueError,OSError,etree.ParserError) as exc:
                # The team's dated listing itself describes a uniform design or ticket release.
                # Retain the failed article read; a marketing link does not block independent football research.
                admin=re.search(r"making of .*uniform|uniform reveal|tickets? (?:now )?on sale",story["title"],re.I)
                if admin and not relevant.search(story["title"]):
                    result["reviewed_stories"].append({**story,"basis":"Official listing identifies equipment or ticket release","article_error":str(exc)})
                else:
                    pending.append({**story,"error":str(exc)})
        result["needs_review"]=pending
        return result
    with ThreadPoolExecutor(max_workers=8) as pool:
        return list(pool.map(check,feeds.items()))


def prepare(packet, review_input):
    run=packet["run"]
    branch=os.environ["GITHUB_REF_NAME"]
    start=packet["startup"]
    index=latest_index()
    import re
    pattern=re.compile(re.escape(run)+r"_PUBLICATION_REQUEST(?:_(\d+))?\.json")
    previous=[]
    for path in RECEIPTS.glob(run+"_PUBLICATION_REQUEST*.json"):
        match=pattern.fullmatch(path.name)
        if match:
            previous.append((int(match[1] or 1),path))
    previous.sort()
    delivered=RECEIPTS/(run+"_PUBLICATION.json")
    if delivered.exists():
        info=json.loads(delivered.read_text())
        request=Path(info["request"]["path"])
        if info["run"]!=run or binding(request)!=info["request"]:
            raise ValueError("Conflicting prior publication")
        return request
    suffix=""
    if previous:
        number,existing=previous[-1]
        original=json.loads(existing.read_text())
        if original["startup"]!={"path":start["path"],"blob":start["blob"]}:
            raise ValueError("Prior request has a different startup")
        if (original["capture_blob"]==review_input["capture_blob"] and original["index"]==binding(index)
                and original["market"]==binding(MARKET) and original["decision"]==binding(DECISION)):
            return existing
        suffix="_"+str(number+1)
    if binding(index)!=packet["index"]:
        raise ValueError("Selector changed during research")
    last=read(index.read_text(),packet["as_of"])["frontier"]
    when=datetime.fromisoformat(last["as_of_utc"].replace("Z","+00:00"))
    checks=team_updates(packet,when)
    print("SOURCE_FEEDS="+json.dumps(checks))
    review,companion,rows=build(packet,review_input,checks)
    if branch=="cfb-dec09-receipt-consumer":
        from cfb_receipt_changed_replay import replay
        replay(packet,review_input,checks)
    def write(path,data):
        if path.exists():
            if path.read_text()!=data:
                raise ValueError("Conflicting request or output "+str(path))
        else:
            path.write_text(data)
        return binding(path)
    evidence=write(OPS/(run+suffix+"_WORKER_RESEARCH.json"),json.dumps({**packet,"news":checks},indent=2)+"\n")
    review+="\n[Retained research]("+Path(evidence["path"]).name+").\n"
    review_ref=write(OPS/(run+suffix+"_REVIEW.md"),review)
    bowl_ref=write(OPS/(run+suffix+"_BOWL_CARD.md"),companion)
    handoffs=[]
    for candidate in OPS.glob("CFB_EVENING_AVAILABILITY_*_REVIEWED_AVAILABILITY_HANDOFF.json"):
        record=json.loads(candidate.read_text())
        done=RECEIPTS/(record["run"]+"_RUN_CLOSURE.json")
        if done.is_file():
            closure=json.loads(done.read_text())
            if (record["role"]=="EVENING_AVAILABILITY" and closure.get("outputs",{}).get("handoff")==binding(candidate)
                and datetime.fromisoformat(record["as_of"])<=datetime.fromisoformat(packet["as_of"])):
                handoffs.append((datetime.fromisoformat(record["as_of"]),candidate))
    if handoffs:
        handoff=max(handoffs)[1]
    else:
        # Resolve the last independently accepted Monitor request via the selected handoff.
        pointers=[p for p in last["pointers"] if p["purpose"].startswith("ACTIVE_WEEK15_MONITOR_HANDOFF:")]
        if len(pointers)!=1:
            raise ValueError("No unique selected predecessor")
        predecessor=Path(pointers[0]["path"]).name.removesuffix("_MONITOR_HANDOFF.md")
        prev=json.loads((RECEIPTS/(predecessor+"_PUBLICATION.json")).read_text())
        earlier=json.loads(Path(prev["request"]["path"]).read_text())
        handoff=Path(earlier["evening"]["path"])
        if binding(handoff)!=earlier["evening"]:
            raise ValueError("Evening predecessor changed")
    request=dict(run=run,startup={"path":start["path"],"blob":start["blob"]},index=packet["index"],
                 market=binding(MARKET),decision=binding(DECISION),evening=binding(handoff),review=review_ref,
                 companion=bowl_ref,capture_blob=review_input["capture_blob"],decision_rows=rows,
                 summary="Six-market reviewed PASS; no qualified single or parlay leg. See current research and bowl card.")
    path=RECEIPTS/(run+"_PUBLICATION_REQUEST"+suffix+".json")
    write(path,json.dumps(request,indent=2)+"\n")
    subprocess.run(["git","add","--",evidence["path"],review_ref["path"],bowl_ref["path"],str(path)],check=True)
    subprocess.run(["git","commit","-m","Submit receipt-triggered reviewed request "+run],check=True)
    from cfb_receipt_push import push_review
    push_review(branch,[r["path"] for r in request.values() if isinstance(r,dict) and "path" in r])
    return path
