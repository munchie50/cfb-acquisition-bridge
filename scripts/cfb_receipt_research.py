"""Read live fixture evidence on the receipt event, independently of the scheduled chat."""
from http.client import HTTPException
import hashlib
import json
import os
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

from lxml import html, etree
from cfb_monitor_collection import active_profile
from cfb_receipt_markets import bowl_offers, weekly_offers, stages_fixture
from cfb_recovery_navigation_reader import read
from cfb_reviewed_monitor_publication import binding, latest_index

OPS = Path("evidence/operational")
ROLES = ("MARKET_MONITOR", "EVENING_AVAILABILITY", "WEEKLY_QA")
HOSTS = frozenset(("navysports.com", "goarmywestpoint.com", "ubbulls.com", "ksuowls.com", "meangreensports.com", "betiq.teamrankings.com", "usajaguars.com", "gobulldogs.com", "tulsahurricane.com",
                   "linesmart.app", "dknetwork.draftkings.com", "earlydowns.com",
                   "www.cbssports.com", "www.ncaa.com", "www.actionnetwork.com",
                   "www.ourlads.com", "thirdanddata.com", "littleelm.city"))
TERMS = re.compile(r"rush|quarterback|starter|injur|opt.out|offensive line|possessions|wind|pace|yards|score|kickoff", re.I)


def now():
    return datetime.now(timezone.utc).isoformat()


class SportRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urlparse(newurl)
        if parsed.scheme != "https" or parsed.hostname not in HOSTS:
            raise ValueError("Redirect outside registered public sports hosts")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


@lru_cache(maxsize=64)
def fetch(url, evening=False):
    parsed = urlparse(url)
    allowed = HOSTS | EVENING_HOSTS if evening else HOSTS
    if parsed.scheme != "https" or parsed.hostname not in allowed:
        raise ValueError("Source outside registered public sports hosts")
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; CFB Engine research)"})
    with build_opener(SportRedirect()).open(req, timeout=12) as response:
        if urlparse(response.url).hostname not in allowed:
            raise ValueError("Unregistered final source host")
        data = response.read(4_000_001)
        if len(data) > 4_000_000:
            raise ValueError("Source exceeds retained page limit")
        return data


def inspect_source(url, teams, evening=False, monitor=False):
    scoped_source = evening or monitor
    data = fetch(url, scoped_source)
    root = html.fromstring(data)
    for node in root.xpath("//script|//style|//nav|//header|//footer"):
        node.drop_tree()
    body = " ".join(root.text_content().split())
    body = re.sub(r"\bKennesaw St\.?(?![a-z])","Kennesaw State",body)
    matches = [team for team in teams if re.search(r"\b"+re.escape(team)+r"\b", body, re.I)]
    if scoped_source:
        matches = [team for team in teams if team_mentioned(team, body)]
    if len(matches) < 2:
        raise ValueError("Fixture opponents not both identifiable on source page")
    evidence = []
    # Some school notes are a single div with br-delimited paragraphs.
    title = " ".join(root.xpath("//title/text()")).lower()
    fixture_page = all(t.lower() in title for t in teams)
    if scoped_source:
        fixture_page = all(team_mentioned(t, title) for t in teams)
    for node in root.xpath("//br"):
        node.tail = "\n" + (node.tail or "")
    for node in root.xpath("//article|//main|//*[@itemprop='articleBody']") or [root]:
        for part in re.split(r"[\r\n•]+|(?<=[.!?])\s+", node.text_content()):
            line = " ".join(part.split())
            if not 30 <= len(line) <= 950 or not (TERMS.search(line) or (scoped_source and PERSONNEL.search(line))):
                continue
            if not fixture_page and not any(re.search(r"\b"+re.escape(t)+r"\b",line,re.I) for t in matches):
                continue
            if scoped_source and not fixture_page and not any(team_mentioned(t, line) for t in teams):
                continue
            if line[:230] not in evidence:
                evidence.append(line[:230])
    priority = re.compile(r"yards per (rush|carry|game)|quarterback|yards rushing|seconds per|possessions|out for|will (miss|start)|inactive|uncertain|wind", re.I)
    evidence.sort(key=lambda line: bool(priority.search(line)), reverse=True)
    if evening:
        evidence = [line for line in evidence if PERSONNEL.search(line)]
    evidence = evidence[:8]
    if urlparse(url).hostname=="www.actionnetwork.com":
        if scoped_source:
            evidence = []  # multi-game tracker needs a matchup-specific section
        for heading in root.xpath("//h2|//h3"):
            title=" ".join(heading.text_content().split())
            if not all(team in title or team.replace(" State"," St") in title for team in teams):
                continue
            if scoped_source and not all(team_mentioned(t, title) for t in teams):
                continue
            subsection=""
            scoped=[]
            for block in heading.xpath("following::h2|following::h3|following::p|following::li"):
                if block.tag in ("h2","h3"):
                    break
                line=" ".join(block.text_content().split())
                if len(line)<65 and any(t in line for t in teams) and not block.xpath(".//a"):
                    subsection=line
                elif re.search(r"quarterback|\bQB\b|starting [A-Z]|expected to start|offensive line|missed|hasn't played",line,re.I):
                    scoped.append((subsection+" — " if subsection else "")+line[:260])
            if scoped:
                evidence=scoped[:8]
                break
    for team in (() if scoped_source else teams):
        alias=team.replace(" State"," St")
        statement=re.search(re.escape(alias)+r"(?:ate)? has no reported injuries at this time",body,re.I)
        if statement:
            evidence.insert(0,statement[0]+". Reported status only; projected bowl participation remains unverified.")
    if evening:
        evidence = [line for line in evidence if PERSONNEL.search(line)]
    if not evidence:
        raise ValueError("No team-attributed football evidence in readable source")
    return dict(url=url, retrieved_utc=now(), page_sha256=hashlib.sha256(data).hexdigest(),
                teams=matches, observations=evidence)


