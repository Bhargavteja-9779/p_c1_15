# RESULT: H14: it is the timing of a label, not the kind of defect

*Written 2026-11-29T00:31:35+00:00*

E15 complete (26 held-out projects, seeds 100-101; results/cycle4_stats.json H14; tables/cycle4_E15_timing.csv). Pre-registered in plan_v9.
I took the defects that stay hidden longer than 180 days and revealed exactly these commits either at commit time or at age 180 days, with everything else as in nowait. Revealing them early raised AUC by a median 0.056; revealing the same commits at 180 days by 0.0029. Early beat late on 26/26 projects (one-sided Wilcoxon p = 1.5e-8), median ratio 13.5. The blind reviewer's worry was that old false-clean labels look worthless because long-dormant defects are atypical. They are not worthless: the same defects are very valuable when known early. What makes a label valuable is when it arrives.
