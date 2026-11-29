# RESULT: H26: the same inspection budget is worth something on new commits and nothing on old ones

*Written 2026-11-29T11:19:15+00:00*

E26 complete (ODaSC-kNN-W30 base, 34 projects, seeds 100-101, 5% inspection budget; results/cycle6_stats.json H26a, H26b; tables/cycle6_E26_inspection.csv). Pre-registered in plan_v12.
Mean ROC-AUC: no inspection 0.7767, inspecting top-risk commits older than 180 days 0.7786, inspecting top-risk new commits at commit time 0.7844; recent > old on 30/34, p = 2.6e-8 (H26a supported). Mean G-mean: none 0.7047, old 0.7047, recent 0.7086; recent > none on 28/34, p = 7.5e-5 (H26b supported). The effect is consistent but small (+0.0039 G-mean at a 5% budget, below my 0.02 margin for 'non-trivial'). The same budget spent on old commits changes G-mean by 0.0. Practical message: if labels are bought, buy them for new commits; at 5% the gain is real but modest.
