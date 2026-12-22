# Fixed historical probability-shrinkage check

This is a development comparison on the eight previously inspected Weeks 4–11, covering 408 governed first-frozen predictions. Week 13 motivated the historical study. Neither is a prospective test.
Before loading row-level outcomes in this experiment, fix p* = 0.5 + 0.90 (p − 0.5) for every home win probability, with no fitting, filtering by result, or market-dependent adjustments. Keep the original p for all primary reporting and production. The 10% coefficient is a deliberately modest research assumption, not optimized on outcomes.
Primary endpoint is mean paired candidate minus original Brier loss across the 408 game IDs. Negative favors shrinkage. Show weekly paired means, leave-one-week-out range and a descriptive week-cluster percentile interval (20,000 uniform resamples of eight whole weeks with replacement, RNG seed 20261222, weighting all games in each resample equally). With eight weeks treat the interval as exploratory. Secondary endpoints use the original fixed 0/25/50/75/100% bins and same bin memberships to compare mean forecasts and observed counts, reporting candidate reassignment counts separately. Confirm direction and order preservation, chronology and unique identities. Do not compare simulated returns or optimize thresholds.
Future proof requires a pre-event same-lineage unchanged baseline and fixed candidate paired on identical games with independently admitted finals. Freeze the rule, maintain exclusions, count all eligible fixtures, compare Brier and fixed bins and explicitly report uncertainty and week sensitivity before any promotion decision. This historical experiment cannot establish a profit effect or deployment benefit.

### Prospective decision rule

This rule was set after the historical replay and before observing any prospective pairs. Start with the next eligible FIRST_FROZEN Champion slate. Before kickoff, bind each original home-win probability and its fixed shadow probability to the same game ID, teams, cutoff and immutable source. Preserve exclusions and account for every scheduled fixture.

Make one decision at the first completed chronological block that contains **at least 12 eligible weeks and 400 paired games**. Keep the entire last week. Use all intervening eligible weeks. If a governed prediction lacks its pregame shadow or an independently verified result, report the coverage gap and hold the decision. If the season ends short of either minimum, report the cohort as pending. A lineage change ends the block and requires a separate preregistration.

Calculate candidate minus baseline mean Brier loss. Resample whole weeks 20,000 times with replacement using seed 20261222. Weight games equally within each resample and use the 2.5th and 97.5th percentiles. **A decrease of 0.001 Brier is the prespecified minimum worthwhile improvement for retaining this shadow.** The horizon and margin are study-design choices. They carry no claim of statistical power.

| First planned decision | Disposition |
|---|---|
| Upper interval bound ≤ −0.001 | Retain the fixed rule in shadow and submit the paired evidence for independent review. |
| Lower interval bound > −0.001 | Reject this fixed candidate for this lineage and archive the comparison. |
| Interval crosses −0.001, with its upper bound above −0.001 | Hold the result as inconclusive. Close this evaluation at its planned horizon. Any further collection needs a separately preregistered block. |

Check unchanged ranking, winner directions, pair identities and fixed-bin counts before interpreting the result. A failed check puts the decision on hold. The endpoint measures probability accuracy. Any production change requires a separate decision, and the experiment provides no evidence of betting returns.