# Recheck reviewed links only. An old finding is never a current observation.
EVENING_HOSTS = frozenset(("sports.yahoo.com", "www.deseret.com", "www.thedailyhoosier.com",
                           "kickoffstatus.com", "www.reuters.com"))
PERSONNEL = re.compile(r"\binjur|quarterback|\bQB\b|opt[ -]?out|portal|unavailable|availability report|ruled out|"
                       r"will (?:miss|start)|inactive|suspension|eligib|starter|offensive line|"
                       r"coaching change|interim coach|questionable|doubtful|did not travel", re.I)


def evening_links(bowl, clock):
    match = re.fullmatch(r"(CFB_MARKET_MONITOR_[A-Za-z0-9_]+)_BOWL_CARD.md", bowl.name)
    if not match:
        return []
    run = match[1]
    source = OPS / (run + "_SOURCE_REVIEW.json")
    closure = Path("evidence/run_receipts") / (run + "_RUN_CLOSURE.json")
    if not source.exists() or not closure.exists():
        return []
    data, end = json.loads(source.read_text()), json.loads(closure.read_text())
    if (end.get("classification") != "RUN_PASS" or data.get("run") != run or
            end.get("run") != run or data.get("role") != "MARKET_MONITOR" or
            end["outputs"]["companion"] != binding(bowl) or
            not data.get("collection", {}).get("capture") or
            data["collection"]["capture"] != end["outputs"]["source"]["blob"]):
        raise ValueError("Monitor companion or capture mismatch")
    links = []
    source_ref = binding(source)
    for item in data.get("groups", []):
        url = item.get("url", "")
        if not isinstance(url, str) or "/gametracker/preview/" in url:
            continue
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.netloc not in HOSTS | EVENING_HOSTS:
            continue
        try:
            age = (clock - datetime.fromisoformat(item.get("at") or item["retrieved_utc"])).total_seconds()
        except (KeyError, ValueError, TypeError):
            continue
        if 0 <= age <= 86400:
            links.append((url, str(item.get("findings", "")), source_ref))
    return links


def team_mentioned(team, text):
    # A shorter school name must not inherit another program's news.
    suffix = {"Texas": r"(?!\s+(?:Tech|State|A&M))", "Iowa": r"(?!\s+State)",
              "Ohio": r"(?!\s+State)", "Oregon": r"(?!\s+State)",
              "Indiana": r"(?!\s+State)"}.get(team, "")
    prefix = {"Texas": r"(?<!North )", "Alabama": r"(?<!South )",
              "Tennessee": r"(?<!Middle )", "Virginia": r"(?<!West )"}.get(team, "")
    suffix += {"Florida": r"(?!\s+Atlantic)", "Oklahoma": r"(?!\s+State)",
               "Arizona": r"(?!\s+State)", "Virginia": r"(?!\s+Tech)",
               "Miami": r"(?!\s*\(?OH\b|\s+Ohio\b)", "Louisiana": r"(?!\s+Tech)"}.get(team, "")
    return re.search(prefix+r"\b"+re.escape(team)+suffix+r"(?!\w)", " ".join(text.split()), re.I)


