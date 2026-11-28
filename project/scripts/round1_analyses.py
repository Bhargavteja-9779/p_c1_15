#!/usr/bin/env python3
"""Review round 1 responses that need no new runs (R1 concerns 1,3,5,7,8,12). From result files + data only.
Writes results/round1_analyses.json and tables/E7_flipped_labels.csv. Idempotent."""
import sys, os, json, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT, now_iso
from src.data import load_any
R, T = ROOT / "results", ROOT / "tables"
df = pd.read_json(R / "raw_results.jsonl", lines=True).drop_duplicates("job_id", keep="last")
out = {"generated": now_iso()}
rng = np.random.default_rng(0)
def boot(x, f=np.mean, n=10000):
    x = np.asarray(x); b = [f(rng.choice(x, len(x))) for _ in range(n)]; return [round(float(np.percentile(b, 2.5)), 4), round(float(np.percentile(b, 97.5)), 4)]
def tci(x):
    x = np.asarray(x); m, s = x.mean(), x.std(ddof=1) / np.sqrt(len(x)); h = stats.t.ppf(0.975, len(x) - 1) * s
    return [round(float(m - h), 4), round(float(m + h), 4)]
MARGIN = 0.02
# R1.1 equivalence (CI inclusion in +/-0.02, t-interval = TOST at alpha .025 each side) for LAW vs each comparator
eq = {}
for exp in ["E1", "E8"]:
    pp = df[df.experiment == exp].groupby(["variant", "project"]).gmean.mean().unstack()
    for b in ["odasc_W30", "odasc_W15_gmax_lat", "wait_W30_gmax_lat", "wait_W90", "orb_W90"]:
        d = (pp.loc["law_lagakos_model_gmax_lat"] - pp.loc[b]).dropna().values
        ci = tci(d); eq[f"{exp}:{b}"] = {"mean": round(float(d.mean()), 4), "t_ci95": ci, "equivalent_within_0.02": bool(ci[0] > -MARGIN and ci[1] < MARGIN)}
out["R1_1_equivalence_LAW"] = eq
# spread with bootstrap over projects
def spread_ci(exp, vars_):
    pp = df[df.experiment.isin(exp)].groupby(["variant", "project"]).gmean.mean().unstack().loc[vars_].T.dropna()
    vals = []
    for _ in range(5000):
        s = pp.iloc[rng.integers(0, len(pp), len(pp))].mean(); vals.append(s.max() - s.min())
    m = pp.mean(); return {"point": round(float(m.max() - m.min()), 4), "boot_ci95": [round(float(np.percentile(vals, 2.5)), 4), round(float(np.percentile(vals, 97.5)), 4)]}
out["R1_1_spread"] = {"E1_handled4": spread_ci(["E1"], ["law_lagakos_model_gmax_lat", "odasc_W30", "odasc_W15_gmax_lat", "wait_W30_gmax_lat"]),
    "AJ_thresholded7": spread_ci(["E8", "E10"], ["nowait_gmax_lat", "wait_W30_gmax_lat", "wait_W90_gmax_lat", "orb_W90_gmax_lat", "odasc_W15_gmax_lat", "odasc_W30_gmax_lat", "law_lagakos_model_gmax_lat"])}
# R1.5 H5 on plan_v4 seeds only; R1.7 Holm over benchmarks
e7 = df[df.experiment == "E7"]
h5 = {}
for bench, seeds, sel in [("cabral_test", [100], ~e7.project.str.startswith("aj_")), ("apachejit", [100, 101, 102], e7.project.str.startswith("aj_"))]:
    for tag, S in [("plan_v4_seeds", seeds), ("all_5_seeds", [100, 101, 102, 103, 104])]:
        a = e7[sel & e7.seed.isin(S)].groupby(["project", "variant"]).auc.mean().unstack()
        gap = a.oracle - a.nowait; y30 = (a.oracle_young_H30 - a.nowait) / gap; o180 = (a.oracle_old_H180 - a.nowait) / gap
        h5[f"{bench}:{tag}"] = {"median_young30": round(float(y30.median()), 4), "median_old180": round(float(o180.median()), 4),
                                "median_young30_boot_ci95": boot(y30.values, np.median), "median_old180_boot_ci95": boot(o180.values, np.median),
                                "H5_supported": bool(y30.median() >= .5 and o180.median() <= .2)}
