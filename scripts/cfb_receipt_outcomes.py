"""Reconcile provider-designated finals by fixture identity, independent of display order."""
import re
from datetime import datetime, timezone
from lxml import html
from cfb_receipt_research import fetch


def nteam(value):
    name = value.lower().replace(".", "").strip()
    # Exact scoreboard spellings. Keep Miami (Ohio) separate from Miami (Florida).
    aliases = {"n texas":"north texas", "s alabama":"south alabama",
               "n dakota st":"north dakota state", "army west point":"army",
               "ga southern":"georgia southern", "fla atlantic":"florida atlantic",
               "fau":"florida atlantic", "miami (fl)":"miami", "miami (fla)":"miami",
               "miami-oh":"miami (oh)", "middle tenn":"middle tennessee",
               "western mich":"western michigan", "w michigan":"western michigan",
               "central mich":"central michigan", "c michigan":"central michigan",
               "southern california":"usc"}
    return aliases.get(name, name[:-3]+" state" if name.endswith(" st") else name)


def pair_score(raw, teams):
    scores={}
    for name,score in raw:
        if not re.fullmatch(r"\d{1,3}",score.strip()):
            raise ValueError("Final score unavailable")
        norm=nteam(name)
        if norm in scores:
            raise ValueError("Duplicate team in official result")
        scores[norm]=int(score)
    if set(scores)!={nteam(t) for t in teams}:
        raise ValueError("Directed teams do not match official score")
    return [scores[nteam(t)] for t in teams]


from functools import lru_cache


@lru_cache(maxsize=4)
def ncaa_games(ncaa):
    doc=html.fromstring(fetch(ncaa))
    games=doc.xpath("//a[contains(@class,'gamePod-link')]")
    if not games:
        import shutil
        import subprocess
        browser=shutil.which("google-chrome") or shutil.which("chromium")
        if browser:
            try:
                rendered=subprocess.run([browser,"--headless","--disable-gpu","--no-sandbox","--virtual-time-budget=16000","--dump-dom",ncaa],capture_output=True,timeout=50,check=True)
            except (subprocess.SubprocessError,OSError) as exc:
                raise ValueError("Official NCAA scoreboard rendering failed: "+str(exc)) from exc
            doc=html.fromstring(rendered.stdout)
            games=doc.xpath("//a[contains(@class,'gamePod-link')]")
    return games


def reconcile(row, week):
    teams=[row["away_team"],row["home_team"]]
    season=row["operational_kickoff_utc"][:4]
    cbs=f"https://www.cbssports.com/college-football/scoreboard/FBS/{season}/regular/{week}/"
    ncaa=f"https://www.ncaa.com/scoreboard/football/fbs/{season}/{week}/all-conf"
    ids = {row["cbs_id"]}
    labels = {row["cbs_abbrev"]}
    if str(week) == "16" and row.get("source_week") in (16,17,18,19) and row.get("live_cbs_id"):
        # Bowl season spans two calendar years. Use retained identities only.
        season = row["snapshot_cutoff_utc"][:4]
        cbs=f"https://www.cbssports.com/college-football/scoreboard/FBS/{season}/postseason/bowls/"
        ncaa=f"https://www.ncaa.com/scoreboard/football/fbs/{season}/{row['source_week']}/all-conf"
        ids.add(row["live_cbs_id"])
        labels.add(row["source_abbr"])
        labels.add(row["cbs_abbrev"].rsplit("_",1)[0]+"_"+"@".join(row["team_codes"]))
        if row["game_id"]=="401874403":
            labels.add("NCAAF_20261215_KENNST@TULSA")
        if row["game_id"]=="401874404":
            labels.add("NCAAF_20261215_BUFF@NORTX")
    doc=html.fromstring(fetch(cbs))
    card=[node for key in ids for node in doc.xpath("//*[@id=$gid]",gid="game-"+key)]
    if len(card)!=1 or card[0].get("data-abbrev") not in labels:
        raise ValueError("CBS exact event identity unavailable")
    state=" ".join(card[0].xpath(".//*[contains(@class,'game-status')]//text()")).lower()
    if "final" not in state:
        raise ValueError("CBS has not marked this event final")
    crows=card[0].xpath(".//tr[td[@class='total']]")
    cbsscore=pair_score([(r.xpath("string(.//a[@class='team-name-link'])"),r.xpath("string(td[@class='total'])")) for r in crows],teams)
    games=ncaa_games(ncaa)
    matches=[]
    for game in games:
        rr=game.xpath(".//li")
        names=[r.xpath("string(.//span[@class='gamePod-game-team-name'])") for r in rr]
        if {nteam(t) for t in names}!={nteam(t) for t in teams}:
            continue
        if "final" not in game.xpath("string(.//*[contains(@class,'gamePod-status')])").lower():
            raise ValueError("NCAA has not marked this event final")
        values=[r.xpath("string(.//span[@class='gamePod-game-team-score'])") for r in rr]
        matches.append((game.get("href"),pair_score(zip(names,values),teams)))
    if len(matches)!=1 or matches[0][1]!=cbsscore:
        raise ValueError("Unique NCAA/CBS final agreement unavailable")
    away,home=cbsscore
    result=dict(game_id=row["game_id"],cbs_id=row["cbs_id"],cbs_url=cbs,ncaa_scoreboard=ncaa,
                ncaa_game=matches[0][0],teams=teams,final_away_home=cbsscore,retrieved_utc=datetime.now(timezone.utc).isoformat())
    if card[0].get("id")[5:] != row["cbs_id"]:
        result["observed_cbs_id"]=card[0].get("id")[5:]
    if row.get("status")=="PREDICTION":
        model=row["numeric"]
        from cfb_weekly_learning_diagnostics import forecast_errors
        margin,_,total,_=forecast_errors(float(model["pred_margin"]),float(model["pred_total"]),away,home)
        result["prospective_s0"]=dict(margin_error=round(margin,5),
                                      total_error=round(total,5),
                                      brier=round((int(home>away)-float(model["pred_win"]))**2,6))
    return result
