#!/usr/bin/env python3
"""plan_v9 pre-registered analyses (H14, H15, H15b, H16, H17, H17b). Written before any E15-E18 result was looked at.
Result files + data only. Writes results/cycle4_stats.json and tables/cycle4_*.csv."""
import sys, os, json, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT, now_iso
from src.data import load_any, shuffle_xy, block_shuffle_xy
R, T = ROOT / "results", ROOT / "tables"
df = pd.read_json(R / "raw_results.jsonl", lines=True).drop_duplicates("job_id", keep="last")
for c in ["shuffle_xy", "block_shuffle", "learner"]:
    if c not in df: df[c] = np.nan
df["shuffle_xy"] = df["shuffle_xy"].fillna(False).astype(bool)
out = {"generated": now_iso()}; S2 = [100, 101]

def shares(d, Hy, Ho, warm=500, step=100):
    t, y, tf = d.t.values, d.y.values, d.t_found.values; yc, oc, al = [], [], []
    for s in range(warm, len(d), step):
        Tn = t[s]; fc = (t < Tn) & (y == 1) & (tf > Tn); age = (Tn - t) / 86400
        al.append(fc.sum()); yc.append((fc & (age < Hy)).sum()); oc.append((fc & (age >= Ho)).sum())
    a = max(np.mean(al), 1e-9); return np.mean(yc) / a, np.mean(oc) / a

def adv_from(a, sy, so, ky="oracle_young_H30", ko="oracle_old_H180"):
    gap = a["oracle"] - a["nowait"]; ry = (a[ky] - a["nowait"]) / gap; ro = (a[ko] - a["nowait"]) / gap
    return dict(gap=gap, rec_young=ry, rec_old=ro, v_young=ry / max(sy, 1e-9), v_old=ro / max(so, 1e-9), adv=ry / max(sy, 1e-9) - ro / max(so, 1e-9))

base = df[df.experiment.isin(["E7", "E11"]) & df.seed.isin(S2) & ~df.shuffle_xy]
projects = sorted(base.project.unique())
ref = base.groupby(["project", "variant"]).auc.mean().unstack()

# ---------------- H14 same-commit timing
e15 = df[df.experiment == "E15"]
if len(e15) == 104:
    a = e15.groupby(["project", "variant"]).auc.mean().unstack().join(ref[["nowait"]])
    g_e, g_l = a.early_S180 - a.nowait, a.late_S180 - a.nowait
    ratio = np.where(g_l > 0, g_e / g_l, np.where(g_e > 0, np.inf, np.nan))
    w = stats.wilcoxon(g_e, g_l, alternative="greater")
    pd.DataFrame({"gain_early": g_e, "gain_late": g_l, "ratio": ratio}).round(4).to_csv(T / "cycle4_E15_timing.csv")
    med_ratio = float(np.nanmedian(ratio))
    out["H14"] = {"n": int(len(a)), "median_gain_early": round(float(g_e.median()), 4), "median_gain_late": round(float(g_l.median()), 4),
                  "projects_early_gt_late": int((g_e > g_l).sum()), "median_ratio": round(med_ratio, 3) if np.isfinite(med_ratio) else "inf",
                  "wilcoxon_one_sided_p": float(w.pvalue), "supported": bool(g_e.median() > g_l.median() and w.pvalue < 0.05 and med_ratio >= 2)}

# ---------------- H15 / H15b graded drift
e16 = df[df.experiment == "E16"]; e13 = df[(df.experiment == "E13") & df.seed.isin(S2)]
if len(e16) == 416 and len(e13):
    rows = []
    for p in projects:
        d = load_any(p); lv = {}
        sy, so = shares(d, 30, 180); lv[0] = adv_from(ref.loc[p], sy, so)
        for i, B in [(1, 500), (2, 2000)]:
            g = e16[(e16.project == p) & (e16.block_shuffle == B)].groupby("variant").auc.mean().rename(lambda v: v.replace(f"_blk{B}", ""))
            sh = [shares(block_shuffle_xy(d, s, B), 30, 180) for s in S2]
            lv[i] = adv_from(g, np.mean([x[0] for x in sh]), np.mean([x[1] for x in sh]))
        g = e13[e13.project == p].groupby("variant").auc.mean().rename(lambda v: v.replace("_shuf", ""))
        sh = [shares(shuffle_xy(d, s), 30, 180) for s in S2]
        lv[3] = adv_from(g, np.mean([x[0] for x in sh]), np.mean([x[1] for x in sh]))
        r_adv = stats.spearmanr([0, 1, 2, 3], [lv[k]["adv"] for k in range(4)])[0]
        r_gap = stats.spearmanr([0, 1, 2, 3], [lv[k]["gap"] for k in range(4)])[0]
        rows.append(dict(project=p, rho_adv=r_adv, rho_gap=r_gap, **{f"adv_L{k}": lv[k]["adv"] for k in range(4)}, **{f"gap_L{k}": lv[k]["gap"] for k in range(4)}))
    G = pd.DataFrame(rows).set_index("project"); G.round(4).to_csv(T / "cycle4_E16_graded_drift.csv")
    w1 = stats.wilcoxon(G.rho_adv.dropna(), alternative="less"); w2 = stats.wilcoxon(G.rho_gap.dropna(), alternative="less")
    out["H15"] = {"n": int(G.rho_adv.notna().sum()), "median_rho": round(float(G.rho_adv.median()), 3),
                  "median_adv_by_level": [round(float(G[f"adv_L{k}"].median()), 4) for k in range(4)],
                  "wilcoxon_one_sided_p": float(w1.pvalue), "supported": bool(G.rho_adv.median() < 0 and w1.pvalue < 0.05)}
    out["H15b"] = {"median_rho": round(float(G.rho_gap.median()), 3), "median_gap_by_level": [round(float(G[f"gap_L{k}"].median()), 4) for k in range(4)],
                   "wilcoxon_one_sided_p": float(w2.pvalue), "supported": bool(G.rho_gap.median() < 0 and w2.pvalue < 0.05)}

