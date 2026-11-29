---
title: "The half-life of a label: where verification latency costs online just-in-time defect prediction"
---


**P. N. Bhargav Teja**^a^ and **Ragavan K**^a,\*^

^a^ School of Computer Science and Engineering, Vellore Institute of Technology, Vellore-632014, Tamil Nadu, India

^\*^ Corresponding author: Ragavan K (ragavan.k@vit.ac.in)

## Abstract

Online just-in-time defect prediction (JIT-SDP) learns from late labels: a defect-inducing commit is recognised only when a later fix points back at it. Work on this verification latency has proposed label policies but not measured which missing labels cost performance. After a latency-aware weighting method tied the strongest baseline, we measured instead. Partial oracles reveal true labels only for commits of a given age, normalised by or matched on the number of wrong labels corrected. We tested this on 34 software projects from four benchmarks, two of them mined for this study after the hypotheses were fixed, and on advertising conversion data. Confirmatory: on the first mined benchmark, labels younger than 30 days were 7.8% of the wrong labels yet recovered 0.6264 of the ranking gap to an oracle, and per corrected label they were worth more than labels older than 180 days on 8 of 8 projects; on ApacheJIT the young labels held a smaller share (0.3432). The value of a label decayed roughly exponentially, with a half-life of 68.8 days on a second mined benchmark and 2.57 days for advertising conversions, inside pre-registered intervals. Exploratory: with the number of corrected labels held fixed, the gradient persisted on all four benchmarks. Destroying the temporal order of the data while keeping every commit's discovery delay removed about two thirds of the latency cost dose-dependently. Spending an inspection budget on new rather than old commits improved ranking much more than decisions. In most projects, latency costs online JIT-SDP mostly through the newest labels.

**Keywords:** Just-in-time defect prediction; Verification latency; Online learning; Concept drift; Delayed labels; Software quality

## 1 Introduction

### 1.1 The problem

JIT-SDP flags risky commits at commit time so that reviewers can look at them first. In practice the model is retrained online on past commits, using whatever labels are known at that moment. A defect-inducing commit, however, is recognised only when a later bug fix is traced back to it. In the 14 projects of Cabral et al. (2019), median commit-to-discovery delays range from 16 days (brackets) to 416 days (spring-integration). At any moment many commits that look clean are defect-inducing, and the model learns from these false-clean labels.

### 1.2 What people do

The established remedy is a waiting time: a commit is trusted as clean only after W days (Cabral et al. 2019). ODaSC (Song et al. 2022) adds a feature-space confidence for these clean labels. HumLa (Song et al. 2023) lets developers inspect flagged commits. Studies of dormant defects (Chen et al. 2014; Ahluwalia et al. 2019; Falessi et al. 2021) emphasise defects that stay hidden for long. McIntosh and Kamei (2018) show that JIT models trained on older changes lose accuracy and recommend retraining on recent data. These works choose how to treat provisional negatives or how often to retrain. They do not measure which missing labels the model needs.

### 1.3 Our first idea, and why it failed

We borrowed a remedy from delayed-feedback modelling in online advertising (Chapelle 2014). The idea: keep every recent commit, but weight its provisional clean label by the probability that it hides an undiscovered defect, estimated from its age and a truncation-corrected discovery-delay distribution (latency-aware weighting, LAW). We tuned LAW and six baselines on four development projects with equal budgets, froze it, and tested it on three benchmarks with five pre-fixed seeds. It never beat our ODaSC-inspired baseline (Section 4). Its truncation-corrected estimator added 0.0026 G-mean. Most of its development-set advantage came from a latency-corrected decision threshold, which helped the baselines as much once they were given it.

### 1.4 The turn

An oracle with immediate true labels was barely better at deciding but clearly better at ranking. On the first benchmark its G-mean was 0.0187 above LAW, while its ROC-AUC was 0.0514 above the best policy. The remaining cost of latency is in what the model learns, so we asked which missing labels carry that cost.

### 1.5 Contributions

We separate confirmatory evidence, where the hypothesis was fixed before the data were touched, from exploratory evidence (Table 3).

1. **A measurement protocol for latency cost.** It has four parts: partial oracles by label age, normalised by the share of wrong labels each corrects; count-matched oracles; a same-defect timing contrast; and a shuffle that destroys temporal structure while keeping each commit's discovery delay (Section 3.4). Code is released.
2. **Recent labels carry the cost (confirmatory).** On a benchmark mined after the hypothesis was fixed, labels younger than 30 days were worth more per corrected label than labels older than 180 days on 8 of 8 projects. The same held on 8 of 8 advertising campaigns (Tables 6 and 11). With the number of corrected labels held fixed, the age gradient held on all four software benchmarks (exploratory on three of them; Table 7).
3. **The half-life of a label (confirmatory).** The value of a corrected label falls roughly exponentially with age. The pre-specified log-linear half-life was 68.8 days on a second mined benchmark and 2.57 days on advertising conversions, both inside pre-registered intervals (Table 8, Figure 2).
4. **Dependence on temporal order (exploratory).** Destroying the temporal order of the data while keeping latency intact removes most of the latency cost and halves the recency advantage, with a dose-response (Tables 9 and 10, Figure 3). A direct drift measure did not explain differences between projects.
5. **A negative result.** A delayed-feedback weighting method does not beat our ODaSC-inspired re-implementation on three benchmarks (Table 4); the original ODaSC and PBSA were not run.
6. **FreshJIT.** We release 21 mined repositories with commit-time change metrics and fix-linked discovery times; 16 met the inclusion rules and were used.

## 2 Related work

**Verification latency.** Marrs, Hickey and Black (2010, 2012) studied the impact of latency on online classification under concept drift and the use of time stamps to handle it, and Krempl et al. (2014) list verification latency among the open challenges of stream mining. Kamei et al. (2013) established JIT quality assurance; Tan et al. (2015) studied online defect prediction with a realistic gap between training and test data, and Tabassum et al. (2020) used waiting-time labelling for cross-project online JIT-SDP. Cabral et al. (2019) introduced waiting-time labelling and ORB. Cabral and Minku (2023) show that drift combined with latency impairs online JIT-SDP and propose PBSA. Song, Minku and Yao (2023b) study the validity of retrospective evaluation under waiting. ODaSC (Song et al. 2022) relabels low-confidence clean examples. HumLa (Song et al. 2023) and its revisit by Liu et al. (2025) add human inspection of flagged commits. Tian, Song and Su (2026) couple JIT-SDP with code testing. None measures which missing labels carry the predictive cost.

