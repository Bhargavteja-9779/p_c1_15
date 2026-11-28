# RESULT: H12: drift is the main reason latency costs, and the main reason recent labels are worth more

*Written 2026-11-28T23:59:49+00:00*

E13 complete (drift-destroying shuffle on all 26 held-out projects, seeds 100-102; results/cycle3_stats.json H12_mechanism, H12b_gap; tables/cycle3_E13_mechanism.csv). Pre-registered in plan_v7 before E11-E13 results.
H12: the per-label advantage of labels younger than 30 days over labels older than 180 days (v_young - v_old) falls from a median 5.9036 with real time order to 2.3482 when (X, y) are shuffled in time while each commit keeps its own discovery delay; paired one-sided Wilcoxon over 26 projects p = 0.00018. Supported (the median more than halves).
H12b: the nowait-to-oracle AUC gap itself falls from a median 0.0774 to 0.0285 (p = 1.5e-8). Without drift, latency costs about a third as much.
Interpretation: most of what verification latency costs an online JIT model is that the missing labels are the ones describing the current development process. A residual remains without drift: recent labels are still worth more per label (2.3482), and the remaining gap is not zero. I do not yet have a mechanism for that residual; one candidate is that wrong labels in a short recent window are dense and systematic, whereas old wrong labels are scattered. On activemq and groovy, where the last 30 days recovered nothing in real order, the shuffle makes them behave like the other projects (0.27 and 0.15), which fits the reading that their real recent history is unusual rather than the decomposition being broken.
