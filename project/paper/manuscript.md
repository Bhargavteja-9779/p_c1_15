# What verification latency costs online just-in-time defect prediction, and where: a pre-registered study on two benchmarks

*Authors, affiliations, ORCID: to be completed by the authors.*

*Target journal: Journal of King Saud University – Computer and Information Sciences (Springer Nature).*

## Abstract

**Problem.** Online just-in-time software defect prediction (JIT-SDP) retrains a model as labels arrive. A commit's label is not known when it is made: a defect it introduced is only found later, when a fix points back at it. Every recent "clean" commit is therefore only provisionally clean, and the standard remedy is to wait W days before trusting a clean label.
**What existing approaches miss.** Methods for this problem propose new label policies (waiting, class re-weighting, confidence-based relabelling), but no study has measured where the cost of latency actually lies: in the decision threshold, in the label policy, or in the ranking learned from missing labels.
**What we did.** We started by proposing a latency-aware weighting (LAW) of provisionally clean commits, borrowed from delayed-feedback conversion modelling and fitted with a truncation-corrected discovery-delay estimator. We tuned it and six baselines on four development projects with equal budgets, froze it, and tested it on 10 held-out projects of the Cabral et al. benchmark and on 8 projects of ApacheJIT that no part of the study had touched, with five pre-fixed seeds.
**Key numbers.** On the Cabral test projects LAW beat a waiting-time baseline given the same latency-corrected threshold (+0.0202 G-mean, Holm p = 0.0195), but this did not replicate on ApacheJIT (+0.004). It was equivalent within ±0.02 G-mean to our re-implementation of the strongest baseline, ODaSC (+0.0009, 95% CI [-0.0111, 0.013]), and not distinguishable from any baseline on ApacheJIT (+0.0052 vs ODaSC-kNN-W30, CI [-0.0272, 0.0376]). Its new component, the truncation-corrected delay estimator, added only 0.0026 G-mean. Label policies that handle the newest provisional negatives were not distinguishable from each other (spread of means 0.0202 and 0.0144 G-mean on the two benchmarks), while an oracle with immediate labels stayed 0.05–0.06 ROC-AUC above. The ranking gap is benchmark-dependent in size but not in kind: revealing only the labels of commits younger than 30 days recovered a median 76% of it on the Cabral test projects (pre-registered; labels older than 180 days: 6%) but only 34% on ApacheJIT (pre-registered hypothesis refuted). In an exploratory analysis on both benchmarks, these young labels were a small minority of the wrong labels (8% and 12%), yet worth far more per label than old ones.
**Implication.** The choice among existing label policies matters less than the literature's focus suggests; the remaining cost of latency is mostly the missing labels of recent commits, and how much they matter varies between benchmarks for reasons we could only partly explain. We report the failed method openly and release all code, configurations and per-run results.

## 1 Introduction

### 1.1 The problem

JIT-SDP flags risky commits at commit time so that reviewers can look at them first. In practice the model is trained online: every so often it is retrained on past commits, using whatever labels are known at that moment. The difficulty is that a defect-inducing commit is only recognised as such when a later bug fix is traced back to it. In the 14 projects of Cabral et al. (2019), we reconstructed discovery times and found median commit-to-discovery delays per project between 16 days (brackets) and 416 days (spring-integration). At any moment, many recent commits that look clean are in fact defect-inducing.

### 1.2 What people do, and what we expected to fix

The established remedy is a waiting time: a commit is trusted as clean only after W days (Cabral et al. 2019). ODaSC (Song et al. 2022) adds a feature-space confidence for those clean labels. Our first observation, from a model-free analysis of all 14 projects, was that waiting barely cleans the labels. Moving from W = 0 to W = 90 days lowered the share of training negatives that are truly defect-inducing only from 0.125 to 0.1193 for tomcat and from 0.0566 to 0.0442 for brackets (Table 5). Its main effect is to change what the recent training data look like: recent commits enter training only if they are already known to be buggy.

This suggested an idea from the delayed-feedback literature in online advertising (Chapelle 2014): keep every recent commit, but weight its provisional clean label by the probability that it is in fact an undiscovered defect, given its age and the distribution of discovery delays. We called this latency-aware weighting (LAW) and fitted the delay distribution with a reverse-time estimator for right-truncated data (Lagakos et al. 1988), because the long delays are only observable for old commits.

### 1.3 It did not work

We tuned LAW and all baselines on four development projects with equal budgets (44 configurations), froze the best LAW variant, and ran a confirmation on 10 held-out projects with five seeds fixed in advance. LAW beat the waiting-time family but tied ODaSC, the strongest baseline. The ablation showed that the truncation-corrected estimator, the one component we thought was new, added only 0.0026 G-mean. A no-re-tuning replication on 8 ApacheJIT projects, which no part of the study had touched before, produced a tie with every baseline. Section 5 reports these failures in full.

### 1.4 What the failure taught us

Two observations from the failed method changed the question. First, most of LAW's apparent advantage on development data came from a latency-corrected decision threshold rather than from the weights, and giving the same threshold to the baselines closed most of the gap. Second, the oracle that sees true labels immediately was only about 0.02–0.04 G-mean above the best policies but 0.05–0.06 ROC-AUC above them: the remaining cost of latency is in how commits are ranked, not in where the cut-off is placed. We therefore asked which missing labels carry this ranking cost, and pre-registered the answer we expected from a development-set diagnostic before running it on the held-out data.

