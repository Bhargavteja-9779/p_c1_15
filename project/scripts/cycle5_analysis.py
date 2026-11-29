#!/usr/bin/env python3
"""plan_v10 pre-registered analyses (H18a, H18b, H19, H20, H21). Written before any E19-E22 result was looked at.
Writes results/cycle5_stats.json and tables/cycle5_*.csv. Sections run only when their experiment is complete."""
import sys, os, json, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT, now_iso
from src.data import load_any, shuffle_xy
R, T = ROOT / "results", ROOT / "tables"
df = pd.read_json(R / "raw_results.jsonl", lines=True).drop_duplicates("job_id", keep="last")
df["shuffle_xy"] = df.get("shuffle_xy", False); df["shuffle_xy"] = df["shuffle_xy"].fillna(False).astype(bool)
out = {"generated": now_iso()}; S2 = [100, 101]
BANDS = [(0, 7), (7, 30), (30, 90), (90, 180), (180, 365), (365, 1e9)]

def fc_shares(d, bands, start_frac=0.0, window=0):
    """Mean over update times of the share of false-clean labels in each age band [lo, hi) (days)."""
    t, y, tf = d.t.values, d.y.values, d.t_found.values; n = len(d); acc = [[] for _ in bands]; al = []
    for s in range(500, n, 100):
        if s < int(start_frac * n): continue
        idx = np.arange(s)
        if window: idx = idx[-window:]
        Tn = t[s]; fc = (y[idx] == 1) & (tf[idx] > Tn); age = (Tn - t[idx]) / 86400
        al.append(fc.sum())
        for k, (lo, hi) in enumerate(bands): acc[k].append((fc & (age >= lo) & (age < hi)).sum())
    a = max(np.mean(al), 1e-9); return [np.mean(x) / a for x in acc]

YO = [(0, 30), (180, 1e9)]
def adv(a, sy, so, ky, ko):
    gap = a["oracle"] - a["nowait"]; ry, ro = (a[ky] - a["nowait"]) / gap, (a[ko] - a["nowait"]) / gap
    return dict(gap=gap, v_young=ry / max(sy, 1e-9), v_old=ro / max(so, 1e-9), adv=ry / max(sy, 1e-9) - ro / max(so, 1e-9))

def strip(v, *suf):
    for x in suf: v = v.replace(x, "")
    return v

# ---------------- H18a / H18b late-window scoring
e19 = df[df.experiment == "E19"]; e13 = df[(df.experiment == "E13") & df.seed.isin(S2)]
if len(e19) == 416:
    rows = []
    for p in sorted(e19.project.unique()):
        d = load_any(p); g = e19[e19.project == p]
        a_r = g[~g.shuffle_xy].groupby("variant").auc.mean().rename(lambda v: strip(v, "_late"))
        a_s = g[g.shuffle_xy].groupby("variant").auc.mean().rename(lambda v: strip(v, "_shuf_late"))
        a_f = e13[e13.project == p].groupby("variant").auc.mean().rename(lambda v: strip(v, "_shuf"))
        sy, so = fc_shares(d, YO, 0.5)
        shl = [fc_shares(shuffle_xy(d, s), YO, 0.5) for s in S2]; shf = [fc_shares(shuffle_xy(d, s), YO) for s in S2]
        R_ = adv(a_r, sy, so, "oracle_young_H30", "oracle_old_H180")
        SL = adv(a_s, np.mean([x[0] for x in shl]), np.mean([x[1] for x in shl]), "oracle_young_H30", "oracle_old_H180")
        SF = adv(a_f, np.mean([x[0] for x in shf]), np.mean([x[1] for x in shf]), "oracle_young_H30", "oracle_old_H180")
        rows.append(dict(project=p, **{f"{k}_real_late": v for k, v in R_.items()}, **{f"{k}_shuf_late": v for k, v in SL.items()}, **{f"{k}_shuf_full": v for k, v in SF.items()}))
    L = pd.DataFrame(rows).set_index("project"); L.round(4).to_csv(T / "cycle5_E19_late_window.csv")
    w_a = stats.wilcoxon(L.v_young_real_late, L.v_old_real_late, alternative="greater")
    w_b = stats.wilcoxon(L.adv_shuf_full, L.adv_shuf_late, alternative="greater")
    out["H18a"] = {"n": int(len(L)), "median_v_young": round(float(L.v_young_real_late.median()), 4), "median_v_old": round(float(L.v_old_real_late.median()), 4),
                   "median_adv": round(float(L.adv_real_late.median()), 4), "projects_v_young_gt_v_old": int((L.v_young_real_late > L.v_old_real_late).sum()),
                   "median_gap": round(float(L.gap_real_late.median()), 4), "wilcoxon_one_sided_p": float(w_a.pvalue),
                   "supported": bool(L.v_young_real_late.median() > L.v_old_real_late.median() and w_a.pvalue < 0.05)}
    out["H18b"] = {"median_adv_shuf_full": round(float(L.adv_shuf_full.median()), 4), "median_adv_shuf_late": round(float(L.adv_shuf_late.median()), 4),
                   "median_gap_shuf_late": round(float(L.gap_shuf_late.median()), 4), "wilcoxon_one_sided_p": float(w_b.pvalue),
                   "supported": bool(w_b.pvalue < 0.05)}
