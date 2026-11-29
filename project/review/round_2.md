# Review round 2 (2026-11-29, after cycles 3–7)

Three fresh-context reviewers (manuscript, result files and code only) plus a final blind novelty score.

| Reviewer | Focus | Score | Recommendation |
|---|---|---|---|
| R1 | Methodology & statistics | 6/10 | major revision |
| R2 | Novelty & related work | 6/10 | major revision |
| R3 | Clarity, reproducibility, fit, ethics | 6/10 | major revision |
| Blind novelty | five dimensions | 16/25 (3/3/4/3/3) | — |

Round 1 was 5, 5, 6 (major). **G10: FAIL** (needs two consecutive accept/minor rounds).

## MAJOR concerns (merged) and status

| # | Concern | Type | Status |
|---|---|---|---|
| R1.1 | Confirmatory and exploratory evidence mixed: only FreshJIT (H10), FreshJIT-2 (H22/H23) and Criteo (H17/H24) were untouched at hypothesis time; plan_v9–v13 tested the same 26 projects after all earlier results | writing | open: needs a per-hypothesis confirmatory/exploratory table and rewording of abstract/contributions |
| R1.2 / R2.4 / R3.4 | Half-life headline depends on the estimator (18.27 / 48.8 / 67.61 / 68.8 d; Criteo 1.61 / 1.92 / 2.57) and was chosen post hoc; pooled fit has methodological issues (no amplitude, first-band normalisation, arbitrary 730-d midpoint) | writing + analysis | open: report one pre-specified estimator (the log-linear H23/H24 one) as headline, all others in a sensitivity table; add amplitude to pooled fit |
| R1.3 | "Drift" over-claimed: the shuffle also removes short-range clustering (one fix blames several neighbouring commits); direct drift measure failed; residual remains | evidence | open: needs a fix-cluster exclusion control; reword to "temporal dependence" |
| R2.1 / R2.2 | Missing prior work: Dal Pozzolo et al. (TNNLS 2018, feedback vs delayed samples in fraud detection), McIntosh & Kamei (TSE 2018, fix-inducing changes as a moving target), Jimenez et al. (FSE 2019), Gomes et al. (CSUR 2022) | writing | open (references to be opened and added) |
| R2.3 | "First measurement" claims must be scoped to verification latency in JIT-SDP | writing | open |
| R3.1 / R3.2 | README does not reproduce cycle 3–7 tables; fresh-clone check covers only E0–E10 | reproducibility | open |
| R3.3 | Licences (Criteo CC BY-NC-SA; FreshJIT derived from 21 repositories) not stated; no code DOI | declarations | open (authors) |
| R3.5 | Structure: table order, no figures, 400-word abstract, project-set counts (26/32/34) | writing | open |

## MINOR (selected)
R1.4 H14 contrast is nested; R1.5 multiplicity across 13 plans; R1.6 bootstrap and permutation share one RNG stream (CIs 26.09–93.19 vs 26.07–93.0 on re-run); H27/H28 n = 31 not 34; R1.7 undocumented deviations (t-intervals vs bootstrap; equivalence margin; three FreshJIT-2 candidates mined earlier); R1.8 ratio instability; R2.5 Wang 2026 cited from record only; R2.6 several works read as abstracts only; R2.9 reference hygiene; R3.8 no SZZ precision check on FreshJIT; R3.9 more limitations.

## Assessment
Every reviewer credits the protocol (volume-normalised age bands, count matching, same-defect timing, delay-preserving shuffle) and the pre-registration trail. Every reviewer also concludes that the core insight (recent labels matter more under drift) is expected, that the practical payoff is small, and that the half-life headline is unstable. The open items are mostly writing and packaging; they would plausibly move the panel towards minor revision but are unlikely to move differentiation or significance above 3.
