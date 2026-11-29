# Decisions log

Every decision with reason and UTC timestamp. Append-only.

- **2026-11-24T03:04:37+00:00** — Place project in repo subfolder project/ on branch claude/dreamy-fermat-7983nm
  - Reason: Prompt specifies project/ layout; repo is the persistent store (container is ephemeral).

- **2026-11-24T03:04:37+00:00** — Hardware: CPU-only (4 cores, 15 GB RAM, no CUDA/MPS). All compute budgets are counted as CPU-hours.
  - Reason: nvidia-smi absent, torch.cuda.is_available()=False. This constrains topic choice to CPU-feasible experiments.

- **2026-11-24T03:11:07+00:00** — Selected journal: Journal of King Saud University – Computer and Information Sciences (Springer Nature, ISSN 1319-1578, IF 6.4 (2025))
  - Reason: Only verifiable reputable candidate with median Received→Accepted near 72 d (71 d last-12-month acceptances, 74 d 24-month window); 17 other verifiable candidates had medians 123–462 d; Elsevier fast journals could not be verified (no Crossref dates, ScienceDirect 403). G1 caveat: marginal on turnaround; 2025 JCR quartile UNVERIFIED (Q1 in 2024 JCR per KSU).

- **2026-11-24T03:11:07+00:00** — Interpretation: "submission→acceptance ≤ 72" evaluated as the MEDIAN (Accepted−Received) of a random sample
  - Reason: Section 4 asks to compute median and range; a per-paper guarantee is impossible.

- **2026-11-24T03:22:41+00:00** — Topic: verification-latency-aware online JIT-SDP (latency-aware weighting, LAW)
  - Reason: Public data with discovery times (Cabral et al. Zenodo 2591761), CPU-cheap, gap not found in 10-query prior-art search; see topic/selected_topic.md

- **2026-11-24T03:22:41+00:00** — Dev/test split by project: dev={fabric,neutron,nova,sentry}, test=other 10 (rng seed 0 draw before modelling)
  - Reason: Tuning only on dev projects; test projects touched only by frozen confirmation runs (Rule 5)