### 1.5 Contributions

1. A pre-registered negative result: a latency-aware weighting method adapted from delayed-feedback modelling, with a truncation-corrected delay estimator, does not beat the strongest existing baseline on two benchmarks (Tables 2 and 3). The estimator component adds only 0.0026 G-mean (Table 4).
2. Evidence that, once the newest provisional negatives are handled, our implementations of existing label policies are not distinguishable on G-mean on either benchmark (spread 0.0202 and 0.0144), with formal equivalence within ±0.02 shown only for LAW versus ODaSC-kNN on the Cabral test projects (Tables 2, 3 and 6). The grouping into policies that handle the newest negatives was made after seeing results.
3. A benchmark-dependent decomposition of the ranking cost of latency by label age (Table 7): on the Cabral test projects the labels of the last 30 days recover a median 76% of the oracle gap and labels older than 180 days 6%; on ApacheJIT the pre-registered hypothesis fails. An exploratory label-count analysis (Table 9, Figure 2) shows that on both benchmarks the young labels are a small share of the wrong labels but carry a disproportionate share of the gap.
4. A model-free characterisation of waiting-time labelling on 14 projects (Table 5) and a full, re-runnable evaluation harness with every run's result file.

## 2 Related work

**Verification latency in online JIT-SDP.** Cabral et al. (2019) introduced the waiting-time labelling framework and the ORB method, which adds class-imbalance boosting. Cabral and Minku (2023) show that concept drift combined with latency impairs the stability of online JIT-SDP. Song, Minku and Yao (2023b) find that the waiting time has little effect on the validity of retrospective evaluation. Cabral and Minku also propose PBSA, which we did not include as a baseline (Section 8). These works design or evaluate label policies; they do not measure which missing labels carry the predictive cost.

**Dormant defects.** Outside online learning, defects that stay hidden for long periods are well documented: Chen et al. (2014) study dormant bugs, Ahluwalia et al. (2019) call the resulting mislabelled classes 'snoring', and Falessi et al. (2021) show that dormant defects reduce recall and propose dropping recently labelled-clean classes from training, an age-based hard filter. Tian, Song and Su (2026) obtain labels for recent changes from test feedback in online JIT-SDP, which is one practical way to supply the recent labels that our decomposition (Section 6.3) finds most valuable; from its abstract we could not tell whether it measures their value by age.

**Label noise from latency.** ODaSC (Song et al. 2022) formulates the one-sided label noise created by waiting-time labelling and down-weights low-confidence clean labels using feature-space micro-clusters. It is the closest prior work and the strongest baseline here.

**Human labelling.** HumLa (Song et al. 2023) lets developers inspect commits the model flags, which removes latency for those commits. Liu et al. (2025) revisit it with non-zero inspection time and observed-label evaluation. Our development-only check of which commits to inspect (Section 6.4) found nothing better than their top-risk choice.

**Delayed feedback outside software engineering.** In conversion-rate prediction, Chapelle (2014) introduced the posterior weight p·S(a)/(1 − p + p·S(a)) that LAW uses; FSIW (Yasui et al. 2020), ES-DFM (Yang et al. 2021), DEFER (Gu et al. 2021), DEFUSE (Chen et al. 2022) and ULC (Wang et al. 2023) refine it. Gao and Yang (2022) train separate heads per delay window to trade freshness against correctness. In continual learning, Csaba et al. (2024) show that accuracy falls as label delay grows. Yasui and Kato (2022) formalise waiting as a time-window assumption, and Li et al. (2021) aggregate per-window models. LAW's weight is also an age-dependent label frequency in the positive-unlabeled sense of Elkan and Noto (2008). These works motivate freshness, but none decomposes the cost of latency by label age on software data.

**Truncated delay estimation.** The reverse-time product-limit estimator for right-truncated data (Lagakos et al. 1988; Kalbfleisch and Lawless 1989) is standard in epidemiological nowcasting (Höhle and an der Heiden 2014).

**Recalibration under delayed labels.** Wang (2026) compares recalibration against retraining for JIT-SDP under limited and delayed labels on ApacheJIT, with first-fix-delay replays and 15- and 90-day waits (replication package; we did not find the associated paper). Our threshold results (Section 6.2) address the same question and are presented as a confirmation, not a contribution.

**Claim → closest prior work → difference.**

| Claim | Closest prior work | Exact difference |
|---|---|---|
| C1 LAW improves online JIT-SDP | ODaSC (Song et al. 2022); DFM weight (Chapelle 2014) | Not supported; we report it as a negative result |
| C2 After handling the newest negatives, label policies are not distinguishable | Cabral et al. 2019; Song et al. 2022; Wang 2026 (recalibration) | Seven of our implementations compared under the same tuned threshold on two benchmarks with pre-fixed seeds; equivalence shown only partly |
| C3 The ranking cost of latency is concentrated in the newest labels | Csaba et al. 2024 (delay hurts; rehearse samples similar to new data); Gao and Yang 2022 (per-window heads); Falessi et al. 2021 (drop recent clean data); Tian et al. 2026 (test feedback for recent changes) | Per-age decomposition with partial oracles and a label-count control on JIT-SDP; benchmark-dependent |
| C4 Waiting barely denoises | Song, Minku and Yao 2023b (waiting time and evaluation validity) | Measures training-label noise by age rather than evaluation validity |

