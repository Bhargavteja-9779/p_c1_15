#!/usr/bin/env python3
"""Cycle-3 pre-registered analyses (plan_v6: H10, H11, H5_rep, H6_rep; plan_v7: H12, H12b). Written before any
E11/E12/E13 result was looked at. Result files only. Writes results/cycle3_stats.json, tables/cycle3_*.csv."""
import sys, os, json, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT, now_iso
from src.data import load_any, shuffle_xy
R, T = ROOT / "results", ROOT / "tables"
df = pd.read_json(R / "raw_results.jsonl", lines=True).drop_duplicates("job_id", keep="last")
if "shuffle_xy" not in df: df["shuffle_xy"] = False
df["shuffle_xy"] = df["shuffle_xy"].fillna(False).astype(bool)
out = {"generated": now_iso()}
rng = np.random.default_rng(0)

def flipped_shares(d):
    """Mean over update times of the share of false-clean labels younger than 30 d / older than 180 d."""
    t, y, tf = d.t.values, d.y.values, d.t_found.values; yc, oc, al = [], [], []
    for start in range(500, len(d), 100):
        Tn = t[start]; fc = (t < Tn) & (y == 1) & (tf > Tn); age = (Tn - t) / 86400
        al.append(fc.sum()); yc.append((fc & (age < 30)).sum()); oc.append((fc & (age >= 180)).sum())
    a = max(np.mean(al), 1e-9); return np.mean(yc) / a, np.mean(oc) / a

def decomposition(rows, shuffled, seeds):
    """Per project: gap, recoveries, shares corrected, per-label values, for E7/E11 (unshuffled) or E13 (shuffled)."""
    res = []
    for p, g in rows.groupby("project"):
        g = g[g.seed.isin(seeds)]
        a = g.groupby("variant").auc.mean().rename(lambda v: v.replace("_shuf", "").replace("_lr", ""))
        if not {"oracle", "nowait", "oracle_young_H30", "oracle_old_H180"} <= set(a.index): continue
        gap = a.oracle - a.nowait
        ry, ro = (a.oracle_young_H30 - a.nowait) / gap, (a.oracle_old_H180 - a.nowait) / gap
        d = load_any(p)
        if shuffled:
            sh = [flipped_shares(shuffle_xy(d, s)) for s in seeds]; sy, so = np.mean([x[0] for x in sh]), np.mean([x[1] for x in sh])
        else:
            sy, so = flipped_shares(d)
        res.append(dict(project=p, gap=gap, rec_young30=ry, rec_old180=ro, share_young30=sy, share_old180=so,
                        v_young=ry / max(sy, 1e-9), v_old=ro / max(so, 1e-9)))
    return pd.DataFrame(res).set_index("project")

bench = lambda p: "freshjit" if p.startswith("fj_") else ("apachejit" if p.startswith("aj_") else "cabral_test")
# ---------------- H10 / H5_rep on FreshJIT (E11, seeds 100-104)
e11 = df[df.experiment == "E11"]
if len(e11):
    D = decomposition(e11, False, [100, 101, 102, 103, 104]); D.round(4).to_csv(T / "cycle3_E11_decomposition.csv")
    w = stats.wilcoxon(D.v_young, D.v_old, alternative="greater")
    out["H10_freshjit"] = {"n": int(len(D)), "median_v_young": round(float(D.v_young.median()), 4), "median_v_old": round(float(D.v_old.median()), 4),
                           "projects_v_young_gt_v_old": int((D.v_young > D.v_old).sum()), "wilcoxon_one_sided_p": float(w.pvalue),
                           "supported": bool(D.v_young.median() > D.v_old.median() and w.pvalue < 0.05)}
    out["H5_rep_freshjit"] = {"median_gap_auc": round(float(D.gap.median()), 4), "median_rec_young30": round(float(D.rec_young30.median()), 4),
                              "median_rec_old180": round(float(D.rec_old180.median()), 4), "median_share_young30": round(float(D.share_young30.median()), 4),
                              "median_share_old180": round(float(D.share_old180.median()), 4),
                              "supported": bool(D.rec_young30.median() >= .5 and D.rec_old180.median() <= .2)}
# ---------------- H11 over 26 projects, benchmark-stratified permutation
e7 = df[df.experiment.isin(["E7", "E11"])]
if e7.project.str.startswith("fj_").any():
    A = decomposition(e7, False, [100, 101, 102, 103, 104])
    prof = []
    for p in A.index:
        d = load_any(p); span = (d.t.max() - d.t.min()) / 86400; prof.append(dict(project=p, commits_per_30d=len(d) / span * 30, bench=bench(p)))
    A = A.join(pd.DataFrame(prof).set_index("project")); A.round(4).to_csv(T / "cycle3_all26_decomposition.csv")
    rho = stats.spearmanr(A.commits_per_30d, A.rec_young30)[0]; null = []
    for _ in range(10000):
        x = A.commits_per_30d.copy()
        for b, idx in A.groupby("bench").groups.items(): x.loc[idx] = rng.permutation(x.loc[idx].values)
        null.append(stats.spearmanr(x, A.rec_young30)[0])
    p_perm = float((np.sum(np.array(null) >= rho) + 1) / (len(null) + 1))
    out["H11_density_all26"] = {"n": int(len(A)), "spearman_rho": round(float(rho), 3), "stratified_perm_p_one_sided": round(p_perm, 4), "supported": bool(rho > 0 and p_perm < 0.05)}
    w = stats.wilcoxon(A.v_young, A.v_old, alternative="greater")
    out["per_label_value_all26_descriptive"] = {"median_v_young": round(float(A.v_young.median()), 4), "median_v_old": round(float(A.v_old.median()), 4),
                                                "projects_v_young_gt_v_old": int((A.v_young > A.v_old).sum()), "wilcoxon_one_sided_p": float(w.pvalue)}
