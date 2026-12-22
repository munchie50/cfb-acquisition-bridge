# Quarterfinal forecast-to-card replay and historical confidence check

December 22, 2026. The four confirmed quarterfinals each have a new, independently reproduced prospective forecast. The governing 40-game postseason publication still excludes these fixtures. A separate four-game profile passed the neutral publisher’s checks in isolation. The live schedule, odds policy and official recommendations remain governed by the existing publication process.

## Pregame forecasts

The forecast freeze was 10:38:15 a.m. Central on December 22. S0 used the existing 34 predictors and frozen fit. Each team contributed 12–14 completed games. The target’s own game and market prices were excluded. The team named in the middle column is the model’s projected outright winner. The margin and total are expected points. [Reproduction and source details](forecast/README.md)

| Neutral-site matchup | Projected winner | Win probability | Margin | Total |
|---|---|---:|---:|---:|
| Miami vs. Utah | Miami | 56.2% | 0.9 | 57.7 |
| Iowa vs. Notre Dame | Notre Dame | 59.9% | 4.9 | 47.0 |
| BYU vs. Georgia | Georgia | 68.0% | 8.6 | 52.1 |
| Texas vs. Wake Forest | Wake Forest | 65.0% | 7.7 | 52.3 |

## Where publication stops today

CBS returned six market sides for each game at 10:39:33 a.m. Central, after the forecast freeze. That time records when the page was received. The last update time for an individual offer is unknown. The original production collector recognizes these playoff IDs as reserved bracket slots and skips them. Its 40-game output reproduced byte-for-byte from the four original CBS pages in the December 22 morning run. The ordinary receipt-bound card reader also rejects all four new games under both their forecast IDs and their CBS IDs.

The isolated four-game profile bound the directed teams, kickoffs, IDs and frozen forecasts to the new CBS capture. It used its own market and decision history. The existing neutral compiler rendered the four games, and a separate read and audit reproduced the saved sheet. A deliberately altered decision failed that audit. All four neutral decisions opened as INCONCLUSIVE. The historical production receipt cannot authorize a decision on a quarterfinal. The sandbox adapter reread the saved publication, mapped the four model IDs to their CBS card IDs, and verified all 24 quote fields. The existing card builder produced four WATCH rows using the earlier card’s selection order. The existing weekly grader read this exact saved card. All four games were pending. It graded four directed synthetic finals, and rejected reversed teams and an early final. Grade the frozen data on independently qualified actual results once the December 30 and January 1 games finish. [Sandbox sheet](publication/Q_SANDBOX_SHEET.md) · [Frozen research card](publication/Q_TRIAL_CARD.json) · [Grader proof](publication/card_trial_result.json) · [Production control replay](publication/baseline_and_qa_result.json)

A second post-freeze CBS response at 10:39:05 a.m. Central had the same four IDs and all 24 offers. In a clean directory, the archived replay reproduced the sheet, card and all three audit receipts from the frozen inputs. All 46 restored source and published input files matched the reference Git revision. [Reproducible publication trial](publication/quarterfinal_publication_trial.zip)

## Before the December 27 trip decision

Qualify the existing Monitor to publish an additional four-game group alongside the 40 using the same collection. Keep each group’s population, original forecast and decision history independently identifiable. A release test should reproduce the existing 40, bind the four new decisions through the ordinary reviewed publication and closure receipts, and read both groups back through the trip-card consumer. Removing the four-game group should restore the existing 40 by itself. Test an identity mismatch and a failed publication before activation. The next Q decision deadline is **Sunday, December 27 at 1 p.m. Central**. Source prices, availability and football review must be current for that decision.

## Historical confidence check

The fixed candidate moved each home-win probability 10% of the way toward 50%. Across 408 frozen Weeks 4–11 forecasts, Brier score declined from 0.245443 to 0.241654, improving in every week. Winner directions and rankings stayed the same. The 92 most confident home forecasts averaged 84.2% originally and 80.8% after adjustment. Home teams won 69.6% of them. Record a prospective comparison from the same historical forecast lineage when eligible forecasts exist. The different quarterfinal S0 lineage is separately frozen above. [Historical comparison and decision rule](calibration/calibration_result.md)
