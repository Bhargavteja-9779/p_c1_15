# The half-life of a label: where verification latency costs online just-in-time defect prediction, and why

*Authors, affiliations, ORCID: to be completed by the authors.*

*Target journal: Journal of King Saud University – Computer and Information Sciences (Springer Nature).*

## Abstract

**Problem.** Online just-in-time software defect prediction (JIT-SDP) retrains a model as labels arrive. A defect-inducing commit is only recognised when a later fix points back at it, so at any moment many commits that look clean are not. Research on this verification latency has focused on label policies (how long to wait, how to re-weight or relabel provisional negatives) and on long-dormant defects.
**What is missing.** No study has measured which missing labels actually cost predictive performance, or why.
**What we did.** After a latency-aware weighting method built from the delayed-feedback literature tied the strongest baseline on two benchmarks, we turned to measurement. We decompose the cost of latency with partial oracles that reveal true labels only for commits of a given age, normalised by the number of wrong labels each corrects. We pre-registered hypotheses and tested them on 26 held-out projects from three benchmarks, one of which (FreshJIT, 8 projects) we mined for this test after the hypotheses were fixed. A drift-destroying shuffle that keeps every commit's discovery delay serves as a mechanism control.
**Key numbers.** On FreshJIT, labels younger than 30 days are a median 7.8% of the wrong labels yet recover 0.6264 of the ranking gap between no correction and an oracle; labels older than 180 days are 69% of the wrong labels and recover 0.0665. Per corrected label, recent labels were worth more on all 8 FreshJIT projects (one-sided Wilcoxon p = 0.0039), on 24 of 26 projects overall, and with a second learner (20 of 24, p = 0.0245). Revealing the same long-dormant defects at commit time rather than at 180 days raised ROC-AUC 0.056 against 0.0029 (26/26 projects), so what matters is when a label arrives, not which defect it describes. Shuffling commits in time while keeping latency intact cut the latency cost from 0.0774 to 0.0285 ROC-AUC and more than halved the recency advantage (p = 0.00018), with a monotone dose-response as more drift was destroyed: most of the cost of latency is that the missing labels describe the current development process. The value of a corrected label decays roughly exponentially with its age, and the gradient survives when every age band receives exactly the same number of corrected labels (median ρ = −1 on all four software benchmarks). A single exponential fitted to all software projects gives a label half-life of 67.61 days (project-bootstrap 95% CI 26.09–93.19); the decay was predicted before mining 8 further repositories and replicated there. With an equal inspection budget, inspecting new commits improved ROC-AUC over inspecting old ones on 30 of 34 projects. The same per-label pattern held on 8/8 campaigns of a post-click conversion dataset from online advertising (p = 0.0039), where drift explained a smaller part; there the pooled label half-life was 1.92 days (95% CI 1.36–3.38), as predicted (below 7 days). Our weighting method did not beat a re-implementation of ODaSC on any benchmark, and label policies given the same latency-aware decision threshold were hard to tell apart.
**Implication.** Latency in online JIT-SDP is mainly a drift problem concentrated in the newest labels; if a quarter of defects were found within a week, 29% of the latency cost would disappear. Efforts to obtain early labels for recent commits target the expensive part; better handling of long-dormant defects and new re-weighting schemes target a small part.

## 1 Introduction

### 1.1 The problem

JIT-SDP flags risky commits at commit time so that reviewers can look at them first. In practice the model is trained online: it is retrained every so often on past commits, using whatever labels are known at that moment. A defect-inducing commit, however, is recognised only when a later bug fix is traced back to it. In the 14 projects of Cabral et al. (2019), median commit-to-discovery delays per project range from 16 days (brackets) to 416 days (spring-integration). At any moment many commits that look clean are in fact defect-inducing, and the model learns from these false-clean labels.

### 1.2 What people do

The established remedy is a waiting time: a commit is trusted as clean only after W days (Cabral et al. 2019). ODaSC (Song et al. 2022) adds a feature-space confidence for these clean labels. Studies of dormant defects (Chen et al. 2014; Ahluwalia et al. 2019; Falessi et al. 2021) emphasise defects that stay hidden for long. These approaches choose how to treat provisional negatives; they do not ask which missing labels the model actually needs.

### 1.3 Our first idea, and why it failed

We borrowed a remedy from delayed-feedback modelling in online advertising (Chapelle 2014): keep every recent commit but weight its provisional clean label by the probability that it hides an undiscovered defect, estimated from its age and a truncation-corrected discovery-delay distribution (latency-aware weighting, LAW). We tuned LAW and six baselines on four development projects with equal budgets, froze it, and tested it on three benchmarks with five pre-fixed seeds. It never beat our re-implementation of ODaSC (Section 4). Its novel estimator added 0.0026 G-mean. Most of its development-set advantage came from a latency-corrected decision threshold, which helped the baselines as much once they were given it.

### 1.4 The turn

An oracle with immediate true labels was barely better at deciding but clearly better at ranking: on the first benchmark its G-mean was 0.0187 above LAW while its ROC-AUC was 0.0514 above the best policy. The remaining cost of latency lies in what the model learns, not in where it puts the threshold. We asked which missing labels carry that cost, and why.

### 1.5 Contributions

1. **A decomposition protocol.** Partial oracles reveal true labels only for commits younger (or older) than H days; each is normalised by the share of false-clean labels it corrects, separating label age from label volume (Section 3.4). Code is released.
2. **The half-life of a label.** The value of a corrected label falls monotonically with its age, also when every age band receives the same number of corrected labels (Table 6c). The label half-life is weeks in software (48.8 days log-linear on 26 projects, found post hoc; 68.8 days on a second mined benchmark where it was predicted in advance; 18.27 days with a non-linear fit on all 34) and 1.6–2.6 days for advertising conversions (Table 6). Labels older than a year are about half of the wrong labels and are worth almost nothing.
3. **A pre-registered, replicated finding.** Per corrected label, labels younger than 30 days are worth far more than labels older than 180 days: on all 8 projects of a benchmark mined after the hypothesis was fixed (p = 0.0039), on 24 of 26 held-out projects across three benchmarks, and with a second learner (Tables 4 and 9).
4. **A mechanism, tested three ways.** Revealing the same defects early or late isolates label timing from defect type (Table 5). A shuffle that destroys temporal drift but keeps every commit's discovery delay removes most of the latency cost, and graded versions show a dose-response (Tables 7 and 8). Latency hurts mainly because the missing labels describe the current development process.
5. **Generality and practical size.** The per-label pattern holds on a non-software delayed-feedback dataset (Table 10), and a fast-feedback simulation quantifies what early labels buy (Table 11).
6. **A negative result.** A delayed-feedback weighting method with a truncation-corrected estimator does not beat ODaSC-kNN on any of three benchmarks, and once policies share the same latency-aware decision threshold they are hard to tell apart (Tables 2 and 3).
7. **FreshJIT.** We release 21 mined projects (16 used, in two pre-registered batches) with commit-time change metrics and fix-linked discovery times, plus the full evaluation harness and every run's result file.

