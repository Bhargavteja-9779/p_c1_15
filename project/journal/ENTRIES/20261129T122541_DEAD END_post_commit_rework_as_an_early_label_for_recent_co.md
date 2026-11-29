# DEAD END: Post-commit rework as an early label for recent commits

*Written 2026-11-29T12:25:41+00:00*

Dev diagnostic D3 on the 8 FreshJIT projects (results/diag/d3_early_signals.json): among commits younger than 30 days whose defect is not yet discovered, the number of later commits touching the same files has a median AUC of 0.499 for the final label, later fix-keyword commits touching the same files 0.55 (per project 0.45-0.67). Too weak to supply the missing recent labels. Abandoned before any held-out run.