**Ageing of defect data.** McIntosh and Kamei (2018) find that JIT models' AUC and Brier score "drop considerably one year after being trained" and that the importance of change properties fluctuates. Studies of dormant defects (Chen et al. 2014; Ahluwalia et al. 2019; Falessi et al. 2021) show that long-hidden defects mislabel training data in release-based prediction. Jimenez et al. (2019) show that realistic labelling changes conclusions in vulnerability prediction. Our results are consistent with McIntosh and Kamei's: old labelled data matter little for the current model. We add a measurement of the missing labels themselves.

**Delayed labels and freshness outside software engineering.**

- *Fraud detection.* Dal Pozzolo et al. (2018) note that "investigators' feedbacks are the most recent supervised information". They train separate classifiers on these feedbacks and on delayed supervised samples.
- *Conversion-rate prediction.* Chapelle (2014) introduced the weight that LAW uses, and Ktena et al. (2019), FSIW (Yasui et al. 2020), ES-DFM (Yang et al. 2021), DEFER (Gu et al. 2021), DEFUSE (Chen et al. 2022), ULC (Wang et al. 2023) and Yasui and Kato (2022) refine or reweight it. Li et al. (2021) and Gao and Yang (2022) combine models for different delay windows.
- *Streams and continual learning.* Csaba et al. (2024) show that accuracy falls with label delay. Castellani et al. (2022) weight labels by arrival time in active learning under latency. Žliobaitė (2010), Grzenda et al. (2020) and Gomes et al. (2022) study detection, evaluation and semi-supervised learning with delayed labels.
- *Value of data over time.* Valavi et al. (2022) show that the value of training data declines with age.

Forgetting mechanisms assume that the value of an example decays with its age: exponential example weighting (Klinkenberg 2004) and fading factors in prequential evaluation build this in. Together these works establish that fresh labels and data matter under drift; the qualitative finding that recent labels matter is therefore not new. Our contribution is not that insight, and the label half-life is an estimate of a decay rate that this literature assumes. It is a protocol that measures, for verification latency, how much each missing label is worth by age, with label volume, label identity and temporal structure controlled, and confirmatory tests on data mined after the hypotheses.

**Recalibration and truncation.** Wang (2026; replication-package record only) compares recalibration with retraining for JIT-SDP on ApacheJIT. The reverse-time estimator we used for LAW comes from nowcasting (Lagakos et al. 1988; Kalbfleisch and Lawless 1989; Höhle and an der Heiden 2014). LAW's weight is a positive-unlabeled label frequency in the sense of Elkan and Noto (2008).

**Claim → closest prior work → difference.**

| Claim | Closest prior work | Difference |
|---|---|---|
| Protocol | Delay-window models (Gao and Yang 2022; Li et al. 2021); permutation of streams (Žliobaitė 2010) | Partial oracles by label age with volume normalisation and count matching; same-defect timing contrast; a shuffle that keeps each example's delay |
| Recent labels carry the cost (qualitatively known) | Marrs et al. 2010; Dal Pozzolo et al. 2018; Csaba et al. 2024; Castellani et al. 2022; McIntosh and Kamei 2018 | A quantified per-label measurement under verification latency, with volume and identity controls, confirmed on data mined after the hypothesis |
| Label half-life | Klinkenberg 2004 and fading factors (assumed exponential decay); Valavi et al. 2022 (value of data by age) | A measured decay rate of the value of missing labels, predicted and confirmed on new data in two domains |
| Dependence on temporal order | Cabral and Minku 2023 | Delay-preserving shuffle with dose-response; direct drift measure reported as not explanatory |
| LAW does not help | Song et al. 2022 | Negative result on three benchmarks with pre-fixed seeds |

## 3 Study design

### 3.1 Data

**Table 1. Project sets.**

| Set | Projects | Source | Role |
|---|---|---|---|
| Development | 4 (fabric, neutron, nova, sentry) | Cabral et al. 2019 | method tuning and diagnostics only |
| Cabral test | 10 | Cabral et al. 2019 (Zenodo 2591761) | method confirmation; then exploratory decomposition |
| ApacheJIT | 8 | Keshavarz and Nagappan 2022 (Zenodo 5907847) | method replication; then exploratory decomposition |
| FreshJIT | 8 | mined (plan_v6) | confirmatory test of H10 |
| FreshJIT-2 | 8 | mined (plan_v11) | confirmatory test of H22, H23 |
| Criteo | 8 campaigns | Diemert et al. 2017 | confirmatory tests of H17, H24 |

"26 projects" in the text means Cabral test, ApacheJIT and FreshJIT; "34" adds FreshJIT-2. Some analyses use fewer projects when a project lacks the required data, and we state this where it happens.

**Cabral et al.** The artifact has 14 GitHub projects with 14 Kamei change metrics, commit times and discovery times. A seeded draw before modelling split it into the development and test sets.

**ApacheJIT.** We used the 8 Apache projects with at least 2000 commits that do not overlap the Cabral test set. Discovery time is the earliest linked fix date. ApacheJIT is a curated sample, not a full history, and its 'lt' metric is unavailable.

**FreshJIT and FreshJIT-2 (this study).** We mined repositories with a Commit Guru-style procedure, the approach used to build the Cabral data:

- *Commits and fixes.* Non-merge commits are ordered by author time. A fix commit is one whose message matches a bug-fix keyword pattern.
- *Defect-inducing commits (SZZ).* The lines each fix deletes or modifies in source files are blamed on its parent (git blame -w). Blank and comment-only lines are ignored, and fixes touching more than 50 source files are skipped.
- *Discovery time.* The earliest fix blaming a commit.
- *Metrics.* The 14 Kamei metrics, computed from history up to each commit.

Candidate lists and the inclusion rule (≥ 2500 commits, ≥ 5 years, ≥ 300 defect-inducing commits; first 8 in list order) were committed before mining. Two exceptions: FreshJIT-2 includes three repositories whose commit counts had been seen when mining the first batch, and no model had been run on them. Five candidates failed the rule (gson, click, axios, koa, retrofit). Table 2 lists the 16 used repositories. The fix-to-SZZ ratio varies (e.g. flask: 863 keyword fixes, 432 with blameable source changes). We did not validate fix precision by hand (Section 10).

**Table 2. Mined repositories (Supplementary File S2).**

