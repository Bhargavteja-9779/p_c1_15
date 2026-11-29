# HANDOFF — read this first
*Auto-generated 2026-11-29T16:31:59+00:00 by scripts/write_handoff.py*

## Where we are
- **Status:** FINISHED   **Cycle:** 7 / 12   **Phase:** HONEST_EXIT   **Pivots:** 0 / 3
- **Step:** paper finished; review round 3 done; fresh-clone check 195/195
- **Last action:** manuscript rewritten and revised; reproduce check all experiments; FINAL_REPORT updated
- **NEXT ACTION:** Authors: declarations, code DOI, licence, purge third-party texts; optional analyses listed in FINAL_REPORT.md

- **Selected journal:** JKSU-CIS (Springer Nature, ISSN 1319-1578, IF 6.4 2025; turnaround median 71–74 d, marginal)
- **Topic:** Verification-latency-aware online JIT-SDP: latency-aware weighting (LAW) of provisionally-clean commits
- **Hypothesis:** LAW beats the best tuned waiting-time baseline by >=0.02 G-mean on 10 held-out projects (Holm p<0.05)

## Running right now
- Queue (full): {'done': 6978}; running jobs: none
- Processes: `none`
- Heartbeat age: 14922s

## Compute
- Cycle 7: 3.16 h / 15 h   Global: 46.99 h / 120 h (CPU-hours; machine has no GPU)

## Gate status (Section 7)
| Gate | Status | Evidence |
|---|---|---|
| G1 | pass (marginal; caveat stated) | journal_selection/selected_journal.md — median 71 d (12 m) / 74 d (24 m); 2025 quartile UNVERIFIED |
| G2 | pass | state/novelty_ledger.json: 48 papers opened, 100 queries; claim table C1-C4 in paper/manuscript.md Sec. 2; closest work (ODaSC, HumLa/Liu 2025, Csaba 2024, Zenodo 24527309) addressed |
| G3 | fail | Blind novelty trajectory 12, 16, 17, 18, 17, 16 (cycles 2-7); final 16/25 (self 18); differentiation and significance capped at 3 by all reviewers |
| G4 | pass (caveat) | All baselines run under the same prequential protocol with equal dev tuning budget (44 configs, state/frozen_config.json). Published ORB mean G-mean 63.02% (Cabral et al. 2019 table, Hoeffding-tree OOB base) vs our ORB-W90 0.6584 on 10 test projects (LightGBM base); ODaSC is a kNN re-implementation, not compared with published per-project numbers |
| G5 | fail (method claim); re-scoped empirical claims supported on untouched data | LAW vs ODaSC-kNN tie on 3 benchmarks (results/statistics.json, cycle3_stats.json). Pre-registered confirmatory empirical findings on untouched data: H10 (FreshJIT 8/8, p=0.0039), H22/H23 (FreshJIT-2), H17/H24 (Criteo) |
| G6 | fail (borderline) for LAW; decomposition controls all reported | E2: estimator +0.0026 |
| G7 | pass | 34 software projects in 4 benchmarks + Criteo; 2 learners + sliding window |
| G8 | pass | tests/test_no_future.py (future discoveries do not change past predictions); dev/test split by project; features commit-time |
| G9 | pass | results/reproduce_check_fresh_clone_v2.json: fresh clone + 3 dataset downloads (sha256) + Criteo prep + tests; 195/195 stored jobs (one per experiment x variant, E0-E28 incl. FreshJIT, FreshJIT-2, Criteo) re-run with 0 mismatches; flask re-mined at recorded HEAD byte-identical |
| G10 | fail | review/round_1.md (5,5,6), round_2.md (6,6,6), round_3.md (6,5,6; R3 minor revision) |
| G11 | pass | scripts/audit_numbers.py: 784 numbers, 0 unmatched |

## Last 10 decisions
- 2026-11-28T23:12:53+00:00: Cycle 3 opened (honest-exit status reverted) on owner directive: continue until novelty >= 20/25, any number of rounds
- 2026-11-28T23:16:39+00:00: FreshJIT included projects fixed by plan_v6 rule: flask, requests, tornado, celery, okhttp, express, mocha, jekyll; E11 (240 runs) and E12 (320 runs) enqueued
- 2026-11-29T00:08:10+00:00: Cycle 4 (plan_v9): address the three blind-review weaknesses with pre-registered experiments; add a non-software dataset (Criteo attribution, CC BY-NC-SA)
- 2026-11-29T01:33:27+00:00: Cycle 5 (plan_v10) opened: tests of the structural/learning-curve explanation, timing x drift, a forgetting learner and a full age curve
- 2026-11-29T09:50:38+00:00: plan_v11: confirm the age curve and label half-life on FreshJIT-2 (newly mined, pre-registered list) and on Criteo
- 2026-11-29T10:33:29+00:00: Cycle 6 (plan_v12): test the diminishing-returns confound with count-matched oracles; equal-budget inspection of recent vs old commits on ODaSC
- 2026-11-29T11:22:16+00:00: Cycle 7 (plan_v13) opened
- 2026-11-29T12:25:41+00:00: Stop adding experiments; finalise the paper with all cycle 3-7 results, run review round 2 and a final blind novelty score, then report the plateau to the owner
- 2026-11-29T12:29:45+00:00: Loop paused for the owner (status PAUSED_FOR_OWNER) after cycle 7
- 2026-11-29T16:31:59+00:00: Loop closed (FINISHED, honest exit) after finishing the paper per the owner's choice (option 1)

