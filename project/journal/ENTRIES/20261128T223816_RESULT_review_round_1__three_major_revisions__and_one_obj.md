# RESULT: Review round 1: three major revisions, and one objection that made C3 stronger

*Written 2026-11-28T22:38:16+00:00*

Three fresh-context reviewers scored 5/10, 5/10 and 6/10, all 'major revision' (review/round_1.md). G10 fails.
The most useful objection (R1.3) was that the partial-oracle decomposition might only reflect how many labels each oracle corrects. I checked it with a model-free count (tables/E7_flipped_labels.csv, results/round1_analyses.json). The opposite holds: the young-30 oracle corrects only a median 8% (Cabral) / 12% (ApacheJIT) of the false-clean labels but recovers 76% / 34% of the gap, while the old-180 oracle corrects 68% / 54% and recovers 6% / 9%. Per corrected label, recent labels are worth far more on BOTH benchmarks. This analysis was done after seeing E7 and is exploratory.
Other answers from existing results: equivalence within +/-0.02 holds for LAW vs ODaSC-kNN on Cabral-test but cannot be shown on ApacheJIT; the density correlations are not significant within either benchmark; the H5 verdict is identical on the plan_v4 seeds alone. Concerns needing new runs or data (original ODaSC and PBSA, a Hoeffding-tree learner, a 730-day cutoff, a third benchmark) are deferred.