| Repository | Set | Commits | Defect-inducing | Keyword fixes | Fixes blamed | Years |
|---|---|---|---|---|---|---|
| flask | FreshJIT | 3832 | 459 | 863 | 432 | 16.57 |
| requests | FreshJIT | 4884 | 583 | 687 | 500 | 15.7 |
| tornado | FreshJIT | 4236 | 748 | 676 | 612 | 17.21 |
| celery | FreshJIT | 12598 | 2147 | 2493 | 1808 | 17.6 |
| okhttp | FreshJIT | 4667 | 836 | 509 | 415 | 15.51 |
| express | FreshJIT | 5701 | 769 | 719 | 576 | 17.35 |
| mocha | FreshJIT | 3678 | 649 | 805 | 515 | 15.24 |
| jekyll | FreshJIT | 9870 | 913 | 1006 | 495 | 17.98 |
| sinatra | FreshJIT-2 | 3739 | 574 | 706 | 443 | 19.19 |
| scrapy | FreshJIT-2 | 9663 | 1677 | 1644 | 1213 | 18.42 |
| redis-py | FreshJIT-2 | 2819 | 597 | 625 | 568 | 17.06 |
| aiohttp | FreshJIT-2 | 13688 | 1989 | 2476 | 1721 | 13.16 |
| pytest | FreshJIT-2 | 13322 | 2959 | 2958 | 2234 | 19.85 |
| fastify | FreshJIT-2 | 4505 | 898 | 1003 | 659 | 10.17 |
| black | FreshJIT-2 | 2528 | 368 | 561 | 414 | 8.71 |
| junit5 | FreshJIT-2 | 11181 | 885 | 903 | 514 | 11.48 |

**Criteo.** The Criteo attribution dataset (Diemert et al. 2017; 30 days of display-advertising traffic; CC BY-NC-SA 4.0) was used for post-click conversion:

- *Rows and labels.* Clicked impressions only. The label is conversion within 30 days, and the discovery time is the conversion timestamp.
- *Features.* Nine categorical context variables, coded in order of first appearance so that no future information enters, plus cost and time since last click. Post-outcome columns were excluded.
- *Streams.* The 8 campaigns with the most conversions (39442–194847 clicks; median conversion delays 0.003–6.8 days).
- *Fixed in advance.* All of this was fixed in a versioned study plan (Supplementary File S1) before the file was downloaded.

### 3.2 Online simulation

A class-balanced LightGBM (150 trees) is retrained every 100 commits after a 500-commit warm-up, on the labels observable at that time. A commit counts as positive only if its defect has been discovered by then. Predictions are made at commit time and scored against final labels. The last 365 days of each software project are excluded from scoring. Criteo streams are retrained every 2% of the stream after a 5% warm-up. No statistic uses future data; an automated test checks that future discoveries cannot change past predictions.

### 3.3 Label policies and thresholds

- **Oracle:** true labels immediately (an upper bound).
- **Nowait:** observed labels at face value.
- **Wait-W:** clean labels trusted after W days.
- **ORB-W:** Wait-W with class-weight boosting.
- **ODaSC-kNN-W:** our ODaSC-inspired re-implementation. A low-confidence clean label, judged from its 50 nearest labelled neighbours instead of DenStream micro-clusters, counts as both classes. It uses the same LightGBM learner as every other policy.
- **LAW:** each provisional negative of age a is split into a positive copy weighted q = p·S(a)/(1 − p + p·S(a)) and a negative copy weighted 1 − q. Here S(a) is the truncation-corrected probability that a defect is still undiscovered at age a, and p is the model's de-biased risk.

The threshold is either 0.5 or a latency-corrected threshold that maximises G-mean over recent scored commits, with not-yet-found commits weighted by S(a). Every baseline was offered the same threshold.

### 3.4 Measurement protocol

- **Age-band oracles.** At each update, reveal true labels only for commits whose age lies in a band. Let rec(o) = (AUC(o) − AUC(nowait)) / (AUC(oracle) − AUC(nowait)) be the share of the ranking gap recovered. Let share(o) be the mean share of false-clean labels the oracle corrects, computed from the data without a model. The value per corrected label is v(o) = rec(o)/share(o).
- **Count-matched oracles.** At each update every band oracle corrects exactly k randomly chosen false-clean labels, where k is the smallest band count. This avoids the ratio and any assumption of linear returns. A random-age oracle with the same k is the reference.
- **Same-defect timing contrast.** For the defects whose natural delay exceeds 180 days, reveal exactly these commits at commit time or at age 180 days. The early condition also contains the late one's labels, so the contrast measures the value of these labels while they are young.
- **Delay-preserving shuffle.** Permute the (features, label) pairs in time, globally or within blocks of 500 or 2000 commits. The time grid is kept, and each moved commit keeps its own discovery delay. Latency, class balance and the delay distribution are unchanged; temporal dependence is removed. That covers drift as well as short-range clustering of labels, since one fix often blames several neighbouring commits.
- **Label half-life.** The value per corrected label is regressed on band midpoint with a log-linear fit (bands with non-positive value dropped), and the half-life is ln 2 divided by the slope. This estimator was fixed before H23 and H24. Other estimators are in Appendix B.

### 3.5 Pre-registration and statistics

Every hypothesis was recorded in a time-stamped, versioned study plan before the runs that test it, and every analysis script before the results it analyses (Supplementary File S1). Table 3 lists all hypotheses and whether their data were untouched when the hypothesis was written. The plan deviations are in Appendix A.

Seeds 100–104 (100–102 or 100–101 for controls) were fixed before any run. The seed SD of G-mean is about 0.003, so the effective sample is the number of projects.

Tests are paired Wilcoxon signed-rank tests over projects, one-sided where pre-registered, with Holm correction within each plan. With 8 projects the smallest attainable p is 0.0039. The confirmatory tests with p-values (H10, H17, H17b, H22, H24; each p = 0.0039 with 8 units) remain below 0.05 after Holm correction over these five (0.0195); H23 is an interval prediction without a p-value. Across the study about 30 hypotheses were tested in 13 plans, several of them written after internal reviews of earlier results, and exploratory tests pool projects from different benchmarks without modelling benchmark clustering. Exploratory results are reported with raw p-values and should be read as such.

The confirmatory tests use the value per corrected label v, which assumes that recovery grows linearly with the number of corrected labels. If returns diminish, v favours small bands, and the young bands are small. The count-matched analysis (Table 7) does not rely on this assumption and shows the same gradient, but it was run on projects that had already been analysed. The confirmatory age-curve and half-life results are therefore conditional on approximately linear returns.

**Table 3. Hypothesis register (pre-registered tests; confirmatory = data untouched when the hypothesis was written).**