## 3 Problem formulation

Commits arrive in time order. Commit i, made at time t_i with change metrics x_i, has a final label y_i ∈ {0, 1}; if y_i = 1, the defect is discovered at time t_i + D_i. At an update time T the learner sees, for every earlier commit, the observed label 1[y_i = 1 and t_i + D_i ≤ T]. Commits with an observed 0 are provisionally clean. A label policy decides which past commits to train on and with which labels and weights. Predictions for commits made between two updates are made at commit time with the current model and a threshold, and are scored against final labels (prequential test-then-train).

**Label policies compared.** *Oracle*: true labels at once (upper bound). *Nowait*: observed labels at face value. *Wait-W*: positives as soon as found; negatives only when older than W days (Cabral et al. 2019). *ORB-W*: Wait-W with ORB class-weight boosting. *ODaSC-kNN-W* (our re-implementation; written ODaSC in tables): Wait-W where a clean label with low confidence (from its k = 50 nearest labelled neighbours, a stand-in for ODaSC's DenStream micro-clusters, with k and δ = 0.9 not tuned) is counted as both classes. The original method uses a Hoeffding-tree ensemble; ours uses the same LightGBM learner as every other policy. *LAW*: every provisionally clean commit of age a is split into a positive copy with weight q and a negative copy with weight 1 − q, q = p·S(a)/(1 − p + p·S(a)), where S(a) is the probability that a defect is still undiscovered at age a (estimated from discoveries seen before T, with the reverse-time estimator or naively) and p is the previous model's de-biased probability (model prior) or the mature defect rate (base prior).

**Thresholds.** Fixed 0.5, or *gmax_lat*: the threshold that maximises G-mean over the last 2000 scored commits, where not-yet-found commits receive a soft positive weight from S(a). Every baseline was offered the same threshold.

## 4 Experimental setup

**Data.** (i) The Cabral et al. (2019) artifact (Zenodo 2591761; sha256 in `literature/data_sha256.txt`): 14 GitHub projects with 14 change metrics, commit times and discovery times. Before any modelling, a seeded draw split them into dev = {fabric, neutron, nova, sentry} and test = the other 10. (ii) ApacheJIT (Keshavarz and Nagappan 2022; Zenodo 5907847): the 8 Apache projects with at least 2000 commits and at least one defect that do not overlap the Cabral test set (activemq, cassandra, flink, groovy, hbase, hive, ignite, kafka). Discovery time is the earliest linked fix date; the 'lt' metric is unavailable and set to 0. ApacheJIT is a curated sample of commits, not full histories.

**Learner and protocol.** Class-balanced LightGBM (150 trees, learning rate 0.05, 31 leaves), retrained every 100 commits after a 500-commit warm-up on the labels observable at that time. The last 365 days of each project are excluded from scoring so that final labels are reasonably complete. Features are log-transformed commit-time metrics; no statistic is fitted on future data (`tests/test_no_future.py` checks that future discoveries cannot change past predictions).

**Tuning budget.** On dev only, with seeds 0–2, we ran 44 configurations (528 runs): W ∈ {15, 30, 60, 90, 180} for Wait, ORB and ODaSC, each with and without the latency-corrected threshold, and 12 LAW variants. Every idea tried is logged in `state/variants_tried.csv`.

**Confirmation.** Seeds 100–104 were fixed before any run. The frozen comparison (plan_v3) ran on the Cabral test projects (E1–E3) and, without re-tuning, on ApacheJIT (E8). Hypotheses H5 (decomposition) and H6 (replication) were written in `experiments/plan_v4.yaml` before any ApacheJIT run. plan_v5 extended H5 to all five confirmation seeds (E7b) and added H9; it was written after the E8 results were known, including the ApacheJIT means of three of the seven thresholded policies used in H9b. When plan_v5 was committed, some E7 result files already existed on disk but had not been analysed. This cannot be verified from the repository, so we also report H5 on the plan_v4 seeds alone: the verdict is the same (Cabral test: median young-30 recovery 0.7613, old-180 0.0404, supported; ApacheJIT: 0.3338 and 0.1015, refuted).

**Table 1. Deviations from the first plan.**

| Plan | Written | What changed | Data seen at that point |
|---|---|---|---|
| plan_v1 | before any run | LAW (lagakos, model prior), fixed 0.5 threshold for all methods, W tuned on dev | none |
| plan_v2 | during dev tuning | ODaSC-style baseline added with the same W grid | dev results of plan_v1 methods |
| plan_v3 | after dev tuning (frozen) | latency-corrected threshold (gmax_lat) designed after LAW's poor operating point on dev, offered to every baseline; LAW variant selected on dev | dev only (44 configurations) |
| plan_v4 | after E1 on Cabral test | H5 decomposition (E7) and H6 ApacheJIT replication (E8) pre-registered | Cabral test results of E1; ApacheJIT untouched |
| plan_v5 | after E8 | E7b (all five seeds for H5) and H9 / E10 | E8 on ApacheJIT; E7 not analysed |

LAW received 12 dev variants, each waiting-time family 10 (5 W values × 2 thresholds), and ODaSC-kNN 10 with k and δ fixed.

**Statistics.** Per-project means over seeds (the mean seed SD of G-mean is 0.0026 on the Cabral test projects and 0.0035 on ApacheJIT, so the effective sample is the 8–10 projects); paired two-sided Wilcoxon signed-rank tests over projects; Holm correction within each family; 10,000-sample bootstrap 95% CIs of the mean paired difference. A difference counts as non-trivial at ≥ 0.02 G-mean (fixed in plan_v1); equivalence is claimed only when the paired t-interval lies inside ±0.02. With 8–10 projects, differences below about 0.02 cannot be detected reliably. Metrics: G-mean of the per-class recalls (primary, as in Cabral et al. 2019), ROC-AUC, recalls, MCC.

**Hardware.** 4 CPU cores, 15 GB RAM, no GPU.

## 5 What did not work: the latency-aware weighting

### 5.1 Development results

On dev, LAW ranked commits best but decided worst. With a fixed threshold its mean dev G-mean was 0.6128 (model prior), below Wait-90 (0.7095) and ODaSC-W30 (0.7497), while its mean dev ROC-AUC was the highest. Adding the latency-corrected threshold lifted it to 0.7632 and lifted the baselines too (Wait-30: 0.6206 to 0.7437; nowait: 0.3855 to 0.6881). The best LAW variant led the best baseline by 0.0135 after 44 configurations, below our 0.02 margin. We froze it anyway rather than keep tuning.

### 5.2 Confirmation on the Cabral test projects

Table 2 shows the frozen comparison on 10 held-out projects with five seeds each.

**Table 2. Mean G-mean over the 10 Cabral test projects (seeds 100–104) and paired comparison with LAW.**

| Policy | G-mean | 95% CI | ROC-AUC | LAW − policy | CI of difference | Holm p |
|---|---|---|---|---|---|---|
| Oracle (upper bound) | 0.7148 | [0.691, 0.7398] | 0.8154 | — | — | — |
| LAW (frozen) | 0.6961 | [0.675, 0.7202] | 0.7506 | — | — | — |
| ODaSC-W15 + threshold | 0.6953 | [0.6711, 0.7208] | 0.764 | 0.0008 | [-0.005, 0.0067] | 1.0 |
| ODaSC-W30 (primary comparator) | 0.6952 | [0.6756, 0.7146] | 0.7621 | 0.0009 | [-0.0086, 0.0114] | 1.0 |
| Wait-W30 + threshold | 0.6759 | [0.6475, 0.7057] | 0.7445 | 0.0202 | [0.0115, 0.0289] | 0.0195 |
| ORB-W90 | 0.6584 | [0.6316, 0.6861] | 0.7241 | 0.0377 | [0.0216, 0.0511] | 0.0195 |
| Wait-W90 | 0.6544 | [0.6262, 0.682] | 0.7267 | 0.0417 | [0.0258, 0.0575] | 0.0195 |
| Nowait | 0.4291 | [0.3618, 0.4936] | 0.7222 | 0.267 | [0.2165, 0.3199] | 0.0117 |

LAW beat the waiting-time family on 9 of 10 projects but did not differ from ODaSC (Wilcoxon p = 0.7695). ODaSC also ranked commits better on these projects (ROC-AUC 0.7621 vs 0.7506). The primary hypothesis (≥ 0.02 over the best baseline, Holm p < 0.05) fails.

### 5.3 Replication on ApacheJIT

**Table 3. Frozen comparison on 8 ApacheJIT projects (seeds 100–104), no re-tuning.**

| Policy | G-mean | 95% CI | ROC-AUC | LAW − policy | CI of difference | Holm p |
|---|---|---|---|---|---|---|
| Oracle (upper bound) | 0.7627 | [0.7322, 0.7874] | 0.853 | — | — | — |
| LAW (frozen) | 0.7259 | [0.683, 0.7644] | 0.7893 | — | — | — |
| ODaSC-W15 + threshold | 0.7256 | [0.6923, 0.755] | 0.7914 | 0.0002 | [-0.0115, 0.0112] | 1.0 |
| Wait-W30 + threshold | 0.7219 | [0.6882, 0.7518] | 0.7873 | 0.004 | [-0.0071, 0.0149] | 1.0 |
| ODaSC-W30 | 0.7207 | [0.6898, 0.7478] | 0.7928 | 0.0052 | [-0.0208, 0.0295] | 1.0 |
| Wait-W90 | 0.7172 | [0.6733, 0.7541] | 0.789 | 0.0087 | [-0.0109, 0.028] | 1.0 |
| ORB-W90 | 0.7114 | [0.6784, 0.7423] | 0.7788 | 0.0145 | [-0.0097, 0.0374] | 1.0 |
| Nowait | 0.6551 | [0.6036, 0.7033] | 0.7709 | 0.0708 | [0.0315, 0.1144] | 0.0938 |

H6 fails: on fresh data LAW is indistinguishable from every baseline, including the waiting-time family it beat on the Cabral projects.

### 5.4 Ablation

**Table 4. Ablation on the 10 Cabral test projects (seeds 100–104): frozen LAW minus LAW with one component removed.**

| Component removed | Variant G-mean | Loss vs frozen LAW | 95% CI | Wins / 10 | Holm p |
|---|---|---|---|---|---|
| Latency-corrected threshold (fixed 0.5) | 0.6163 | 0.0798 | [0.0504, 0.1168] | 10 | 0.0078 |
| Model prior (base rate instead) | 0.6731 | 0.023 | [0.0161, 0.0306] | 10 | 0.0078 |
| Weighting altogether (nowait + same threshold) | 0.6771 | 0.019 | [0.015, 0.0228] | 10 | 0.0078 |
| Truncation-corrected estimator (naive CDF instead) | 0.6935 | 0.0026 | [0.0006, 0.0055] | 9 | 0.0195 |

Every component has a detectable effect, but they are very unequal. The threshold dominates. The truncation-corrected estimator, the part we had considered new, is consistent in sign but an order of magnitude below our 0.02 margin: statistically detectable, practically negligible.

## 6 What latency actually costs

### 6.1 Waiting barely denoises

**Table 5. Share of training negatives that are truly defect-inducing (averaged over update times), by waiting time (model-free; all 14 projects; `tables/rq1_waiting_time_tradeoff.csv`).** Selected projects:

| Project | W = 0 | W = 90 | W = 365 | History excluded at W = 90 |
|---|---|---|---|---|
| tomcat | 0.125 | 0.1193 | 0.108 | 0.048 |
| neutron | 0.1124 | 0.0993 | 0.0814 | 0.1022 |
| nova | 0.0686 | 0.0536 | 0.0325 | 0.0705 |
| brackets | 0.0566 | 0.0442 | 0.0262 | 0.1182 |
| spring-integration | 0.1288 | 0.1187 | 0.0992 | 0.0851 |

**Figure 1.** Share of false-clean labels by commit age, per project (`figures/rq1_false_clean_by_age.png`).

Most remaining false-clean commits are old ones whose defects take longer than W to surface. Waiting mainly changes the class composition of recent training data, which explains why its effect on G-mean is largely an operating-point effect.

### 6.2 Label policies are hard to tell apart once the newest negatives are handled

The grouping in this section was made after seeing the results and is exploratory. On the Cabral test projects the four policies that handle the newest negatives (LAW, ODaSC-W30, ODaSC-W15 with threshold, Wait-W30 with threshold) span 0.6759 to 0.6961 G-mean (Table 2; spread 0.0202, bootstrap 95% CI [0.0149, 0.0304]). Wait-W90 and ORB-W90, which keep a fixed threshold and discard the newest negatives, are about 0.04 lower. On ApacheJIT, seven thresholded policies span 0.7115 to 0.7259 (Table 6; spread 0.0144, CI [0.0113, 0.0375]). Formal equivalence within ±0.02 holds for LAW versus ODaSC-kNN-W30 on the Cabral test projects (paired t-interval [-0.0111, 0.013]) and for LAW versus ODaSC-W15 and Wait-W30 with threshold on ApacheJIT, but not for LAW versus ODaSC-kNN-W30 on ApacheJIT ([-0.0272, 0.0376]); there the data are too noisy to show either a difference or equivalence. The latency-corrected threshold itself was decisive only for the policy that keeps the newest negatives at face value: on ApacheJIT it raised nowait by 0.0564 (CI [0.0236, 0.0934], 8/8 projects, Holm p = 0.0312) and changed Wait-90, ORB-90 and ODaSC-30 by less than 0.005 (H9a fails; Table 6). H9b (the spread among thresholded policies is smaller than the mean threshold gain) holds narrowly, 0.0144 against 0.0165, and only because of the large nowait gain; we do not treat it as evidence. These results agree with the recalibration study of Wang (2026) and are a confirmation, not a contribution.

**Table 6. Effect of the latency-corrected threshold on ApacheJIT (E10 + E8; seeds 100–104).**

| Label policy | Fixed 0.5 → corrected threshold (mean gain) | 95% CI | Wins / 8 | Holm p | Thresholded G-mean |
|---|---|---|---|---|---|
| Nowait | 0.0564 | [0.0236, 0.0934] | 8 | 0.0312 | 0.7115 |
| Wait-W90 | 0.0049 | [-0.01, 0.0243] | 4 | 1.0 | 0.7221 |
| ORB-W90 | 0.0002 | [-0.0083, 0.0092] | 4 | 1.0 | 0.7116 |
| ODaSC-W30 | 0.0045 | [-0.0114, 0.0207] | 4 | 1.0 | 0.7252 |
| LAW (model prior) | -0.0006 | [-0.0192, 0.0152] | 5 | not in family | 0.7259 |

### 6.3 The ranking cost sits in the newest labels — on one benchmark

To locate the remaining cost, we re-ran the simulation with partial oracles that reveal true labels only for commits younger (or older) than H days at each update, and expressed each as the share of the nowait-to-oracle ROC-AUC gap it recovers. On dev (three projects, one seed) the last 30 days recovered about 81% and labels older than 180 days about 5%. We pre-registered H5 (young-30 recovers ≥ 50% and old-180 ≤ 20% for the median project of each benchmark) and ran it on all 18 held-out projects with five seeds.

**Table 7. Share of the nowait→oracle ROC-AUC gap recovered by partial oracles (median over projects; E7, seeds 100–104).**

| Benchmark | Median gap (AUC) | Young < 30 d | Young < 180 d | Old > 30 d | Old > 180 d | H5 |
|---|---|---|---|---|---|---|
| Cabral test (10) | 0.0906 | 0.7559 | 0.9383 | 0.2876 | 0.0554 | supported |
| ApacheJIT (8) | 0.0829 | 0.3431 | 0.776 | 0.6024 | 0.0909 | refuted |

On the Cabral test projects, revealing the last 30 days beat revealing everything older than 180 days by 0.058 ROC-AUC (95% CI [0.0425, 0.0724], 10/10 projects, Wilcoxon p = 0.002, Holm-adjusted over the two benchmarks 0.0039). On ApacheJIT the same contrast was 0.0045 (CI [-0.0236, 0.0294], p = 0.7422), and on activemq and groovy the last 30 days recovered nothing.

**Is this just label volume? (exploratory, after seeing the results).** A partial oracle that reveals more wrong labels might recover more of the gap simply because it corrects more labels. We therefore counted, at every update, how many false-clean labels each partial oracle corrects (model-free; Table 9, Figure 2). The opposite holds. On the Cabral test projects the young-30 oracle corrects a median 0.0814 of the false-clean labels but recovers 0.7559 of the gap, whereas the old-180 oracle corrects 0.6809 and recovers 0.0554. On ApacheJIT the young-30 oracle corrects 0.1157 and recovers 0.3432; the old-180 oracle corrects 0.542 and recovers 0.0909. On both benchmarks, then, a recent label is worth far more than an old one (median recovery per unit share corrected 7.5444 vs 0.0886 on the Cabral test projects, 2.6892 vs 0.169 on ApacheJIT); the benchmarks differ in how much of the total gap the last 30 days hold, not in the direction.

**Why the benchmarks differ (exploratory).** ApacheJIT is a curated sample: its projects have 24–169 commits per 30 days against 72–248 in the Cabral projects, and only 10–33% of their defects are found within 30 days against 18–57% (Table 8). Pooled over all 18 projects, the share recovered by the young-30 labels correlates with commit density (Spearman ρ = 0.69, p = 0.002) and with the share of defects found within 30 days (ρ = 0.70, p = 0.001), but not with the defect rate (ρ = -0.22, p = 0.376). Within each benchmark the correlations are weaker and not significant (commits per 30 days: ρ = 0.515, p = 0.128 on the Cabral test projects; ρ = 0.524, p = 0.183 on ApacheJIT), so the pooled values are partly a benchmark effect. Our conjecture is that what matters is how many informative labels a recent window holds rather than calendar age; we could not test it on untouched data.

**Table 8. Benchmark profile (`tables/E7_diag_benchmark_profile.csv`).** Commits per 30 days, median discovery delay (days) and share of discovered defects found within 30 days, per project.

| Project | Commits | Commits per 30 d | Defect rate | Median delay (d) | Found within 30 d | Young-30 recovery |
|---|---|---|---|---|---|---|
| brackets | 17310 | 248.2 | 0.234 | 16.0 | 0.571 | 0.8971 |
| broadleaf | 14910 | 139.6 | 0.169 | 45.0 | 0.456 | 0.7686 |
| camel | 30517 | 234.2 | 0.205 | 29.0 | 0.505 | 0.7763 |
| jgroups | 18316 | 106.3 | 0.172 | 117.0 | 0.351 | 0.7432 |
| matplotlib | 19061 | 195.0 | 0.161 | 115.0 | 0.36 | 0.3908 |
| npm | 7892 | 81.1 | 0.178 | 104.0 | 0.288 | 0.7933 |
| spring-integration | 8691 | 71.8 | 0.268 | 416.0 | 0.183 | 0.597 |
| tomcat | 18877 | 132.7 | 0.276 | 196.0 | 0.313 | 0.6298 |
| wagtail | 8103 | 133.0 | 0.123 | 87.0 | 0.347 | 0.7387 |
| zulip | 18465 | 236.6 | 0.244 | 82.0 | 0.355 | 0.8066 |
| aj_activemq | 6126 | 36.0 | 0.229 | 568.3 | 0.113 | -0.0461 |
| aj_cassandra | 8159 | 62.2 | 0.382 | 142.3 | 0.21 | 0.5918 |
| aj_flink | 11691 | 106.4 | 0.24 | 95.9 | 0.224 | 0.4555 |
| aj_groovy | 8059 | 40.6 | 0.2 | 561.2 | 0.099 | -0.1141 |
| aj_hbase | 8730 | 56.4 | 0.433 | 137.0 | 0.231 | 0.2909 |
| aj_hive | 6842 | 49.8 | 0.617 | 97.2 | 0.276 | 0.4612 |
| aj_ignite | 12036 | 169.1 | 0.203 | 128.8 | 0.229 | 0.3528 |
| aj_kafka | 2384 | 23.9 | 0.468 | 67.1 | 0.334 | 0.3335 |


**Table 9. Share of false-clean labels each partial oracle corrects (model-free, mean over update times) and share of the AUC gap it recovers (`tables/E7_flipped_labels.csv`).** Medians over projects.

| Benchmark | Young < 30 d: share corrected | Young < 30 d: gap recovered | Old > 180 d: share corrected | Old > 180 d: gap recovered |
|---|---|---|---|---|
| Cabral test (10) | 0.0814 | 0.7559 | 0.6809 | 0.0554 |
| ApacheJIT (8) | 0.1157 | 0.3432 | 0.542 | 0.0909 |

**Figure 2.** Share of the AUC gap recovered against share of false-clean labels corrected, per project (`figures/E7_recovery_vs_flipped.png`). Points above the diagonal are labels worth more than their number.

### 6.4 Inspection budgets (development only)

Because the newest labels mattered on development data, we tested whether a small budget of developer inspections at commit time helps, and which commits to inspect (E9; dev projects, seeds 0–2, 18 variants). Inspecting the top-risk commits, as HumLa does, was at least as good as inspecting the commits nearest the threshold for every base policy (pre-registered H7 refuted), and the best 5% budget raised mean dev ROC-AUC by 0.0112–0.0234, less than the 0.0328 spread between label policies without inspection (H8 refuted). We did not take any inspection variant to confirmation.

## 7 Robustness

To check whether slower defect discovery changes the picture, we stretched every discovery delay by a factor of two (E3; Cabral test projects, seeds 100–104). LAW reached 0.6902 G-mean, ODaSC-W30 0.6978, ODaSC-W15 with threshold 0.6952 and Wait-W90 0.645. LAW still beat Wait-W90 (0.0452, CI [0.0281, 0.0645], 10/10 projects, Holm p = 0.0059) and still did not differ from ODaSC-W30 (−0.0077, CI [−0.0171, 0.0017], Holm p = 0.2109). Slower discovery hurts waiting more than it hurts weighting or confidence-based relabelling, but it does not separate those two.

Generalisation across benchmarks is reported in Sections 5.3 and 6.3. The convergence finding (C2) held on both benchmarks in the weak sense of "not distinguishable"; the pre-registered decomposition finding (C3) held on one, and the exploratory per-label pattern on both.

### 7.1 Beyond defect prediction

The setting is a general one: labels that arrive late and one-sidedly, so that recent negatives are unreliable. Fraud detection (chargebacks), conversion-rate prediction (late conversions) and clinical prediction (outcomes observed after follow-up) share it. Our results suggest three checks that transfer to any such setting. First, compare label policies only after giving each the same latency-aware operating point, otherwise threshold effects masquerade as label-policy effects. Second, measure the gap to an oracle with immediate labels separately for ranking and for decisions. Third, decompose the ranking gap by label age with partial oracles and a count of the labels each one corrects; in our data the cost concentrated in a small set of recent labels, which points to label acquisition for recent items (inspection, testing, early signals) rather than to further re-weighting.

## 8 Threats to validity and limitations

- **Construct.** Labels come from SZZ-style fix linking in both benchmarks; defects never fixed, or fixed without a link, remain labelled clean. Discovery times on ApacheJIT come from the earliest linked fix date, and its 'lt' metric is missing.
- **Benchmark dependence.** Our main positive finding (C3) holds on one benchmark and fails on the other. The density explanation was formed after seeing the data and is untested.
- **Internal.** ODaSC is re-implemented with a kNN stand-in for DenStream micro-clusters on a LightGBM learner, with k and δ not tuned; the original (Hoeffding-tree ensemble) may behave differently, and our convergence finding is about our implementations. PBSA (Cabral and Minku 2023) was not included as a baseline. All baselines received the same tuning budget and the same threshold option; the threshold itself was designed on dev after seeing LAW's operating point (Table 1).
- **Statistical.** With 8–10 projects, a Wilcoxon test cannot reach very small p-values, and a 0.02 G-mean difference is near the detection limit. We counted 18 E9 variants, 44 dev configurations and every confirmation variant (`state/variants_tried.csv`).
- **External and sensitivity.** Only open-source projects; ApacheJIT samples commits rather than full histories. One learner (LightGBM, 150 trees, retrained every 100 commits) was used; online JIT-SDP studies usually use Hoeffding-tree ensembles. We did not vary the 365-day scoring cutoff (median discovery delays reach 568 days on ApacheJIT, so final labels in the scoring window are incomplete and oracle gaps may be underestimated) or the 2000-commit threshold window.
- **Practical significance.** A 0.02 G-mean difference corresponds to a few percentage points of recall on either class; we did not translate it into review effort.
- **Re-use of test projects.** The 10 Cabral test projects were used for the frozen confirmation (E1) and afterwards for the pre-registered decomposition (E7). E7 tests a different hypothesis, but these projects are no longer untouched.

## 9 Conclusion

We set out to make online JIT-SDP cope better with verification latency by weighting provisionally clean commits, and it did not work: on two benchmarks the method tied the strongest existing baseline, and its new estimator added almost nothing. The failure pointed elsewhere. Once the newest provisional negatives are handled, our implementations of existing label policies could not be told apart, and what remains is a ranking cost from labels the model does not yet have. On one benchmark that cost lay mostly in the labels of the last month; on the other it did not, although on both a recent label was worth far more than an old one. Methods for this problem should be judged against a policy that handles the newest negatives with a latency-aware threshold, and against the oracle's ranking gap, rather than against a fixed waiting time.

## Declarations

- **Data availability.** Both datasets are public (Zenodo 2591761 and Zenodo 5907847). All per-run results (`results/raw_results.jsonl`), configurations, seeds and code are in the replication package.
- **Code availability.** To be completed by the authors (repository URL / archive DOI).
- **Compute.** All runs used CPU only; the compute ledger is in `state/budget.json`.
- **Use of AI assistance.** The journal choice, literature search, code, experiments, analyses and this draft were produced by an AI research agent (Claude, Anthropic) running an autonomous research protocol; every number was traced to a result file by `scripts/audit_numbers.py` and references were checked against Crossref. The authors must state what they verified themselves before submission.
- **Ethics.** Only public open-source repository data were used; no human participants.
- **Funding, competing interests, author contributions.** To be completed by the authors.

## References

- Cabral, G. G., Minku, L. L., Shihab, E., Mujahid, S. (2019). Class imbalance evolution and verification latency in just-in-time software defect prediction. ICSE 2019. https://doi.org/10.1109/ICSE.2019.00076
- Cabral, G. G., Minku, L. L. (2023). Towards reliable online just-in-time software defect prediction. IEEE TSE. https://doi.org/10.1109/TSE.2022.3175789
- Chapelle, O. (2014). Modeling delayed feedback in display advertising. KDD 2014. https://doi.org/10.1145/2623330.2623634
- Chen, Y., et al. (2022). Asymptotically unbiased estimation for delayed feedback modeling via label correction (DEFUSE). WWW 2022. https://doi.org/10.1145/3485447.3511965
- Csaba, B., et al. (2024). Label delay in online continual learning. NeurIPS 2024. https://arxiv.org/abs/2312.00923
- Gao, H., Yang, Y. (2022). Multi-head online learning for delayed feedback modeling. arXiv:2205.12406. https://arxiv.org/abs/2205.12406
- Gu, S., et al. (2021). Real negatives matter: continuous training with real negatives for delayed feedback modeling (DEFER). KDD 2021. https://doi.org/10.1145/3447548.3467086
- Höhle, M., an der Heiden, M. (2014). Bayesian nowcasting during the STEC O104:H4 outbreak in Germany, 2011. Biometrics. https://doi.org/10.1111/biom.12194
- Kalbfleisch, J. D., Lawless, J. F. (1989). Inference based on retrospective ascertainment. JASA. https://doi.org/10.1080/01621459.1989.10478780
- Keshavarz, H., Nagappan, M. (2022). ApacheJIT: a large dataset for just-in-time defect prediction. MSR 2022. Data: https://doi.org/10.5281/zenodo.5907847
- Lagakos, S. W., Barraj, L. M., De Gruttola, V. (1988). Nonparametric analysis of truncated survival data, with application to AIDS. Biometrika. https://doi.org/10.1093/biomet/75.3.515
- Liu, X., Zhou, Y., Tang, Y., Qian, J., Zhou, Y. (2025). Human-in-the-loop online just-in-time software defect prediction: what have we achieved and what do we still miss? Sci. Comput. Program. 244:103296. https://doi.org/10.1016/j.scico.2025.103296
- Song, L., Li, S., Minku, L. L., Yao, X. (2022). A novel data stream learning approach to tackle one-sided label noise from verification latency (ODaSC). IJCNN 2022. https://doi.org/10.1109/IJCNN55064.2022.9891911
- Song, L., Minku, L. L., Teng, X., Yao, X. (2023). A practical human labeling method for online just-in-time software defect prediction (HumLa). ESEC/FSE 2023. https://doi.org/10.1145/3611643.3616307
- Song, L., Minku, L. L., Yao, X. (2023b). On the validity of retrospective predictive performance evaluation procedures in just-in-time software defect prediction. EMSE. https://doi.org/10.1007/s10664-023-10341-8
- Wang, Y., et al. (2023). Unbiased delayed feedback label correction for conversion rate prediction (ULC). KDD 2023. https://doi.org/10.1145/3580305.3599536
- Yang, J., et al. (2021). Capturing delayed feedback in conversion rate prediction via elapsed-time sampling (ES-DFM). AAAI 2021. https://doi.org/10.1609/aaai.v35i5.16587
- Yasui, S., et al. (2020). A feedback shift correction in predicting conversion rates under delayed feedback (FSIW). WWW 2020. https://doi.org/10.1145/3366423.3380032
- Ahluwalia, A., Falessi, D., Di Penta, M. (2019). Snoring: a noise in defect prediction datasets. MSR 2019. https://doi.org/10.1109/MSR.2019.00019
- Chen, T.-H., Nagappan, M., Shihab, E., Hassan, A. E. (2014). An empirical study of dormant bugs. MSR 2014. https://doi.org/10.1145/2597073.2597108
- Elkan, C., Noto, K. (2008). Learning classifiers from only positive and unlabeled data. KDD 2008. https://doi.org/10.1145/1401890.1401920
- Falessi, D., Ahluwalia, A., Di Penta, M. (2021). The impact of dormant defects on defect prediction: a study of 19 Apache projects. ACM TOSEM. https://doi.org/10.1145/3467895
- Li, H., et al. (2021). Follow the prophet: accurate online conversion rate prediction in the face of delayed feedback. SIGIR 2021. https://doi.org/10.1145/3404835.3463045
- Tian, D., Song, L., Su, X. (2026). Just-in-time quality assurance with assistance of automated defect prediction and code testing. ACM TOSEM. https://doi.org/10.1145/3779653
- Wang, F. (2026). Replication package for "Recalibration vs. retraining for just-in-time defect prediction under limited and delayed labels: a multi-source empirical study". Zenodo. https://doi.org/10.5281/zenodo.24527309
- Yasui, S., Kato, M. (2022). Learning classifiers under delayed feedback with a time window assumption. KDD 2022. https://doi.org/10.1145/3534678.3539372
