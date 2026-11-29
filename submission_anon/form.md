---
title: "Details for the submission form (do NOT upload this file)"
---

Copy these into the submission system fields. They are kept out of the anonymised manuscript, as double-anonymous review requires.

## Journal

Journal of King Saud University – Computer and Information Sciences (Springer Nature)

## Article type

Original research article

## Title

The half-life of a label: where verification latency costs online just-in-time defect prediction

## Authors and affiliations

1. P. N. Bhargav Teja (first author). School of Computer Science and Engineering, Vellore Institute of Technology, Vellore-632014, Tamil Nadu, India
2. Ragavan K (corresponding author). School of Computer Science and Engineering, Vellore Institute of Technology, Vellore-632014, Tamil Nadu, India. E-mail: ragavan.k@vit.ac.in

## Abstract (247 words)

Online just-in-time defect prediction (JIT-SDP) learns from late labels: a defect-inducing commit is recognised only when a later fix points back at it. Work on this verification latency has proposed label policies but not measured which missing labels cost performance. After a latency-aware weighting method tied the strongest baseline, we measured instead. Partial oracles reveal true labels only for commits of a given age, normalised by or matched on the number of wrong labels corrected. We tested this on 34 software projects from four benchmarks, two mined after the hypotheses were fixed, and on advertising conversion data. On the first mined benchmark (confirmatory), labels younger than 30 days were 7.8% of the wrong labels yet recovered 0.6264 of the ranking gap to an oracle, and per corrected label they were worth more than labels older than 180 days on 8 of 8 projects; on ApacheJIT the young labels held a smaller share (0.3432). The value of a label decayed roughly exponentially, with a half-life of 68.8 days on a second mined benchmark and 2.57 days for advertising conversions, inside pre-registered intervals. With the number of corrected labels held fixed, the gradient persisted on all four benchmarks (exploratory). Destroying the temporal order of the data while keeping every commit's discovery delay removed about two thirds of the latency cost dose-dependently. Spending an inspection budget on new rather than old commits improved ranking much more than decisions. In most projects, latency costs online JIT-SDP mostly through the newest labels.

## Keywords

Just-in-time defect prediction; Verification latency; Online learning; Concept drift; Delayed labels; Software quality

## Statements and declarations

**Funding.** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.

**Competing interests.** The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Author contributions (CRediT).**

- P. N. Bhargav Teja: Conceptualization, Methodology, Software, Data curation, Formal analysis, Investigation, Visualization, Writing – original draft.
- Ragavan K: Supervision, Validation, Writing – review & editing.

**Ethics approval and consent.** Not applicable. Only public data were used and the study involved no human participants.

**Data availability.**

- The Cabral et al. dataset (Zenodo 2591761) and ApacheJIT (Zenodo 5907847) are public.
- The Criteo attribution dataset is available from its publisher.
- The FreshJIT dataset mined for this study, the study plans and all per-run results are provided as supplementary material.

**Code availability.** The code used in this study is available from the corresponding author on reasonable request.

**Use of generative AI.** Generative AI tools were used to assist in the preparation of this work. The authors reviewed, edited and verified all content, including the code, analyses, results and text, and take full responsibility for the content of this article. (This statement also appears in Section 3.6 of the manuscript, as the guidelines require.)
