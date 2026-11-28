# BREAKTHROUGH: H10 confirmed on a benchmark nobody had touched: a recent label is worth far more than an old one

*Written 2026-11-28T23:29:21+00:00*

E11 complete (FreshJIT: flask, requests, tornado, celery, okhttp, express, mocha, jekyll; seeds 100-104; results/cycle3_stats.json, tables/cycle3_E11_decomposition.csv). Pre-registered in plan_v6 before mining.
H10: per unit share of false-clean labels corrected, the labels younger than 30 days recover a median 6.4272 of the AUC gap against 0.1049 for labels older than 180 days; young > old on 8/8 projects, one-sided Wilcoxon p = 0.0039. Supported.
H5 replication: young-30 recovers a median 0.6264 of the gap while correcting only 0.078 of the wrong labels; old-180 recovers 0.0665 while correcting 0.6922. Supported (the rule that failed on ApacheJIT holds here).
H11 (commit density explains how much the last 30 days hold), over all 26 held-out projects with a within-benchmark permutation test: rho = 0.333, one-sided p = 0.0633. Not supported; the density explanation from cycle 2 remains unconfirmed.
Evidence this is not luck: the hypothesis, the project list, the inclusion rule and the analysis script were all committed before mining or running; the effect holds on every one of the 8 new projects, and descriptively on 24 of 26 held-out projects across three benchmarks.
