# Where verification latency costs online JIT defect prediction

Code, data and per-run results for the study in `paper/manuscript.md`. Each job is one prequential simulation (`src/jit.py: simulate`, called through `src/jobs.py: jit_run`). All results are appended to `results/raw_results.jsonl`, and every table in the paper is regenerated from that file.

## Setup

```bash
pip install -r requirements.txt   # Python 3.11+; torch is only used for optional checkpoints
python scripts/get_data.py        # Cabral et al. 2019 (Zenodo 2591761), sha256-checked
python scripts/get_apachejit.py   # ApacheJIT (Zenodo 5907847), sha256-checked
python scripts/get_criteo.py      # Criteo attribution data (CC BY-NC-SA 4.0), sha256-checked
python scripts/prep_criteo.py     # builds the 8 Criteo campaign streams (data/criteo/)
python -m pytest -q tests         # leakage and estimator tests
```

FreshJIT and FreshJIT-2 (`data/freshjit/*.csv`, with `*.meta.json` recording each repository's HEAD) are included in the repository. To re-mine one of them: `python scripts/mine_freshjit.py owner/repo`. The result depends on the repository's current history; the HEAD used is in the meta file.

## Run everything

Every queued job is exported, per experiment, to `experiments/specs/<EXP>.json`.

```bash
for e in E0 E1 E2 E3 E7 E8 E9 E10 E11 E12 E13 E14 E15 E16 E17 E18 E19 E20 E21 E22 E23 E24 E25 E26 E27 E28; do
  python scripts/enqueue_list.py experiments/specs/$e.json 5; done
bash scripts/launch_runner.sh 4            # detached workers; status: python scripts/status.py
```

Expected compute: about 47 CPU-hours for all 4000+ runs on 4 cores. A single run takes from seconds to a few minutes.

Then run the analyses:

```bash
python scripts/final_report.py       # E0-E10: results/statistics.json, results/metrics.json
python scripts/cycle3_analysis.py    # E11-E14
python scripts/cycle4_analysis.py    # E15-E18
python scripts/cycle5_analysis.py    # E19-E22
python scripts/cycle5b_analysis.py   # E23-E24
python scripts/drift_measure.py      # drift measures (tables/drift_measures.csv)
python scripts/cycle6_analysis.py    # E25-E26, half-life sensitivity
python scripts/cycle7_analysis.py    # E27-E28, pooled half-life
python scripts/label_halflife.py     # log-linear half-lives (26 projects)
python scripts/paper_numbers.py      # derived numbers
python scripts/audit_numbers.py      # every number in the paper traced to a result file
python scripts/reproduce_check.py --max 400   # re-run one stored job per experiment x variant and compare
```

## Where each paper table comes from

| Paper | Experiment | File |
|---|---|---|
| Table 1, 2 (project sets, mined repositories) | — | `data/freshjit/*.meta.json`, `data/criteo/meta.json` |
| Table 3 (hypothesis register) | all | `experiments/plan_v*.yaml`, `results/*stats.json` |
| Table 4 (LAW vs ODaSC-kNN) | E1, E8, E12 | `results/round1_analyses.json`, `results/cycle3_stats.json` |
| Table 5 (threshold) | E8, E10 | `results/statistics.json` → `E10_H9_threshold_vs_label_policy` |
| Table 6 (decomposition) | E7, E11 | `tables/cycle3_by_benchmark.csv`, `results/cycle3_stats.json` |
| Table 7 (count-matched) | E25 | `tables/cycle6_E25_count_matched.csv`, `results/cycle6_stats.json` |
| Table 8 (age curve, half-life) | E22, E23, E24 | `tables/cycle5_E22_age_curve.csv`, `tables/cycle5b_*`, `results/cycle5b_stats.json`, `results/label_halflife.json` |
| Table 9, 10 (shuffles) | E13, E16 | `tables/cycle3_E13_mechanism.csv`, `tables/cycle4_E16_graded_drift.csv` |
| Table 11 (Criteo) | E18 | `tables/cycle4_E18_criteo.csv`, `results/cycle4_stats.json` |
| Section 5.2 (timing) | E15, E20 | `tables/cycle4_E15_timing.csv`, `tables/cycle5_E20_timing_x_drift.csv` |
| Section 6 (late window, forgetting, drift measure) | E19, E21, E27 | `results/cycle5_stats.json`, `results/cycle7_stats.json`, `tables/drift_measures.csv` |
| Section 7 (second learner) | E14 | `tables/cycle3_E14_lr_decomposition.csv` |
| Section 8 (inspection, fast feedback) | E26, E28, E17 | `tables/cycle6_E26_inspection.csv`, `tables/cycle7_E28_budget_sweep.csv`, `tables/cycle4_E17_fast_feedback.csv` |
| Appendix B (half-life estimators) | — | `tables/label_halflife.csv`, `tables/cycle6_S1_half_life_nls.csv`, `results/cycle7_stats.json` |
| Appendix C (waiting-time noise) | — | `tables/rq1_waiting_time_tradeoff.csv` (`scripts/rq1_label_noise.py`) |
| Figures 1–4 | — | `figures/fig_count_matched.png`, `fig_age_curve.png`, `fig_dose_response.png`, `fig_budget.png` |

## Pre-registration

Each hypothesis was committed in `experiments/plan_v*.yaml` before its runs, and each analysis script before its results; the git history is the record. The research diary is `journal/ENTRIES/`, every variant tried is in `state/variants_tried.csv`, and decisions are in `state/decisions.md`.

## Licences

The code licence is to be chosen by the authors. The data keep their sources' licences:
- Cabral et al.: "other-open".
- ApacheJIT: Zenodo record.
- Criteo: CC BY-NC-SA 4.0; not redistributed here.
- FreshJIT: derived from public repositories under their own licences; no author identities.

## Reproducibility evidence

A fresh clone of this repository, with all three datasets downloaded and checked by sha256, re-ran one stored job per experiment × variant: 195 jobs covering D1 and E0–E28, with 0 mismatches (`results/reproduce_check_fresh_clone_v2.json`, `logs/fresh_clone_test_v2.log`). Re-mining `pallets/flask` at the commit recorded in `data/freshjit/flask.meta.json` (`python scripts/mine_freshjit.py pallets/flask --rev <head>`) reproduces the committed CSV byte-for-byte.
