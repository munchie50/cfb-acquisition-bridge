# Weekly QA • December 7 historical confidence check

Eight earlier weeks, 408 governed pregame predictions and 408 verified results. The September 26 archive (artifact 10897612260, SHA-256 772b8683365ebf62d35fc3813beb138688b84af4172a0b261fd9218691d5adcf) independently reproduced all 408 probabilities by unique game ID. Each kickoff follows the freeze. Applied the [Week 13 fixed bins](CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-11-29_R1_ANALYTICS_ADDENDUM.md) without refitting. Week 13 supplied the question and is excluded from the comparison. This is a historical replication across earlier games. Future validation still requires new same-lineage observations.

| Week | Games | 0–<25% | 25–<50% | 50–<75% | 75–100% |
|---|---:|---|---|---|---|
| 4 | 53 | 19.3% → 25.0% (1/4) | 38.1% → 33.3% (6/18) | 63.0% → 65.0% (13/20) | 82.8% → 81.8% (9/11) |
| 5 | 47 | 17.4% → 0.0% (0/1) | 37.1% → 22.2% (2/9) | 63.4% → 61.9% (13/21) | 84.7% → 68.8% (11/16) |
| 6 | 49 | 16.8% → 50.0% (2/4) | 39.6% → 58.3% (7/12) | 62.5% → 45.5% (10/22) | 84.3% → 63.6% (7/11) |
| 7 | 51 | 20.3% → 33.3% (1/3) | 41.0% → 43.8% (7/16) | 61.6% → 71.4% (15/21) | 87.4% → 72.7% (8/11) |
| 8 | 49 | 15.7% → 100.0% (1/1) | 39.5% → 76.9% (10/13) | 63.3% → 71.4% (20/28) | 79.3% → 71.4% (5/7) |
| 9 | 45 | 15.1% → 33.3% (1/3) | 39.1% → 58.3% (7/12) | 62.6% → 58.8% (10/17) | 83.8% → 84.6% (11/13) |
| 10 | 55 | 21.5% → 50.0% (1/2) | 39.3% → 33.3% (5/15) | 63.4% → 48.1% (13/27) | 84.1% → 54.5% (6/11) |
| 11 | 59 | 16.8% → 75.0% (3/4) | 39.5% → 28.6% (4/14) | 62.3% → 58.6% (17/29) | 85.1% → 58.3% (7/12) |
| Pooled | 408 | 17.9% → 45.5% (10/22) | 39.2% → 44.0% (48/109) | 62.8% → 60.0% (111/185) | 84.2% → 69.6% (64/92) |

Each cell gives mean forecast → actual home-win rate (home wins/games). Week 13 recorded 12/20 versus 10/20 in the middle bins. The reversal repeated in 2/8 earlier weeks (6 and 8). Pooled, the higher middle group won 60.0% versus 44.0% in the lower group. The highest bin averaged 84.2% with 64 wins in 92 games (69.6%). This warrants a prospective sandbox check. These descriptive results justify no new probability scale, staking or recommendation threshold.

[Weeks 4–8 governed finals and original probabilities](audits/CFB_COMPLETED_WEEKS4_8_BASELINE_20261025.json) · [Weeks 9–11 joined finals and exclusions](audits/CFB_WEEKS9_11_FROZEN_WINNER_CALIBRATION_20261115.json). Retained original weekly populations, including Week 7’s single modeled non-FBS opponent. Week 12's [admission check](audits/CFB_WEEK12_70_GAME_OUTCOME_ONLY_INDEPENDENT_JOIN_QA_20261122.json) holds canonical outcome admission. Week 14 and the 40 bowl S0 projections belong to separate prospective cohorts. Week 14 delivery baseline remains eight due, zero on time, eight missed, eight manual recoveries and two separate play-by-play exclusions.

## Historical price replay

In the targeted Week 13 check, [four named public DraftKings observations](operational/CFB_WEEK13_NOV28_SATURDAY_ESPN_DK_BENCHMARKS.json) identify a book and market. The [Kansas–Oklahoma State decision](operational/recommendation_reviews/CFB_WEEK13_KANSAS_OKSTATE_UNDER_PRETRIP_20261128.json) binds under 65.5 at −115, recovered 15:11:17 UTC and decided 15:12:47 UTC November 28. The operator update clock is null. One documented decision-linked retrieval, zero certified at-decision book histories from four observations, no verified closing comparison or venue execution. The [Week 11 price shadow](audits/CFB_WEEK11_PRICE_SHADOW_AND_REPLAY_PROGRESS_20261112.json) separately had zero confirmed price-only misses across five conditionals. No retrospective ROI from these displays.

## Challenger and parlay work

Recomputed the [44 paired Week 8 losses](audits/CFB_S2_WEEK8_OUTCOME_COMPARISON_20261025.json). S2_K1 vs its contemporaneous S0 REFRESH control had margin MAE 11.629 vs 10.682, total MAE 15.761 vs 15.393 and Brier 0.22244 vs 0.20044. This was a prospective matched control in the sandbox. For Week 13 there are zero qualified Challenger pairs among the 54 original forecasts in the accepted review. A new comparison needs immutable same-game Challenger outputs before cutoff. A historical rerun cannot supply that clock.

Batch A had one qualified leg across three games. Zero eligible tickets, zero full/shorter paired quotes and zero seconds spent comparing ticket quotes. Market Monitor owns the first same-book comparison when three to four independently qualified legs coexist. Weekly QA owns equal-total-stake comparisons after verified finals. Actual tickets remain isolated.