## 2 Related work

**Verification latency in online JIT-SDP.** Cabral et al. (2019) introduced waiting-time labelling and the ORB method; Cabral and Minku (2023) show that drift combined with latency impairs the stability of online JIT-SDP and propose PBSA. Song, Minku and Yao (2023b) find that the waiting time has little effect on the validity of retrospective evaluation. ODaSC (Song et al. 2022) formulates the one-sided label noise created by waiting and relabels low-confidence clean examples. None of these measures which missing labels carry the predictive cost.

**Dormant defects.** Chen et al. (2014) study dormant bugs, Ahluwalia et al. (2019) call the resulting mislabelled classes "snoring", and Falessi et al. (2021) show that dormant defects reduce recall and propose dropping recently labelled-clean classes from training. These studies concern release-based, offline prediction. In the online setting we study, the oldest false-clean labels carry little of the ranking cost, but the same defects would be valuable if known early (Section 5.2), so the issue is their timing rather than their existence.

**Early labels for recent commits.** HumLa (Song et al. 2023) lets developers inspect flagged commits at commit time; Liu et al. (2025) revisit it with non-zero inspection time; Tian, Song and Su (2026) obtain labels for recent changes from test feedback. These are ways to supply the labels our decomposition finds most valuable; our results explain why such approaches can pay off.

**Delayed feedback and label delay outside software engineering.** Chapelle (2014) introduced the posterior weight LAW uses; FSIW (Yasui et al. 2020), ES-DFM (Yang et al. 2021), DEFER (Gu et al. 2021), DEFUSE (Chen et al. 2022) and ULC (Wang et al. 2023) refine it; Yasui and Kato (2022) formalise waiting as a time-window assumption; Li et al. (2021) and Gao and Yang (2022) combine models for different delay windows. LAW's weight is also an age-dependent label frequency in the positive-unlabeled sense of Elkan and Noto (2008). In continual learning, Csaba et al. (2024) show that accuracy falls as label delay grows and rehearse stored samples similar to new data. These works make freshness plausible; none measures, with a volume and a drift control, how much of the cost sits in labels of each age.

**Time-dependent value of data.** Valavi et al. (2022) show that the value of training data declines with its age (for next-word prediction, seven-year-old text is worth about half as much as current text). We measure a different quantity: the value of the missing labels under verification latency, by age, with label volume held fixed.

**Delayed labels in data streams.** Žliobaitė (2010) analyses when change is detectable under delayed labelling; Grzenda, Gomes and Bifet (2020) propose evaluation protocols for delayed-label streams; Castellani, Schmitt and Hammer (2022) study stream-based active learning under verification latency and drift, weighting labels by arrival time on the assumption that newer labels are less likely to be outdated. These works assume or exploit label freshness; none measures the value of a label as a function of its age, isolates timing from content, or separates drift from latency with a control.

**Recalibration under delayed labels.** Wang (2026) compares recalibration against retraining for JIT-SDP under delayed labels on ApacheJIT. Our threshold results confirm that the operating point dominates decision metrics; we do not claim them as new.

**Truncated delay estimation.** The reverse-time product-limit estimator for right-truncated data (Lagakos et al. 1988; Kalbfleisch and Lawless 1989) is standard in nowcasting (Höhle and an der Heiden 2014).

**Claim → closest prior work → difference.**

| Claim | Closest prior work | Exact difference |
|---|---|---|
| C1 Decomposition protocol with a label-volume control | Partial-label analyses in delayed-feedback CVR (Gao and Yang 2022; Li et al. 2021) | They split models by delay window; we split the *labels* by age with partial oracles and normalise by the number of labels each corrects |
| C2 Recent labels are worth far more per label; the same label is worth more early | Csaba et al. 2024; Castellani et al. 2022 (assume newer labels more useful); Falessi et al. 2021 (dormant defects, offline) | First measurement of label value by age with a volume control and a same-label timing contrast; pre-registered; confirmed on a benchmark mined after the hypothesis and on a non-software dataset |
| C3 Drift is the mechanism | Cabral and Minku 2023 (drift + latency impair stability); Žliobaitė 2010 | Delay-preserving shuffle controls with a dose-response show that drift accounts for most of the latency cost in software projects |
| C4 LAW does not beat ODaSC; policies are hard to tell apart under a shared threshold | Song et al. 2022; Wang 2026 | Negative result on three benchmarks with pre-fixed seeds |
| C5 FreshJIT | ApacheJIT (Keshavarz and Nagappan 2022); Cabral et al. 2019 | 12 further projects with discovery times, mined with a documented, pre-registered procedure |

## 3 Study design

### 3.1 Data

**Cabral test.** The Cabral et al. (2019) artifact (Zenodo 2591761): 14 GitHub projects with commit times, 14 change metrics and discovery times. A seeded draw before any modelling put fabric, neutron, nova and sentry in a development set and the other 10 projects in a test set.

**ApacheJIT.** ApacheJIT (Keshavarz and Nagappan 2022; Zenodo 5907847): the 8 Apache projects with at least 2000 commits that do not overlap the Cabral test set. Discovery time is the earliest linked fix date. ApacheJIT is a curated sample of commits rather than full histories, and its 'lt' metric is unavailable.

