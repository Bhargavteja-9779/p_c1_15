# RESULT: E2 and E3 complete: the estimator is real but negligible; doubling delays does not change the ranking

*Written 2026-11-28T22:32:54+00:00*

E2 (ablation, 10 Cabral test projects x seeds 100-104; results/statistics.json E2_ablation_full_vs_component_removed): removing the latency-corrected threshold costs 0.0798 G-mean (10/10, Holm p = 0.0078); replacing the model prior by the base rate costs 0.023 (10/10, Holm p = 0.0078); dropping the weighting altogether (nowait + same threshold) costs 0.019 (10/10, Holm p = 0.0078); replacing the Lagakos estimator by the naive empirical CDF costs 0.0026 (9/10, Holm p = 0.0195, CI [0.0006, 0.0055]).
With all 10 projects the estimator effect is consistent in sign, which the partial E2 of cycle 1 (+0.0001, 4-5 projects) did not show, but it is an order of magnitude below the 0.02 margin. I will call it statistically detectable and practically negligible. G6 ('no component that does nothing') is therefore borderline for the estimator.
E3 (discovery delays doubled): LAW 0.6902, ODaSC-W30 0.6978, ODaSC-W15+threshold 0.6952, Wait-W90 0.645. LAW minus ODaSC-W30 = -0.0077 (CI [-0.0171, 0.0017], 2 wins / 8 losses, Holm p = 0.21); LAW minus Wait-W90 = +0.0452 (10/10, Holm p = 0.0059). Slower discovery hurts waiting more than LAW or ODaSC, but does not open a gap between LAW and ODaSC.
