# HANDOFF — read this first
*Auto-generated 2026-11-28T22:39:04+00:00 by scripts/write_handoff.py*

## Where we are
- **Status:** FINISHED   **Cycle:** 2 / 12   **Phase:** HONEST_EXIT   **Pivots:** 0 / 3
- **Step:** cycle 2 complete; honest exit
- **Last action:** Review round 1 (3x major), round-1 analyses, manuscript revised, audit 0 unmatched, FINAL_REPORT.md written
- **NEXT ACTION:** None automatically. Human: see FINAL_REPORT.md 'What a human needs to do' (fresh data for cycle 3, deferred baselines, remove third-party full texts before release, declarations). To resume the loop set state/agent_state.json status=RUNNING.

- **Selected journal:** JKSU-CIS (Springer Nature, ISSN 1319-1578, IF 6.4 2025; turnaround median 71–74 d, marginal)
- **Topic:** Verification-latency-aware online JIT-SDP: latency-aware weighting (LAW) of provisionally-clean commits
- **Hypothesis:** LAW beats the best tuned waiting-time baseline by >=0.02 G-mean on 10 held-out projects (Holm p<0.05)

## Running right now
- Queue (full): {'done': 2562}; running jobs: none
- Processes: `none`
- Heartbeat age: 12383s

## Compute
- Cycle 2: 11.87 h / 15 h   Global: 26.91 h / 120 h (CPU-hours; machine has no GPU)

## Gate status (Section 7)
| Gate | Status | Evidence |
|---|---|---|
| G1 | pass (marginal; caveat stated) | journal_selection/selected_journal.md — median 71 d (12 m) / 74 d (24 m); 2025 quartile UNVERIFIED |
| G2 | pass | state/novelty_ledger.json: 48 papers opened, 100 queries; claim table C1-C4 in paper/manuscript.md Sec. 2; closest work (ODaSC, HumLa/Liu 2025, Csaba 2024, Zenodo 24527309) addressed |
| G3 | fail | state/novelty_ledger.json scores: self 12/25, blind reviewer 13/25 -> 12 (dimensions below 3: mechanism 2, significance 2, differentiation 2 self) |
| G4 | pass (caveat) | All baselines run under the same prequential protocol with equal dev tuning budget (44 configs, state/frozen_config.json). Published ORB mean G-mean 63.02% (Cabral et al. 2019 table, Hoeffding-tree OOB base) vs our ORB-W90 0.6584 on 10 test projects (LightGBM base); ODaSC is a kNN re-implementation, not compared with published per-project numbers |
| G5 | fail | E1 LAW vs ODaSC-W30 +0.0009 CI [-0.0086,0.0114]; E8 (ApacheJIT) +0.0052 CI [-0.0208,0.0295]; results/statistics.json |
| G6 | fail (borderline) | E2 complete: threshold 0.0798, model prior 0.023, weighting 0.019, Lagakos estimator only 0.0026 (Holm p=0.0195) - detectable but practically negligible |
| G7 | pass (limitation stated) | C2 holds on Cabral-test and ApacheJIT; C3 (H5) holds on Cabral-test only, failure on ApacheJIT stated in paper Sec. 6.3 and 8; E3 delay x2 robustness reported |
| G8 | pass | tests/test_no_future.py (future discoveries do not change past predictions); dev/test split by project; features commit-time |
| G9 | pass | results/reproduce_check_fresh_clone.json: fresh clone + Zenodo download + README; 97/97 re-run jobs identical; tests pass |
| G10 | fail | review/round_1.md: R1 5/10 major, R2 5/10 major, R3 6/10 major; writing concerns addressed in manuscript, evidence concerns partly answered from existing results (results/round1_analyses.json), 3 experiment groups deferred |
| G11 | pass | scripts/audit_numbers.py after round-1 revision: 732 numbers, 0 unmatched (results/audit_report.md) |

## Last 10 decisions
- 2026-11-25T10:19:45+00:00: Consolidated on lineage claude/zealous-lamport-bjc4um (latest, 73 commits: E0 done, plan_v3 frozen, E1 done). Fast-forwarded working branch claude/dreamy-fermat-7983nm to it. Branches zen-cray (cycle-2 JKSU benchmark, owner directive), keen-edison and magical-bardeen were parallel forks from the same handoff and are NOT merged; useful items will be ported explicitly
- 2026-11-25T10:25:36+00:00: Prior art: Recalibration-vs-Retraining JIT-SDP study (Zenodo 24527309, 2026-11-25) logged as HIGH threat to an operating-point claim
- 2026-11-25T10:26:41+00:00: plan_v4: E7 latency-cost decomposition (H5) on 18 non-dev projects and E8 frozen replication (H6) on 8 fresh ApacheJIT projects
- 2026-11-25T10:28:10+00:00: E9 dev grid: inspection policies {rand, top, unc} x budgets {2%,5%} x base methods {nowait_gmax_lat, LAW, ODaSC_W30}; 162 dev runs; all counted as variants
- 2026-11-28T16:43:45+00:00: E9 analysed on dev: H7 and H8 refuted; no inspection variant is promoted to confirmation
- 2026-11-28T16:54:49+00:00: plan_v5: E7b completes H5 on all 5 confirmation seeds (336 jobs); E10/H9 tests threshold-vs-label-policy on ApacheJIT (200 jobs)
- 2026-11-28T17:53:28+00:00: H5 reported as heterogeneous (supported on Cabral-test, refuted on ApacheJIT); no post-hoc redefinition of the window is tested on these data as confirmation
- 2026-11-28T18:18:12+00:00: End of cycle 2: take the HONEST EXIT (Section 11.7) after finishing E2/E3, the manuscript, one review round, audit and reproducibility check, instead of starting cycle 3 / pivot 1
- 2026-11-28T18:18:17+00:00: Correction to the previous entry: compute used at that time was 23.35 CPU-h global (cycle 2: 8.32 h), not about 21
- 2026-11-28T22:39:04+00:00: State set to FINISHED (honest exit, Section 11.7 / Rule 11) after cycle 2; FINAL_REPORT.md written

## Last failures (journal entries)
- journal/ENTRIES/20261125T101945_FAILURE_the_primary_hypothesis_fails_on_held_out_data__and.md
- journal/ENTRIES/20261128T165402_FAILURE_h6_fails__no_replication_of_the_e1_wins.md
- journal/ENTRIES/20261125T102820_DEAD END_a_feature_dependent_discovery_delay_model.md
- journal/ENTRIES/20261128T164345_DEAD END_choosing_which_commits_to_inspect.md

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