| Hypothesis | Data | Status | Result |
|---|---|---|---|
| H1 LAW beats best baseline by ≥ 0.02 | Cabral test | confirmatory | refuted |
| H6 replication | ApacheJIT; FreshJIT | confirmatory | refuted (ties) |
| H2 policy differences are mostly operating-point differences | dev | exploratory | supported |
| H3 rate-matching threshold | dev | exploratory | refuted |
| H7, H8 uncertainty-based inspection; inspection gain > policy spread | dev | exploratory | refuted |
| H9a, H9b threshold gain per policy; spread < gain | ApacheJIT | exploratory | refuted; narrowly supported |
| H5 young-30 recovers ≥ 0.5, old-180 ≤ 0.2 | Cabral test / ApacheJIT / FreshJIT | exploratory / confirmatory / confirmatory | supported / refuted / supported |
| H10 per-label value young-30 > old-180 | FreshJIT | confirmatory | supported (8/8) |
| H11 commit density explains share | 26 projects | exploratory | refuted |
| H12, H12b shuffle reduces advantage and cost | 26 projects | exploratory | supported |
| H13 second learner | 26 projects | exploratory | supported at the criterion boundary |
| H14 same-defect timing | 26 projects | exploratory | supported |
| H15, H15b graded dose-response | 26 projects | exploratory | supported |
| H16 fast feedback | 26 projects | exploratory | supported |
| H17, H17b Criteo per-label value; shuffle | Criteo | confirmatory | supported |
| H18a late-window scoring | 26 projects | exploratory | supported |
| H18b learning-curve explanation of residual | 26 projects | exploratory | refuted |
| H19 timing × shuffle | 26 projects | exploratory | supported |
| H20 forgetting learner | 26 projects | exploratory | supported |
| H21 age curve | 26 projects | exploratory | supported |
| H22, H23 age curve; half-life in 20–120 days | FreshJIT-2 | confirmatory | supported |
| H24 Criteo age curve; half-life < 7 days | Criteo | confirmatory | supported |
| H25a, H25b count-matched gradient; young > random | 34 projects | exploratory | supported |
| H26a, H26b equal-budget inspection | 34 projects | exploratory | supported (small effect) |
| H27, H28 drift measure predicts advantage | 31 projects | exploratory | refuted |
| H29 drift per day larger for Criteo | Criteo, software | descriptive only | not tested |
| H30 20% budget, effort-aware recall | 34 projects | exploratory | refuted |

There is no H4. Experiment identifiers (E0–E28) are listed in Supplementary File S1.

## 4 What did not work: the latency-aware weighting

**Table 4. Frozen LAW versus ODaSC-kNN-W30 (seeds 100–104).**

| Benchmark | LAW G-mean | ODaSC-kNN-W30 G-mean | Difference | Paired t-interval | Verdict |
|---|---|---|---|---|---|
| Cabral test (10) | 0.6961 | 0.6952 | 0.0009 | [-0.0111, 0.013] | equivalent within ±0.02 (TOST at α = 0.025 per side; margin repurposed, Appendix A) |
| ApacheJIT (8) | 0.7259 | 0.7207 | 0.0052 | [-0.0272, 0.0376] | not distinguishable |
| FreshJIT (8) | 0.685 | 0.6967 | -0.0117 | [-0.0254, 0.0019] | not distinguishable |

**Against the waiting-time family.** LAW beat Wait-W90 on the Cabral test projects (+0.0417, Holm p = 0.0195) and on FreshJIT (+0.0587, Holm p = 0.0469), but not on ApacheJIT (+0.0087).

**Ablation (Cabral test).**

- Latency-corrected threshold: +0.0798, the dominant component.
- Model prior: +0.023.
- Truncation-corrected estimator: +0.0026 (Holm p = 0.0195), practically negligible.

**Delays doubled.** LAW and ODaSC-kNN did not differ (−0.0077, Holm p = 0.2109).

**Threshold.** The latency-corrected threshold mattered mainly for the policy that keeps the newest negatives at face value (Table 5). On FreshJIT the oracle, which keeps the fixed threshold, had a lower G-mean (0.6623) than the thresholded policies but the highest ROC-AUC (0.8103 against 0.7714 for LAW). Decision metrics are dominated by the operating point; the replication-package record of Wang (2026) addresses the same recalibration question. The cost that no label policy recovered was in the ranking.

**Table 5. Effect of the latency-corrected threshold on ApacheJIT (thresholded minus fixed-0.5 G-mean).**

| Label policy | Gain | 95% CI | Holm p |
|---|---|---|---|
| Nowait | 0.0564 | [0.0236, 0.0934] | 0.0312 |
| Wait-W90 | 0.0049 | [-0.01, 0.0243] | 1.0 |
| ORB-W90 | 0.0002 | [-0.0083, 0.0092] | 1.0 |
| ODaSC-kNN-W30 | 0.0045 | [-0.0114, 0.0207] | 1.0 |

## 5 Where the cost of latency sits

### 5.1 Young and old labels

On the development projects, the last 30 days of labels recovered about 81% of the nowait-to-oracle ROC-AUC gap, and labels older than 180 days about 5%. H5 tested this on the Cabral test projects and ApacheJIT. After seeing both, we added the volume normalisation and pre-registered H10 for a benchmark not yet built (FreshJIT).

**Table 6. Decomposition by benchmark (medians over projects; seeds 100–104; Supplementary File S3).**

| Benchmark | Gap (AUC) | Young-30: share corrected | Young-30: gap recovered | Old-180: share corrected | Old-180: gap recovered | v young-30 | v old-180 | v young > v old |
|---|---|---|---|---|---|---|---|---|
| Cabral test (10) | 0.0905 | 0.0815 | 0.7559 | 0.6808 | 0.0554 | 7.5415 | 0.0886 | 10/10 |
| ApacheJIT (8) | 0.083 | 0.1156 | 0.3432 | 0.5419 | 0.0909 | 2.6891 | 0.1692 | 6/8 |
| FreshJIT (8) | 0.0696 | 0.078 | 0.6264 | 0.6922 | 0.0665 | 6.4272 | 0.1049 | 8/8 |

**Confirmatory (H10, FreshJIT).** Recent labels were worth more per corrected label on 8 of 8 projects (median 6.4272 against 0.1049; one-sided p = 0.0039).

**Exploratory.**

- The share of the gap held by the last 30 days differed between benchmarks: 0.7559 on the Cabral test projects, 0.3432 on ApacheJIT. A pre-registered density explanation for this was refuted (H11: Spearman ρ = 0.333, within-benchmark permutation p = 0.0633).
- On ApacheJIT the young labels were still worth more per label on 6 of 8 projects. The exceptions were activemq and groovy.

### 5.2 Timing, not defect type

Old false-clean labels belong to defects that stay hidden for long, which might be atypical. Revealing the same long-dormant defects at commit time rather than at 180 days raised ROC-AUC by a median 0.056 against 0.0029, on 26 of 26 projects (H14, exploratory; p = 1.5 × 10⁻⁸; median ratio 13.461; Supplementary File S3). These defects are valuable when known early; what makes a label valuable is when it arrives.

### 5.3 Same number of labels, different ages

