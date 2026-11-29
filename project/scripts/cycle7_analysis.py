#!/usr/bin/env python3
"""plan_v13 analyses: H27, H28 (drift measure predicts recency advantage), H30 (budget sweep), S2 (pooled half-life).
Written before E27/E28 results and before the drift measures were seen. Writes results/cycle7_stats.json."""
import sys, os, json, numpy as np, pandas as pd
from scipy import stats
from scipy.optimize import curve_fit
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT, now_iso
from src.data import load_any
R, T = ROOT / "results", ROOT / "tables"
df = pd.read_json(R / "raw_results.jsonl", lines=True).drop_duplicates("job_id", keep="last")
df["shuffle_xy"] = df["shuffle_xy"].fillna(False).astype(bool)
out = {"generated": now_iso()}; S2 = [100, 101]; rng = np.random.default_rng(0)
F2 = ["sinatra", "scrapy", "redis-py", "aiohttp", "pytest", "fastify", "black", "junit5"]
bench = lambda p: ("freshjit2" if p[3:] in F2 else "freshjit") if p.startswith("fj_") else ("apachejit" if p.startswith("aj_") else ("criteo" if p.startswith("cr_") else "cabral_test"))

def shares(d):
    t, y, tf = d.t.values, d.y.values, d.t_found.values; yc, oc, al = [], [], []
    for s in range(500, len(d), 100):
        Tn = t[s]; fc = (t[:s] < Tn) & (y[:s] == 1) & (tf[:s] > Tn); age = (Tn - t[:s]) / 86400
        al.append(fc.sum()); yc.append((fc & (age < 30)).sum()); oc.append((fc & (age >= 180)).sum())
    a = max(np.mean(al), 1e-9); return np.mean(yc) / a, np.mean(oc) / a

def perm_spearman(x, yv, groups, n=10000):
    prng = np.random.default_rng(1)   # own stream: results do not depend on which sections ran
    rho = stats.spearmanr(x, yv)[0]; null = []
    for _ in range(n):
        xx = x.copy()
        for g in set(groups):
            idx = np.where(groups == g)[0]; xx[idx] = prng.permutation(xx[idx])
        null.append(stats.spearmanr(xx, yv)[0])
    return float(rho), float((np.sum(np.array(null) >= rho) + 1) / (n + 1))

# ---------------- H27 / H28
dm_path = T / "drift_measures.csv"
e27 = df[df.experiment == "E27"]
if dm_path.exists() and len(e27) == 32:
    DM = pd.read_csv(dm_path).set_index("project")
    runs = df[(df.experiment.isin(["E7", "E11", "E23", "E27"])) & df.seed.isin(S2) & ~df.shuffle_xy]
    rows = []
    for p in [q for q in DM.index if not q.startswith("cr_")]:
        a = runs[runs.project == p].groupby("variant").auc.mean()
        if not {"oracle", "nowait", "oracle_young_H30", "oracle_old_H180"} <= set(a.index): continue
        gap = a.oracle - a.nowait; sy, so = shares(load_any(p))
        rows.append(dict(project=p, adv=(a.oracle_young_H30 - a.nowait) / gap / sy - (a.oracle_old_H180 - a.nowait) / gap / max(so, 1e-9)))
    A = pd.DataFrame(rows).set_index("project").join(DM)
    km = pd.read_csv(T / "cycle6_E25_count_matched.csv", index_col=0); A = A.join((km.km_0_30 - km.km_365_inf).rename("km_diff"))
    A["bench"] = [bench(p) for p in A.index]; A.round(4).to_csv(T / "cycle7_drift_vs_recency.csv")
    B = A.dropna(subset=["D", "adv"]); r1, p1 = perm_spearman(B.D.values, B.adv.values, B.bench.values)
    C_ = A.dropna(subset=["D", "km_diff"]); r2, p2 = perm_spearman(C_.D.values, C_.km_diff.values, C_.bench.values)
    out["H27"] = {"n": int(len(B)), "spearman_rho": round(r1, 3), "perm_p_one_sided": round(p1, 4), "supported": bool(r1 > 0 and p1 < 0.05)}
    out["H28"] = {"n": int(len(C_)), "spearman_rho": round(r2, 3), "perm_p_one_sided": round(p2, 4), "supported": bool(r2 > 0 and p2 < 0.05)}
    out["drift_D_descriptive"] = {b: round(float(g.D.median()), 4) for b, g in DM.assign(b=[bench(p) for p in DM.index]).groupby("b")}
    out["drift_C_descriptive"] = {b: round(float(g.C.median()), 4) for b, g in DM.assign(b=[bench(p) for p in DM.index]).groupby("b")}
