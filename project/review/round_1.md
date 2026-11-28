# Review round 1 (2026-11-28)

Panel: three reviewer passes with fresh context (manuscript, result files and code only). Full reports are summarised here.

| Reviewer | Focus | Score | Recommendation |
|---|---|---|---|
| R1 | Methodology & statistics | 5/10 | major revision |
| R2 | Novelty & related work | 5/10 | major revision |
| R3 | Clarity, reproducibility, fit, ethics | 6/10 | major revision |

**G10 status: FAIL** (needs two consecutive rounds of accept/minor with no unresolved MAJOR concern).

## Triage of MAJOR concerns

Legend: (a) writing → fixed / claim weakened in manuscript; (b) needs evidence → analysis run (no new simulation) or deferred experiment; (c) rebuttal.

| # | Concern | Type | Action |
|---|---|---|---|
| R1.1 | "Tie"/"converge" claimed from non-significance; no equivalence test | (b) done | `scripts/round1_analyses.py` → `results/round1_analyses.json`: t-interval equivalence vs ±0.02. LAW ≡ ODaSC-kNN-W30 on Cabral-test (CI [-0.0111, 0.013]); NOT shown on ApacheJIT (CI [-0.0272, 0.0376]). Spread CIs: Cabral 0.0202 [0.0149, 0.0304]; ApacheJIT 0.0144 [0.0113, 0.0375]. Manuscript now says "not distinguishable" except where equivalence holds; C2 weakened. |
| R1.2 | C2 grouping defined post hoc; H9 provenance misreported; H9b verdict omitted | (a) fixed | Provenance stated in Sec. 4; H9b result and its fragility reported in Sec. 6.2; C2 grouping labelled exploratory. |
| R1.3 | C3 confounds label age with number of labels corrected | (b) done | Model-free count of false-clean labels each partial oracle corrects (`tables/E7_flipped_labels.csv`). Young-30 corrects a median 0.0814 (Cabral) / 0.1157 (ApacheJIT) of false-clean labels but recovers 0.7559 / 0.3432 of the gap; old-180 corrects 0.6809 / 0.542 and recovers 0.0554 / 0.0909. Recency is not an artefact of volume. Reported as exploratory (Table 8, Figure 2). |
| R1.4 | No deviations table plan_v1→v5 | (a) fixed | Deviations table added (Sec. 4, Table 9). |
| R1.5 | "E7b planned before any E7 result was looked at" unverifiable | (a)+(b) | Statement softened to what the logs show (result files existed on disk but were not analysed; the analysis script printed no E7 statistics before plan_v5 was committed). H5 verdict recomputed on plan_v4 seeds only: identical (Cabral 0.7613 / 0.0404 → supported; ApacheJIT 0.3338 / 0.1015 → refuted). |
| R2.1 | Missing close prior work (Falessi 2021, Ahluwalia 2019, Chen 2014, Tian et al. TOSEM 2026) | (a) fixed | Added to Sec. 2 and the claim table (DOIs Crossref-checked). |
| R2.2 | Tan et al. 2015, Kamei et al. 2013 not cited; PBSA not a baseline | (a) partial / deferred | Kamei 2013 and Tan 2015 DOIs verified via Crossref, but full texts were not opened in this project, so per Rule 1 they are not cited for any specific finding; listed for the authors to add. PBSA (Cabral & Minku) now named; omission as baseline stated as a limitation (deferred experiment). |
| R2.3 | C2 rests on re-implemented ODaSC (kNN stand-in, LightGBM) | (a) + deferred | Renamed ODaSC-kNN throughout; claims restricted to "our implementations"; running the original ODaSC/Hoeffding-tree OOB is deferred (human / next cycle). |
| R2.4 | Overlap with recalibration study (Wang 2026, Zenodo 24527309) understated | (a) fixed | Full reference with author; threshold effect now framed as confirmation, not contribution. |
| R3.1 | Journal fit: general ML lesson missing | (a) fixed | New Sec. 7.1 "Beyond defect prediction". |
| R3.2 | Table order; no figures | (a) fixed | Tables renumbered in order of appearance; 3 figures referenced. |
| R3.3 | Declarations incomplete; AI statement vague | (a) partial | Specific AI-use and ethics statements drafted; author, funding, code DOI remain placeholders for the authors. |
| R3.4 | Third-party full texts tracked in the repository | (c)/human | Not removed automatically (repository owner's decision). FINAL_REPORT flags it: remove `literature/fulltext/` and `literature/pdfs/*.pdf|*.txt` before any public release. |

## MINOR concerns (selected)

- R1.6 small-n percentile bootstrap → t-intervals added for equivalence; remaining CIs labelled percentile bootstrap.
- R1.7 Holm-adjusted p for young-30 vs old-180 reported (0.0039).
- R1.8 within-benchmark correlations reported: commits per 30 d ρ = 0.515 (Cabral, p = 0.128), 0.524 (ApacheJIT, p = 0.183); the density explanation is weaker than the pooled ρ suggested and is now framed as such.
- R1.9 365-day scoring cutoff vs long ApacheJIT delays → limitation (sensitivity run deferred).
- R1.11 abstract now quotes the thresholded comparator (Wait-W30 + threshold, +0.0202, not replicated).
- R1.12 mean seed SD 0.0026 (E1) / 0.0035 (E8) reported; effective n = projects.
- R2.6/2.7 PU-learning link and Yasui & Kato 2022, Li et al. 2021 added.
- R3.5–3.7 README table-to-script map; Cabral sha256 check; dependency notes → partly done (see FINAL_REPORT).
- R3.9 single learner, cutoff and window sensitivity → limitations.

## Deferred experiments (need new compute or new data; not run)

1. Original ODaSC (DenStream) and PBSA as baselines; Hoeffding-tree OOB learner (R2.3, R2.2, R2.9, R3.9).
2. 730-day scoring-cutoff sensitivity (R1.9).
3. Third, untouched benchmark with discovery times to test the density conjecture and C3 (R2.5).
