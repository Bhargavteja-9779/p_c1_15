# RESULT: Third replication of the frozen comparison (FreshJIT): still a tie with ODaSC-kNN

*Written 2026-11-28T23:36:37+00:00*

E12 complete (8 FreshJIT projects x seeds 100-104; results/cycle3_stats.json H6_rep_freshjit). Mean G-mean: ODaSC-kNN-W30 0.6967, ODaSC-W15+threshold 0.6925, LAW 0.685, Wait-W30+threshold 0.6752, oracle 0.6623, ORB-W90 0.6607, Wait-W90 0.6263, nowait 0.4563. LAW - ODaSC-kNN-W30 = -0.0117 (t-CI [-0.0254, 0.0019], 2/8 wins, Holm p = 0.33); LAW beats Wait-W90 (+0.0587, Holm p = 0.047). So on three benchmarks the method never beats the strongest baseline.
SURPRISE: the oracle with immediate true labels has the LOWEST G-mean among the latency-aware policies (0.6623) but the highest ROC-AUC (0.8103 vs 0.7714 for LAW). It uses the fixed 0.5 threshold. On this benchmark the operating point decides G-mean more than label quality does, which is the same lesson as cycle 1, now seen from the other side. The ranking gap (0.0389 AUC to LAW) is where latency costs.
