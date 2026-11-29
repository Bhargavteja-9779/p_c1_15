# OBSERVATION: The half-life depends on how it is fitted (sensitivity analysis S1)

*Written 2026-11-29T10:34:20+00:00*

Pre-specified in plan_v12 as a sensitivity analysis of already-seen data. A non-linear least-squares exponential fit on all six bands (keeping non-positive values) gives median half-lives of 11.88 days (Cabral test, bootstrap CI [10.1, 22.36]), 20.53 (ApacheJIT, [4.36, 78.48]), 24.51 (FreshJIT, [10.13, 57.3]), 35.63 (FreshJIT-2, [14.78, 142.59]), 18.27 over all 34 software projects ([12.03, 35.59]) and 1.61 days for Criteo ([1.03, 1.99]) (results/cycle6_stats.json S1). The log-linear fit gave 48.8 (26 projects), 68.8 (FreshJIT-2) and 2.57 (Criteo). The order of magnitude (weeks for software, about a day or two for ad conversions) is robust; the exact value is not, and the paper must report both estimators. The non-linear fit also gives ApacheJIT a finite half-life, answering the objection that it was hidden.
