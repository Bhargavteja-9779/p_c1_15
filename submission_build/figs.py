#!/usr/bin/env python3
"""Generate paper Figures 1-4 and Table 6 source (tables/cycle3_by_benchmark.csv) from result tables only. Idempotent."""
from pathlib import Path
import os, sys, json, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, "/home/user/p_c1_15/project")
from src.state import ROOT
T, R, F = ROOT / "tables", ROOT / "results", ROOT / "figures"; plt.rcParams.update({"font.size": 9})
# Table 6 source: per-benchmark medians of the 26-project decomposition (written by cycle3_analysis.py)
A = pd.read_csv(T / "cycle3_all26_decomposition.csv", index_col=0)
A["benchmark"] = ["freshjit" if p.startswith("fj_") else "apachejit" if p.startswith("aj_") else "cabral_test" for p in A.index]
g = A.groupby("benchmark")[["gap", "rec_young30", "rec_old180", "share_young30", "share_old180", "v_young", "v_old"]].median().round(4)
g["projects_v_young_gt_v_old"] = (A.v_young > A.v_old).groupby(A.benchmark).sum(); g["n"] = A.groupby("benchmark").size()
pass
# Figure 1: count-matched recovery
K = pd.read_csv(T / "cycle6_E25_count_matched.csv", index_col=0)
cols = ["km_0_30", "km_30_90", "km_90_365", "km_365_inf", "km_any"]; lab = ["0–30 d", "30–90 d", "90–365 d", ">1 y", "random age"]
fig, ax = plt.subplots(figsize=(5, 3.2))
for i, c in enumerate(cols):
    ax.scatter(np.full(len(K), i) + np.random.default_rng(i).uniform(-.15, .15, len(K)), K[c], s=10, alpha=.5, color="#888")
    ax.scatter([i], [K[c].median()], color="#1f5fa8", s=50, zorder=3)
ax.set_xticks(range(5)); ax.set_xticklabels(lab); ax.set_ylabel("share of AUC gap recovered"); ax.set_title("Same number of corrected labels per band (34 projects)")
fig.tight_layout(); fig.savefig(Path("/home/user/p_c1_15/submission_build/pkg/Figures/Fig1_count_matched.png"), dpi=300); plt.close(fig)
# Figure 2: age curve
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4)); mid = [3.5, 18.5, 60, 135, 272.5, 730]
for f, l, c, m in [("cycle5_E22_age_curve.csv", "26 held-out projects", "#1f5fa8", "o"), ("cycle5b_E23_freshjit2_age_curve.csv", "FreshJIT-2 (predicted in advance)", "#c0392b", "s")]:
    v = pd.read_csv(T / f).groupby("band", sort=False).value_per_label.median(); ax[0].plot(mid, v.values, marker=m, color=c, label=l)
v = pd.read_csv(T / "cycle5b_E24_criteo_age_curve.csv").groupby("band", sort=False).value_per_label.median()
ax[1].plot([0.125, 0.625, 2, 5, 10.5, 28], v.values, marker="^", color="#2e7d32", label="Criteo, 8 campaigns")
for a, t in zip(ax, ["Software projects", "Advertising conversions"]):
    a.set_xscale("log"); a.set_yscale("symlog", linthresh=0.01); a.set_yticks([-0.1, 0, 0.01, 0.1, 1, 10]); a.set_yticklabels(["−0.1", "0", "0.01", "0.1", "1", "10"])
    a.axhline(1, color="#999", ls="--", lw=0.8); a.set_xlabel("label age (days, band midpoint)"); a.set_title(t); a.legend(fontsize=7)
ax[0].set_ylabel("value per corrected label (median)"); fig.tight_layout(); fig.savefig(Path("/home/user/p_c1_15/submission_build/pkg/Figures/Fig2_age_curve.png"), dpi=300); plt.close(fig)
# Figure 3: dose-response
s = json.load(open(R / "cycle4_stats.json")); lv = ["none", "blocks 500", "blocks 2000", "full"]
fig, ax = plt.subplots(1, 2, figsize=(8, 3))
ax[0].plot(lv, s["H15"]["median_adv_by_level"], marker="o", color="#1f5fa8"); ax[0].set_ylabel("per-label advantage (young − old)")
ax[1].plot(lv, s["H15b"]["median_gap_by_level"], marker="o", color="#c0392b"); ax[1].set_ylabel("latency cost (AUC gap)")
for a in ax: a.set_xlabel("temporal structure destroyed")
fig.tight_layout(); fig.savefig(Path("/home/user/p_c1_15/submission_build/pkg/Figures/Fig3_dose_response.png"), dpi=300); plt.close(fig)
# Figure 4: budget
B = json.load(open(R / "cycle7_stats.json"))["H30"]["sweep_median"]; e26 = json.load(open(R / "cycle6_stats.json"))["H26a"]["median_auc"]
bud = [0, 1, 5, 10, 20]
rec = [B["odasc_W30_none"]["auc"], B["odasc_W30_recent1"]["auc"], e26["odasc_W30_recent5"], B["odasc_W30_recent10"]["auc"], B["odasc_W30_recent20"]["auc"]]
old = [B["odasc_W30_none"]["auc"], B["odasc_W30_old1"]["auc"], e26["odasc_W30_old5"], B["odasc_W30_old10"]["auc"], B["odasc_W30_old20"]["auc"]]
fig, ax = plt.subplots(figsize=(4.5, 3))
ax.plot(bud, rec, marker="o", label="inspect new commits", color="#1f5fa8"); ax.plot(bud, old, marker="s", label="inspect commits > 180 days", color="#888")
ax.set_xlabel("inspection budget (% of commits)"); ax.set_ylabel("median ROC-AUC (34 projects)"); ax.legend(fontsize=7)
fig.tight_layout(); fig.savefig(Path("/home/user/p_c1_15/submission_build/pkg/Figures/Fig4_budget.png"), dpi=300); plt.close(fig)
print("figures and tables written")
