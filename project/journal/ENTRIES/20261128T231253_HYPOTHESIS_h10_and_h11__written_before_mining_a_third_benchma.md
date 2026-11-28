# HYPOTHESIS: H10 and H11, written before mining a third benchmark

*Written 2026-11-28T23:12:53+00:00*

The owner asked me to keep going until the novelty is strong. The only finding with novelty left is that the ranking cost of latency sits in the newest labels, and the round-1 label count suggested it holds per label on both benchmarks even though the share of the gap differs. Both were seen before I formulated them. So I will build a third benchmark from repositories nobody in this project has touched, with the same Commit Guru/SZZ labelling the Cabral data used, and test once: H10 (per corrected label, labels younger than 30 days recover more of the AUC gap than labels older than 180 days; one-sided Wilcoxon over the new projects) and H11 (commit density predicts the share the last 30 days hold, tested over all 26 held-out projects with a within-benchmark permutation test). The project list and the inclusion rule are in plan_v6, fixed now.