- **2026-11-24T03:22:41+00:00** — Primary metric G-mean over the evaluation window (commits from #500 to last-365-days), against final labels
  - Reason: Matches Cabral et al. 2019; last year excluded because final labels there are least complete

- **2026-11-24T03:22:41+00:00** — Runner parallelised to 3 workers (cores-1); budget counts summed worker seconds (CPU-time-like)
  - Reason: 4-core machine; budget remains conservative because seconds are summed across workers

- **2026-11-24T03:35:03+00:00** — User allowed Frontiers journals; checked Frontiers in AI (median 78 d), Big Data (74 d), Computer Science (100 d)
  - Reason: None faster than JKSU-CIS (71–74 d) and quartiles UNVERIFIED -> keep JKSU-CIS (journal_selection/journal_comparison.md addendum)

- **2026-11-24T23:02:09+00:00** — Liu et al. 2024a (PU learning for JIT-SDP, EMSE 29(5):98) marked UNVERIFIED / not found
  - Reason: 8 searches in Crossref/OpenAlex incl. EMSE 2024 listing found no such paper; EMSE 29(4):98 is an unrelated paper. Not used as prior art or reference unless a resolvable DOI appears.

- **2026-11-24T23:02:09+00:00** — plan_v2: add ODaSC-style baseline (batch adaptation: kNN label confidence at labelling time, delta=0.9, k=50, pool=5000 recent labelled commits) tuned over W in {15,30,60,90,180} on dev = 5 configs, same budget as wait/orb
  - Reason: ODaSC is the closest prior work (same noise, same data); Rule 6 requires strongest baselines with equal tuning budget. Exact DenStream/Hoeffding OOB reimplementation is outside our shared-learner protocol; adaptation keeps its label-confidence rule on the shared LightGBM learner and is described as an adaptation.

- **2026-11-24T23:02:09+00:00** — plan_v2: LAW configuration for E1 chosen on dev from its 4 E0 variants (best mean dev G-mean), instead of the plan_v1 pre-specified lagakos+model
  - Reason: Equal treatment: baselines pick W from 5 configs on dev; plan_v1 tuning_budget already allowed <=5 configs per method. Decided before any test-project run; partial E0 shows lagakos+model unstable (std .095).

- **2026-11-24T23:02:09+00:00** — Runner fix: a restarted worker now resets its own stale 'running' jobs
  - Reason: After the account handoff, E0_sentry_law_lagakos_base_s2 stayed 'running' forever because worker 0 holds its own lock and looked alive.

- **2026-11-24T23:04:02+00:00** — Test projects are not touched until the selected LAW variant beats the best baseline (incl. ODaSC) on dev
  - Reason: Running E1 with a method already losing on dev would spend the held-out set; any later LAW revision would then be evaluated on test data already seen (Rule 5). Ladder 6.4 runs on dev first.

- **2026-11-24T23:13:20+00:00** — 6.4 ladder rung 3-4: enqueue E0c (dev only, 252 runs): thr_policy in {ratematch (H3 as pre-written), gmax_lat (latency-corrected G-mean threshold)} for nowait and LAW-base; gmax_lat for all 15 wait/orb/odasc configs
  - Reason: Dev diagnosis showed operating point dominates G-mean differences; baselines get the same threshold option so any gain is not an artefact of unequal treatment. ratematch already looked weak on a 5000-commit fabric slice (0.547 vs wait-W90 0.669); tested fully anyway as pre-registered.

- **2026-11-25T00:25:33+00:00** — E0c extended with law_{lagakos,naive}_model_gmax_lat (24 runs, dev only)
  - Reason: Post-E0 observation: LAW-model has best dev AUC but broken operating point; the latency-corrected threshold targets exactly that. Counted as 2 more variants in the forking-paths ledger.

- **2026-11-25T00:25:33+00:00** — Runner: dead-worker resets refund the attempt; enqueue.py takes the queue lock
  - Reason: Container restart on 2026-11-25 would otherwise push healthy jobs toward failed_permanent; enqueue previously required stopping workers.

- **2026-11-25T07:54:45+00:00** — FROZEN (plan_v3): proposed = LAW lagakos+model with latency-corrected G-mean threshold; comparators nowait, wait_W90, orb_W90, odasc_W30 (primary), wait_W30_gmax_lat, odasc_W15_gmax_lat
  - Reason: Best mean dev G-mean 0.763 vs best baseline odasc_W30 0.750 (+0.013, below the 0.02 margin; 44 dev variants). Freezing now and letting the held-out confirmation decide, instead of further dev tuning that would only add forking paths.

- **2026-11-25T10:19:45+00:00** — Cycle 2 starts (cycle-1 budget of 15 CPU-h exhausted at 15.04 h). Finish frozen plan_v3 E2/E3 (332 skipped_budget jobs) first
  - Reason: They are pre-registered parts of the frozen confirmation; leaving them unfinished would hide ablation/robustness evidence

- **2026-11-25T10:19:45+00:00** — Consolidated on lineage claude/zealous-lamport-bjc4um (latest, 73 commits: E0 done, plan_v3 frozen, E1 done). Fast-forwarded working branch claude/dreamy-fermat-7983nm to it. Branches zen-cray (cycle-2 JKSU benchmark, owner directive), keen-edison and magical-bardeen were parallel forks from the same handoff and are NOT merged; useful items will be ported explicitly
  - Reason: User asked to continue from the latest branch; parallel sessions diverged after the 2026-11-24 handoff

- **2026-11-25T10:25:36+00:00** — Prior art: Recalibration-vs-Retraining JIT-SDP study (Zenodo 24527309, 2026-11-25) logged as HIGH threat to an operating-point claim
  - Reason: Same question family (delayed labels, recalibration) and same ApacheJIT data; any threshold/recalibration finding must be framed relative to it

- **2026-11-25T10:26:41+00:00** — plan_v4: E7 latency-cost decomposition (H5) on 18 non-dev projects and E8 frozen replication (H6) on 8 fresh ApacheJIT projects
  - Reason: Dev D1 pointed to a mechanism; a fresh benchmark is the only honest confirmation after the Cabral test projects were used in E1

- **2026-11-25T10:28:10+00:00** — E9 dev grid: inspection policies {rand, top, unc} x budgets {2%,5%} x base methods {nowait_gmax_lat, LAW, ODaSC_W30}; 162 dev runs; all counted as variants
  - Reason: Targets the D1 mechanism; dev only; confirmation later on ApacheJIT

- **2026-11-28T16:43:45+00:00** — E9 analysed on dev: H7 and H8 refuted; no inspection variant is promoted to confirmation
  - Reason: Top-risk (prior art, HumLa) >= uncertainty at both budgets; gains below label-policy spread. Promoting a variant that loses on dev would waste the fresh ApacheJIT set

- **2026-11-28T16:54:49+00:00** — plan_v5: E7b completes H5 on all 5 confirmation seeds (336 jobs); E10/H9 tests threshold-vs-label-policy on ApacheJIT (200 jobs)
  - Reason: Method claim failed on both benchmarks (E1, E8). The remaining candidate contribution is empirical; G5 requires SEEDS_CONFIRM. Written before looking at any E7 result.

- **2026-11-28T17:53:28+00:00** — H5 reported as heterogeneous (supported on Cabral-test, refuted on ApacheJIT); no post-hoc redefinition of the window is tested on these data as confirmation
  - Reason: Both benchmarks are now used; a commit-count window chosen after seeing E7 would be a forking path. Logged as conjecture for future fresh data.

- **2026-11-28T18:18:12+00:00** — End of cycle 2: take the HONEST EXIT (Section 11.7) after finishing E2/E3, the manuscript, one review round, audit and reproducibility check, instead of starting cycle 3 / pivot 1
  - Reason: G3 fails (12/25; blind 13/25) and G5 fails for the method on both benchmarks. Pivot conditions 6.5(a)-(c) hold, but the only pivot with a credible novelty path (testing the commit-density conjecture for C3) needs FRESH projects with defect-discovery times. Every public JIT dataset with discovery times found (Cabral 14, ApacheJIT) is now used; the realistic-jit-sdp and recalibration packages reuse ApacheJIT/Kamei and exclude raw data. Creating fresh data means mining new repositories with SZZ, whose label quality cannot be validated here; spending more test-set looks on used data would add forking paths (Rule 5/8). Per Rule 11 I stop and report rather than continue in a way that weakens the evidence. Global compute ceiling NOT reached (about 21 of 120 CPU-h); this exit is before the formal ceilings, and the state stays resumable (see FINAL_REPORT 'what a human needs to do').

- **2026-11-28T18:18:17+00:00** — Correction to the previous entry: compute used at that time was 23.35 CPU-h global (cycle 2: 8.32 h), not about 21
  - Reason: status.py read after writing the entry

- **2026-11-28T22:39:04+00:00** — State set to FINISHED (honest exit, Section 11.7 / Rule 11) after cycle 2; FINAL_REPORT.md written
  - Reason: Gates G3, G5, G6, G10 unmet; no untouched confirmation data available; see FINAL_REPORT.md section 'What a human needs to do'. To resume, set status back to RUNNING and start cycle 3 with fresh mined data.

- **2026-11-28T23:12:53+00:00** — Cycle 3 opened (honest-exit status reverted) on owner directive: continue until novelty >= 20/25, any number of rounds
  - Reason: Owner instruction 2026-11-28. Ceilings in Section 0 still apply (120 CPU-h, 12 cycles). Path: untouched mined benchmark + pre-registered H10/H11 (plan_v6) to strengthen C3, plus a released protocol/dataset (Type D).

- **2026-11-28T23:16:39+00:00** — FreshJIT included projects fixed by plan_v6 rule: flask, requests, tornado, celery, okhttp, express, mocha, jekyll; E11 (240 runs) and E12 (320 runs) enqueued
  - Reason: Pre-registered rule applied mechanically; mined CSVs committed as a released dataset (derived from public repositories)

- **2026-11-29T00:08:10+00:00** — Cycle 4 (plan_v9): address the three blind-review weaknesses with pre-registered experiments; add a non-software dataset (Criteo attribution, CC BY-NC-SA)
  - Reason: Blind novelty 16/25; owner directive to reach 20/25 honestly. Original Criteo conversion-log links are dead (404), so the attribution dataset (impression + conversion timestamps, 700 campaigns) is used.

- **2026-11-29T01:33:27+00:00** — Cycle 5 (plan_v10) opened: tests of the structural/learning-curve explanation, timing x drift, a forgetting learner and a full age curve
  - Reason: Blind novelty 17/25; objections are specific and testable

- **2026-11-29T09:50:38+00:00** — plan_v11: confirm the age curve and label half-life on FreshJIT-2 (newly mined, pre-registered list) and on Criteo
  - Reason: The half-life is a post-hoc summary; it needs untouched data before it can be claimed

- **2026-11-29T10:33:29+00:00** — Cycle 6 (plan_v12): test the diminishing-returns confound with count-matched oracles; equal-budget inspection of recent vs old commits on ODaSC
  - Reason: Blind novelty 18/25; the count-matching objection could invalidate the per-label values, so it is tested before anything else

- **2026-11-29T11:22:16+00:00** — Cycle 7 (plan_v13) opened
  - Reason: Blind novelty 17/25 (plateau 16-18). The reviewers' remaining levers: an explanatory drift measure, a stable pooled half-life, and a practically meaningful budget analysis.

- **2026-11-29T12:25:41+00:00** — Stop adding experiments; finalise the paper with all cycle 3-7 results, run review round 2 and a final blind novelty score, then report the plateau to the owner
  - Reason: Blind novelty 16-18 over four cycles; the last cycle's three pre-registered hypotheses failed and the only method idea derived from the finding (early proxy labels) is a dead end on dev. Pivot is not permitted by Section 6.5 (score > 14). Further cycles on this topic would add variants without a credible path to 20/25 (Rule 11).

- **2026-11-29T12:29:45+00:00** — Loop paused for the owner (status PAUSED_FOR_OWNER) after cycle 7
  - Reason: Blind novelty plateau 16-18 over five cycles; round-2 panel 6/6/6 major; pivot not permitted at score > 14 (Section 6.5); no further experiment with a credible path to 20/25 (Rule 11). FINAL_REPORT.md lists the owner's options.

- **2026-11-29T16:31:59+00:00** — Loop closed (FINISHED, honest exit) after finishing the paper per the owner's choice (option 1)
  - Reason: Gates G3, G5 (method), G6, G10 unmet; G9 now passes for all experiments; remaining items are author declarations and reviewer-requested analyses listed in FINAL_REPORT.md
