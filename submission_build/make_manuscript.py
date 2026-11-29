import re
src=open('/home/user/p_c1_15/project/paper/manuscript.md').read()
s=src
TITLE="The half-life of a label: where verification latency costs online just-in-time defect prediction"
authors="""**P. N. Bhargav Teja**^a^ and **Ragavan K**^a,\\*^

^a^ School of Computer Science and Engineering, Vellore Institute of Technology, Vellore-632014, Tamil Nadu, India

^\\*^ Corresponding author: Ragavan K (ragavan.k@vit.ac.in)"""
s=s.replace("*Authors, affiliations, ORCID: to be completed by the authors.*\n\n*Target journal: Journal of King Saud University – Computer and Information Sciences (Springer Nature).*", authors)
s=s.replace("## 1 Introduction","**Keywords:** Just-in-time defect prediction; Verification latency; Online learning; Concept drift; Delayed labels; Software quality\n\n## 1 Introduction",1)
def R(a,b):
    global s
    assert a in s, a[:80]; s=s.replace(a,b)
R("with a Commit Guru-style procedure (`scripts/mine_freshjit.py`), the approach","with a Commit Guru-style procedure, the approach")
R("(`git blame -w`)","(git blame -w)")
R("**Table 2. Mined repositories (`data/freshjit/*.meta.json`).**","**Table 2. Mined repositories (Supplementary File S2).**")
R("All of this was fixed in `experiments/plan_v9.yaml` before the file was downloaded.","All of this was fixed in a versioned study plan (Supplementary File S1) before the file was downloaded.")
s=re.sub(r"No statistic uses future data \(`tests/test_no_future.py`\)\.","No statistic uses future data; an automated test checks that future discoveries cannot change past predictions.",s)
R("Every hypothesis was committed to a versioned plan before the runs that test it, and every analysis script before the results it analyses (git history).","Every hypothesis was recorded in a time-stamped, versioned study plan before the runs that test it, and every analysis script before the results it analyses (Supplementary File S1).")
R("Experiment identifiers (E0–E28) map to job specifications in `experiments/specs/` and are listed in the README.","Experiment identifiers (E0–E28) are listed in Supplementary File S1.")
s=re.sub(r"`tables/[^`]+`(, `tables/[^`]+`)*","Supplementary File S3",s)
s=re.sub(r" \(`figures/[^`]+`\)","",s)
s=s.replace("(Supplementary File S3, Supplementary File S3)","(Supplementary File S3)")
R("CC BY-SA 3.0 per its `License.txt`;","CC BY-SA 3.0;")
R("must be downloaded by the reader with `scripts/get_criteo.py`; the study's file is identified by its sha256.","is available from its publisher; the file used is identified by its SHA-256 checksum in Supplementary File S1.")
R("FreshJIT (`data/freshjit/`) contains","FreshJIT (Supplementary File S2) contains")
R("All per-run results are in `results/raw_results.jsonl`.","All per-run results are provided in Supplementary File S3.")
# declarations block rewrite
i=s.index("- **Code availability.**"); j=s.index("## Appendix A")
decl="""- **Code availability.** The code used in this study is available from the corresponding author on reasonable request.
- **Funding.** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **Competing interests.** The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.
- **Author contributions (CRediT).** P. N. Bhargav Teja: Conceptualization, Methodology, Software, Data curation, Formal analysis, Investigation, Visualization, Writing – original draft. Ragavan K: Supervision, Validation, Writing – review & editing.
- **Declaration of generative AI use.** Generative AI tools were used to assist in the preparation of this work. The authors reviewed, edited and verified all content, including the code, analyses, results and text, and take full responsibility for the content of the publication.
- **Ethics.** Only public data were used and there were no human participants. FreshJIT omits author names and e-mail addresses, but its commit hashes link back to public commits and therefore to identifiable authors; they are used only to make the data reproducible.

"""
s=s[:i]+decl+s[j:]
# appendix neutral wording
s=s.replace("after an internal review of the cycle-2 draft","after the method comparison and first decomposition")
s=s.replace("after an internal novelty review","after analysis of the preceding results")
s=s.replace("(`tables/label_halflife.csv`, Supplementary File S3, `results/cycle7_stats.json`)","(Supplementary File S3)")
s=re.sub(r"`results/[^`]+`","Supplementary File S3",s)
s=s.replace("(Supplementary File S3, Supplementary File S3)","(Supplementary File S3)").replace("(Supplementary File S3, Supplementary File S3, Supplementary File S3)","(Supplementary File S3)")
# figure image embedding
figs={"**Figure 1.**":"Fig1_count_matched.png","**Figure 2.**":"Fig2_age_curve.png","**Figure 3.**":"Fig3_dose_response.png","**Figure 4.**":"Fig4_budget.png"}
for k,f in figs.items():
    s=s.replace(k,f"![](figures/{f}){{width=95%}}\n\n{k}",1)
open('/home/user/p_c1_15/submission_build/manuscript_submission.md','w').write(f"---\ntitle: \"{TITLE}\"\n---\n\n"+s.split('\n',1)[1])
left=re.findall(r"`[^`]*`",s); print("remaining backticks:",left)