# ---------------- H6_rep on FreshJIT (E12)
e12 = df[df.experiment == "E12"]
if len(e12):
    pp = e12.groupby(["variant", "project"]).gmean.mean().unstack(); pa = e12.groupby(["variant", "project"]).auc.mean().unstack()
    rows = []
    for b in [v for v in pp.index if v not in ("law_lagakos_model_gmax_lat", "oracle")]:
        d = (pp.loc["law_lagakos_model_gmax_lat"] - pp.loc[b]).dropna().values
        m, s = d.mean(), d.std(ddof=1) / np.sqrt(len(d)); h = stats.t.ppf(.975, len(d) - 1) * s
        rows.append(dict(baseline=b, mean_diff=round(float(m), 4), t_ci95=[round(float(m - h), 4), round(float(m + h), 4)],
                         wins=int((d > 0).sum()), n=int(len(d)), wilcoxon_p=float(stats.wilcoxon(d).pvalue),
                         equivalent_within_0_02=bool(m - h > -.02 and m + h < .02)))
    ps = [r["wilcoxon_p"] for r in rows]; o = np.argsort(ps); run = 0
    for r_, i in enumerate(o):
        run = max(run, (len(ps) - r_) * ps[i]); rows[i]["holm_p"] = float(min(1, run))
    out["H6_rep_freshjit"] = {"comparisons": rows, "means": {v: round(float(pp.loc[v].mean()), 4) for v in pp.index},
                              "auc_means": {v: round(float(pa.loc[v].mean()), 4) for v in pa.index}}
    pp.round(4).to_csv(T / "cycle3_E12_gmean_by_project.csv")
# ---------------- H12 / H12b mechanism (E13 shuffled vs unshuffled, seeds 100-102)
e13 = df[df.experiment == "E13"]
if len(e13) and len(e7):
    S = decomposition(e13, True, [100, 101, 102]); U = decomposition(e7, False, [100, 101, 102])
    J = U.join(S, lsuffix="_unshuf", rsuffix="_shuf", how="inner")
    J["adv_unshuf"] = J.v_young_unshuf - J.v_old_unshuf; J["adv_shuf"] = J.v_young_shuf - J.v_old_shuf
    J.round(4).to_csv(T / "cycle3_E13_mechanism.csv")
    w = stats.wilcoxon(J.adv_unshuf, J.adv_shuf, alternative="greater"); w2 = stats.wilcoxon(J.gap_unshuf, J.gap_shuf, alternative="greater")
    out["H12_mechanism"] = {"n": int(len(J)), "median_adv_unshuf": round(float(J.adv_unshuf.median()), 4), "median_adv_shuf": round(float(J.adv_shuf.median()), 4),
                            "wilcoxon_one_sided_p": float(w.pvalue),
                            "supported": bool(J.adv_shuf.median() <= 0.5 * J.adv_unshuf.median() and w.pvalue < 0.05),
                            "median_rec_young30_unshuf": round(float(J.rec_young30_unshuf.median()), 4), "median_rec_young30_shuf": round(float(J.rec_young30_shuf.median()), 4)}
    out["H12b_gap"] = {"median_gap_unshuf": round(float(J.gap_unshuf.median()), 4), "median_gap_shuf": round(float(J.gap_shuf.median()), 4),
                       "wilcoxon_one_sided_p": float(w2.pvalue), "supported": bool(w2.pvalue < 0.05)}
# ---------------- H13 second learner (E14, LR, seeds 100-102)
e14 = df[df.experiment == "E14"]
if len(e14):
    L = decomposition(e14, False, [100, 101, 102]); L.round(4).to_csv(T / "cycle3_E14_lr_decomposition.csv")
    keep = L[L.gap > 0.005]; w = stats.wilcoxon(keep.v_young, keep.v_old, alternative="greater")
    out["H13_lr"] = {"n_total": int(len(L)), "n_gap_gt_0.005": int(len(keep)), "median_gap": round(float(L.gap.median()), 4),
                     "projects_v_young_gt_v_old": int((keep.v_young > keep.v_old).sum()), "median_v_young": round(float(keep.v_young.median()), 4),
                     "median_v_old": round(float(keep.v_old.median()), 4), "wilcoxon_one_sided_p": float(w.pvalue),
                     "supported": bool((keep.v_young > keep.v_old).sum() >= 20 and w.pvalue < 0.05)}
json.dump(out, open(R / "cycle3_stats.json", "w"), indent=1); print(json.dumps(out, indent=1)[:4000])
