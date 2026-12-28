"""Run with Python 3.11 from the audited tree root. Reads local files only."""
from pathlib import Path
from collections import Counter
from datetime import datetime
from statistics import fmean
import json,re
E=Path("evidence")
A=E/"audits"
O=E/"operational"
def load(path):return json.loads(path.read_text())
def dt(s):return datetime.fromisoformat(s.replace("Z","+00:00"))
def score(gid,pred,a,h):
    m,t,p=map(float,pred)
    assert h!=a and 0<p<1
    return dict(gid=gid,m=h-a-m,t=h+a-t,p=p,y=int(h>a),b=(p-int(h>a))**2,
        win_m=int((m>0)==(h>a)),win_p=int((p>=.5)==(h>a)))
def nums(x,prefix=""):return [x[prefix+"pred_"+k] for k in ("margin","total","win")]
def metrics(label,rows):
    assert len({r["gid"] for r in rows})==len(rows)
    print(label,len(rows),"margin sign / p class",sum(x["win_m"] for x in rows),sum(x["win_p"] for x in rows),
          "different",sum(x["win_m"]!=x["win_p"] for x in rows),
          "mMAE mBias tMAE tBias Brier",
          *[round(fmean(fn(x[k]) for x in rows),6) for k,fn in [("m",abs),("m",float),("t",abs),("t",float),("b",float)]])
def cells(rows):
    for i in range(4):
        s=[x for x in rows if i/4<=x["p"]<(i+1)/4]
        n=len(s)
        p=sum(x["y"] for x in s)/n
        z=1.96
        c=(p+z*z/(2*n))/(1+z*z/n)
        d=z*((p*(1-p)+z*z/(4*n))/n)**.5/(1+z*z/n)
        print(i,n,sum(x["y"] for x in s),round(fmean(x["p"] for x in s),4),round(p,4),"Wilson",round(c-d,4),round(c+d,4))
def table(path,first):
    for line in path.read_text().splitlines():
        if re.match(first,line):
            yield [s.strip() for s in line.strip("|").split("|")]
def final(s):return [int(v) for v in re.match(r"(\d+)–(\d+)",s).groups()]
source=load(A/"CFB_COMPLETED_WEEKS4_8_BASELINE_20261025.json")
regular={}
for w in range(4,9):
    regular[w]=[score(x["game_id"],nums(x["original_numeric_strings"]),x["final_away"],x["final_home"]) for x in source["rows"] if x["week"]==w]
    metrics(w,regular[w])
s2=load(A/"CFB_S2_WEEK8_OUTCOME_COMPARISON_20261025.json")["rows"]
for prefix in ("s0_",""):
    metrics("week8 paired "+("S0" if prefix else "S2"),[score(x["game_id"],nums(x,prefix),x["final_away"],x["final_home"]) for x in s2])
w10=load(A/"CFB_WEEK10_ORIGINAL_REFRESH_PAIRED_QA_20261108T165731Z.json")
for key in ("margin_abs","total_abs","brier"):
    delta=[float(x["accepted_refresh"][key])-float(x["original"][key]) for x in w10["rows"] if x["original"] and key in x["original"]]
    print("week10 paired refresh minus original",key,len(delta),round(fmean(delta),6),sum(x<0 for x in delta))
w13=list(table(O/"CFB_WEEK13_OFFICIAL_OUTCOME_QA_20261129_R1.md",r"\| NCAAF_"))
assert len(w13)==69
regular[13]=[score(x[2],x[7:10],*final(x[5])) for x in w13 if x[6]=="ARCHIVE_PREDICTION"]
metrics(13,regular[13])
w14=load(A/"CFB_WEEK14_APPROVED_PROSPECTIVE_BINDINGS_20261129.json")["rows"]
time14=load(O/"CFB_HEALTH_WEEKLY_QA_20261207_DECISION_TIMELINESS.json")["week14"]["games"]
pub=O/"CFB_WEEK14_HOT_SHEET_2026-12-01_1709CT.md"
all14={x[0]:x for x in table(O/"CFB_WEEK14_OFFICIAL_OUTCOME_QA_20261207_R1.md",r"\| (?:40|CBS-)")}
checks={x["game_id"]:x for x in time14}
assert len(w14)==len(all14)==len(checks)==10
models14=[]
for r in w14:
    gid=r["game_id"]
    x=all14[gid]
    assert x[1]==r["cbs_id"] and x[2]==r["away_team"]+" @ "+r["home_team"]
    if r["status"]!="PREDICTION":
        assert checks[gid]["status"]=="EXCLUDED"
        continue
    assert nums(r["numeric"])==x[5].split(" / ")
    assert dt(checks[gid]["deadline"])==dt(r["latest_decision_deadline_utc"])==dt(x[6].split()[0])
    assert checks[gid]["status"]=="missed"
    assert checks[gid]["first_missing_step"].split("Last verified open item: ")[-1] in pub.read_text()
    models14.append(score(gid,nums(r["numeric"]),*final(x[3])))
