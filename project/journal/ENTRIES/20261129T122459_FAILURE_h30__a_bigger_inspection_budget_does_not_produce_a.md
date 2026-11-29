# FAILURE: H30: a bigger inspection budget does not produce a practically large gain

*Written 2026-11-29T12:24:59+00:00*

E28 complete (ODaSC-kNN-W30 + inspection budgets 1/5/10/20%, 34 projects, seeds 100-101; results/cycle7_stats.json H30; tables/cycle7_E28_budget_sweep.csv). Pre-registered in plan_v13.
Median ROC-AUC rises with the budget only when spent on new commits (none 0.782; recent 1/10/20% 0.7843/0.7964/0.8013; old 1/10/20% 0.7816/0.7845/0.7845), the clearest dose-response of the practical experiments. But effort-aware recall at 20% of changed lines does not separate recent from old at 20% (0.1508 vs 0.1334, p = 0.5) and the median G-mean gain over no inspection is 0.0088 (>= 0.02 on 5/34 projects). H30 refuted.
Cycle 7 therefore produced one stable summary (pooled half-life) and three refuted hypotheses. Novelty has plateaued around 17-18 (blind). Pivot is not allowed by Section 6.5 (score > 14). The remaining honest lever is a method that supplies the high-value missing labels for recent commits from signals observable before a fix is linked.
