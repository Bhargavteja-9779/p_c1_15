import sys, json, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
T="/home/user/p_c1_15/project/tables/"; R="/home/user/p_c1_15/project/results/"; O="/home/user/p_c1_15/submission_anon/figs/"
plt.rcParams.update({"font.family":"Liberation Sans","font.size":9,"axes.titlesize":9,"axes.labelsize":9,"legend.fontsize":8,"xtick.labelsize":8,"ytick.labelsize":8})
def save(fig,name):
    fig.savefig(O+name+".png",dpi=300); fig.savefig(O+name+".tif",dpi=300,pil_kwargs={"compression":"tiff_lzw"}); plt.close(fig)
K=pd.read_csv(T+"cycle6_E25_count_matched.csv",index_col=0)
cols=["km_0_30","km_30_90","km_90_365","km_365_inf","km_any"]; lab=["0–30 d","30–90 d","90–365 d",">1 y","Random age"]
fig,ax=plt.subplots(figsize=(5,3.2))
for i,c in enumerate(cols):
    ax.scatter(np.full(len(K),i)+np.random.default_rng(i).uniform(-.15,.15,len(K)),K[c],s=10,alpha=.5,color="#888")
    ax.scatter([i],[K[c].median()],color="#1f5fa8",s=50,zorder=3)
ax.set_xticks(range(5)); ax.set_xticklabels(lab); ax.set_ylabel("Share of AUC gap recovered"); ax.set_xlabel("Age band of the corrected labels")
fig.tight_layout(); save(fig,"Fig1")
fig,ax=plt.subplots(1,2,figsize=(9,3.4)); mid=[3.5,18.5,60,135,272.5,730]
for f,l,c,m in [("cycle5_E22_age_curve.csv","26 held-out projects","#1f5fa8","o"),("cycle5b_E23_freshjit2_age_curve.csv","FreshJIT-2","#c0392b","s")]:
    v=pd.read_csv(T+f).groupby("band",sort=False).value_per_label.median(); ax[0].plot(mid,v.values,marker=m,color=c,label=l)
v=pd.read_csv(T+"cycle5b_E24_criteo_age_curve.csv").groupby("band",sort=False).value_per_label.median()
ax[1].plot([0.125,0.625,2,5,10.5,28],v.values,marker="^",color="#2e7d32",label="Criteo, 8 campaigns")
for a,t in zip(ax,["(a)","(b)"]):
    a.set_xscale("log"); a.set_yscale("symlog",linthresh=0.01); a.set_yticks([-0.1,0,0.01,0.1,1,10]); a.set_yticklabels(["−0.1","0","0.01","0.1","1","10"])
    a.axhline(1,color="#999",ls="--",lw=0.8); a.set_xlabel("Label age (days, band midpoint)"); a.legend(loc="lower left"); a.text(0.02,0.95,t,transform=a.transAxes,fontweight="bold",va="top")
ax[0].set_ylabel("Value per corrected label (median)"); fig.tight_layout(); save(fig,"Fig2")
s=json.load(open(R+"cycle4_stats.json")); lv=["None","Blocks of 500","Blocks of 2000","Full"]
fig,ax=plt.subplots(1,2,figsize=(8,3))
ax[0].plot(lv,s["H15"]["median_adv_by_level"],marker="o",color="#1f5fa8"); ax[0].set_ylabel("Per-label advantage (young − old)")
ax[1].plot(lv,s["H15b"]["median_gap_by_level"],marker="o",color="#c0392b"); ax[1].set_ylabel("Latency cost (AUC gap)")
for a,t in zip(ax,["(a)","(b)"]): a.set_xlabel("Temporal order destroyed"); a.text(0.02,0.95,t,transform=a.transAxes,fontweight="bold",va="top")
fig.tight_layout(); save(fig,"Fig3")
B=json.load(open(R+"cycle7_stats.json"))["H30"]["sweep_median"]; e26=json.load(open(R+"cycle6_stats.json"))["H26a"]["median_auc"]
bud=[0,1,5,10,20]
rec=[B["odasc_W30_none"]["auc"],B["odasc_W30_recent1"]["auc"],e26["odasc_W30_recent5"],B["odasc_W30_recent10"]["auc"],B["odasc_W30_recent20"]["auc"]]
old=[B["odasc_W30_none"]["auc"],B["odasc_W30_old1"]["auc"],e26["odasc_W30_old5"],B["odasc_W30_old10"]["auc"],B["odasc_W30_old20"]["auc"]]
fig,ax=plt.subplots(figsize=(4.5,3))
ax.plot(bud,rec,marker="o",label="Inspect new commits",color="#1f5fa8"); ax.plot(bud,old,marker="s",label="Inspect commits older than 180 days",color="#888")
ax.set_xlabel("Inspection budget (% of commits)"); ax.set_ylabel("Median ROC-AUC (34 projects)"); ax.legend()
fig.tight_layout(); save(fig,"Fig4")
print("ok")
