#!/usr/bin/env python3
"""plan_v11 pre-registered analyses (H22, H23 on FreshJIT-2; H24 on Criteo). Written before any E23/E24 result.
Writes results/cycle5b_stats.json and tables/cycle5b_*.csv."""
import sys, os, json, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT, now_iso
from src.data import load_any
R, T = ROOT / "results", ROOT / "tables"
df = pd.read_json(R / "raw_results.jsonl", lines=True).drop_duplicates("job_id", keep="last")
df["shuffle_xy"] = df["shuffle_xy"].fillna(False).astype(bool)
out = {"generated": now_iso()}

def band_shares(d, bands, warm, step):
    t, y, tf = d.t.values, d.y.values, d.t_found.values; acc = [[] for _ in bands]; al = []
    for s in range(warm, len(d), step):
        Tn = t[s]; fc = (t[:s] < Tn) & (y[:s] == 1) & (tf[:s] > Tn); age = (Tn - t[:s]) / 86400; al.append(fc.sum())
        for k, (lo, hi) in enumerate(bands): acc[k].append((fc & (age >= lo) & (age < hi)).sum())
    a = max(np.mean(al), 1e-9); return [np.mean(x) / a for x in acc]

def curve(runs, ref, bands, names, mids, warm_step):
    rows, rhos, hls, r2s = [], [], [], []
    for p in sorted(runs.project.unique()):
        a = runs[runs.project == p].groupby("variant").auc.mean(); gap = ref.loc[p, "oracle"] - ref.loc[p, "nowait"]
        d = load_any(p); w, st = warm_step(len(d)); sh = band_shares(d, bands, w, st); vs = []
        for k, nm in enumerate(names):
            rec = (a[nm] - ref.loc[p, "nowait"]) / gap; v = rec / sh[k] if sh[k] > 0.005 else np.nan; vs.append(v)
            rows.append(dict(project=p, band=nm, share=sh[k], recovery=rec, value_per_label=v))
        ok = [(k, v) for k, v in enumerate(vs) if np.isfinite(v)]
        if len(ok) >= 3: rhos.append(stats.spearmanr([k for k, _ in ok], [v for _, v in ok])[0])
        fin = [(mids[k], vs[k]) for k in range(len(mids)) if np.isfinite(vs[k]) and vs[k] > 0]
        if len(fin) >= 3:
            x, y = np.array([f[0] for f in fin]), np.log([f[1] for f in fin]); b, a0 = np.polyfit(x, y, 1)
            hls.append(np.log(2) / -b if b < 0 else np.inf); r2s.append(1 - np.sum((y - (a0 + b * x)) ** 2) / np.sum((y - y.mean()) ** 2))
    return pd.DataFrame(rows), rhos, hls, r2s

e23 = df[df.experiment == "E23"]
if len(e23) == 128:
    ref = e23[e23.variant.isin(["oracle", "nowait"])].groupby(["project", "variant"]).auc.mean().unstack()
    B = [(0, 7), (7, 30), (30, 90), (90, 180), (180, 365), (365, 1e9)]
    names = ["band_0_7", "band_7_30", "band_30_90", "band_90_180", "band_180_365", "band_365_inf"]
    A, rhos, hls, r2s = curve(e23[e23.variant.str.startswith("band")], ref, B, names, [3.5, 18.5, 60, 135, 272.5], lambda n: (500, 100))
    A.round(4).to_csv(T / "cycle5b_E23_freshjit2_age_curve.csv", index=False)
    w = stats.wilcoxon(rhos, alternative="less")
    out["H22"] = {"n": len(rhos), "median_rho": round(float(np.median(rhos)), 3), "wilcoxon_one_sided_p": float(w.pvalue),
                  "supported": bool(np.median(rhos) < 0 and w.pvalue < 0.05),
                  "median_by_band": A.groupby("band", sort=False)[["share", "recovery", "value_per_label"]].median().round(4).to_dict(orient="index")}
    out["H23"] = {"half_lives_days": [round(float(h), 1) for h in hls], "median_half_life_days": round(float(np.median(hls)), 1),
                  "median_r2": round(float(np.median(r2s)), 3), "supported": bool(20 <= np.median(hls) <= 120 and np.median(r2s) >= 0.7)}
e24 = df[df.experiment == "E24"]
if len(e24) == 144:
    ref = df[(df.experiment == "E18") & ~df.shuffle_xy & df.variant.isin(["oracle", "nowait"])].groupby(["project", "variant"]).auc.mean().unstack()
    CB = [(0, 0.25), (0.25, 1), (1, 3), (3, 7), (7, 14), (14, 1e9)]
    names = ["cband_0_0.25", "cband_0.25_1", "cband_1_3", "cband_3_7", "cband_7_14", "cband_14_inf"]
    A, rhos, hls, r2s = curve(e24, ref, CB, names, [0.125, 0.625, 2, 5, 10.5], lambda n: (int(n * 0.05), max(100, int(n * 0.02))))
    A.round(4).to_csv(T / "cycle5b_E24_criteo_age_curve.csv", index=False)
    w = stats.wilcoxon(rhos, alternative="less")
    out["H24"] = {"n": len(rhos), "median_rho": round(float(np.median(rhos)), 3), "wilcoxon_one_sided_p": float(w.pvalue),
                  "half_lives_days": [round(float(h), 2) for h in hls], "median_half_life_days": round(float(np.median(hls)), 2),
                  "median_r2": round(float(np.median(r2s)), 3),
                  "supported": bool(np.median(rhos) < 0 and w.pvalue < 0.05 and np.median(hls) < 7),
                  "median_by_band": A.groupby("band", sort=False)[["share", "recovery", "value_per_label"]].median().round(4).to_dict(orient="index")}
keys = [k for k in ["H22", "H24"] if k in out]
ps = [out[k]["wilcoxon_one_sided_p"] for k in keys]; o = np.argsort(ps); run = 0
for r_, i in enumerate(o):
    run = max(run, (len(ps) - r_) * ps[i]); out[keys[i]]["holm_p"] = round(float(min(1, run)), 5)
json.dump(out, open(R / "cycle5b_stats.json", "w"), indent=1); print(json.dumps(out, indent=1)[:3000])