**FreshJIT (this study).** Fixed in `experiments/plan_v6.yaml` before any repository was cloned. We mined 12 candidate GitHub repositories with a Commit Guru-style procedure, the one used to build the Cabral data. Non-merge commits are ordered by author time; fix commits are those whose message matches a bug-fix keyword pattern. The lines each fix deletes or modifies in source files are blamed (`git blame -w` on the fix's parent; blank and comment-only lines ignored; fixes touching more than 50 source files skipped); every blamed commit is defect-inducing, discovered at the earliest fix blaming it. All 14 Kamei change metrics are computed from history up to each commit. The first 8 candidates meeting the rule (≥ 2500 commits, ≥ 5 years, ≥ 300 defect-inducing commits) were used: flask, requests, tornado, celery, okhttp, express, mocha and jekyll, with 3678–12598 commits and defect rates of 9.3–17.9% (Table 1).

**FreshJIT-2.** To test the label half-life on untouched data, a second batch was mined with the unchanged procedure from a list fixed in `experiments/plan_v11.yaml` before mining: sinatra, scrapy, redis-py, aiohttp, pytest, fastify, black and junit5 (2528–13688 commits; four further candidates failed the 2500-commit rule).

**Table 1. FreshJIT projects (`data/freshjit/*.meta.json`).**

| Project | Commits | Defect-inducing | Years |
|---|---|---|---|
| flask | 3832 | 459 | 16.57 |
| requests | 4884 | 583 | 15.7 |
| tornado | 4236 | 748 | 17.21 |
| celery | 12598 | 2147 | 17.6 |
| okhttp | 4667 | 836 | 15.51 |
| express | 5701 | 769 | 17.35 |
| mocha | 3678 | 649 | 15.24 |
| jekyll | 9870 | 913 | 17.98 |

### 3.2 Online simulation

A class-balanced LightGBM (150 trees) is retrained every 100 commits after a 500-commit warm-up, on the labels observable at that time: a commit counts as positive only if its defect has been discovered by then. Predictions are made at commit time and scored against final labels; the last 365 days of each project are excluded from scoring. No statistic uses future data (`tests/test_no_future.py`).

### 3.3 Label policies and thresholds

Oracle (true labels immediately; upper bound); nowait (observed labels at face value); Wait-W (clean labels trusted only after W days); ORB-W (Wait-W with class-weight boosting); ODaSC-kNN-W (our re-implementation of ODaSC: a low-confidence clean label, judged from its 50 nearest labelled neighbours as a stand-in for DenStream micro-clusters, counts as both classes; same LightGBM learner); LAW (each provisional negative of age a is split into a positive copy with weight q = p·S(a)/(1 − p + p·S(a)) and a negative copy with weight 1 − q, where S(a) is the truncation-corrected probability that a defect is still undiscovered at age a and p is the model's de-biased risk). The decision threshold is a fixed 0.5 or a latency-corrected threshold that maximises G-mean over recent scored commits, with not-yet-found commits weighted by S(a). Every baseline was offered the same threshold.

### 3.4 Decomposition protocol

Partial oracles *young-H* (*old-H*) reveal the true labels of commits younger (older) than H days at each update, H ∈ {30, 180}. For a partial oracle o, let rec(o) = (AUC(o) − AUC(nowait)) / (AUC(oracle) − AUC(nowait)) be the share of the ranking gap it recovers, and share(o) the mean over update times of the share of false-clean labels it corrects (computed from the data, without a model). The value per corrected label is v(o) = rec(o)/share(o); a value above 1 means a label is worth more than its number.

### 3.5 Drift-destroying control

Within each project we permute the (features, label) pairs in time with a seeded permutation, keep the time grid, and give each moved commit its own discovery delay. Latency, class balance and the delay distribution are unchanged; any change of P(x, y) over time is destroyed.

### 3.6 Further controls

*Same-commit timing contrast.* For the set S of defects whose natural discovery delay exceeds 180 days, we reveal exactly these commits either at commit time or at age 180 days, with nowait labels otherwise; only the timing of the same labels differs. *Graded drift control.* (features, label) pairs are permuted only within contiguous blocks of 500 or 2000 commits (each commit keeping its delay), giving four levels of drift destruction with the unshuffled and fully shuffled data. *Fast feedback.* A seeded random fraction f ∈ {0.1, 0.25, 0.5} of all defects is discovered within 7 days.

### 3.7 A non-software dataset

To test generality we used the Criteo attribution dataset (Diemert et al. 2017; 30 days of display-advertising traffic): clicked impressions only, label = conversion within 30 days, discovery time = conversion timestamp, features = nine categorical context variables (coded in order of first appearance, so that no future information enters) plus cost and time since last click; post-outcome columns were excluded. The 8 campaigns with most conversions were the streams (39442–194847 clicks; median conversion delays 0.003–6.8 days). The model is retrained every 2% of a stream after a 5% warm-up; the horizons are scaled to the delay scale (young < 1 day, old > 7 days); seeds 100–102. All of this was fixed in `experiments/plan_v9.yaml` before the file was downloaded.

### 3.8 Pre-registration, seeds and statistics

Every hypothesis was written into a versioned plan before the runs that test it (Table 12 lists the deviations). Seeds 0–2 were used for development; seeds 100–104 were fixed before any run and used for all held-out results (100–102 for the mechanism and second-learner controls). We report per-project means over seeds (seed SD of G-mean about 0.003, so the effective sample is the projects); paired Wilcoxon signed-rank tests over projects (one-sided where pre-registered); Holm correction within each family; paired t-intervals, with equivalence claimed only when the interval lies within ±0.02 G-mean. Every idea tried is logged in `state/variants_tried.csv`.

## 4 What did not work: the latency-aware weighting

**Table 2. Frozen LAW versus our re-implementation of ODaSC (ODaSC-kNN-W30) on three benchmarks (seeds 100–104).**

| Benchmark | LAW G-mean | ODaSC-kNN-W30 G-mean | Difference | Paired t-interval | Verdict |
|---|---|---|---|---|---|
| Cabral test (10) | 0.6961 | 0.6952 | 0.0009 | [-0.0111, 0.013] | equivalent within ±0.02 |
| ApacheJIT (8) | 0.7259 | 0.7207 | 0.0052 | [-0.0272, 0.0376] | not distinguishable |
| FreshJIT (8) | 0.685 | 0.6967 | -0.0117 | [-0.0254, 0.0019] | not distinguishable |

LAW beat Wait-W90 on the Cabral test projects (+0.0417, Holm p = 0.0195) and on FreshJIT (+0.0587, Holm p = 0.0469) but not on ApacheJIT (+0.0087). In the ablation on the Cabral test projects, the latency-corrected threshold was the dominant component (+0.0798), the model prior added +0.023, and the truncation-corrected estimator +0.0026 (Holm p = 0.0195): consistent in sign but practically negligible. With every discovery delay doubled, LAW and ODaSC-kNN still did not differ (−0.0077, Holm p = 0.2109).

**Table 3. Effect of the latency-corrected threshold on ApacheJIT (thresholded G-mean minus fixed-0.5 G-mean).**

| Label policy | Gain | 95% CI | Holm p |
|---|---|---|---|
| Nowait | 0.0564 | [0.0236, 0.0934] | 0.0312 |
| Wait-W90 | 0.0049 | [-0.01, 0.0243] | 1.0 |
| ORB-W90 | 0.0002 | [-0.0083, 0.0092] | 1.0 |
| ODaSC-kNN-W30 | 0.0045 | [-0.0114, 0.0207] | 1.0 |

The threshold matters for the policy that keeps the newest negatives at face value; once those are handled, thresholded policies span only 0.0144 G-mean on ApacheJIT. On FreshJIT the oracle, which keeps the fixed threshold, has a lower G-mean (0.6623) than the thresholded policies but the highest ROC-AUC (0.8103 against 0.7714 for LAW). Decision metrics are dominated by the operating point, in line with Wang (2026); the latency cost that no label policy recovers is in the ranking.

## 5 Where the cost of latency sits

On the development projects (three projects, one seed), revealing the labels of the last 30 days recovered about 81% of the nowait-to-oracle ROC-AUC gap and revealing labels older than 180 days about 5%. We pre-registered H5 (median young-30 recovery ≥ 0.5 and old-180 ≤ 0.2) and tested it on the Cabral test projects and ApacheJIT. After round-1 review we added the label-volume control and pre-registered H10 for a benchmark not yet built: per corrected label, young-30 labels are worth more than old-180 labels (one-sided Wilcoxon over FreshJIT projects).

**Table 4. Decomposition by benchmark (medians over projects; seeds 100–104; `tables/cycle3_by_benchmark.csv`).**

| Benchmark | Gap (AUC) | Young-30: share corrected | Young-30: gap recovered | Old-180: share corrected | Old-180: gap recovered | v young-30 | v old-180 | v young > v old |
|---|---|---|---|---|---|---|---|---|
| Cabral test (10) | 0.0905 | 0.0815 | 0.7559 | 0.6808 | 0.0554 | 7.5415 | 0.0886 | 10/10 |
| ApacheJIT (8) | 0.083 | 0.1156 | 0.3432 | 0.5419 | 0.0909 | 2.6891 | 0.1692 | 6/8 |
| FreshJIT (8) | 0.0696 | 0.078 | 0.6264 | 0.6922 | 0.0665 | 6.4272 | 0.1049 | 8/8 |

H5 (gap share) was supported on the Cabral test projects (young-30 beat old-180 by 0.058 ROC-AUC, 10/10 projects, Holm-adjusted p = 0.0039), refuted on ApacheJIT (0.3432; nothing on activemq and groovy) and supported on FreshJIT (0.6264 and 0.0665). H10 (per-label value), pre-registered for FreshJIT before it was mined, was supported: recent labels were worth more on 8/8 projects, median v 6.4272 against 0.1049, one-sided p = 0.0039. Over all 26 held-out projects the pattern holds on 24 (median 6.0005 against 0.0931); the exceptions are activemq and groovy. The benchmarks therefore differ in how much of the gap the last 30 days hold, not in the direction of the per-label effect. Our earlier conjecture that commit density explains the difference (H11) was not supported (Spearman ρ = 0.333 over 26 projects, within-benchmark permutation p = 0.0633).

### 5.2 Timing, not defect type

Old false-clean labels belong to defects that stay hidden for long, which might be atypical. If their low value reflected the kind of defect rather than the age of the label, revealing them early would not help either. It does (Table 5; H14, pre-registered).

**Table 5. Same-commit timing contrast: AUC gain over nowait when the defects with natural delay > 180 days are revealed at commit time or at age 180 days (26 held-out projects, seeds 100–101; `tables/cycle4_E15_timing.csv`).**

| Quantity | Value |
|---|---|
| Median gain, revealed at commit time | 0.056 |
| Median gain, same commits revealed at 180 days | 0.0029 |
| Projects with early > late | 26 of 26 |
| Median ratio early / late | 13.461 |
| One-sided Wilcoxon p | 1.5 × 10⁻⁸ |

### 5.3 The age curve and the half-life of a label

Two horizons say little about the shape of the decay. Band oracles reveal true labels only for commits whose age falls in one of six bands (H21, pre-registered). The value per corrected label falls monotonically with age (median per-project Spearman ρ = −0.943, p = 9.7 × 10⁻⁶; Table 6). The decline is close to exponential, so we summarise it by a label half-life, ln 2 divided by the slope of a log-linear fit of value against band midpoint: median 48.8 days (IQR 35.1–90.2; median R² 0.88). Because we found this summary after looking at the data, we predicted it for a second batch of mined repositories before mining them (H22, H23): there the curve was again monotone (median ρ = −1, p = 0.0039) and the median half-life was 68.8 days (per project 48.6–139.8; median R² 0.907), inside the pre-registered 20–120-day interval.

**Same number of labels, different ages.** Dividing recovery by the share of labels corrected assumes linear returns, and old bands hold many more wrong labels, so part of their low value per label could be arithmetic. We therefore re-ran the decomposition with count-matched oracles (H25, pre-registered): at every update each oracle corrects exactly the same number k of randomly chosen wrong labels, k being the smallest count over four age bands. The gradient is unchanged (Table 6c): the median per-project Spearman ρ between band and recovered gap is −1 overall and on each of the four software benchmarks (p = 8.3 × 10⁻⁸), and the youngest band recovers more than the same number of random-age labels on 32 of 34 projects (0.2825 against 0.1023, p = 1.9 × 10⁻⁹).

**Table 6c. Count-matched oracles: share of the gap recovered when each band receives the same number of corrected labels (34 projects, seeds 100–101; `tables/cycle6_E25_count_matched.csv`).**

| Label age | 0–30 days | 30–90 days | 90–365 days | over 1 year | random age |
|---|---|---|---|---|---|
| Median share of gap recovered | 0.2825 | 0.1277 | 0.028 | 0.0129 | 0.1023 |

**How long is a half-life?** Our headline estimate is a single exponential fitted to all projects' age curves after normalising each by its first band: 67.61 days for software (32 projects with a positive first band; project-bootstrap 95% CI 26.09–93.19) and 1.92 days for Criteo (1.36–3.38) (`results/cycle7_stats.json`). Per-project estimates depend on the fit. A log-linear fit drops bands with non-positive value; a non-linear least-squares fit of value = A·exp(−ln 2·age/h) keeps all six bands. The latter gives medians of 11.88 days (Cabral test; bootstrap 95% CI 10.1–22.36), 20.53 (ApacheJIT; 4.36–78.48), 24.51 (FreshJIT; 10.13–57.3), 35.63 (FreshJIT-2; 14.78–142.59) and 18.27 days over all 34 software projects (12.03–35.59), against 1.61 days for Criteo (1.03–1.99) (`tables/cycle6_S1_half_life_nls.csv`). The robust statement is the order of magnitude: weeks for software defects, about a day or two for advertising conversions.

**Table 6. Value per corrected label by label age (medians over projects).** 26 held-out projects (E22, seeds 100–101; `tables/cycle5_E22_age_curve.csv`) and FreshJIT-2 (E23, 8 projects mined after the prediction; `tables/cycle5b_E23_freshjit2_age_curve.csv`).

| Label age | 26 projects: share of wrong labels | 26 projects: gap recovered | 26 projects: value per label | FreshJIT-2: share | FreshJIT-2: gap recovered | FreshJIT-2: value per label |
|---|---|---|---|---|---|---|
| 0–7 days | 0.028 | 0.3606 | 10.5842 | 0.0226 | 0.3067 | 14.0685 |
| 7–30 days | 0.0596 | 0.3375 | 4.9401 | 0.0492 | 0.3932 | 8.3131 |
| 30–90 days | 0.1158 | 0.2218 | 1.6704 | 0.0903 | 0.3496 | 3.7753 |
| 90–180 days | 0.1276 | 0.064 | 0.4228 | 0.0974 | 0.1947 | 2.1029 |
| 180–365 days | 0.1869 | 0.032 | 0.1586 | 0.1597 | 0.113 | 0.7054 |
| over 1 year | 0.4627 | 0.0044 | 0.0168 | 0.5681 | 0.0136 | 0.0241 |
| Label half-life (median) | | | 48.8 days | | | 68.8 days |

The half-life is a property of the setting, not a constant. For the Criteo conversion streams (Section 3.7) we predicted a half-life below 7 days before running the band oracles (H24). The curve was again monotone (median ρ = −1, 8/8 campaigns, p = 0.0039) and the median half-life was 2.57 days (median R² 0.95): on a time scale where conversions arrive within days, labels lose their value within days. Labels older than 14 days recovered nothing of the gap (median −0.0076).

**Table 6b. Criteo: value per corrected label by label age (8 campaigns, seeds 100–102; `tables/cycle5b_E24_criteo_age_curve.csv`).**

| Label age | Share of wrong labels | Gap recovered | Value per label |
|---|---|---|---|
| 0–6 hours | 0.0422 | 0.2729 | 6.7686 |
| 6 hours–1 day | 0.0964 | 0.4908 | 5.3386 |
| 1–3 days | 0.2167 | 0.6086 | 2.7701 |
| 3–7 days | 0.2901 | 0.2814 | 0.9671 |
| 7–14 days | 0.251 | 0.0989 | 0.3784 |
| over 14 days | 0.101 | -0.0076 | -0.0742 |
| Label half-life (median) | | | 2.57 days |

## 6 Why: drift

If recent labels matter because they describe the current development process, removing the change of P(x, y) over time should shrink both the cost of latency and the advantage of recent labels. We pre-registered this (H12, H12b) and ran the drift-destroying shuffle on all 26 held-out projects with seeds 100–102.

**Table 7. Mechanism control: medians over 26 projects, with real time order and with (features, label) shuffled in time while keeping each commit's discovery delay (`tables/cycle3_E13_mechanism.csv`).**

| Quantity | Real order | Drift destroyed | One-sided Wilcoxon p |
|---|---|---|---|
| Latency cost: nowait → oracle AUC gap | 0.0774 | 0.0285 | 1.5 × 10⁻⁸ |
| Young-30 share of the gap recovered | 0.592 | 0.2644 | — |
| Per-label advantage, v young-30 − v old-180 | 5.9036 | 2.3482 | 0.00018 |

Without drift, the latency cost falls by about two thirds (H12b) and the advantage of a recent label more than halves (H12). On activemq and groovy, where the last 30 days recovered nothing in real order, the shuffled data behave like the other projects, which points to something unusual in their recent histories rather than to a failure of the decomposition. A drift-free residual remains: recent labels are still worth more per label (2.3482), possibly because the false-clean labels of a short recent window are dense and systematic while old ones are scattered. We have not tested this.

If drift is the mechanism, destroying less of it should remove less of the effect. Shuffling only within blocks of 500 or 2000 commits gives a monotone dose-response (Table 8; H15 and H15b, pre-registered): the median per-project rank correlation between the amount of drift destroyed and the recency advantage is −1, and likewise for the latency cost.

**Table 8. Graded drift control: medians over 26 projects (seeds 100–101; `tables/cycle4_E16_graded_drift.csv`).**

| Drift destroyed | None | Blocks of 500 | Blocks of 2000 | Full |
|---|---|---|---|---|
| Per-label advantage, v young-30 − v old-180 | 5.8481 | 4.7161 | 3.3251 | 2.2562 |
| Latency cost (AUC gap) | 0.076 | 0.069 | 0.0419 | 0.0266 |

One-sided Wilcoxon p for a negative trend: 1.2 × 10⁻⁵ (advantage) and 1.7 × 10⁻⁶ (cost).

**Is the effect an artefact of scarce early data?** Early in a stream only young labels exist and training data are scarce, so recent labels could look valuable for that reason alone. Scoring only the second half of each stream (H18a, pre-registered) the effect becomes larger, not smaller: median value per label 9.0174 for labels younger than 30 days against 0.1645 for labels older than 180 days (25/26 projects, p = 5.5 × 10⁻⁶). We also expected the drift-free residual of Table 7 to be this learning-curve artefact (H18b). With shuffled data and second-half scoring the median advantage fell from 2.2553 to 0.4704, but the paired test was not significant (p = 0.129), so we cannot claim to have explained the residual. Descriptively, without drift and with plentiful data, latency cost very little (median gap 0.0074 AUC against 0.0485 in real order).

**Can a direct drift measure explain the differences between projects?** No. We pre-registered that a direct measure of how fast old labelled data lose relevance (AUC of a model trained on 30–180-day-old data minus one trained on data older than a year, true labels, equal sizes) would predict across projects how much more a recent label is worth (H27, H28). It did not (Spearman ρ = −0.179 and −0.035; within-benchmark permutation p = 0.77 and 0.55). The drift explanation therefore rests on the ablation controls (Tables 7 and 8), which show that temporal structure drives most of the effect on average; what makes one project's recency effect larger than another's remains open.

**Timing and drift together.** The early-versus-late advantage of revealing the same long-dormant defects (Table 5) shrank from 0.0452 to 0.01 AUC when drift was destroyed (H19, p = 1.5 × 10⁻⁸), yet early still beat late on 25/26 shuffled projects. Most of the value of timely labels comes from drift; a smaller part does not.

## 7 Robustness

**Table 9. Second learner (logistic regression; 26 held-out projects, seeds 100–102; `tables/cycle3_E14_lr_decomposition.csv`).**

| Quantity | Value |
|---|---|
| Projects with an AUC gap above 0.005 | 24 of 26 |
| Median latency cost (AUC gap) | 0.0146 |
| Median v young-30 / v old-180 | 4.8723 / 0.259 |
| Projects with v young > v old | 20 of 24 |
| One-sided Wilcoxon p | 0.0245 |

The per-label recency effect holds with logistic regression (pre-registered H13), at the boundary of our pre-registered criterion. The whole latency cost is about five times smaller for this less flexible learner (0.0146 against 0.0774 AUC), which fits the drift reading: a model that can track the current concept loses more when the current labels are missing. The H5 verdicts are identical on the plan_v4 seeds alone, and doubling all discovery delays did not change the comparison between label policies (Section 4).

**Forgetting learner.** A sliding-window learner that trains only on the most recent 2000 commits already discounts old labels. Recent labels were still worth far more per label (median 4.0878 against 0.0403; 24/26 projects; H20, p = 1.3 × 10⁻⁶).

### 7.1 Outside software engineering

On the Criteo post-click conversion streams (H17, H17b, pre-registered), labels younger than one day were a median 0.1382 of the wrong labels and recovered 0.5959 of the gap, while labels older than seven days recovered 0.0904 (Table 10). Recent labels were worth more per label on 8 of 8 campaigns. Destroying drift reduced the latency cost on 8 of 8 campaigns, but only by about a third, and after shuffling recent labels still recovered a similar share of the gap: in this advertising data a larger part of the recency value does not come from drift. The per-label pattern generalises; the size of the drift share is domain-dependent.

**Table 10. Criteo post-click conversion, 8 campaigns (seeds 100–102; `tables/cycle4_E18_criteo.csv`).**

| Quantity | Value |
|---|---|
| Median latency cost (AUC gap) | 0.0235 |
| Young < 1 d: share of wrong labels / share of gap recovered | 0.1382 / 0.5959 |
| Old > 7 d: share of gap recovered | 0.0904 |
| Median v young / v old | 4.5587 / 0.2564 |
| Campaigns with v young > v old | 8 of 8 (p = 0.0039) |
| Latency cost with drift destroyed | 0.0157 (8 of 8 lower, p = 0.0039) |

### 7.2 Spending a fixed labelling budget

The finding predicts where a fixed labelling budget should go. On top of the strongest baseline (ODaSC-kNN-W30) we spent 5% of each update batch on inspections that reveal true labels, either HumLa-style on the riskiest new commits at commit time or on the riskiest commits older than 180 days (H26, pre-registered; 34 projects, seeds 100–101; `tables/cycle6_E26_inspection.csv`). Inspecting new commits gave a higher ROC-AUC than inspecting old ones on 30 of 34 projects (mean 0.7844 against 0.7786; p = 2.6 × 10⁻⁸) and a higher G-mean than no inspection on 28 of 34 (0.7086 against 0.7047; p = 7.5 × 10⁻⁵). The same budget spent on old commits did not change G-mean at all (0.7047). The gain at this budget is consistent but small. A pre-registered budget sweep (1%, 10% and 20%; H30) showed a clear dose-response in ranking only when the budget was spent on new commits (median ROC-AUC 0.782 without inspection; 0.7843, 0.7964 and 0.8013 for new commits; 0.7816, 0.7845 and 0.7845 for old ones), but at 20% the effort-aware recall at 20% of changed lines did not separate new from old inspections (0.1508 against 0.1334, p = 0.5) and the median G-mean gain was 0.0088, so H30 was refuted: the practical payoff of spending labels on recent commits is real in ranking but modest in decisions.

### 7.3 How much do early labels buy?

If a random fraction f of all defects were discovered within a week (for instance through test feedback or inspection), the share of the latency cost recovered would be 0.122 for f = 0.1, 0.2905 for f = 0.25 and 0.5181 for f = 0.5 (Table 11). At f = 0.25 it exceeded 0.25 on 20 of 26 projects (H16, p = 0.0011): each defect found early removes slightly more than its proportional share.

**Table 11. Fast feedback (26 held-out projects, seeds 100–101; `tables/cycle4_E17_fast_feedback.csv`).**

| Fraction of defects found within 7 days | 0.1 | 0.25 | 0.5 |
|---|---|---|---|
| Median share of the latency cost recovered | 0.122 | 0.2905 | 0.5181 |

All six plan_v9 hypotheses passed after Holm correction over the six (largest adjusted p = 0.0078).

## 8 Implications

**For JIT-SDP practice.** The expensive missing labels are those of the last few weeks. A team that wants a better online model should invest in early labels for recent commits (Table 11 gives the expected return): inspection of flagged commits (HumLa), test feedback (Tian et al. 2026) or reviewer signals. Better treatment of long-dormant defects, or yet another re-weighting of provisional negatives, targets a small part of the cost.

**For JIT-SDP research.** Compare label policies only after giving each the same latency-aware operating point, otherwise threshold effects pass for label-policy effects. Report the ranking gap to an oracle separately from decision metrics. Use the decomposition and the shuffle control to say where, and why, a new method gains.

**Beyond defect prediction.** Labels that arrive late and one-sidedly also occur in fraud detection (chargebacks), conversion-rate prediction and clinical prediction. The protocol transfers unchanged: partial oracles by label age, normalised by the number of labels corrected, plus a drift-destroying shuffle that keeps each example's delay.

## 9 Threats to validity

- **Construct.** All three benchmarks label defects through fix links (SZZ-style); defects never fixed remain labelled clean. FreshJIT uses keyword-identified fixes, which miss unlabelled fixes and include some non-fixes. ApacheJIT lacks the 'lt' metric.
- **Internal.** ODaSC is our kNN-based re-implementation on LightGBM, not the original Hoeffding-tree ensemble; PBSA was not included. These affect Section 4 only, not the decomposition. The partial oracles change labels, not model capacity, so they isolate label information. The shuffle control keeps delays but also removes legitimate temporal structure (for example, developers' growing experience); "drift" here means any change of P(x, y) over time.
- **Mechanism by ablation only.** A direct drift measure did not predict between-project differences (H27, H28 refuted).
- **Unexplained residual.** Our pre-registered learning-curve explanation of the drift-free part (H18b) was not supported.
- **Statistical.** With 8–10 projects per benchmark, small effects are hard to detect; H13 passed at the boundary of its criterion; the density explanation (H11) failed, and the drift-free residual is unexplained.
- **Re-use of data.** The Cabral test projects and ApacheJIT were used for the method confirmation before the decomposition was tested on them. FreshJIT was mined after H10 was fixed and is the only benchmark untouched at hypothesis time.
- **External.** Open-source projects plus one advertising dataset; two learners; the share of the effect due to drift differed between domains. The 365-day scoring cutoff leaves some late discoveries out of final labels, which likely understates the old-label share of the cost.

## 10 Conclusion

We set out to reduce the cost of verification latency in online JIT-SDP with a better label policy, and failed: our weighting tied the strongest existing policy on three benchmarks. Measuring where the cost sits proved more useful than another policy. The labels that matter are the newest: per corrected label they are worth far more than old labels, on a benchmark built after we fixed this hypothesis and on 24 of 26 projects overall. Their value halves within weeks in software projects (18–69 days depending on the estimator) and within one to three days for advertising conversions, and this holds when the number of corrected labels is held fixed. They matter mostly because the process drifts: with drift removed, most of the cost of latency disappears. Methods for this problem should aim at getting recent labels earlier, and should be evaluated against threshold-matched baselines and the oracle's ranking gap.

## Declarations

- **Data availability.** Cabral et al. (Zenodo 2591761) and ApacheJIT (Zenodo 5907847) are public. FreshJIT (`data/freshjit/`) is derived from public repositories (commit SHAs, metrics, labels, discovery times; mining script `scripts/mine_freshjit.py`; repository HEADs recorded). All per-run results are in `results/raw_results.jsonl`.
- **Code availability.** To be completed by the authors (repository URL / archive DOI).
- **Compute.** CPU only; ledger in `state/budget.json`.
- **Use of AI assistance.** The journal choice, literature search, code, data mining, experiments, analyses and this draft were produced by an AI research agent (Claude, Anthropic) running an autonomous research protocol; every number was traced to a result file by `scripts/audit_numbers.py` and references were checked against Crossref. The authors must state what they verified themselves.
- **Ethics.** Only public open-source repository data were used; no human participants.
- **Funding, competing interests, author contributions.** To be completed by the authors.

## Appendix: plan deviations

**Table 12. Deviations from the first plan.**

| Plan | Written | What changed | Data seen at that point |
|---|---|---|---|
| plan_v1 | before any run | LAW, fixed 0.5 threshold for all methods, W tuned on dev | none |
| plan_v2 | during dev tuning | ODaSC-style baseline added | dev results of plan_v1 methods |
| plan_v3 | after dev tuning (frozen) | latency-corrected threshold designed after LAW's poor operating point on dev, offered to every baseline | dev only (44 configurations) |
| plan_v4 | after E1 (Cabral test) | H5 decomposition and H6 ApacheJIT replication | E1; ApacheJIT untouched |
| plan_v5 | after E8 | H5 on all seeds; H9 threshold study | E8; E7 not analysed |
| plan_v6 | after review round 1 | FreshJIT mining procedure, candidates, inclusion rule; H10, H11 | Cabral test and ApacheJIT decomposition and label counts; FreshJIT not yet mined |
| plan_v7 | while E11/E12 ran | drift-destroying shuffle control; H12, H12b | FreshJIT mining summaries only |
| plan_v8 | after H10 was analysed | second learner; H13 | E11; one-project LR smoke test |
| plan_v9 | after blind novelty review (16/25) | same-commit timing (H14), graded drift (H15, H15b), fast feedback (H16), Criteo (H17, H17b) | all earlier results; Criteo file not yet downloaded |
| plan_v10 | after blind novelty review (17/25) | late-window scoring (H18a, H18b), timing × drift (H19), forgetting learner (H20), age curve (H21) | all earlier results |
| plan_v11 | after H21 and the post-hoc half-life | FreshJIT-2 list and rule; H22, H23 (half-life interval), H24 (Criteo half-life < 7 days) | E22; FreshJIT-2 not mined except three projects' counts |
| plan_v12 | after blind novelty review (18/25) | count-matched oracles (H25a, H25b), equal-budget inspection (H26a, H26b), half-life fit sensitivity | all earlier results |
| plan_v13 | after blind novelty review (17/25) | direct drift measure (H27, H28), budget sweep with effort-aware recall (H30), pooled half-life | all earlier results |

## References

- Castellani, A., Schmitt, S., Hammer, B. (2022). Stream-based active learning with verification latency in non-stationary environments. ICANN 2022. https://doi.org/10.1007/978-3-031-15937-4_22
- Diemert, E., Meynet, J., Galland, P., Lefortier, D. (2017). Attribution modeling increases efficiency of bidding in display advertising. AdKDD & TargetAd Workshop, KDD 2017. Data: https://huggingface.co/datasets/criteo/criteo-attribution-dataset
- Grzenda, M., Gomes, H. M., Bifet, A. (2020). Delayed labelling evaluation for data streams. Data Mining and Knowledge Discovery. https://doi.org/10.1007/s10618-019-00654-y
- Žliobaitė, I. (2010). Change with delayed labeling: when is it detectable? ICDM Workshops 2010. https://doi.org/10.1109/ICDMW.2010.49
- Ahluwalia, A., Falessi, D., Di Penta, M. (2019). Snoring: a noise in defect prediction datasets. MSR 2019. https://doi.org/10.1109/MSR.2019.00019
- Cabral, G. G., Minku, L. L., Shihab, E., Mujahid, S. (2019). Class imbalance evolution and verification latency in just-in-time software defect prediction. ICSE 2019. https://doi.org/10.1109/ICSE.2019.00076
- Cabral, G. G., Minku, L. L. (2023). Towards reliable online just-in-time software defect prediction. IEEE TSE. https://doi.org/10.1109/TSE.2022.3175789
- Chapelle, O. (2014). Modeling delayed feedback in display advertising. KDD 2014. https://doi.org/10.1145/2623330.2623634
- Chen, T.-H., Nagappan, M., Shihab, E., Hassan, A. E. (2014). An empirical study of dormant bugs. MSR 2014. https://doi.org/10.1145/2597073.2597108
- Chen, Y., et al. (2022). Asymptotically unbiased estimation for delayed feedback modeling via label correction (DEFUSE). WWW 2022. https://doi.org/10.1145/3485447.3511965
- Csaba, B., et al. (2024). Label delay in online continual learning. NeurIPS 2024. https://arxiv.org/abs/2312.00923
- Elkan, C., Noto, K. (2008). Learning classifiers from only positive and unlabeled data. KDD 2008. https://doi.org/10.1145/1401890.1401920
- Falessi, D., Ahluwalia, A., Di Penta, M. (2021). The impact of dormant defects on defect prediction: a study of 19 Apache projects. ACM TOSEM. https://doi.org/10.1145/3467895
- Gao, H., Yang, Y. (2022). Multi-head online learning for delayed feedback modeling. arXiv:2205.12406. https://arxiv.org/abs/2205.12406
- Gu, S., et al. (2021). Real negatives matter: continuous training with real negatives for delayed feedback modeling (DEFER). KDD 2021. https://doi.org/10.1145/3447548.3467086
- Höhle, M., an der Heiden, M. (2014). Bayesian nowcasting during the STEC O104:H4 outbreak in Germany, 2011. Biometrics. https://doi.org/10.1111/biom.12194
- Kalbfleisch, J. D., Lawless, J. F. (1989). Inference based on retrospective ascertainment. JASA. https://doi.org/10.1080/01621459.1989.10478780
- Keshavarz, H., Nagappan, M. (2022). ApacheJIT: a large dataset for just-in-time defect prediction. MSR 2022. Data: https://doi.org/10.5281/zenodo.5907847
- Lagakos, S. W., Barraj, L. M., De Gruttola, V. (1988). Nonparametric analysis of truncated survival data, with application to AIDS. Biometrika. https://doi.org/10.1093/biomet/75.3.515
- Li, H., et al. (2021). Follow the prophet: accurate online conversion rate prediction in the face of delayed feedback. SIGIR 2021. https://doi.org/10.1145/3404835.3463045
- Liu, X., Zhou, Y., Tang, Y., Qian, J., Zhou, Y. (2025). Human-in-the-loop online just-in-time software defect prediction: what have we achieved and what do we still miss? Sci. Comput. Program. 244:103296. https://doi.org/10.1016/j.scico.2025.103296
- Song, L., Li, S., Minku, L. L., Yao, X. (2022). A novel data stream learning approach to tackle one-sided label noise from verification latency (ODaSC). IJCNN 2022. https://doi.org/10.1109/IJCNN55064.2022.9891911
- Song, L., Minku, L. L., Teng, X., Yao, X. (2023). A practical human labeling method for online just-in-time software defect prediction (HumLa). ESEC/FSE 2023. https://doi.org/10.1145/3611643.3616307
- Song, L., Minku, L. L., Yao, X. (2023b). On the validity of retrospective predictive performance evaluation procedures in just-in-time software defect prediction. EMSE. https://doi.org/10.1007/s10664-023-10341-8
- Tian, D., Song, L., Su, X. (2026). Just-in-time quality assurance with assistance of automated defect prediction and code testing. ACM TOSEM. https://doi.org/10.1145/3779653
- Valavi, E., Hestness, J., Ardalani, N., Iansiti, M. (2022). Time and the value of data. arXiv:2203.09118 (Harvard Business School Working Paper 21-016). https://arxiv.org/abs/2203.09118
- Wang, F. (2026). Replication package for "Recalibration vs. retraining for just-in-time defect prediction under limited and delayed labels: a multi-source empirical study". Zenodo. https://doi.org/10.5281/zenodo.24527309
- Wang, Y., et al. (2023). Unbiased delayed feedback label correction for conversion rate prediction (ULC). KDD 2023. https://doi.org/10.1145/3580305.3599536
- Yang, J., et al. (2021). Capturing delayed feedback in conversion rate prediction via elapsed-time sampling (ES-DFM). AAAI 2021. https://doi.org/10.1609/aaai.v35i5.16587
- Yasui, S., et al. (2020). A feedback shift correction in predicting conversion rates under delayed feedback (FSIW). WWW 2020. https://doi.org/10.1145/3366423.3380032
- Yasui, S., Kato, M. (2022). Learning classifiers under delayed feedback with a time window assumption. KDD 2022. https://doi.org/10.1145/3534678.3539372
