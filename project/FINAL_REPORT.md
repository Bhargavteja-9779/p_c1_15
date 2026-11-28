# FINAL REPORT — honest exit after cycle 2

*Written 2026-11-28. Branch `claude/dazzling-franklin-71d6ob` of the project repository.*

## Why the loop stopped

The loop stopped at the end of cycle 2 with gates G3, G5, G6 and G10 unmet. No formal ceiling was reached (26.91 of 120 CPU-hours; 2 of 12 cycles; 0 of 3 pivots). I stopped early under Rule 11, for the reason logged in `state/decisions.md` (2026-11-28):

- The method claim failed on both available benchmarks.
- The only next step with a credible novelty path is to test the commit-density explanation of the decomposition result. That test needs fresh projects with defect-discovery times.
- Every public JIT-SDP dataset with discovery times that I found has now been used (Cabral et al. 14 projects; ApacheJIT 8 projects).
- Continuing on these data would add forking paths rather than evidence.

The project is resumable. Section "What a human needs to do" below explains how.

## (i) Gates

| Gate | Status | Evidence |
|---|---|---|
| G1 Journal | pass (marginal) | JKSU-CIS (Springer Nature). Median Accepted − Received is 71 d (12-month window) and 74 d (24-month window), against a 72-day rule. The 2025 quartile is UNVERIFIED. See `journal_selection/selected_journal.md`. |
| G2 Prior art | pass | 48 papers opened, 100 queries, claim table C1–C4 (`state/novelty_ledger.json`, manuscript Sec. 2) |
| G3 Novelty ≥ 20/25 | **fail** | Self 12/25, blind reviewer 13/25, so 12 counts |
| G4 Baselines | pass (caveat) | Same protocol and same dev tuning budget for all methods. Our ORB-W90 scores 0.6584 against a published ORB average of 63.02%. ODaSC is a kNN re-implementation, not the original. |
| G5 Main result | **fail** | LAW vs ODaSC-kNN-W30: +0.0009, CI [-0.0086, 0.0114] (Cabral test); +0.0052, CI [-0.0208, 0.0295] (ApacheJIT) |
| G6 Ablation | **fail (borderline)** | The truncation-corrected estimator adds only 0.0026 G-mean (Holm p = 0.0195): detectable, but practically negligible |
| G7 Generalisation | pass (limitation stated) | Two benchmarks. C3 holds on only one of them, and the paper says so. |
| G8 Leakage | pass | `tests/test_no_future.py`, project-level dev/test split, commit-time features |
| G9 Reproducibility | pass | Fresh clone + Zenodo download + README commands: 97 of 97 re-run jobs identical (`results/reproduce_check_fresh_clone.json`) |
| G10 Review | **fail** | Round 1: 5/10, 5/10 and 6/10, all "major revision" (`review/round_1.md`) |
| G11 Number audit | pass | `scripts/audit_numbers.py`: 731 numbers checked, 0 unmatched |

## (ii) Best verified results (all from `results/statistics.json`, `results/metrics.json`, `results/round1_analyses.json`)

1. **The proposed method (LAW) does not beat the strongest baseline.**
   - Cabral test (10 projects × 5 seeds): LAW 0.6961 G-mean vs ODaSC-kNN-W30 0.6952. The two are equivalent within ±0.02 (t-interval [-0.0111, 0.013]).
   - ApacheJIT (8 projects × 5 seeds): LAW 0.7259 vs ODaSC-kNN-W30 0.7207. They cannot be told apart.
   - Against Wait-W30 given the same threshold: +0.0202 on Cabral (Holm p = 0.0195), not replicated on ApacheJIT (+0.004).
2. **Ablation.** The latency-corrected threshold is the dominant component (+0.0798). The truncation-corrected estimator adds only +0.0026.
3. **Label policies are hard to tell apart once the newest negatives are handled.**
   - Spread of mean G-mean: 0.0202 on Cabral, 0.0144 on ApacheJIT.
   - The oracle with immediate labels stays 0.0514 AUC (Cabral) and 0.0602 AUC (ApacheJIT) above the best policy.
4. **Where the ranking cost sits (pre-registered H5).**
   - Cabral test: the labels of the last 30 days recover a median 0.7559 of the AUC gap; labels older than 180 days recover 0.0554. Supported (Holm p = 0.0039).
   - ApacheJIT: 0.3431 vs 0.0909. Refuted.