metrics("Week 14 prospective",models14)
print(Counter(x.get("deadline","excluded") for x in time14))
scope=load(A/"CFB_WEEK16_POSTSEASON_BINDINGS_20261214.json")["rows"]
wt=load(O/"CFB_WEEKLY_QA_20261227_0900CT_WORKER_TIMELINESS.json")["current"]
ww=load(O/"CFB_WEEKLY_QA_20261227_0900CT_WORKER_WEEKLY_FINDINGS.json")
fix=ww["report"]["fixtures"]
assert len(scope)==len(fix)==len(wt["games"])==40 and {x["game_id"] for x in scope}==set(fix)=={x["game_id"] for x in wt["games"]}
eligible=[r for r in scope if dt(r["operational_kickoff_utc"])<=dt(ww["as_of"])]
print("elapsed/unique CBS IDs/source weeks",len(eligible),len(set(x["cbs_id"] for x in eligible)),Counter(x["source_week"] for x in eligible))
print("unverified", [r["game_id"] for r in eligible if type(fix[r["game_id"]])!=dict])
print("delivery",Counter((x["status"],x.get("delivery",{}).get("decision"),x.get("delivery",{}).get("mode")) for x in wt["games"]))
bowl=[]
for r in eligible:
    gid=r["game_id"]
    x=fix[gid]
    if type(x)!=dict:continue
    assert x["teams"]==[r["away_team"],r["home_team"]] and x["cbs_id"]==r["cbs_id"]
    z=score(gid,nums(r["numeric"]),*x["final_away_home"])
    q=x["prospective_s0"]
    assert round(-z["m"],5)==q["margin_error"] and round(-z["t"],5)==q["total_error"] and round(z["b"],6)==q["brier"]
    bowl.append(z)
metrics("Dec 27 provisional, all",bowl)
metrics("Dec 20 subset",bowl[:9])
metrics("later increment",bowl[9:])
for stamp in ("20261221","20261224T150451Z","20261225T033113Z","20261226T145026Z"):
    path=O/"bowls_2026"/("CARD_D_"+stamp+".json")
    if not path.exists():
        print("missing",path)
        continue
    card=load(path)
    wins={}
    for leg in card["singles"]:
        x=fix[leg["game_id"]]
        assert x["teams"]==leg["teams"]
        a,h=x["final_away_home"]
        line=leg["line"] or 0
        edge={"away":a-h+line,"home":h-a+line,"over":a+h-line,"under":line-a-h}[leg["side"]]
        assert edge and leg["id"] not in wins
        wins[leg["id"]]=int(edge>0)
    pairs=card["parlays"]
    count=Counter(l for pair in pairs for l in pair["legs"])
    primary=[s for s in card["singles"] if s["rank"]]
    print(stamp, "primary",sum(wins[s["id"]] for s in primary),len(primary),"all singles",sum(wins.values()),len(wins),
          "parlays",sum(all(wins[l] for l in pair["legs"]) for pair in pairs),len(pairs),"leg counts",count)
# Exercise only local, read-only grade and selection routines. No calls to production.
import sys
sys.dont_write_bytecode=True
sys.path[:0]=["scripts","qa"]
from cfb_weekly_card_qa import replay
from cfb_opportunity_card import parlay_pairs, parlay_counts
passed=Counter()
for path in sorted((O/"bowls_2026").glob("*.json")):
    card=load(path)
    if not isinstance(card,dict) or card.get("schema")!="cfb-card-v1":continue
    try:
        replay(card,{},dt("2026-12-28T18:51:00Z"))
        passed["pass"]+=1
    except ValueError as exc:
        passed["reject"]+=1
        print(path.name,exc)
        seen={}
        for s in card["singles"]:
            sel=s["game_id"],s["market"],s["side"],s["line"]
            if sel in seen:
                print(sel,seen[sel]["id"],s["id"],seen[sel].get("comparison_book"),s.get("comparison_book"),s.get("alternate_of"))
            else:
                seen[sel]=s
    if "20261228T173555Z" in path.name:
        pairs=parlay_pairs(card,research=True)
        picks,games,nt=parlay_counts(card,pairs)
        mix=[[{s["game_id"] for s in card["singles"] if s["id"] in ticket["legs"]} for ticket in group] for group in pairs.values()]
        print(path.name,nt,"research overlap within pairs",[len(set.intersection(*p)) if len(p)==2 else None for p in mix],
            "game appearances",sorted(games.values()),"strict subsets",sum(a<b for pair in mix for a in pair for grp in mix for b in grp))