## Last failures (journal entries)
- journal/ENTRIES/20261125T101945_FAILURE_the_primary_hypothesis_fails_on_held_out_data__and.md
- journal/ENTRIES/20261128T165402_FAILURE_h6_fails__no_replication_of_the_e1_wins.md
- journal/ENTRIES/20261129T115355_FAILURE_a_direct_drift_measure_does_not_explain_which_proj.md
- journal/ENTRIES/20261129T122459_FAILURE_h30__a_bigger_inspection_budget_does_not_produce_a.md
- journal/ENTRIES/20261125T102820_DEAD END_a_feature_dependent_discovery_delay_model.md
- journal/ENTRIES/20261128T164345_DEAD END_choosing_which_commits_to_inspect.md
- journal/ENTRIES/20261129T122541_DEAD END_post_commit_rework_as_an_early_label_for_recent_co.md

## Commands (run from `project/`)
| What | Command |
|---|---|
| Status | `python scripts/status.py` |
| Runner log | `tail -f logs/runner.log` |
| Supervisor log | `tail -f logs/supervisor.log` |
| Launch/resume compute (Layer A) | `bash scripts/launch_runner.sh` (idempotent; tmux session `research_runner`) |
| Smoke test | `python run_all.py --mode quick` |
| Start agent supervisor (Layer B) | `setsid nohup bash scripts/supervisor.sh >> logs/supervisor.log 2>&1 &` |
| Stop everything | `bash scripts/stop_all.sh` |
| Install autostart (cron @reboot + 5-min watchdog) | `bash scripts/install_autostart.sh` |
| Remove autostart (both layers) | `bash scripts/install_autostart.sh --remove` |
| Regenerate this file | `python scripts/write_handoff.py` |
| Keep runner alive + auto-commit (ephemeral container) | `bash scripts/watch_and_checkpoint.sh` |
| Snapshot backup | `bash scripts/snapshot.sh` |

## Moving to a new account / machine
1. Everything lives in git on branch `claude/zealous-lamport-bjc4um` of `bhargavteja-9779/p_c1_15` (pushed after every step; the earlier branch claude/dreamy-fermat-7983nm holds history up to the first handoff).
2. On the new machine: `git clone` that repo, `git checkout claude/zealous-lamport-bjc4um`, `pip install -r project/requirements.txt`.
3. Paste the contents of `project/BOOTSTRAP_PROMPT.txt` into the new agent session.

## Known problems / environment facts
- **The original session ran in an ephemeral cloud container** (4 CPU cores, 15 GB RAM, **no GPU**, no `crontab`). Detached runs there die when the container is reclaimed; the git branch is the durable store. Background jobs are therefore kept short and results are committed as soon as they land.
- **Layer B (supervisor) was NOT started in the cloud container**: the agent was already running interactively there, and a second headless agent would edit the same files concurrently. `scripts/supervisor.sh` is provided and tested for syntax; it auto-detects the `claude` CLI and uses `claude -p ... --dangerously-skip-permissions`. Run it yourself on a persistent machine. Auto-restart is NOT active unless you start it.
- No autostart was installed in the cloud container (no crontab, no systemd user session). On a persistent Linux machine run `bash scripts/install_autostart.sh`.
- Compute budgets in Section 0 are interpreted as CPU-hours on this machine.

## Where things are
- State: `state/` (agent_state.json, queue.json, budget.json, decisions.md, variants_tried.csv, novelty_ledger.json, gates.json)
- Research diary: `journal/ENTRIES/` (append-only)
- Journal choice: `journal_selection/` ; literature: `literature/` ; topic: `topic/` ; plans: `experiments/plan_v*.yaml`
- Code: `src/` (runner, jobs, models), `scripts/` (status, report, audit, supervisor), `tests/`
- Results: `results/raw_results.jsonl` (canonical), `results/*.json`, `tables/`, `figures/`
- Paper: `paper/` ; reviews: `review/`

