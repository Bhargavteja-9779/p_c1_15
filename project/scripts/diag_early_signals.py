#!/usr/bin/env python3
"""Cycle 8 DEV diagnostic (FreshJIT 8 projects only): are post-commit activity signals, observable at time T before any
fix is linked, informative about whether a young not-yet-discovered commit is defect-inducing?
Signals for commit i at T: n_retouch = later commits (t_i < t_j < T) touching any of i's files; n_fixtouch = those whose
message matches the fix pattern. Reports AUC of each signal (and of age-normalised rates) vs the final label among young
(< 30 d) not-yet-found commits, pooled over evaluation times in the second half. Writes results/diag/d3_early_signals.json."""
import sys, os, json, re, subprocess, numpy as np, pandas as pd, collections
from sklearn.metrics import roc_auc_score
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from src.state import ROOT
from src.data import FJ_PROJECTS, load_any
FIX_RE = re.compile(r"\b(fix(e[sd])?|bug|defect|patch|fault|crash|error|issue|resolve[sd]?)\b", re.I)
def files_by_commit(name):
    repo = ROOT / "data" / "freshjit_raw" / f"{name}.git"
    txt = subprocess.run(["git", "-C", str(repo), "log", "--no-merges", "--no-renames", "--name-only", "--format=%x00%H%x01%s", "HEAD"], capture_output=True, text=True, errors="replace").stdout
    out = {}
    for b in txt.split("\x00")[1:]:
        lines = b.split("\n"); h, s = lines[0].split("\x01", 1); out[h] = (set(l for l in lines[1:] if l.strip()), bool(FIX_RE.search(s)))
    return out
res = {}
for p in FJ_PROJECTS:
    d = load_any("fj_" + p); fb = files_by_commit(p); n = len(d)
    files = [fb.get(h, (set(), False))[0] for h in d.commit_id]; isfix = np.array([fb.get(h, (set(), False))[1] for h in d.commit_id])
    t, y, tf = d.t.values, d.y.values, d.t_found.values
    rows = []
    for s in range(n // 2, n, 250):
        T = t[s]; young = np.where(((T - t[:s]) / 86400 < 30) & (tf[:s] > T))[0]
        if len(young) < 5: continue
        later = collections.defaultdict(lambda: [0, 0])   # file -> touches; computed per young commit below
        lo = young.min()
        for i in young:
            fi = files[i]; nr = nf = 0
            for j in range(i + 1, s):
                if fi & files[j]:
                    nr += 1; nf += int(isfix[j])
            a = max((T - t[i]) / 86400, 0.5)
            rows.append((y[i], nr, nf, nr / a, nf / a))
    R = np.array(rows)
    if len(set(R[:, 0])) < 2: continue
    res[p] = {"n": int(len(R)), "base_rate": round(float(R[:, 0].mean()), 3),
              **{k: round(float(roc_auc_score(R[:, 0], R[:, c])), 3) for k, c in [("auc_retouch", 1), ("auc_fixtouch", 2), ("auc_retouch_rate", 3), ("auc_fixtouch_rate", 4)]}}
    print(p, res[p], flush=True)
os.makedirs(ROOT / "results" / "diag", exist_ok=True)
json.dump(res, open(ROOT / "results" / "diag" / "d3_early_signals.json", "w"), indent=1)
print("median", {k: round(float(np.median([v[k] for v in res.values()])), 3) for k in ["auc_retouch", "auc_fixtouch", "auc_retouch_rate", "auc_fixtouch_rate"]})
