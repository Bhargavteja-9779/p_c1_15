# RESULT: H13: the recency effect survives a second learner, narrowly

*Written 2026-11-29T00:01:40+00:00*

E14 complete (logistic regression, 26 held-out projects, seeds 100-102; results/cycle3_stats.json H13_lr; tables/cycle3_E14_lr_decomposition.csv). 24 of 26 projects have an oracle gap above 0.005 AUC. Among them, recent labels are worth more per label on 20 (exactly the pre-registered minimum), median v_young 4.8723 vs v_old 0.259, one-sided Wilcoxon p = 0.0245. Supported, but at the boundary.
A new observation: the whole latency cost is much smaller for logistic regression (median gap 0.0146 AUC) than for LightGBM (0.0774 on the same projects and seeds). A flexible learner has more to lose from missing recent labels, which fits the drift reading: a model that can track the current concept needs the current labels.