5. **Exploratory label-count check (added after review round 1).**
   - The last 30 days hold only 8% (Cabral) / 12% (ApacheJIT) of the wrong labels, yet recover 76% / 34% of the gap.
   - Old labels make up 68% / 54% of the wrong labels and recover 6% / 9%.
   - So per label, recent labels are worth far more on both benchmarks.
6. **Waiting barely denoises.** Going from W = 0 to W = 90 reduces false-clean training negatives only slightly, for example 0.125 → 0.1193 on tomcat.
7. **Inspection budget (dev only).** Choosing commits by uncertainty did not beat HumLa-style top-risk inspection (H7 refuted).

## (iii) Honest novelty score

12/25 (self: differentiation 2, mechanism 2, evidence 3, breadth 3, significance 2). The blind reviewer gave 13/25. The label-count analysis made C3 stronger after the score was recorded, but it is post hoc and does not change the score.

## (iv) What a human needs to do

1. **Decide on the scientific path.** Two options:
   - (a) Submit the paper as an honest empirical and negative-result study to a venue that values this kind of work. JKSU-CIS fit is weak (reviewer R3), and an SE venue (EMSE, JSS, IST) may fit better.
   - (b) Run cycle 3 to strengthen C3. For that, mine 5–10 new projects with fix-linked discovery times (for example PyDriller + SZZ on Apache or GitHub projects not in Cabral or ApacheJIT), and pre-register before running: "per corrected label, young-30 labels recover more of the AUC gap than old-180 labels" and the density hypothesis. Then run `experiments/specs/E7.json`-style jobs once.
2. **Deferred experiments from review round 1:**
   - run the original ODaSC (DenStream / Hoeffding tree) and PBSA as baselines;
   - add a Hoeffding-tree OOB learner;
   - add a 730-day scoring-cutoff sensitivity check.
3. **Before any public release, remove third-party full texts:** `literature/fulltext/`, `literature/pdfs/*.pdf` and `literature/pdfs/*.txt` are publisher content tracked in git. Also consider shipping a clean package without the agent-operation files (`MASTER_PROMPT.md`, `BOOTSTRAP_PROMPT.txt`, `HANDOFF.md`, `state/`).
4. **Fill in the declarations:** authors, affiliations, funding, competing interests, author contributions, a code-archive DOI, and what the humans verified (AI-use statement).
5. **Verify the 2025 JCR quartile** of JKSU-CIS (UNVERIFIED; Clarivate is paywalled). Note the 72-day turnaround rule is met only marginally.
6. **Kamei et al. 2013 and Tan et al. 2015** are verified via Crossref but were not opened. Cite them after reading.

## (v) What we learned (story-style summary, from `journal/ENTRIES/`)

- **The starting idea.** I began by thinking that the waiting-time rule wastes the freshest data. I borrowed a remedy from online advertising: weight each recent "clean" commit by the chance that it hides an undiscovered defect, using a delay distribution corrected for truncation.
- **Development data.** It ranked commits well but chose a poor decision threshold. A latency-aware threshold fixed that, and it fixed the baselines too.
- **Held-out projects.** The method tied ODaSC. The estimator I thought was new did almost nothing.
- **Fresh benchmark.** It tied everything.
- **The turn.** The oracle with immediate labels was still clearly better at ranking, even though every policy chose similar thresholds. So I asked which missing labels cause that ranking gap. On development projects, and then on the 10 held-out Cabral projects, the answer was the labels of the last month. On ApacheJIT it was not.
- **Review round 1.** A reviewer suspected the effect was just label volume. Counting the labels showed the opposite: on both benchmarks a few recent labels carry most of the cost. How much of the total they carry differs between benchmarks, for reasons I could only partly explain.
- **What to do next.** The honest next step is a fresh benchmark, which I could not obtain here.
- **Variants.** Every variant tried is in `state/variants_tried.csv` (77 rows); every failure is in the journal (35 entries).

## Locations

- Manuscript: `paper/manuscript.md`
- Reviews: `review/round_1.md`
- Results: `results/` (`raw_results.jsonl` canonical; `statistics.json`, `metrics.json`, `paper_numbers.json`, `round1_analyses.json`)
- Tables and figures: `tables/`, `figures/`
- Plans: `experiments/plan_v1..v5.yaml`, job specs in `experiments/specs/`
- Diary: `journal/ENTRIES/`; decisions: `state/decisions.md`; gates: `state/gates.json`; prior art: `state/novelty_ledger.json`, `literature/`
