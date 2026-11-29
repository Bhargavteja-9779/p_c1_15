# Supplementary Material

**The half-life of a label: where verification latency costs online just-in-time defect prediction**

P. N. Bhargav Teja and Ragavan K, School of Computer Science and Engineering, Vellore Institute of Technology, Vellore-632014, Tamil Nadu, India. Corresponding author: Ragavan K (ragavan.k@vit.ac.in).

## S1 Study plans and hypotheses (`S1_Study_plans_and_hypotheses/`)

- `plan_v1.yaml` … `plan_v13.yaml`: the versioned study plans, each written before the runs it describes. Explanatory comment lines and one status note were removed; the experiment and hypothesis definitions are verbatim.
- `hypothesis_register.csv`: every pre-registered hypothesis, the data it was tested on, whether that test was confirmatory or exploratory, and the outcome (Table 3 of the paper).
- `experiments.csv`: the experiment identifiers E0–E28 used in the paper.
- `data_checksums.txt`: SHA-256 checksums of the public data files used.

## S2 FreshJIT dataset (`S2_FreshJIT_dataset/`)

FreshJIT contains 21 GitHub repositories mined for this study; 16 met the inclusion rules and were used (Table 2 of the paper).

**`<repo>.csv`.** One row per non-merge commit, ordered by author time. Columns:
- `commit_id`
- `t`: author time, Unix seconds
- `fix`: the commit message matches the bug-fix pattern
- the 14 Kamei change metrics: `ns, nd, nf, entrophy, la, ld, lt, ndev, age, nuc, exp, rexp, sexp`
- `y`: 1 if defect-inducing (SZZ)
- `t_found`: discovery time, i.e. the earliest fix blaming the commit; `inf` if never found

**`<repo>.meta.json`.** The repository, the commit (HEAD) mined, the number of commits, keyword fixes, fixes eligible for SZZ and defect-inducing commits, the years covered, and the fix pattern.

**Notes.** Author names and e-mail addresses are not included. Each repository is under its own open-source licence.

## S3 Results (`S3_Results/`)

- `per_run_results.csv`: one row per simulation run, with experiment, project, label policy (`method`, `variant`), seed, settings and metrics (G-mean, recalls, ROC-AUC, MCC and, where applicable, effort-aware recall).
- `tables/`: per-project and per-benchmark tables behind each table and section of the paper. File names give the paper location.
- `statistics/`: statistical test results (paired Wilcoxon tests, Holm-adjusted p-values, confidence intervals, permutation tests) for every hypothesis.

## Data sources

- **Cabral et al. (2019):** Zenodo 2591761, CC BY-SA 3.0.
- **ApacheJIT (Keshavarz and Nagappan 2022):** Zenodo 5907847.
- **Criteo attribution dataset (Diemert et al. 2017):** CC BY-NC-SA 4.0; available from its publisher and not redistributed here.

The code used in this study is available from the corresponding author on reasonable request.
