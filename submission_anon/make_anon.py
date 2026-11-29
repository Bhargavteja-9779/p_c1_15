import re
s=open('/home/user/p_c1_15/submission_build/manuscript_submission.md').read()
def R(a,b,cnt=1):
    global s
    assert a in s, a[:90]; s=s.replace(a,b,cnt)
# 1 author block
s=re.sub(r"\n\*\*P\. N\. Bhargav Teja\*\*.*?\(ragavan\.k@vit\.ac\.in\)\n","\n",s,flags=re.S)
# 2 abstract trim
R("Confirmatory: on the first mined benchmark,","On the first mined benchmark (confirmatory),")
R("inside pre-registered intervals. Exploratory: with the number of corrected labels held fixed, the gradient persisted on all four benchmarks.","inside pre-registered intervals. With the number of corrected labels held fixed, the gradient persisted on all four benchmarks (exploratory).")
R("tested this on 34 software projects from four benchmarks, two of them mined for this study after the hypotheses were fixed, and on advertising conversion data.","tested this on 34 software projects from four benchmarks, two mined after the hypotheses were fixed, and on advertising conversion data.")
a=s.split('## Abstract')[1].split('**Keywords')[0]; print('abstract words',len(a.split()))
# 3 contributions: no table/figure refs before their sections
s=s.replace(" (Tables 6 and 11)"," (Sections 5.1 and 7)").replace(" (exploratory on three of them; Table 7)"," (exploratory on three of them; Section 5.3)").replace(" (Table 8, Figure 2)"," (Section 5.4)").replace(" (Tables 9 and 10, Figure 3)"," (Section 6)").replace(" (Table 4)."," (Section 4).",1)
s=s.replace("We separate confirmatory evidence, where the hypothesis was fixed before the data were touched, from exploratory evidence (Table 3).","We separate confirmatory evidence, where the hypothesis was fixed before the data were touched, from exploratory evidence (Section 3.5).")
# 4 AI statement to Methods
R("## 4 What did not work","### 3.6 Use of generative AI tools\n\nGenerative AI tools were used to assist in the preparation of this work. The authors reviewed, edited and verified all content, including the code, analyses, results and text, and take full responsibility for the content of this article.\n\n## 4 What did not work")
# 5 declarations -> only data & code availability
i=s.index("## Declarations"); j=s.index("## Appendix A")
dec=s[i:j]
data=dec[dec.index("- **Data availability.**"):dec.index("- **Code availability.**")]
s=s[:i]+"## Data and code availability\n\n"+data.replace("- **Data availability.**\n","").strip()+"\n\nThe code used in this study is available from the corresponding author on reasonable request. FreshJIT omits author names and e-mail addresses; its commit hashes refer to public commits and are included only to make the data reproducible.\n\n"+s[j:]
# 6 captions
s=re.sub(r"\*\*Table (\w+)\. ([^*]+?)\.\*\*",lambda m:f"**Table {m.group(1)}** {m.group(2)}",s)
s=re.sub(r"\*\*Figure (\d)\.\*\* ([^\n]+?)\.?\n",lambda m:f"**Fig. {m.group(1)}** {m.group(2).rstrip('.')}\n",s)
s=re.sub(r"\bFigures? (\d)",lambda m:f"Fig. {m.group(1)}",s)
s=s.replace("## Appendix B: half-life estimators\n\n","## Appendix B: half-life estimators\n\n**Table A2** Label half-life by estimator\n\n")
s=s.replace("Share of training negatives that are truly defect-inducing, averaged over update times (model-free; Supplementary File S3):","**Table A3** Share of training negatives that are truly defect-inducing, averaged over update times (model-free; Supplementary File S3)")
s=s.replace("**Table A1** Plans and what data had been seen when each was written","**Table A1** Study plans and the data seen when each was written")
# 7 sort parenthetical citations
def sortcit(m):
    parts=[p.strip() for p in m.group(1).split(';')]
    if len(parts)<2 or not all(re.search(r"\b(19|20)\d\d[ab]?\b",p) for p in parts): return m.group(0)
    return "("+"; ".join(sorted(parts,key=lambda p:(re.sub(r'[^a-zA-Z ]','',p.split()[0]).lower(),p)))+")"
s=re.sub(r"\(([^()]*?;[^()]*?)\)",sortcit,s)
assert not any(k in s for k in ['Bhargav','Ragavan','Vellore','ragavan','VIT']), [k for k in ['Bhargav','Ragavan','Vellore','ragavan','VIT'] if k in s]
open('anon.md','w').write(s)
# first-mention order check
seen=[]
for m in re.finditer(r"(Table|Fig\.) (A?\d+)",s):
    k=m.group(1)+m.group(2)
    if k not in seen: seen.append(k)
print(seen)