# ---------------- H30 budget sweep
e28 = df[df.experiment == "E28"]
if len(e28) == 476:
    g = e28.groupby(["project", "variant"])[["auc", "gmean", "recall20_loc"]].mean().unstack()
    g.round(4).to_csv(T / "cycle7_E28_budget_sweep.csv")
    r20, gm = g["recall20_loc"], g["gmean"]
    w = stats.wilcoxon(r20.odasc_W30_recent20, r20.odasc_W30_old20, alternative="greater")
    d = gm.odasc_W30_recent20 - gm.odasc_W30_none
    out["H30"] = {"n": int(len(g)), "median_recall20_recent20": round(float(r20.odasc_W30_recent20.median()), 4), "median_recall20_old20": round(float(r20.odasc_W30_old20.median()), 4),
                  "median_recall20_none": round(float(r20.odasc_W30_none.median()), 4), "wilcoxon_one_sided_p": float(w.pvalue),
                  "median_gmean_gain_recent20_vs_none": round(float(d.median()), 4), "projects_gain_ge_0.02": int((d >= 0.02).sum()),
                  "supported": bool(w.pvalue < 0.05 and d.median() >= 0.02),
                  "sweep_median": {v: {m: round(float(g[m][v].median()), 4) for m in ["auc", "gmean", "recall20_loc"]} for v in g["auc"].columns}}
# ---------------- S2 pooled half-life
f = lambda x, h: np.exp(-np.log(2) * x / h)
def pooled(paths, mids):
    pts = []
    for pth in paths:
        if not pth.exists(): continue
        A_ = pd.read_csv(pth)
        for p, gg in A_.groupby("project"):
            v = gg.value_per_label.values.astype(float)
            if not np.isfinite(v[0]) or v[0] <= 0: continue
            for k in range(len(mids)):
                if np.isfinite(v[k]): pts.append((p, mids[k], v[k] / v[0]))
    P_ = pd.DataFrame(pts, columns=["project", "x", "v"]); projs = P_.project.unique()
    fit = lambda Q: curve_fit(f, Q.x.values, Q.v.values, p0=[30.0], bounds=([1e-3], [1e5]))[0][0]
    h = fit(P_); bs = []; brng = np.random.default_rng(2)
    for _ in range(2000):
        pick = brng.choice(projs, len(projs)); bs.append(fit(pd.concat([P_[P_.project == q] for q in pick])))
    return {"n_projects": int(len(projs)), "half_life_days": round(float(h), 2), "boot_ci95": [round(float(np.percentile(bs, 2.5)), 2), round(float(np.percentile(bs, 97.5)), 2)]}
out["S2_pooled_half_life"] = {"software_34": pooled([T / "cycle5_E22_age_curve.csv", T / "cycle5b_E23_freshjit2_age_curve.csv"], [3.5, 18.5, 60, 135, 272.5, 730]),
                              "criteo_8": pooled([T / "cycle5b_E24_criteo_age_curve.csv"], [0.125, 0.625, 2, 5, 10.5, 28])}
keys = [k for k in ["H27", "H28", "H30"] if k in out]
ps = [out[k].get("perm_p_one_sided", out[k].get("wilcoxon_one_sided_p")) for k in keys]; o = np.argsort(ps); run = 0
for r_, i in enumerate(o):
    run = max(run, (len(ps) - r_) * ps[i]); out[keys[i]]["holm_p"] = round(float(min(1, run)), 5)
json.dump(out, open(R / "cycle7_stats.json", "w"), indent=1); print(json.dumps(out, indent=1)[:3000])
