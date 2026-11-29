# FINAL REPORT: status after cycle 7 (novelty plateau)

*Updated 2026-11-29. Branch `claude/dazzling-franklin-71d6ob`. The cycle-2 version of this report is in git history.*

## Where the loop stands

The owner asked the loop to continue until novelty reached 20/25. Cycles 3–7 were run for that purpose. The blind novelty score, from a reviewer with fresh context each cycle and with the lower of the blind and self scores counted, went:

| After cycle | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| Blind score (/25) | 13 | 16 | 17 | 18 | 17 | 16 |
| Self score (/25) | 12 | 18 | 19 | 20 | 20 | 18 |

**20/25 was not reached.** The pattern is consistent across reviewers:
- **Credited.** The measurement protocol (volume-normalised age-band oracles, count matching, a same-defect timing contrast, a delay-preserving drift shuffle) and the pre-registration trail.
- **Capped at 3.** Differentiation and significance. The core insight, that recent labels matter more under drift, is expected from prior work (Csaba et al. 2024, Castellani et al. 2022, Valavi et al. 2022, Dal Pozzolo et al. 2018, McIntosh & Kamei 2018), and the measured practical gain is small.

Under Section 6.5 a pivot is allowed only when the score is ≤ 14, so the protocol does not permit one. Further cycles on this topic would add variants without a credible path to 20 (Rule 11). The loop is **paused for the owner's decision** (`state/agent_state.json` status `PAUSED_FOR_OWNER`).

Compute: 46.99 of 120 CPU-h; cycle 7 of 12; pivots 0 of 3.

## Gates (`state/gates.json`)

| Gate | Status |
|---|---|
| G1 Journal | pass (marginal: JKSU-CIS, median turnaround 71–74 d) |
| G2 Prior art | pass (54 papers opened, 100+ queries, claim table) |
| G3 Novelty ≥ 20 | **fail**: final blind 16/25 |
| G4 Baselines | pass (caveat: ODaSC is a kNN re-implementation) |
| G5 Main result | **fail** for the method (LAW ties ODaSC-kNN on 3 benchmarks); the re-scoped empirical claims are supported on untouched data |
| G6 Ablation | fail (borderline) for LAW |
| G7 Generalisation | pass (34 software projects in 4 benchmarks + Criteo; 2 learners + a sliding window) |
| G8 Leakage | pass |
| G9 Reproducibility | pass for E0–E10 (97/97 fresh-clone re-runs identical); cycles 3–7 not yet in the fresh-clone check |
| G10 Review | **fail**: round 1 (5, 5, 6) and round 2 (6, 6, 6), all major revision |
| G11 Number audit | pass (772 numbers, 0 unmatched) |

## Verified results

### Confirmatory: hypothesis fixed before the data were touched
- **H10 (FreshJIT, mined after the hypothesis).** Per corrected label, labels younger than 30 days were worth more than labels older than 180 days on 8/8 projects: median 6.4272 vs 0.1049, p = 0.0039.
- **H22/H23 (FreshJIT-2, mined after the prediction).** The age curve was monotone, median Spearman ρ = −1 (p = 0.0039). The label half-life was 68.8 days with the log-linear fit, inside the pre-registered 20–120-day interval.
- **H17/H24 (Criteo post-click conversion, 8 campaigns).** The same per-label pattern held on 8/8 campaigns (p = 0.0039), with a log-linear half-life of 2.57 days (predicted < 7).

### Pre-registered, but on projects already used before
These are the 26 Cabral-test and ApacheJIT projects.
- **H14.** Revealing the same long-dormant defects at commit time vs at 180 days: 0.056 vs 0.0029 AUC, 26/26 projects.
- **H12/H15.** Destroying temporal structure while keeping each commit's delay removes about two thirds of the latency cost, with a monotone dose-response.
- **H25.** Count-matched oracles keep the age gradient: ρ = −1 on all four software benchmarks, 34 projects.
- **H26.** With an equal 5% inspection budget, inspecting new commits beat inspecting old ones (ROC-AUC, 30/34), but added only +0.0039 G-mean over ODaSC.

### Refuted
- **LAW.** The proposed weighting method tied ODaSC-kNN on 3 benchmarks.
- H5 on ApacheJIT; H11 (commit density); H18b (learning-curve explanation of the residual); H27 and H28 (a direct drift measure does not explain differences between projects); H30 (budget sweep, effort-aware recall).
- **Dead end.** Early rework signals as proxy labels (development data only).

## What a human needs to decide

1. **Accept the plateau and finish the paper (recommended).** This is an honest, carefully controlled empirical study, not a strong-Q1 novelty. Round-2 work is mostly writing and packaging:
   - label each claim confirmatory or exploratory;
   - pick one pre-specified half-life estimator for the headline and move the rest to a sensitivity table;
   - add a fix-cluster exclusion control for the "drift" reading (R1.3);
   - add the missing prior work (Dal Pozzolo 2018, McIntosh & Kamei 2018, Jimenez 2019, Gomes 2022);
   - rewrite the README pipeline and extend the fresh-clone check to cycles 3–7;
   - state the licences (Criteo CC BY-NC-SA; FreshJIT per-repository licences);
   - add figures.

   That would plausibly move reviewers towards minor revision. An empirical SE venue (EMSE, JSS, IST) fits better than JKSU-CIS.
2. **Override the pivot rule and start a new topic.** This needs a new journal-scope topic, new data and several cycles, with no guarantee of reaching 20/25.
3. **Before any public release**, remove third-party full texts (`literature/fulltext/`, `literature/pdfs/*.pdf|*.txt`) and fill in the authors, funding, competing-interest and AI-use declarations, plus a code DOI.

## Story (from `journal/ENTRIES/`, 65 entries; `state/variants_tried.csv`, 91 rows)

- **The first idea.** I set out to make online defect prediction cope with late labels by borrowing a weighting trick from online advertising.
- **It failed.** The method tied the strongest baseline on three benchmarks, and its new estimator did nothing.
- **The turn.** An oracle with immediate labels ranked clearly better while deciding about as well. So I measured which missing labels carry the cost.
- **What held.** On a benchmark mined only after the hypothesis was written, and then on a second one and on advertising data, labels from the last few weeks were worth an order of magnitude more per label than old ones. This held when the number of corrected labels was held fixed.
- **Why.** Shuffling time while keeping every delay removed most of the cost, with a dose-response.
- **What did not hold.** A direct drift measure did not explain differences between projects, my learning-curve explanation of the residual failed, and spending labels on new commits helped only a little in practice.
- **The verdict.** Every reviewer found the protocol new and the insight expected.
