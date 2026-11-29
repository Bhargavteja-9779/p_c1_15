# RESULT: H15/H15b: a dose-response for drift; H16: fast feedback pays off slightly more than proportionally

*Written 2026-11-29T01:01:02+00:00*

E16 and E17 complete (26 held-out projects, seeds 100-101; results/cycle4_stats.json; tables/cycle4_E16_graded_drift.csv, cycle4_E17_fast_feedback.csv). Pre-registered in plan_v9.
H15: shuffling (X, y) only within blocks of 500 commits, then 2000, then the whole history destroys progressively more drift. The median per-label advantage of a recent label falls 5.8481 -> 4.7161 -> 3.3251 -> 2.2562; median per-project Spearman rho = -1, one-sided Wilcoxon p = 1.2e-5. H15b: the latency cost falls 0.076 -> 0.069 -> 0.0419 -> 0.0266 AUC, p = 1.7e-6. Both supported. A graded control behaving monotonically is much stronger evidence for drift than the single full shuffle.
H16: if a random fraction f of all defects were discovered within 7 days, the share of the latency cost recovered is 0.122 (f = 0.1), 0.2905 (f = 0.25) and 0.5181 (f = 0.5). At f = 0.25 it exceeds 0.25 on 20/26 projects, p = 0.0011. Supported, though the excess over proportional is small; the practical message is roughly 'each fast-found defect removes its share of the latency cost, a bit more'.
