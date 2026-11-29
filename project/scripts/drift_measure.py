#!/usr/bin/env python3
"""plan_v13 drift measures per stream (computed with TRUE final labels; independent of the latency simulation).
D: mean over second-half updates of AUC(model trained on 'recent' aged data) - AUC(model trained on 'old' aged data),
equal training sizes (min of pools, cap 2000), scored on the next update batch. C: domain-classifier AUC separating the
newest window from old data (5-fold CV). Writes tables/drift_measures.csv."""
import sys, os, numpy as np, pandas as pd, lightgbm as lgb
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_score
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT
from src.data import load_any, FJ_PROJECTS, FJ2_PROJECTS
from src.jit import FEATS
from scripts.enqueue import TEST
P = TEST + ["aj_" + p for p in "activemq cassandra flink groovy hbase hive ignite kafka".split()] + ["fj_" + p for p in FJ_PROJECTS + FJ2_PROJECTS]
import json
CR = ["cr_" + c for c in json.load(open(ROOT / "data" / "criteo" / "meta.json"))["campaigns"]]
PRM = dict(n_estimators=100, learning_rate=0.05, num_leaves=15, min_child_samples=20, verbose=-1, n_jobs=1)
def measure(p):
    d = load_any(p); n = len(d); feats = FEATS if all(c in d.columns for c in FEATS) else [c for c in d.columns if c.startswith("f_")]
    X = np.log1p(np.clip(d[feats].to_numpy(float), 0, None)); y = d.y.to_numpy(int); t = d.t.to_numpy(float)
    cr = p.startswith("cr_"); rec, old, newest, oldc = ((1, 7), (14, 1e9), 1, 14) if cr else ((30, 180), (365, 1e9), 30, 365)
    step = max(100, int(n * 0.02)) if cr else 100; rng = np.random.default_rng(0); Ds, Cs = [], []
    for s in range(n // 2, n - step, step):
        T = t[s]; age = (T - t[:s]) / 86400
        r = np.where((age >= rec[0]) & (age < rec[1]))[0]; o = np.where(age >= old[0])[0]
        m = min(len(r), len(o), 2000)
        if m < 200: continue
        r, o = rng.choice(r, m, replace=False), rng.choice(o, m, replace=False)
        te = np.arange(s, min(s + step, n))
        if len(set(y[r])) < 2 or len(set(y[o])) < 2 or len(set(y[te])) < 2: continue
        a = [roc_auc_score(y[te], lgb.LGBMClassifier(**PRM, random_state=0).fit(X[idx], y[idx]).predict_proba(X[te])[:, 1]) for idx in (r, o)]
        Ds.append(a[0] - a[1])
        if len(Cs) < 10:   # domain classifier on a subset of updates (cost)
            nw = np.where(age < newest)[0]; od = np.where(age >= oldc)[0]; k = min(len(nw), len(od), 2000)
            if k >= 100:
                idx = np.concatenate([rng.choice(nw, k, replace=False), rng.choice(od, k, replace=False)]); lab = np.r_[np.ones(k), np.zeros(k)]
                Cs.append(cross_val_score(lgb.LGBMClassifier(**PRM, random_state=0), X[idx], lab, cv=5, scoring="roc_auc").mean())
    return dict(project=p, D=np.mean(Ds) if Ds else np.nan, n_updates=len(Ds), C=np.mean(Cs) if Cs else np.nan)
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(3) as pool: rows = pool.map(measure, P + CR)
    out = pd.DataFrame(rows); out.round(4).to_csv(ROOT / "tables" / "drift_measures.csv", index=False); print(out.round(4).to_string())
