# RESULT: H18a, H19, H20 supported; my learning-curve explanation (H18b) is not

*Written 2026-11-29T09:29:27+00:00*

E19-E21 complete (26 held-out projects, seeds 100-101; results/cycle5_stats.json; tables/cycle5_E19_late_window.csv, cycle5_E20_timing_x_drift.csv, cycle5_E21_forgetting.csv). Pre-registered in plan_v10.
H18a: scoring only the second half of each stream (data no longer scarce), the per-label value of recent labels is even larger: median v_young30 9.0174 vs v_old180 0.1645, 25/26 projects, p = 5.5e-6. Supported.
H18b (FAILED): I expected the drift-free residual to be a learning-curve artefact. With shuffled data and second-half scoring the median advantage does fall (2.2553 -> 0.4704), but the paired test is not significant (p = 0.129; Holm 0.129). Not supported. Descriptively, the latency cost itself almost disappears in that setting (median gap 0.0074 AUC against 0.0485 with real order), which makes the per-label ratios noisy. So: when data are plentiful and there is no drift, latency costs very little; but I cannot claim to have explained the residual.
H19: the early-vs-late advantage of revealing the same long-dormant defects shrinks from 0.0452 to 0.01 AUC when drift is destroyed (p = 1.5e-8), yet early still beats late on 25/26 shuffled projects (p = 3e-8). Timing value is mostly drift, with a smaller part that is not.
H20: with a sliding-window learner (last 2000 commits), recent labels are still worth far more per label: median v_young30 4.0878 vs v_old180 0.0403, 24/26, p = 1.3e-6. Supported; forgetting does not remove the effect.