print("Stored card compatibility with empty outcomes",passed)
obs={}
for day in (12,13,19,20,26,27):
    w=load(O/f"CFB_WEEKLY_QA_202612{day}_0900CT_WORKER_WEEKLY_FINDINGS.json")
    assert w["report"]["previous_learning"]["path"].endswith("2026-12-07_WEEK14_R1.md")
    if day<19:continue
    scored={gid:z for gid,z in w["report"]["fixtures"].items() if isinstance(z,dict) and z.get("prospective_s0")}
    print("Dec",day,"scored",len(scored),"repeat",len(obs.keys()&scored.keys()))
    for gid,row in scored.items():
        if gid in obs:
            for key in ("teams","final_away_home","ncaa_game","cbs_id","prospective_s0"):
                assert obs[gid][key]==row[key],(key,gid)
    obs.update(scored)
print("unique",len(obs))
week15=load(O/"CFB_WEEK15_OFFICIAL_OUTCOME_QA_20261214_MANUAL.json")
metrics("Week 15 provisional",[score(week15["game_id"],nums(week15["lineage"]["numeric"]),week15["final"]["away"],week15["final"]["home"])])
w911=load(A/"CFB_WEEKS9_11_FROZEN_WINNER_CALIBRATION_20261115.json")["z"]
for w,path in [(9,E/"scheduler_qa"/"CFB_WEEK9_ORIGINAL_ANCESTRY_RECOVERY_20261025.json"),(10,E/"scheduler_qa"/"CFB_WEEK10_ORIGINAL_ANCESTRY_RECOVERY_20261104.json"),(11,A/"CFB_WEEK11_ORIGINAL_ANCESTRY_RECOVERY_20261109.json")]:
    j=load(path)
    scanned={x["id"]:x for x in w911 if x["week"]==w}
    assert j["original_zip_sha256"]==source["original_archive_sha256"]
    assert len(scanned)==len(j["rows"]) and {x["game_id"] for x in j["rows"]}==set(scanned)
    regular[w]=[]
    for r in j["rows"]:
        f=scanned[r["game_id"]]
        if r["first_frozen_status"]!="PREDICTION":
            assert f["p"] is None and f["m"] is None
            continue
        q=r["original_numeric_strings"]
        assert float(q["pred_win"])==f["p"] and float(q["pred_margin"])==f["m"]
        z=score(f["id"],nums(q),*f["final"])
        assert z["y"]==f["y"] and z["win_m"]==f["marginCorrect"]
        regular[w].append(z)
    metrics(w,regular[w])
earlier=[s for w in range(4,12) for s in regular[w]]
metrics("W4–11",earlier)
cells(earlier)
pooled=earlier+regular[13]
metrics("W4–11+13",pooled)
cells(pooled)
print("sensitivity to week exclusion")
for w,rows in sorted(regular.items()):
    others=[s for s in pooled if s not in rows]
    print("Excluding",w,[(len(v),round(fmean(s["p"]-s["y"] for s in v),4)) for v in [[s for s in others if s["p"]<.25],[s for s in others if s["p"]>=.75]]])
w12=load(A/"CFB_WEEK12_FIRST_FROZEN_SCORE_CANDIDATE_20261122_QA_ONLY.json")["rows"]
metrics("W12 candidate separately",[score(x["game_id"],[x["pred_home_margin"],x["pred_total"],x["pred_home_win_probability"]],x["away_points"],x["home_points"]) for x in w12 if x["original_status"]=="PREDICTION"])
slots=[r for r in table(O/"CFB_DEC07_OPERATING_DISPOSITION_AND_SLOT_RECONCILIATION.md",r"\| CFB Market Monitor Rebuilt") if "2026-12-02"<=r[1][:10]<="2026-12-05"]
assert len(slots)==8 and sum(r[3]=="completed" for r in slots)==8 and sum(r[4]=="Unrecovered" for r in slots)==2
starts=sorted((E/"run_receipts").glob("CFB_MARKET_MONITOR_2026120[2-5]*_RUN_STARTED.md"))
assert len(starts)==6 and all("RUN_STARTED" in r.read_text() for r in starts)
assert not any((E/"run_receipts").glob("CFB_MARKET_MONITOR_2026120[2-5]*_RUN_CLOSURE.*"))
assert len(pooled)==462
assert len(regular[13])==54 and len(earlier)==408
assert len(models14)==8 and len(obs)==24
assert passed=={"pass":39,"reject":3}
print("Observed baseline reproduced, including three structural rejections.")
