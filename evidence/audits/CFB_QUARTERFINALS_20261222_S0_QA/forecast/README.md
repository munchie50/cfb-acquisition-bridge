# Quarterfinal forecasts frozen December 22

Four verified, neutral-site quarterfinal matchups received new prospective S0 forecasts at **2026-12-22 16:38:15 UTC** (10:38:15 a.m. CT). Margin is the listed home team's points minus its opponent's. Win probability is for the listed home team to win outright. Each team had 12–14 qualified prior games. The eight chronology rows exclude the target itself. The independent acceptance script reproduced all four forecasts within its absolute tolerance of 1e-12 and checked the manifest-listed output hashes.

## Reproduce the frozen version

Run the following from a checkout of `munchie50/cfb-acquisition-bridge` with Python 3.12, Git, curl, unzip and an authenticated GitHub CLI with Actions artifact read access. The original run used Python 3.12.16. The Python packages below match it. Supply previously retained source bytes if a GitHub artifact or release asset has expired. The SHA-256 checks identify the required versions.

```bash
set -eu
repo_dir=$(git rev-parse --show-toplevel)
code_rev=cac1df8190ecf36a0190b8465b5bdfbe4e7cb31c
replay_dir=$(mktemp -d)
cd "$replay_dir"
mkdir raw fit output acceptance
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install pandas==2.2.3 numpy==2.3.5 pyarrow==27.0.0 pyreadr==0.5.9 narwhals==2.31.0
producer=phase4_challenger_b_2026_refresh_predict_v1_246.py
auditor=cfb_qa_weekly_refresh_acceptance.py
git -C "$repo_dir" show "$code_rev:scripts/$producer" > "$producer"
git -C "$repo_dir" show "$code_rev:scripts/$auditor" > "$auditor"
git -C "$repo_dir" show "$code_rev:evidence/operational/bowls_2026/CARD_SCOPES_20261221.json" > scopes.json

curl -fLsS --retry 2 https://raw.githubusercontent.com/sportsdataverse/cfbfastR-cfb-data/9d028e7a08da8c98ef1a31ddf25a41590021e2a1/cfb/cfb_schedules/parquet/cfb_schedules_2026.parquet -o raw/cfb_schedules_2026.parquet
gh api -H 'Accept: application/octet-stream' /repos/sportsdataverse/sportsdataverse-data/releases/assets/921466339 > raw/pbp_2026.rds
gh api /repos/munchie50/cfb-acquisition-bridge/actions/artifacts/10895838069/zip > fit.zip
sha256sum -c <<'HASHES'
45c1cba5046e542d1b10c33bc461f305a51f571539d4f7bd5090265bd91ce301  raw/cfb_schedules_2026.parquet
baae2f5c08d3dc27e7af8e06a4163be2ff8730e2e6ccb9b61438a301c812c427  raw/pbp_2026.rds
3a2cabfcd37e0bcf0cae85efc77eaa6755ffb12734d1e48c4c582ed1de375587  fit.zip
62784e62d49e92b11a069792f8c8c14def0e9e7bc9eb7a00b4793b95f1a8ebfd  phase4_challenger_b_2026_refresh_predict_v1_246.py
dfd0df2920dcb921bd43db4812e71bd159e54398a17ff6a9021ba71f1b3d2f61  cfb_qa_weekly_refresh_acceptance.py
HASHES
unzip -q fit.zip selected_coefficients.csv train_scaling.csv -d fit

python - <<'PY'
import json
from pathlib import Path
import pandas as pd

cols = ["season","game_id","start_date","home_team","away_team","neutral_site"]
source = pd.read_parquet("raw/cfb_schedules_2026.parquet",
                         columns=cols + ["venue","home_division","away_division"])
targets = []
for game in json.loads(Path("scopes.json").read_text())["trips"]["Q"]["games"]:
    matched = source[(source.home_team == game["home_team"]) &
                     (source.away_team == game["away_team"]) &
                     (pd.to_datetime(source.start_date, utc=True) == pd.Timestamp(game["kickoff_utc"]))]
    assert game["status"] == "confirmed" and len(matched) == 1
    row = matched.iloc[0]
    assert row.neutral_site and row.home_division == row.away_division == "fbs"
    assert game["site"].startswith(row.venue)
    targets.append(dict(row[cols], population_class="FBS_VS_FBS"))
assert len({r["game_id"] for r in targets}) == len(targets) == 4
pd.DataFrame(targets).to_csv("target.csv", index=False)

# Same empty-exclusion schema adaptation used in the December 7 prospective replay.
source = Path("phase4_challenger_b_2026_refresh_predict_v1_246.py").read_text()
old = "E=pd.DataFrame(exclusions);"
new = 'E=pd.DataFrame(exclusions) if exclusions else pd.DataFrame(columns=["season","game_id","start_date","home_team","away_team","population_class","venue_state","reasons"]);'
assert source.count(old) == 1
Path("isolated_producer.py").write_text(source.replace(old, new))
PY
echo '189098aad336b6c1b4df3dbe438bf9dfd59085829c087f2e2082e41dd8b28af2  isolated_producer.py' | sha256sum -c -
python isolated_producer.py target.csv raw/cfb_schedules_2026.parquet raw/pbp_2026.rds fit output 2026-12-22T16:38:15+00:00
python "$auditor" output raw fit acceptance
cat acceptance/weekly_refresh_acceptance.json
```

The acceptance result is `PASS_WEEKLY_REFRESH_ACCEPTANCE` with four eligible, zero excluded and eight team-side chronology rows. The frozen prediction CSV has SHA-256 `c0edb799d15064b7afccabe9823df553e3d697e2ddf9f420831d8cb289991014`. Source publication and acquisition times precede the freeze. The separate whole-source preflight ran at 16:39:55 UTC on the same bytes and found play-by-play for all 913 completed qualifying games. A later preflight invocation reports its own execution time.

The retained CSVs contain the target identities, cutoff, prior-game features, chronology and forecasts. No target result, market, wager or local filesystem path appears in those outputs. The points-for and points-against fields summarize completed prior games. The empty exclusions ledger preserves its header. The two team-side CSVs are identical outputs required by the existing producer. This snapshot can inform reviews after its freeze. The original 40-game cohort and the earlier quarterfinal watch card retain their separate histories. Forecast acceptance does not establish a fair spread-cover probability, forecast accuracy, or an executable wager.
