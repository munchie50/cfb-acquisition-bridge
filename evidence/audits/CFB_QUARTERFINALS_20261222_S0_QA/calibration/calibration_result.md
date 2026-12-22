## December 22 · Historical probability shrinkage check

The fixed shadow rule improved historical Brier score from **0.245443 to 0.241654** across all 408 governed Weeks 4–11 predictions. The paired change was **−0.003790**, with improvement in each of the eight weeks. It supports collecting a prospective comparison. Champion probabilities and recommendation rules continue under their existing authority.

Before opening the outcome rows for this comparison, the rule was fixed at half plus 90% of the original home-win probability's distance from half. This moves 80% to 77% and 20% to 23%. The same coefficient applied to all games. No parameters were fit. These games had already informed the high-confidence hypothesis, and Week 13 supplied the original question.

| Original home win probability band | Games | Original mean | Shadow mean | Home wins |
|---|---:|---:|---:|---:|
| Below 25% | 22 | 17.90% | 21.11% | 10/22 (45.45%) |
| 25% to below 50% | 109 | 39.23% | 40.31% | 48/109 (44.04%) |
| 50% to below 75% | 185 | 62.81% | 61.53% | 111/185 (60.00%) |
| 75% to 100% | 92 | 84.19% | 80.77% | 64/92 (69.57%) |

All eight leave-one-week-out estimates remained negative, ranging from −0.004283 to −0.003233. A descriptive 95% percentile interval from 20,000 week-cluster resamples was −0.005508 to −0.002099. Eight historical weeks supply limited independent information. The original forecast groups stay fixed in the table. Reassigning by candidate probability would move four games out of the lowest band and 13 out of the highest. All outright directions and forecast rankings were preserved.

**Evidence and replay.** Source revision cac1df8190ecf36a0190b8465b5bdfbe4e7cb31c. Checked the original probabilities, freeze before kickoff, unique game IDs, directed finals and original per-game Brier. Weeks 9–11 retained their 27 original exclusions. Calculated the paired change independently from squared errors and their algebraic expansion. Use the unchanged September 26 archive lineage. [Weeks 4–8 inputs](../../CFB_COMPLETED_WEEKS4_8_BASELINE_20261025.json) · [Weeks 9–11 inputs](../../CFB_WEEKS9_11_FROZEN_WINNER_CALIBRATION_20261115.json) · [Original confidence audit](../../../CFB_ENGINE_WEEKLY_BETA_LEARNING_REVIEW_2026-12-07_MULTIWEEK_CONFIDENCE.md)

**Next eligible evidence.** Register unchanged baseline and fixed shadow probabilities for the same future fixtures before kickoff. Retain original IDs, exclusions and clocks and score against independently admitted finals. Report the paired loss, uncertainty, rank stability and original fixed bins. Week 12's held outcome-only cohort and Week 13 were examined previously. Weeks 14–16 are separate prospective S0 populations. Historical Brier improvement cannot establish a return effect, future accuracy or a promotion.

**Prospective decision.** After the historical run, before any new same-lineage pairs, we specified one decision at the first complete block with at least 12 eligible weeks and 400 paired games. Retain the fixed shadow for independent review only if the upper 95% week-cluster interval bound is at or below −0.001 Brier. Reject it if the lower bound is above −0.001. Otherwise hold the result as inconclusive. A coverage or integrity failure also places the decision on hold. [Prespecified method and decision rule](preregister.md)
