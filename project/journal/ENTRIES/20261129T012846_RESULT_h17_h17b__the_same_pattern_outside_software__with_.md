# RESULT: H17/H17b: the same pattern outside software, with a larger drift-free part

*Written 2026-11-29T01:28:46+00:00*

E18 complete (Criteo attribution data, post-click conversion, 8 campaigns, seeds 100-102; results/cycle4_stats.json H17, H17b; tables/cycle4_E18_criteo.csv). Pre-registered in plan_v9 before the file was downloaded.
H17: labels younger than one day are a median 0.1382 of the wrong labels and recover 0.5959 of the gap; labels older than seven days recover 0.0904. Per corrected label, recent labels are worth more on 8/8 campaigns (median 4.5587 vs 0.2564), one-sided p = 0.0039. Supported.
H17b: destroying drift reduces the latency cost from 0.0235 to 0.0157 AUC (8/8, p = 0.0039). Supported, but the reduction (about a third) is smaller than for software projects (about two thirds), and after shuffling the young labels still recover a similar share of the gap (descriptive, not pre-registered). In this advertising data a larger part of the recency value does not come from drift. I will report this difference rather than claim drift explains everything.
All six plan_v9 hypotheses (H14, H15, H15b, H16, H17, H17b) pass after Holm correction over the six (largest adjusted p = 0.0078).