def evening_work(fixtures, bowl, clock, gaps):
    try:
        links = evening_links(bowl, clock)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        links = []
        gaps.append(dict(scope="Monitor research links", observed_at=now(), error=str(exc)))
    for row in fixtures:
        kickoff = datetime.fromisoformat(row["operational_kickoff_utc"])
        if kickoff <= clock:
            continue
        pair = (row["away_team"], row["home_team"])
        code = row.get("cbs_abbrev") or row.get("source_abbr") or ""
        if re.fullmatch(r"NCAAF_\d{8}_[A-Z0-9]+@[A-Z0-9]+", code):
            yield ("https://www.cbssports.com/college-football/gametracker/preview/"
                   + code.replace("@", "%40") + "/", pair, None)
        seen = set()
        for url, note, ref in reversed(links):
            if url in seen or len(seen) >= 4:
                continue
            hint = (url + " " + note).replace("-", " ")
            if any(team_mentioned(team, hint) for team in pair):
                seen.add(url)
                yield url, pair, ref


def collect(receipt, capture):
    info = json.loads(receipt.read_text())
    run, role = info["run"], info["role"]
    if role not in ROLES or not re.fullmatch(r"CFB_"+role+r"_[A-Za-z0-9_]+", run):
        raise ValueError("Unrecognized receipt identity")
    if receipt != Path("evidence/run_receipts")/(run+"_RUN_STARTED.json"):
        raise ValueError("Receipt filename and identity differ")
    head = os.environ["GITHUB_SHA"]
    clock = datetime.now(timezone.utc)
    index = latest_index()
    nav = read(index.read_text(), clock.isoformat())["frontier"]["pointers"]
    profile = active_profile(clock)
    def pointer(kind):
        items = [p for p in nav if p["purpose"].split(":")[0] == kind]
        if len(items) != 1 or binding(Path(items[0]["path"]))["blob"] != items[0]["blob"]:
            raise ValueError("Unverified selector "+kind)
        return Path(items[0]["path"])
    opening = profile.name == 'WEEK16' and not any(p['purpose'].startswith('ACTIVE_WEEK16_LINEAGE:') for p in nav)
    if opening:
        lineage = profile.lineage
        if binding(lineage)['blob'] != profile.lineage_blob:
            raise ValueError('Unverified opening census')
    else:
        lineage = pointer("ACTIVE_"+profile.name+"_LINEAGE")
    sheet = pointer("CURRENT_HOT_SHEET")
    review = pointer("CURRENT_BOWL_COMPANION" if opening else "CURRENT_"+profile.name+"_SCREEN")
    bowl = pointer("CURRENT_BOWL_COMPANION")
    fixtures = json.loads(lineage.read_text())["rows"]
    teams = sorted({r[k] for r in fixtures for k in ("away_team", "home_team")})
    groups, gaps = [], []
    def urls_of(path):
        return list(dict.fromkeys(re.findall(r"https://[^\s)>]+", path.read_text())))
    evening = role == "EVENING_AVAILABILITY" and profile.name == "WEEK16"
    monitor = role == "MARKET_MONITOR" and profile.name == "WEEK16"
    origins = {}
    def inspect(args):
        url, pair = args
        try:
            finding = inspect_source(url, pair, evening, monitor)
            if args in origins:
                finding["research_source"] = origins[args]
            return True, finding
        except (ValueError, OSError, HTTPException, etree.ParserError, etree.XMLSyntaxError) as exc:
            return False, dict(url=url, teams=pair, observed_at=now(), error=str(exc))
    work = []
    for fixture in fixtures:
        if profile.name == "WEEK16" and datetime.fromisoformat(fixture["operational_kickoff_utc"]) <= clock:
            continue
        pair = [fixture["away_team"], fixture["home_team"]]
        urls=urls_of(review)
        if fixture["game_id"]=="401862844":
            urls.extend(urls_of(OPS/"CFB_WEEK15_DEC07_SIX_MARKET_REVIEW.md"))
            urls.append("https://goarmywestpoint.com/game-center/20144")
        for url in dict.fromkeys(urls):
            if urlparse(url).hostname in HOSTS:
                work.append((url, pair))
    calendar = OPS/"CFB_2026_27_BOWL_CALENDAR.md"
    imminent = set()
    if calendar.exists():
        # A short companion can omit team names. Recover imminent scheduled pairs by ID.
        imminent = {r['game_id'] for r in fixtures if profile.name == 'WEEK16'
                    and 0 < (datetime.fromisoformat(r['operational_kickoff_utc']) - clock).total_seconds() <= 72*3600}
        entries = []
        for line in calendar.read_text().splitlines():
            fields = [f.strip() for f in line.strip("|").split("|")]
            if len(fields) == 7 and len(fields[0]) == 1 and " vs. " in fields[3]:
                pair = fields[3].split(" vs. ")
                # Only games named by the live selected bowl companion.
                if fields[-1].split(" / ")[-1] in imminent or stages_fixture(pair, bowl.read_text()):
                    entries.append(pair)
        for pair in entries:
            bowl_urls = urls_of(bowl)
            bowl_urls.append("https://www.actionnetwork.com/ncaaf/2026-college-football-bowl-news-tracker-opt-outs-transfer-portal-injuries-coaching-changes-updates")
            for team, official in (
                ("Buffalo","https://ubbulls.com/game-center/8599"),
                ("North Texas","https://littleelm.city/article/little-elm-daily-sports-column-2026-12-07"),
                ("Kennesaw State","https://ksuowls.com/news/2026/12/6/football-owls-accept-invitational-to-is4s-salute-to-veterans-bowl.aspx"),
                ("Kennesaw State","https://betiq.teamrankings.com/college-football/matchups/2026-salute-to-veterans-bowl-kennesaw-state-tulsa/injury-report/"),
                ("Tulsa","https://tulsahurricane.com/news/2026/12/7/football-watch-tre-lamb-previews-tulsas-is4s-salute-to-veterans-bowl-matchup"),
                ("South Alabama","https://usajaguars.com/news/2026/12/6/football-south-alabama-accept-invite-to-transperfect-san-juan-bowl-in-puerto-rico.aspx"),
                ("Fresno State","https://gobulldogs.com/game-center/19486")):
                if team in pair:
                    bowl_urls.append(official)
            for url in dict.fromkeys(bowl_urls):
                if urlparse(url).hostname in HOSTS:
                    work.append((url,pair))
    if evening or monitor:
        active = {frozenset((r["away_team"], r["home_team"])) for r in fixtures
                  if datetime.fromisoformat(r["operational_kickoff_utc"]) > clock}
        work = [(url, pair) for url, pair in work if frozenset(pair) in active]
        for url, pair, origin in evening_work(fixtures, bowl, clock, gaps):
            work.append((url, pair))
            if origin:
                origins[url, pair] = origin
    # One lookup per URL/pair. The existing fetch cache shares pages across pairs.
    work = list(dict.fromkeys((url,tuple(pair)) for url,pair in work))
    with ThreadPoolExecutor(max_workers=6) as pool:
        for good, result in pool.map(inspect, work):
            (groups if good else gaps).append(result)
    packet = dict(run=run, role=role, as_of=now(), startup={**binding(receipt),"commit":head},
                  index=binding(index), sheet=binding(sheet), companion=binding(bowl),
                  fixtures=[dict(game_id=r["game_id"],teams=[r["away_team"],r["home_team"]]) for r in fixtures],
                  groups=groups,gaps=gaps)
    if capture:
        m = json.loads((capture/"manifest.json").read_text())
        if (m["producer_head"],int(m["run_id"]),int(m["run_attempt"])) != (
                head,int(os.environ["GITHUB_RUN_ID"]),int(os.environ["GITHUB_RUN_ATTEMPT"])):
            raise ValueError("Qualified capture does not belong to this Actions attempt")
        packet["collection"] = dict(run=m["run_id"],attempt=m["run_attempt"],head=head,
                                    recovered_by=m["recovered_by"],capture=binding(capture/"capture.md")["blob"])
        packet["weekly_markets"] = weekly_offers(profile,lineage,(capture/"capture.md").read_text(),m)
    try:
        if profile.name == "WEEK16":
            if not capture:
                raise ValueError('No verified postseason collection')
            packet['bowl_markets'] = {
                r['game_id']: dict(packet['weekly_markets'][r['game_id']], cbs_id=r['live_cbs_id'],
                    recovered_by=m['recovered_by'], url=json.loads(lineage.read_text())['urls'][r['source_week']-16])
                for r in fixtures if (r['game_id'] in imminent or stages_fixture([r['away_team'],r['home_team']],bowl.read_text()))
                and datetime.fromisoformat(r['operational_kickoff_utc']) > clock}
        else:
            packet["bowl_markets"] = bowl_offers(bowl.read_text())
    except (ValueError,KeyError,OSError,IndexError) as exc:
        gaps.append(dict(scope="staged bowl markets", observed_at=now(), error=str(exc)))
    return packet


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--capture", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    packet = collect(args.receipt, args.capture)
    args.output.write_text(json.dumps(packet, indent=2)+"\n")
    print(json.dumps({k:packet[k] for k in ("run","as_of","groups","gaps","weekly_markets","bowl_markets") if k in packet}))