# ---------------- H16 fast feedback
e17 = df[df.experiment == "E17"]
if len(e17) == 156:
    a = e17.groupby(["project", "variant"]).auc.mean().unstack().join(ref[["nowait", "oracle"]])
    gap = a.oracle - a.nowait; rec = {f: (a[f"fast_{f}"] - a.nowait) / gap for f in [10, 25, 50]}
    pd.DataFrame(rec).round(4).to_csv(T / "cycle4_E17_fast_feedback.csv")
    w = stats.wilcoxon(rec[25] - 0.25, alternative="greater")
    out["H16"] = {"n": int(len(a)), "median_recovery": {f"f{f}": round(float(rec[f].median()), 4) for f in rec},
                  "projects_rec25_gt_0.25": int((rec[25] > 0.25).sum()), "wilcoxon_one_sided_p": float(w.pvalue),
                  "supported": bool(rec[25].median() > 0.25 and w.pvalue < 0.05)}

# ---------------- H17 / H17b Criteo
e18 = df[df.experiment == "E18"]
if len(e18) == 192:
    rows = []
    for p, g in e18.groupby("project"):
        d = load_any(p); n = len(d); warm, step = int(n * 0.05), max(100, int(n * 0.02))
        a = g[~g.shuffle_xy].groupby("variant").auc.mean(); b = g[g.shuffle_xy].groupby("variant").auc.mean().rename(lambda v: v.replace("_shuf", ""))
        sy, so = shares(d, 1, 7, warm, step)
        U = adv_from(a, sy, so, "oracle_young_H1", "oracle_old_H7")
        sh = [shares(shuffle_xy(d, s), 1, 7, warm, step) for s in [100, 101, 102]]
        Sx = adv_from(b, np.mean([x[0] for x in sh]), np.mean([x[1] for x in sh]), "oracle_young_H1", "oracle_old_H7")
        rows.append(dict(project=p, share_young=sy, share_old=so, **{k + "_unshuf": v for k, v in U.items()}, **{k + "_shuf": v for k, v in Sx.items()}))
    C = pd.DataFrame(rows).set_index("project"); C.round(4).to_csv(T / "cycle4_E18_criteo.csv")
    w = stats.wilcoxon(C.v_young_unshuf, C.v_old_unshuf, alternative="greater"); w2 = stats.wilcoxon(C.gap_unshuf, C.gap_shuf, alternative="greater")
    out["H17"] = {"n": int(len(C)), "median_gap": round(float(C.gap_unshuf.median()), 4), "median_v_young": round(float(C.v_young_unshuf.median()), 4),
                  "median_v_old": round(float(C.v_old_unshuf.median()), 4), "median_share_young": round(float(C.share_young.median()), 4),
                  "median_rec_young": round(float(C.rec_young_unshuf.median()), 4), "median_rec_old": round(float(C.rec_old_unshuf.median()), 4),
                  "projects_v_young_gt_v_old": int((C.v_young_unshuf > C.v_old_unshuf).sum()), "wilcoxon_one_sided_p": float(w.pvalue),
                  "supported": bool(C.v_young_unshuf.median() > C.v_old_unshuf.median() and w.pvalue < 0.05)}
    out["H17b"] = {"median_gap_unshuf": round(float(C.gap_unshuf.median()), 4), "median_gap_shuf": round(float(C.gap_shuf.median()), 4),
                   "wilcoxon_one_sided_p": float(w2.pvalue), "supported": bool(w2.pvalue < 0.05)}

# Holm over the six pre-registered tests
keys = [k for k in ["H14", "H15", "H15b", "H16", "H17", "H17b"] if k in out]
ps = [out[k]["wilcoxon_one_sided_p"] for k in keys]; o = np.argsort(ps); run = 0
for r_, i in enumerate(o):
    run = max(run, (len(ps) - r_) * ps[i]); out[keys[i]]["holm_p_over_plan_v9"] = round(float(min(1, run)), 5)
json.dump(out, open(R / "cycle4_stats.json", "w"), indent=1); print(json.dumps(out, indent=1))
