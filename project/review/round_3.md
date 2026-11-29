# Review round 3 (2026-11-29, on the rewritten manuscript)

| Reviewer | Focus | Score | Recommendation |
|---|---|---|---|
| R1 | Methodology & statistics | 6/10 | major revision |
| R2 | Novelty & related work | 5/10 | major revision |
| R3 | Clarity, reproducibility, fit, ethics | 6/10 | **minor revision** (major if declarations stay empty) |

Trajectory: round 1 (5, 5, 6), round 2 (6, 6, 6), round 3 (6, 5, 6). **G10: FAIL.**

## Addressed after round 3 (in the manuscript / repository)
- R3.1 generators for Figures 1–4 and Table 6 committed (`scripts/make_figures_tables.py`; Table 6 source regenerates identically).
- R3.5 `mine_freshjit.py --rev`; re-mining flask at its recorded HEAD reproduces the committed CSV byte-for-byte.
- R3.4 Cabral data licence corrected (CC BY-SA 3.0); third-party extracted text untracked (earlier PDFs left for the owner's decision).
- R3.6 hypothesis register completed (H2, H3, H7–H9, H29; no H4).
- R3.9 privacy statement on commit hashes.
- R2.1/R2.2 latency and forgetting literature added (Marrs et al. 2010, 2012; Krempl et al. 2014; Kamei et al. 2013; Tan et al. 2015; Tabassum et al. 2020; Klinkenberg 2004; Ktena et al. 2019); the qualitative finding stated as not new; half-life framed as an estimate of a decay rate that forgetting methods assume.
- R2.3 inspection result framed as confirming HumLa's design.
- R2.6 author order: Crossref lists Yasui first for the KDD 2022 paper; the reviewer's correction was not applied.
- R1.1 the dependence of the confirmatory v-based results on linear returns is stated; count-matched evidence noted as exploratory.
- R1.2 Holm statement corrected (H10, H17, H17b, H22, H24; H23 is an interval prediction).
- R1.3 abstract tags confirmatory vs exploratory claims and reports the smaller ApacheJIT share.
- R1.4 multiplicity and benchmark pooling stated; R1.5/R1.6 censoring caveats; R1.7 H25 relabelled exploratory; R1.8 TOST wording.

## Still open
- Original ODaSC and PBSA baselines (R2.4, R1.8).
- A linearity check for v (reveal random subsets of different sizes within a band) or an age curve built from count-matched recovery (R1.1).
- Benchmark-stratified or mixed-effects versions of the pooled exploratory tests (R1.4); seed-bootstrap CIs per project (R1.9).
- Criteo end-of-stream censoring sensitivity (R1.6).
- Hand-validated SZZ precision sample (R3.8).
- Data Shapley / temporal data valuation citations (arXiv API unavailable for verification).
- Declarations, authors, code DOI and licence (authors).