# ---------------- H19 timing x drift
e15, e20 = df[df.experiment == "E15"], df[df.experiment == "E20"]
base = df[df.experiment.isin(["E7", "E11"]) & df.seed.isin(S2) & ~df.shuffle_xy].groupby(["project", "variant"]).auc.mean().unstack()
if len(e20) == 104:
    a = e15.groupby(["project", "variant"]).auc.mean().unstack(); b = e20.groupby(["project", "variant"]).auc.mean().unstack()
    nw_s = e13.groupby(["project", "variant"]).auc.mean().unstack()["nowait_shuf"]
    dr = (a.early_S180 - a.late_S180); ds = (b.early_S180_shuf - b.late_S180_shuf)
    ge_s, gl_s = b.early_S180_shuf - nw_s, b.late_S180_shuf - nw_s
    pd.DataFrame({"diff_real": dr, "diff_shuf": ds, "gain_early_shuf": ge_s, "gain_late_shuf": gl_s}).round(4).to_csv(T / "cycle5_E20_timing_x_drift.csv")
    w = stats.wilcoxon(dr, ds, alternative="greater"); w2 = stats.wilcoxon(ge_s, gl_s, alternative="greater")
    out["H19"] = {"n": int(len(dr)), "median_diff_real": round(float(dr.median()), 4), "median_diff_shuf": round(float(ds.median()), 4),
                  "wilcoxon_one_sided_p": float(w.pvalue), "supported": bool(w.pvalue < 0.05),
                  "shuffled_early_vs_late": {"median_gain_early": round(float(ge_s.median()), 4), "median_gain_late": round(float(gl_s.median()), 4),
                                             "projects_early_gt_late": int((ge_s > gl_s).sum()), "wilcoxon_one_sided_p": float(w2.pvalue)}}
# ---------------- H20 forgetting learner
e21 = df[df.experiment == "E21"]
if len(e21) == 208:
    rows = []
    for p in sorted(e21.project.unique()):
        a = e21[e21.project == p].groupby("variant").auc.mean().rename(lambda v: strip(v, "_win2000"))
        sy, so = fc_shares(load_any(p), YO, window=2000)
        rows.append(dict(project=p, share_young=sy, share_old=so, **adv(a, sy, so, "oracle_young_H30", "oracle_old_H180")))
    W = pd.DataFrame(rows).set_index("project"); W.round(4).to_csv(T / "cycle5_E21_forgetting.csv")
    w = stats.wilcoxon(W.v_young, W.v_old, alternative="greater")
    out["H20"] = {"n": int(len(W)), "median_gap": round(float(W.gap.median()), 4), "median_v_young": round(float(W.v_young.median()), 4),
                  "median_v_old": round(float(W.v_old.median()), 4), "median_share_old": round(float(W.share_old.median()), 4),
                  "projects_v_young_gt_v_old": int((W.v_young > W.v_old).sum()), "wilcoxon_one_sided_p": float(w.pvalue),
                  "supported": bool(W.v_young.median() > 1 and W.v_young.median() > W.v_old.median() and w.pvalue < 0.05)}
# ---------------- H21 age curve
e22 = df[df.experiment == "E22"]
if len(e22) == 312:
    rows, rhos = [], []
    for p in sorted(e22.project.unique()):
        a = e22[e22.project == p].groupby("variant").auc.mean(); gap = base.loc[p, "oracle"] - base.loc[p, "nowait"]
        sh = fc_shares(load_any(p), BANDS); vs = []
        for k, (lo, hi) in enumerate(BANDS):
            name = f"band_{lo}_{int(hi) if hi < 1e8 else 'inf'}"; rec = (a[name] - base.loc[p, "nowait"]) / gap
            v = rec / sh[k] if sh[k] > 0.005 else np.nan; vs.append(v)
            rows.append(dict(project=p, band=name, share=sh[k], recovery=rec, value_per_label=v))
        ok = [(k, v) for k, v in enumerate(vs) if np.isfinite(v)]
        if len(ok) >= 3: rhos.append(stats.spearmanr([k for k, _ in ok], [v for _, v in ok])[0])
    A = pd.DataFrame(rows); A.round(4).to_csv(T / "cycle5_E22_age_curve.csv", index=False)
    w = stats.wilcoxon(rhos, alternative="less")
    med = A.groupby("band", sort=False)[["share", "recovery", "value_per_label"]].median().round(4)
    out["H21"] = {"n": len(rhos), "median_rho": round(float(np.median(rhos)), 3), "wilcoxon_one_sided_p": float(w.pvalue),
                  "supported": bool(np.median(rhos) < 0 and w.pvalue < 0.05), "median_by_band": med.to_dict(orient="index")}
keys = [k for k in ["H18a", "H18b", "H19", "H20", "H21"] if k in out]
ps = [out[k]["wilcoxon_one_sided_p"] for k in keys]; o = np.argsort(ps); run = 0
for r_, i in enumerate(o):
    run = max(run, (len(ps) - r_) * ps[i]); out[keys[i]]["holm_p_over_plan_v10"] = round(float(min(1, run)), 5)
json.dump(out, open(R / "cycle5_stats.json", "w"), indent=1); print(json.dumps(out, indent=1)[:3000])