The ratio v assumes linear returns, and old bands hold many more wrong labels. We therefore re-ran the decomposition with count-matched oracles (H25; Table 7, Figure 1). The recovered gap fell with age on every benchmark: median per-project Spearman ρ = −1 overall and within each of the four benchmarks, p = 8.3 × 10⁻⁸. The youngest band beat the same number of random-age labels on 32 of 34 projects (p = 1.9 × 10⁻⁹).

**Table 7. Count-matched oracles: median share of the gap recovered when every band corrects the same number of labels (34 projects, seeds 100–101; Supplementary File S3).**

| 0–30 days | 30–90 days | 90–365 days | over 1 year | random age |
|---|---|---|---|---|
| 0.2825 | 0.1277 | 0.028 | 0.0129 | 0.1023 |

![](figures/Fig1_count_matched.png){width=95%}

**Figure 1.** Count-matched recovery per project and band.

### 5.4 The age curve and the half-life of a label

Six age bands show the shape of the decay (Table 8, Figure 2):

- **26 projects (H21, exploratory).** Value per corrected label fell monotonically with age (median ρ = −0.943, p = 9.7 × 10⁻⁶).
- **The half-life.** The decline looked exponential, so before mining FreshJIT-2 we predicted that its log-linear half-life would lie between 20 and 120 days (H22, H23). The curve was monotone on FreshJIT-2 (median ρ = −1, p = 0.0039). The median half-life was 68.8 days (per project 48.6–139.8; median R² 0.907).
- **Criteo (H24).** We predicted a half-life below 7 days. The curve was monotone on 8 of 8 campaigns (p = 0.0039), with a median half-life of 2.57 days (median R² 0.95).

The half-life is therefore a property of the setting: weeks for software defects, days for advertising conversions. Other estimators give different values with the same order of magnitude (Appendix B), so we report the pre-specified one.

**Table 8. Value per corrected label by label age (medians over projects).** Software: 26 projects (E22, exploratory) and FreshJIT-2 (E23, confirmatory). Criteo bands: 0–6 hours, 6 hours–1 day, 1–3, 3–7, 7–14 and over 14 days (E24, confirmatory). Sources: Supplementary File S3.

| Band | 26 projects: share | 26 projects: value | FreshJIT-2: share | FreshJIT-2: value | Criteo band | Criteo: share | Criteo: value |
|---|---|---|---|---|---|---|---|
| 1 | 0.028 | 10.5842 | 0.0226 | 14.0685 | 0–6 h | 0.0422 | 6.7686 |
| 2 | 0.0596 | 4.9401 | 0.0492 | 8.3131 | 6 h–1 d | 0.0964 | 5.3386 |
| 3 | 0.1158 | 1.6704 | 0.0903 | 3.7753 | 1–3 d | 0.2167 | 2.7701 |
| 4 | 0.1276 | 0.4228 | 0.0974 | 2.1029 | 3–7 d | 0.2901 | 0.9671 |
| 5 | 0.1869 | 0.1586 | 0.1597 | 0.7054 | 7–14 d | 0.251 | 0.3784 |
| 6 | 0.4627 | 0.0168 | 0.5681 | 0.0241 | > 14 d | 0.101 | -0.0742 |
| Half-life (log-linear) | | 48.8 d | | 68.8 d | | | 2.57 d |

Software bands 1–6: 0–7, 7–30, 30–90, 90–180, 180–365 days and over a year. Labels older than a year are about half of the wrong labels in software and are worth almost nothing.

![](figures/Fig2_age_curve.png){width=95%}

**Figure 2.** Value per corrected label by age, software (left) and Criteo (right).

## 6 Why: temporal dependence

**Table 9. Delay-preserving shuffle: medians over 26 projects (seeds 100–102; Supplementary File S3).**

| Quantity | Real order | Shuffled | One-sided p |
|---|---|---|---|
| Latency cost (nowait → oracle AUC gap) | 0.0774 | 0.0285 | 1.5 × 10⁻⁸ |
| Young-30 share of gap recovered | 0.592 | 0.2644 | — |
| Per-label advantage, v young-30 − v old-180 | 5.9036 | 2.3482 | 0.00018 |

**Table 10. Graded shuffle (26 projects, seeds 100–101; Supplementary File S3).**

| Temporal structure destroyed | None | Blocks of 500 | Blocks of 2000 | Full |
|---|---|---|---|---|
| Per-label advantage | 5.8481 | 4.7161 | 3.3251 | 2.2562 |
| Latency cost (AUC gap) | 0.076 | 0.069 | 0.0419 | 0.0266 |

**What the shuffles show** (all exploratory):

- **Most of the cost depends on temporal structure.** Removing it cut the latency cost by about two thirds and halved the recency advantage (H12, H12b).
- **Dose-response.** Removing it in graded steps lowered both monotonically. The median per-project ρ was −1, with p = 1.2 × 10⁻⁵ for the advantage and 1.7 × 10⁻⁶ for the cost (H15, H15b; Figure 3).
- **Not an artefact of scarce early data.** Scoring only the second half of each stream made the recency effect larger: 9.0174 against 0.1645 per label, on 25 of 26 projects (H18a, p = 5.5 × 10⁻⁶).
- **Timing value is mostly temporal structure.** The early-versus-late value of the same defects shrank from 0.0452 to 0.01 AUC without temporal structure (H19, p = 1.5 × 10⁻⁸).

**What remains unexplained:**

- **The residual.** A drift-free residual remains: recent labels are still worth more per label after shuffling. Our pre-registered learning-curve explanation of it failed (H18b, p = 0.129).
- **Between-project differences.** A direct drift measure did not predict how strongly the effect shows per project. That measure is the AUC of a model trained on 30–180-day-old data minus that of one trained on data older than a year, with true labels and equal sizes. Over 31 projects with enough data, ρ = −0.179 (p = 0.7672) and −0.035 (p = 0.5389) (H27, H28).
- **Drift versus clustering.** The shuffle removes drift and also short-range clustering of labels. We call the mechanism temporal dependence, and do not claim that it is drift in the narrow sense.

![](figures/Fig3_dose_response.png){width=95%}

**Figure 3.** Dose-response of the graded shuffle.

## 7 Robustness and generality

**Second learner (H13).** With logistic regression the per-label effect held on 20 of the 24 projects with a usable gap (median 4.8723 against 0.259; p = 0.0245). The pre-registered criterion was "at least 20 of 26", with projects whose gap is ≤ 0.005 excluded in advance. The latency cost was about five times smaller for this learner (median gap 0.0146 against 0.0774).

**Forgetting learner (H20).** A sliding-window learner trained on the most recent 2000 commits still valued recent labels far more (4.0878 against 0.0403 per label; 24 of 26 projects; p = 1.3 × 10⁻⁶).

