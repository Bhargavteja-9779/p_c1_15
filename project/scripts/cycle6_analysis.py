#!/usr/bin/env python3
"""plan_v12: H25a, H25b (count-matched oracles), H26a, H26b (equal-budget inspection) and S1 (half-life sensitivity).
Written before any E25/E26 result. Writes results/cycle6_stats.json and tables/cycle6_*.csv."""
import sys, os, json, numpy as np, pandas as pd
from scipy import stats
from scipy.optimize import curve_fit
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT, now_iso
R, T = ROOT / "results", ROOT / "tables"
df = pd.read_json(R / "raw_results.jsonl", lines=True).drop_duplicates("job_id", keep="last")
df["shuffle_xy"] = df["shuffle_xy"].fillna(False).astype(bool)
out = {"generated": now_iso()}; S2 = [100, 101]
bench = lambda p: ("freshjit2" if p[3:] in ["sinatra", "scrapy", "redis-py", "aiohttp", "pytest", "fastify", "black", "junit5"] else "freshjit") if p.startswith("fj_") else ("apachejit" if p.startswith("aj_") else ("criteo" if p.startswith("cr_") else "cabral_test"))
rng = np.random.default_rng(0)

# references: oracle and nowait AUC per project (seeds 100-101; unshuffled; cumulative learner)
ref = df[df.experiment.isin(["E7", "E11", "E23"]) & df.seed.isin(S2) & ~df.shuffle_xy & df.variant.isin(["oracle", "nowait"])].groupby(["project", "variant"]).auc.mean().unstack()

# ---------------- H25 count-matched
e25 = df[df.experiment == "E25"]
if len(e25) == 340:
    a = e25.groupby(["project", "variant"]).auc.mean().unstack().join(ref)
    gap = a.oracle - a.nowait; names = ["km_0_30", "km_30_90", "km_90_365", "km_365_inf"]
    rec = pd.DataFrame({n: (a[n] - a.nowait) / gap for n in names + ["km_any"]})
    rec.round(4).to_csv(T / "cycle6_E25_count_matched.csv")
    rhos = rec[names].apply(lambda r: stats.spearmanr(range(4), r.values)[0], axis=1)
    w1 = stats.wilcoxon(rhos.dropna(), alternative="less"); w2 = stats.wilcoxon(rec.km_0_30, rec.km_any, alternative="greater")
    out["H25a"] = {"n": int(rhos.notna().sum()), "median_rho": round(float(rhos.median()), 3), "median_recovery_by_band": {n: round(float(rec[n].median()), 4) for n in names},
                   "wilcoxon_one_sided_p": float(w1.pvalue), "supported": bool(rhos.median() < 0 and w1.pvalue < 0.05),
                   "by_benchmark_median_rho": rhos.groupby([bench(p) for p in rhos.index]).median().round(3).to_dict()}
    out["H25b"] = {"median_recovery_young": round(float(rec.km_0_30.median()), 4), "median_recovery_random_age": round(float(rec.km_any.median()), 4),
                   "projects_young_gt_random": int((rec.km_0_30 > rec.km_any).sum()), "wilcoxon_one_sided_p": float(w2.pvalue), "supported": bool(w2.pvalue < 0.05)}
# ---------------- H26 equal-budget inspection
e26 = df[df.experiment == "E26"]
if len(e26) == 204:
    g = e26.groupby(["project", "variant"])[["auc", "gmean"]].mean().unstack()
    auc, gm = g["auc"], g["gmean"]
    pd.concat({"auc": auc, "gmean": gm}, axis=1).round(4).to_csv(T / "cycle6_E26_inspection.csv")
    w1 = stats.wilcoxon(auc.odasc_W30_recent5, auc.odasc_W30_old5, alternative="greater")
    w2 = stats.wilcoxon(gm.odasc_W30_recent5, gm.odasc_W30_none, alternative="greater")
    out["H26a"] = {"n": int(len(auc)), "median_auc": {v: round(float(auc[v].median()), 4) for v in auc.columns},
                   "mean_auc": {v: round(float(auc[v].mean()), 4) for v in auc.columns},
                   "projects_recent_gt_old": int((auc.odasc_W30_recent5 > auc.odasc_W30_old5).sum()), "wilcoxon_one_sided_p": float(w1.pvalue), "supported": bool(w1.pvalue < 0.05)}
    d = gm.odasc_W30_recent5 - gm.odasc_W30_none
    out["H26b"] = {"mean_gmean": {v: round(float(gm[v].mean()), 4) for v in gm.columns}, "mean_gain_recent_vs_none": round(float(d.mean()), 4),
                   "projects_recent_gt_none": int((d > 0).sum()), "wilcoxon_one_sided_p": float(w2.pvalue), "supported": bool(w2.pvalue < 0.05),
                   "mean_gain_old_vs_none": round(float((gm.odasc_W30_old5 - gm.odasc_W30_none).mean()), 4)}
# ---------------- S1 half-life sensitivity (analysis-only, already-seen data)
f = lambda x, A, h: A * np.exp(-np.log(2) * x / h)
rows = []
for path, mids in [(T / "cycle5_E22_age_curve.csv", [3.5, 18.5, 60, 135, 272.5, 730]), (T / "cycle5b_E23_freshjit2_age_curve.csv", [3.5, 18.5, 60, 135, 272.5, 730]),
                   (T / "cycle5b_E24_criteo_age_curve.csv", [0.125, 0.625, 2, 5, 10.5, 28])]:
    if not path.exists(): continue
    A = pd.read_csv(path)
    for p, g in A.groupby("project"):
        v = g.value_per_label.values.astype(float); ok = np.isfinite(v); x = np.array(mids)[ok]
        try:
            (A0, h), _ = curve_fit(f, x, v[ok], p0=[max(v[ok][0], 1e-3), mids[2]], bounds=([0, 1e-3], [1e4, 1e5]), maxfev=20000)
        except Exception:
            h = np.nan
        rows.append(dict(project=p, benchmark=bench(p), half_life_nls=h))
H = pd.DataFrame(rows); H.round(3).to_csv(T / "cycle6_S1_half_life_nls.csv", index=False)
res = {}
for b, g in H.groupby("benchmark"):
    x = g.half_life_nls.dropna().values
    bs = [np.median(rng.choice(x, len(x))) for _ in range(2000)] if len(x) else [np.nan]
    res[b] = {"n": int(len(x)), "median_days": round(float(np.median(x)), 2), "boot_ci95": [round(float(np.percentile(bs, 2.5)), 2), round(float(np.percentile(bs, 97.5)), 2)]}
sw = H[H.benchmark != "criteo"].half_life_nls.dropna().values
res["all_software"] = {"n": int(len(sw)), "median_days": round(float(np.median(sw)), 2),
                       "boot_ci95": [round(float(np.percentile([np.median(rng.choice(sw, len(sw))) for _ in range(2000)], q)), 2) for q in (2.5, 97.5)]}
out["S1_half_life_nls"] = res
keys = [k for k in ["H25a", "H25b", "H26a", "H26b"] if k in out]
ps = [out[k]["wilcoxon_one_sided_p"] for k in keys]; o = np.argsort(ps); run = 0
for r_, i in enumerate(o):
    run = max(run, (len(ps) - r_) * ps[i]); out[keys[i]]["holm_p"] = round(float(min(1, run)), 5)
json.dump(out, open(R / "cycle6_stats.json", "w"), indent=1); print(json.dumps(out, indent=1)[:3500])
