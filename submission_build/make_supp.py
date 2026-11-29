import os, re, json, glob, shutil, pandas as pd
P='/home/user/p_c1_15/project'; B='/home/user/p_c1_15/submission_build/pkg/Supplementary_Material'
shutil.rmtree(B, ignore_errors=True)
S1=f'{B}/S1_Study_plans_and_hypotheses'; S2=f'{B}/S2_FreshJIT_dataset'; S3=f'{B}/S3_Results'
for d in (S1,S2,S3): os.makedirs(d)
# S1 plans: commentary lines removed, content verbatim
for f in sorted(glob.glob(f'{P}/experiments/plan_v*.yaml'), key=lambda x:int(re.findall(r'v(\d+)',x)[0])):
    lines=[l for l in open(f).read().split('\n') if not l.lstrip().startswith('#')]
    open(f'{S1}/{os.path.basename(f)}','w').write('\n'.join(lines).strip()+'\n')
exps=[("E0","Development tuning of all label policies (4 development projects, seeds 0-2)"),("E1","Frozen comparison on the 10 Cabral test projects"),("E2","Ablation of LAW components"),("E3","Discovery delays doubled"),("E7","Age decomposition (young/old partial oracles), Cabral test and ApacheJIT"),("E8","Frozen comparison replicated on ApacheJIT"),("E9","Inspection policies on development projects"),("E10","Latency-corrected threshold vs fixed threshold, ApacheJIT"),("E11","Age decomposition on FreshJIT"),("E12","Frozen comparison on FreshJIT"),("E13","Delay-preserving shuffle (full)"),("E14","Age decomposition with logistic regression"),("E15","Same-defect timing contrast"),("E16","Graded (block) shuffle"),("E17","Simulated fast feedback"),("E18","Criteo decomposition and shuffle"),("E19","Second-half scoring"),("E20","Timing contrast on shuffled data"),("E21","Sliding-window learner"),("E22","Six-band age curve, 26 projects"),("E23","Six-band age curve, FreshJIT-2"),("E24","Six-band age curve, Criteo"),("E25","Count-matched band oracles"),("E26","Equal-budget inspection (5%)"),("E27","Young/old oracles on FreshJIT-2"),("E28","Inspection budget sweep")]
pd.DataFrame(exps,columns=["experiment","description"]).to_csv(f'{S1}/experiments.csv',index=False)
# hypothesis register from manuscript Table 3
ms=open('/home/user/p_c1_15/submission_build/manuscript_submission.md').read()
t3=ms.split('**Table 3.')[1].split('\n\n')[1]
rows=[[c.strip() for c in l.strip('|').split('|')] for l in t3.strip().split('\n') if l.startswith('|') and not l.startswith('|---')]
pd.DataFrame(rows[1:],columns=rows[0]).to_csv(f'{S1}/hypothesis_register.csv',index=False)
sha=open(f'{P}/literature/data_sha256.txt').read()
open(f'{S1}/data_checksums.txt','w').write("SHA-256 checksums of the public data files used\n"
 "Cabral et al. 2019 artifact (Zenodo 2591761, spdisc-icse19-V1.02.zip): 209bbf3856deb1348ab9964b73aef8f7d5e3a5863b8cc30de4bdc885ef965017\n"
 "ApacheJIT (Zenodo 5907847, apachejit_dataset_replication.zip): 533e7c6fc4f7cb6f34b35539a972d00baa63a125e88ddb5743283dd277edcd5c\n"
 "Criteo attribution dataset (criteo_attribution_dataset.tsv.gz): 94ac7a465564349bc7ba008602211d5990a3c53cc133abc0aadef61ea2391a98\n")
# S2 FreshJIT
for f in glob.glob(f'{P}/data/freshjit/*'): shutil.copy(f, S2)
# S3 results
df=pd.read_json(f'{P}/results/raw_results.jsonl',lines=True).drop_duplicates('job_id',keep='last')
df=df.drop(columns=[c for c in ['written','cycle','seconds','job_id'] if c in df.columns])
df.to_csv(f'{S3}/per_run_results.csv',index=False)
tab={"Table6_decomposition_by_benchmark.csv":"cycle3_by_benchmark.csv","Table6_decomposition_all_projects.csv":"cycle3_all26_decomposition.csv",
 "Table7_count_matched_oracles.csv":"cycle6_E25_count_matched.csv","Table8_age_curve_26_projects.csv":"cycle5_E22_age_curve.csv",
 "Table8_age_curve_FreshJIT2.csv":"cycle5b_E23_freshjit2_age_curve.csv","Table8_age_curve_Criteo.csv":"cycle5b_E24_criteo_age_curve.csv",
 "Table9_delay_preserving_shuffle.csv":"cycle3_E13_mechanism.csv","Table10_graded_shuffle.csv":"cycle4_E16_graded_drift.csv",
 "Table11_Criteo.csv":"cycle4_E18_criteo.csv","Sec5_2_timing_contrast.csv":"cycle4_E15_timing.csv","Sec6_timing_on_shuffled_data.csv":"cycle5_E20_timing_x_drift.csv",
 "Sec6_second_half_scoring.csv":"cycle5_E19_late_window.csv","Sec6_drift_measures.csv":"drift_measures.csv","Sec7_logistic_regression.csv":"cycle3_E14_lr_decomposition.csv",
 "Sec7_sliding_window.csv":"cycle5_E21_forgetting.csv","Sec8_inspection_5pct.csv":"cycle6_E26_inspection.csv","Sec8_budget_sweep.csv":"cycle7_E28_budget_sweep.csv",
 "Sec8_fast_feedback.csv":"cycle4_E17_fast_feedback.csv","AppB_half_life_loglinear.csv":"label_halflife.csv","AppB_half_life_nls.csv":"cycle6_S1_half_life_nls.csv",
 "AppC_waiting_time_label_noise.csv":"rq1_waiting_time_tradeoff.csv","Table6_label_share_corrected.csv":"E7_flipped_labels.csv","Table5_threshold_ApacheJIT_by_project.csv":"E10_E8_gmean_by_project_apachejit.csv",
 "Table4_LAW_vs_baselines_Cabral_by_project.csv":"E1_gmean_by_project.csv","Table4_LAW_vs_baselines_ApacheJIT_by_project.csv":"E8_gmean_by_project.csv","Table4_LAW_vs_baselines_FreshJIT_by_project.csv":"cycle3_E12_gmean_by_project.csv"}
os.makedirs(f'{S3}/tables')
for new,old in tab.items(): shutil.copy(f'{P}/tables/{old}', f'{S3}/tables/{new}')
js={"statistics_method_comparison.json":"statistics.json","statistics_decomposition_FreshJIT_mechanism_second_learner.json":"cycle3_stats.json",
 "statistics_timing_graded_shuffle_fast_feedback_Criteo.json":"cycle4_stats.json","statistics_late_window_forgetting_age_curve.json":"cycle5_stats.json",
 "statistics_FreshJIT2_Criteo_half_life.json":"cycle5b_stats.json","statistics_count_matched_inspection.json":"cycle6_stats.json",
 "statistics_drift_measure_budget_pooled_half_life.json":"cycle7_stats.json","statistics_equivalence_and_label_counts.json":"round1_analyses.json","half_life_loglinear_summary.json":"label_halflife.json"}
os.makedirs(f'{S3}/statistics')
for new,old in js.items(): shutil.copy(f'{P}/results/{old}', f'{S3}/statistics/{new}')
print('ok', len(os.listdir(S2)), len(os.listdir(f'{S3}/tables')))