**Advertising conversions (H17, H17b, confirmatory; Table 11).** The per-label pattern held on 8 of 8 Criteo campaigns. Shuffling reduced the latency cost on 8 of 8, but only by about a third. In this domain a larger part of the recency value does not depend on temporal structure.

**Table 11. Criteo post-click conversion, 8 campaigns (seeds 100–102; Supplementary File S3).**

| Quantity | Value |
|---|---|
| Median latency cost (AUC gap) | 0.0235 |
| Young < 1 d: share of wrong labels / share of gap recovered | 0.1382 / 0.5959 |
| Old > 7 d: share of gap recovered | 0.0904 |
| Median v young / v old | 4.5587 / 0.2564 (8 of 8, p = 0.0039) |
| Latency cost after shuffling | 0.0157 (8 of 8 lower, p = 0.0039) |

## 8 What it means in practice

**Equal-budget inspection (H26, H30; Figure 4).** On top of ODaSC-kNN-W30 we spent a fixed budget on inspections that reveal true labels. They went either to the riskiest new commits at commit time (HumLa-style) or to the riskiest commits older than 180 days.

- **5% budget.** Inspecting new commits gave a higher ROC-AUC than inspecting old ones on 30 of 34 projects (mean 0.7844 against 0.7786; p = 2.6 × 10⁻⁸). It gave a higher G-mean than no inspection on 28 of 34 (0.7086 against 0.7047; p = 7.5 × 10⁻⁵).
- **Budget sweep.** Median ROC-AUC rose with the budget only when it was spent on new commits: 0.782 without inspection, 0.7843, 0.7964 and 0.8013 at 1%, 10% and 20%, against 0.7816, 0.7845 and 0.7845 for old commits.
- **Decisions.** At 20%, effort-aware recall at 20% of changed lines did not separate new from old inspections (0.1508 against 0.1334, p = 0.5), and the median G-mean gain was 0.0088 (H30 refuted).

This confirms the design choice of HumLa (Song et al. 2023), which inspects new flagged commits, rather than being a new finding: the benefit shown is for ranking; for decisions it is small.

**Fast feedback (H16).** If a random fraction of all defects were found within a week, the share of the latency cost recovered would be 0.122, 0.2905 and 0.5181 for 10%, 25% and 50%.

![](figures/Fig4_budget.png){width=95%}

**Figure 4.** ROC-AUC against inspection budget, new versus old commits.

**For research.**

- Compare label policies only after giving each the same latency-aware operating point.
- Report the ranking gap to an oracle separately from decision metrics.
- Use count-matched age-band oracles and the delay-preserving shuffle to say where a method gains.

These checks transfer to any setting with late, one-sided labels, such as fraud chargebacks, conversions and clinical outcomes, as the Criteo results illustrate. That transfer is why we address a broad computing journal rather than a software-engineering venue only.

## 9 Threats to validity

- **Labels.** All software labels come from SZZ-style fix linking, and defects never fixed remain clean. FreshJIT uses keyword-identified fixes. The pattern includes words such as "issue" and "error", so some non-fixes are counted, and fix precision was not validated by hand. ApacheJIT lacks 'lt'.
- **Confirmatory versus exploratory.** Only FreshJIT (H10), FreshJIT-2 (H22, H23) and Criteo (H17, H24) were untouched when their hypotheses were written. The other decomposition results come from projects that had informed earlier hypotheses (Table 3).
- **Half-life estimator.** The value depends on the estimator: 18.27 to 68.8 days for software and 1.61 to 2.57 for Criteo across the estimators in Appendix B. The pre-registered intervals were wide, and the ratio v is unstable when the oracle gap is small. The count-matched results (Table 7) avoid the ratio.
- **Mechanism.** The shuffles show dependence on temporal structure, not drift specifically. A direct drift measure failed (H27, H28), and the drift-free residual is unexplained (H18b).
- **Baselines.** The ODaSC baseline is ODaSC-inspired (kNN instead of DenStream, LightGBM instead of a Hoeffding-tree ensemble), and PBSA was not included. Both affect Section 4 only.
- **Label precision.** We did not hand-check a sample of FreshJIT fix commits, so the precision of the keyword-plus-SZZ labels is unknown; this, the untuned simulation settings and the re-implemented baselines limit how far the findings generalise.
- **Simulation settings.** We used one LightGBM configuration plus logistic regression and a sliding window. Warm-up (500 commits), retraining interval (100 commits) and the 365-day scoring cutoff were not varied. Late discoveries outside the cutoff probably understate the old-label share.
- **Censoring in the controls.** The delay-preserving shuffle moves the right-truncation at the end of each stream along with the commits, so early long-delay defects moved late may never be discovered within the stream. Criteo streams are scored to their end, so conversions after the data end are missing from the final labels near the end.
- **Oracle idealisation.** Inspections reveal final labels instantly, and fast feedback is simulated at random.
- **Same pipeline.** All mined data come from our own mining script, and all results come from one simulation code base.
- **Statistics.** About 30 hypotheses across 13 plans were tested with Holm correction within plans. With 8 projects per confirmatory test, p = 0.0039 is the smallest attainable value.

## 10 Conclusion

We set out to reduce the cost of verification latency in online JIT-SDP with a better label policy, and failed. Measuring where the cost sits proved more useful. The missing labels that matter are the newest ones:

- per corrected label they are worth far more than old ones, on repositories mined after we fixed this hypothesis and in advertising data;
- the same holds when the number of corrected labels is held fixed;
- their value halves within weeks in software and within days for conversions.

Most of this depends on temporal structure. The practical lever is to obtain recent labels sooner. That helps ranking clearly and decisions modestly.

## Declarations

- **Data availability.**
  - Cabral et al. (Zenodo 2591761, CC BY-SA 3.0; derived results are shared under the same terms) and ApacheJIT (Zenodo 5907847) are public.
  - Criteo attribution data (CC BY-NC-SA 4.0) is available from its publisher; the file used is identified by its SHA-256 checksum in Supplementary File S1.
  - FreshJIT (Supplementary File S2) contains commit hashes, change metrics, labels and discovery times derived from 21 public repositories (each under its own open-source licence; repository and HEAD recorded per project). Author identities are not included.
  - All per-run results are provided in Supplementary File S3.
- **Code availability.** The code used in this study is available from the corresponding author on reasonable request.
- **Funding.** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **Competing interests.** The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.
- **Author contributions (CRediT).** P. N. Bhargav Teja: Conceptualization, Methodology, Software, Data curation, Formal analysis, Investigation, Visualization, Writing – original draft. Ragavan K: Supervision, Validation, Writing – review & editing.
- **Declaration of generative AI use.** Generative AI tools were used to assist in the preparation of this work. The authors reviewed, edited and verified all content, including the code, analyses, results and text, and take full responsibility for the content of the publication.
- **Ethics.** Only public data were used and there were no human participants. FreshJIT omits author names and e-mail addresses, but its commit hashes link back to public commits and therefore to identifiable authors; they are used only to make the data reproducible.

