#!/usr/bin/env python3
"""Exploratory (post hoc, after H21): fit log(value per corrected label) = a - b * age_midpoint over the five finite
age bands of E22 per project; label half-life = ln 2 / b (days). Writes tables/label_halflife.csv and
results/label_halflife.json."""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT, now_iso
A = pd.read_csv(ROOT / "tables" / "cycle5_E22_age_curve.csv")
MID = {"band_0_7": 3.5, "band_7_30": 18.5, "band_30_90": 60, "band_90_180": 135, "band_180_365": 272.5}
rows = []
for p, g in A.groupby("project"):
    g = g[g.band.isin(MID) & (g.value_per_label > 0)]
    if len(g) < 3: rows.append(dict(project=p, half_life_days=np.nan, r2=np.nan)); continue
    x = g.band.map(MID).values; y = np.log(g.value_per_label.values)
    b, a = np.polyfit(x, y, 1); r2 = 1 - np.sum((y - (a + b * x)) ** 2) / np.sum((y - y.mean()) ** 2)
    rows.append(dict(project=p, half_life_days=np.log(2) / -b if b < 0 else np.inf, r2=r2, n_bands=len(g)))
H = pd.DataFrame(rows).set_index("project"); H.round(3).to_csv(ROOT / "tables" / "label_halflife.csv")
bench = lambda p: "freshjit" if p.startswith("fj_") else ("apachejit" if p.startswith("aj_") else "cabral_test")
H["bench"] = [bench(p) for p in H.index]
out = {"generated": now_iso(), "status": "exploratory (post hoc)", "median_half_life_days": round(float(H.half_life_days.median()), 1),
       "iqr_half_life_days": [round(float(H.half_life_days.quantile(.25)), 1), round(float(H.half_life_days.quantile(.75)), 1)],
       "median_r2": round(float(H.r2.median()), 3), "by_benchmark_median": H.groupby("bench").half_life_days.median().round(1).to_dict(),
       "n_finite": int(np.isfinite(H.half_life_days).sum())}
json.dump(out, open(ROOT / "results" / "label_halflife.json", "w"), indent=1); print(json.dumps(out, indent=1)); print(H.round(2).to_string())