out["R1_5_H5_by_seed_set"] = h5
s = json.load(open(R / "statistics.json"))["E7_H5_decomposition"]
ps = [s["cabral_test"]["young30_minus_old180_auc"]["wilcoxon_p"], s["apachejit"]["young30_minus_old180_auc"]["wilcoxon_p"]]
out["R1_7_holm_young30_vs_old180"] = {"cabral_test": round(min(1, 2 * min(ps)) if ps[0] <= ps[1] else max(ps[0], min(1, 2 * min(ps))), 4), "apachejit": round(max(ps[1], min(1, 2 * min(ps))), 4)}
# R1.3 how many labels each partial oracle flips (model-free): mean over update times of #false-clean commits revealed
rows = []
for p in sorted(e7.project.unique()):
    d = load_any(p); t = d.t.values; y = d.y.values; tf = d.t_found.values
    cnt = {k: [] for k in ["young_H30", "young_H180", "old_H30", "old_H180", "all"]}
    for start in range(500, len(d), 100):
        Tn = t[start]; tr = t < Tn; fc = tr & (y == 1) & (tf > Tn); age = (Tn - t) / 86400
        cnt["all"].append(fc.sum()); cnt["young_H30"].append((fc & (age < 30)).sum()); cnt["young_H180"].append((fc & (age < 180)).sum())
        cnt["old_H30"].append((fc & (age >= 30)).sum()); cnt["old_H180"].append((fc & (age >= 180)).sum())
    r = {"project": p, **{f"flipped_{k}": round(float(np.mean(v)), 1) for k, v in cnt.items()}}
    a = e7[e7.project == p].groupby("variant").auc.mean(); gap = a.oracle - a.nowait
    for k in ["young_H30", "young_H180", "old_H30", "old_H180"]:
        rec = (a[f"oracle_{k}"] - a.nowait) / gap
        r[f"recovery_{k}"] = round(float(rec), 4)
        r[f"share_flipped_{k}"] = round(r[f"flipped_{k}"] / max(r["flipped_all"], 1e-9), 4)
    rows.append(r)
fl = pd.DataFrame(rows); fl.to_csv(T / "E7_flipped_labels.csv", index=False)
fl["bench"] = np.where(fl.project.str.startswith("aj_"), "apachejit", "cabral_test")
out["R1_3_flipped"] = {b: {"median_share_flipped_young30": round(float(g.share_flipped_young_H30.median()), 4),
                           "median_recovery_young30": round(float(g.recovery_young_H30.median()), 4),
                           "median_share_flipped_old180": round(float(g.share_flipped_old_H180.median()), 4),
                           "median_recovery_old180": round(float(g.recovery_old_H180.median()), 4),
                           "median_recovery_per_share_young30": round(float((g.recovery_young_H30 / g.share_flipped_young_H30).median()), 4),
                           "median_recovery_per_share_old180": round(float((g.recovery_old_H180 / g.share_flipped_old_H180.replace(0, np.nan)).median()), 4)}
                       for b, g in fl.groupby("bench")}
# R1.8 within-benchmark correlations
prof = pd.read_csv(T / "E7_diag_benchmark_profile.csv").merge(fl[["project", "recovery_young_H30", "bench"]], on="project")
out["R1_8_within_benchmark_spearman"] = {b: {c: [round(float(x), 3) for x in spearmanr] for c in ["commits_per_30d", "share_found_within_30d"]
                                             for spearmanr in [stats.spearmanr(g[c], g.recovery_young_H30)]}
                                         for b, g in prof.groupby("bench")}
# R1.12 seed SD
out["R1_12_mean_seed_sd_gmean"] = {e: round(float(df[df.experiment == e].groupby(["variant", "project"]).gmean.std().mean()), 4) for e in ["E1", "E8"]}
json.dump(out, open(R / "round1_analyses.json", "w"), indent=1); print(json.dumps(out, indent=1))