## Appendix A: plan deviations

**Table A1. Plans and what data had been seen when each was written.**

| Plan | Written | What changed | Data seen at that point |
|---|---|---|---|
| plan_v1 | before any run | LAW, fixed 0.5 threshold, W tuned on dev | none |
| plan_v2 | during dev tuning | ODaSC-style baseline added | dev results |
| plan_v3 | after dev tuning (frozen) | latency-corrected threshold designed after LAW's poor dev operating point; offered to every baseline | dev only (44 configurations) |
| plan_v4 | after E1 | H5 decomposition, H6 ApacheJIT replication | E1; ApacheJIT untouched |
| plan_v5 | after E8 | H5 on all seeds; H9 threshold study | E8 |
| plan_v6 | after the method comparison and first decomposition | FreshJIT procedure and rule; H10, H11 | Cabral test and ApacheJIT decompositions |
| plan_v7 | while E11/E12 ran | shuffle control (H12) | FreshJIT mining summaries only |
| plan_v8 | after H10 | second learner (H13) | E11; one-project smoke test |
| plan_v9 | after analysis of the preceding results | timing (H14), graded shuffle (H15), fast feedback (H16), Criteo (H17) | all earlier results; Criteo not downloaded |
| plan_v10 | after analysis of the preceding results | late window (H18), timing × shuffle (H19), forgetting (H20), age curve (H21) | all earlier results |
| plan_v11 | after H21 and a post-hoc half-life | FreshJIT-2 list and rule; H22–H24 | E22; three FreshJIT-2 candidates' commit counts |
| plan_v12 | after analysis of the preceding results | count-matched oracles (H25), equal-budget inspection (H26) | all earlier results |
| plan_v13 | after analysis of the preceding results | direct drift measure (H27, H28), budget sweep (H30), pooled half-life | all earlier results |

Further deviations:

- **Interval types.** plan_v3 specified bootstrap CIs. Equivalence statements use paired t-intervals, and other CIs are percentile bootstrap.
- **The ±0.02 margin.** It was fixed in plan_v1 as a "non-trivial effect" threshold and later also used as the equivalence margin.
- **H27/H28 sample size.** The drift measure was pre-registered for 34 projects and used 31; three had too few labelled commits in one of the age pools.

## Appendix B: half-life estimators

| Estimator | Software | Criteo |
|---|---|---|
| Log-linear per project, median (pre-specified for H23, H24) | 48.8 d (26 projects, exploratory); 68.8 d (FreshJIT-2, confirmatory) | 2.57 d |
| Non-linear least squares A·exp(−ln 2·age/h), all bands, median | 18.27 d (34 projects; bootstrap 95% CI 12.03–35.59) | 1.61 d (1.03–1.99) |
| Pooled exponential on first-band-normalised curves | 67.61 d (32 projects; 26.28–92.57) | 1.92 d (1.37–3.36) |

The non-linear fit weights the large young-band values heavily. The log-linear fit drops non-positive bands. The pooled fit has no free amplitude and assigns a 730-day midpoint to the last software band. All three agree on the order of magnitude (Supplementary File S3).

## Appendix C: how much waiting cleans labels

Share of training negatives that are truly defect-inducing, averaged over update times (model-free; Supplementary File S3):

| Project | W = 0 | W = 90 | W = 365 | History excluded at W = 90 |
|---|---|---|---|---|
| tomcat | 0.125 | 0.1193 | 0.108 | 0.048 |
| neutron | 0.1124 | 0.0993 | 0.0814 | 0.1022 |
| nova | 0.0686 | 0.0536 | 0.0325 | 0.0705 |
| brackets | 0.0566 | 0.0442 | 0.0262 | 0.1182 |
| spring-integration | 0.1288 | 0.1187 | 0.0992 | 0.0851 |

## References

