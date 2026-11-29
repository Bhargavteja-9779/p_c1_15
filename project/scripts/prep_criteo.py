#!/usr/bin/env python3
"""plan_v9 E18: build post-click conversion streams from the Criteo attribution dataset.
Clicked impressions only; label = conversion; discovery time = conversion_timestamp; the 8 campaigns with the most
conversions among clicked impressions (ties by campaign id). Features: cat1..cat9 as codes in order of first
appearance within the stream (no future information), cost, time_since_last_click. Leaky/post-outcome columns are
dropped. Writes data/criteo/<campaign>.csv and data/criteo/meta.json. Idempotent."""
import os, json, numpy as np, pandas as pd
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "data", "criteo"); os.makedirs(OUT, exist_ok=True)
import glob as _glob
if os.path.exists(os.path.join(OUT, "meta.json")) and len(_glob.glob(os.path.join(OUT, "*.csv"))) >= 8:
    print("exists"); raise SystemExit
cols = ["timestamp", "campaign", "conversion", "conversion_timestamp", "click", "cost", "time_since_last_click"] + [f"cat{i}" for i in range(1, 10)]
d = pd.read_csv(os.path.join(ROOT, "data", "criteo_raw", "criteo_attribution_dataset.tsv.gz"), sep="\t", usecols=cols)
n_all = len(d); d = d[d.click == 1].copy()
conv = d.groupby("campaign").conversion.sum().reset_index().sort_values(["conversion", "campaign"], ascending=[False, True])
top = conv.campaign.head(8).tolist(); meta = {"n_impressions": int(n_all), "n_clicked": int(len(d)), "campaigns": {}}
for c in top:
    s = d[d.campaign == c].sort_values("timestamp", kind="stable").reset_index(drop=True)
    o = pd.DataFrame({"t": s.timestamp.astype(float), "y": s.conversion.astype(int)})
    ct = s.conversion_timestamp.astype(float)
    o["t_found"] = np.where((o.y == 1) & (ct >= o.t), ct, np.where(o.y == 1, o.t, np.inf))
    for i in range(1, 10):
        o[f"f_cat{i}"] = pd.factorize(s[f"cat{i}"])[0]   # order of first appearance
    o["f_cost"] = s.cost.astype(float); o["f_tslc"] = s.time_since_last_click.clip(lower=0).astype(float)
    o.to_csv(os.path.join(OUT, f"{c}.csv"), index=False)
    dl = (o.t_found - o.t)[o.y == 1] / 86400
    meta["campaigns"][str(c)] = {"n": int(len(o)), "conversions": int(o.y.sum()), "days": round(float((o.t.max() - o.t.min()) / 86400), 2),
                                 "median_delay_days": round(float(dl.median()), 3), "share_found_within_1d": round(float((dl <= 1).mean()), 3)}
json.dump(meta, open(os.path.join(OUT, "meta.json"), "w"), indent=1); print(json.dumps(meta, indent=1))