- Ahluwalia, A., Falessi, D., Di Penta, M. (2019). Snoring: a noise in defect prediction datasets. MSR 2019. https://doi.org/10.1109/MSR.2019.00019
- Cabral, G. G., Minku, L. L. (2023). Towards reliable online just-in-time software defect prediction. IEEE Transactions on Software Engineering (published online 2022). https://doi.org/10.1109/TSE.2022.3175789
- Cabral, G. G., Minku, L. L., Shihab, E., Mujahid, S. (2019). Class imbalance evolution and verification latency in just-in-time software defect prediction. ICSE 2019. https://doi.org/10.1109/ICSE.2019.00076
- Castellani, A., Schmitt, S., Hammer, B. (2022). Stream-based active learning with verification latency in non-stationary environments. ICANN 2022. https://doi.org/10.1007/978-3-031-15937-4_22
- Chapelle, O. (2014). Modeling delayed feedback in display advertising. KDD 2014. https://doi.org/10.1145/2623330.2623634
- Chen, T.-H., Nagappan, M., Shihab, E., Hassan, A. E. (2014). An empirical study of dormant bugs. MSR 2014. https://doi.org/10.1145/2597073.2597108
- Chen, Y., et al. (2022). Asymptotically unbiased estimation for delayed feedback modeling via label correction (DEFUSE). WWW 2022. https://doi.org/10.1145/3485447.3511965
- Csaba, B., et al. (2024). Label delay in online continual learning. NeurIPS 2024. https://arxiv.org/abs/2312.00923
- Dal Pozzolo, A., Boracchi, G., Caelen, O., Alippi, C., Bontempi, G. (2018). Credit card fraud detection: a realistic modeling and a novel learning strategy. IEEE Transactions on Neural Networks and Learning Systems 29(8). https://doi.org/10.1109/TNNLS.2017.2736643
- Diemert, E., Meynet, J., Galland, P., Lefortier, D. (2017). Attribution modeling increases efficiency of bidding in display advertising. AdKDD & TargetAd Workshop, KDD 2017. Data: https://huggingface.co/datasets/criteo/criteo-attribution-dataset
- Elkan, C., Noto, K. (2008). Learning classifiers from only positive and unlabeled data. KDD 2008. https://doi.org/10.1145/1401890.1401920
- Falessi, D., Ahluwalia, A., Di Penta, M. (2021). The impact of dormant defects on defect prediction: a study of 19 Apache projects. ACM TOSEM. https://doi.org/10.1145/3467895
- Gao, H., Yang, Y. (2022). Multi-head online learning for delayed feedback modeling. arXiv:2205.12406. https://arxiv.org/abs/2205.12406
- Gomes, H. M., Grzenda, M., Mello, R., Read, J., Le Nguyen, M. H., Bifet, A. (2022). A survey on semi-supervised learning for delayed partially labelled data streams. ACM Computing Surveys 55(4). https://doi.org/10.1145/3523055
- Grzenda, M., Gomes, H. M., Bifet, A. (2020). Delayed labelling evaluation for data streams. Data Mining and Knowledge Discovery. https://doi.org/10.1007/s10618-019-00654-y
- Gu, S., et al. (2021). Real negatives matter: continuous training with real negatives for delayed feedback modeling (DEFER). KDD 2021. https://doi.org/10.1145/3447548.3467086
- Höhle, M., an der Heiden, M. (2014). Bayesian nowcasting during the STEC O104:H4 outbreak in Germany, 2011. Biometrics. https://doi.org/10.1111/biom.12194
- Jimenez, M., Rwemalika, R., Papadakis, M., Sarro, F., Le Traon, Y., Harman, M. (2019). The importance of accounting for real-world labelling when predicting software vulnerabilities. ESEC/FSE 2019. https://doi.org/10.1145/3338906.3338941
- Kalbfleisch, J. D., Lawless, J. F. (1989). Inference based on retrospective ascertainment. JASA. https://doi.org/10.1080/01621459.1989.10478780
- Keshavarz, H., Nagappan, M. (2022). ApacheJIT: a large dataset for just-in-time defect prediction. MSR 2022. Data: https://doi.org/10.5281/zenodo.5907847
- Kamei, Y., Shihab, E., Adams, B., Hassan, A. E., Mockus, A., Sinha, A., Ubayashi, N. (2013). A large-scale empirical study of just-in-time quality assurance. IEEE Transactions on Software Engineering 39(6). https://doi.org/10.1109/TSE.2012.70
- Klinkenberg, R. (2004). Learning drifting concepts: example selection vs. example weighting. Intelligent Data Analysis 8(3). https://doi.org/10.3233/IDA-2004-8305
- Krempl, G., Žliobaitė, I., Brzeziński, D., Hüllermeier, E., Last, M., Lemaire, V., et al. (2014). Open challenges for data stream mining research. ACM SIGKDD Explorations 16(1). https://doi.org/10.1145/2674026.2674028
- Ktena, S. I., Tejani, A., Theis, L., Myana, P. K., Dilipkumar, D., Huszár, F., et al. (2019). Addressing delayed feedback for continuous training with neural networks in CTR prediction. RecSys 2019. https://doi.org/10.1145/3298689.3347002
- Lagakos, S. W., Barraj, L. M., De Gruttola, V. (1988). Nonparametric analysis of truncated survival data, with application to AIDS. Biometrika. https://doi.org/10.1093/biomet/75.3.515
- Li, H., Pan, F., Ao, X., Yang, Z., Lu, M., Pan, J., Liu, D., Xiao, L., He, Q. (2021). Follow the prophet: accurate online conversion rate prediction in the face of delayed feedback. SIGIR 2021. https://doi.org/10.1145/3404835.3463045
- Liu, X., Zhou, Y., Tang, Y., Qian, J., Zhou, Y. (2025). Human-in-the-loop online just-in-time software defect prediction: what have we achieved and what do we still miss? Science of Computer Programming 244:103296. https://doi.org/10.1016/j.scico.2025.103296
- Marrs, G. R., Hickey, R. J., Black, M. M. (2010). The impact of latency on online classification learning with concept drift. KSEM 2010. https://doi.org/10.1007/978-3-642-15280-1_42
- Marrs, G., Black, M., Hickey, R. (2012). The use of time stamps in handling latency and concept drift in online learning. Evolving Systems. https://doi.org/10.1007/s12530-012-9055-4
- McIntosh, S., Kamei, Y. (2018). Are fix-inducing changes a moving target? A longitudinal case study of just-in-time defect prediction. IEEE Transactions on Software Engineering 44(5). https://doi.org/10.1109/TSE.2017.2693980
- Song, L., Li, S., Minku, L. L., Yao, X. (2022). A novel data stream learning approach to tackle one-sided label noise from verification latency (ODaSC). IJCNN 2022. https://doi.org/10.1109/IJCNN55064.2022.9891911
- Song, L., Minku, L. L., Teng, X., Yao, X. (2023). A practical human labeling method for online just-in-time software defect prediction (HumLa). ESEC/FSE 2023. https://doi.org/10.1145/3611643.3616307
- Song, L., Minku, L. L., Yao, X. (2023b). On the validity of retrospective predictive performance evaluation procedures in just-in-time software defect prediction. Empirical Software Engineering. https://doi.org/10.1007/s10664-023-10341-8
- Tabassum, S., Minku, L. L., Feng, D., Cabral, G. G., Song, L. (2020). An investigation of cross-project learning in online just-in-time software defect prediction. ICSE 2020. https://doi.org/10.1145/3377811.3380403
- Tan, M., Tan, L., Dara, S., Mayeux, C. (2015). Online defect prediction for imbalanced data. ICSE 2015 (SEIP). https://doi.org/10.1109/ICSE.2015.139
- Tian, D., Song, L., Su, X. (2026). Just-in-time quality assurance with assistance of automated defect prediction and code testing. ACM TOSEM. https://doi.org/10.1145/3779653
- Valavi, E., Hestness, J., Ardalani, N., Iansiti, M. (2022). Time and the value of data. arXiv:2203.09118 (Harvard Business School Working Paper 21-016). https://arxiv.org/abs/2203.09118
- Wang, F. (2026). Replication package for "Recalibration vs. retraining for just-in-time defect prediction under limited and delayed labels: a multi-source empirical study" (dataset and software record). Zenodo. https://doi.org/10.5281/zenodo.24527309
- Wang, Y., et al. (2023). Unbiased delayed feedback label correction for conversion rate prediction (ULC). KDD 2023. https://doi.org/10.1145/3580305.3599536
- Yang, J., et al. (2021). Capturing delayed feedback in conversion rate prediction via elapsed-time sampling (ES-DFM). AAAI 2021. https://doi.org/10.1609/aaai.v35i5.16587
- Yasui, S., Kato, M. (2022). Learning classifiers under delayed feedback with a time window assumption. KDD 2022. https://doi.org/10.1145/3534678.3539372
- Yasui, S., et al. (2020). A feedback shift correction in predicting conversion rates under delayed feedback (FSIW). WWW 2020. https://doi.org/10.1145/3366423.3380032
- Žliobaitė, I. (2010). Change with delayed labeling: when is it detectable? ICDM Workshops 2010. https://doi.org/10.1109/ICDMW.2010.49
