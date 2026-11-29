---
title: "Cover Letter"
---

To: The Editor-in-Chief, *Journal of King Saud University – Computer and Information Sciences*

**Re: Submission of an original research article, "The half-life of a label: where verification latency costs online just-in-time defect prediction"**

Dear Editor,

We are pleased to submit the above manuscript for consideration as an original research article in the *Journal of King Saud University – Computer and Information Sciences*.

**The problem.** Online just-in-time defect prediction learns from labels that arrive late. A defect-inducing commit is recognised only when a later fix points back at it. Much work proposes ways to handle these provisional labels, but no study has measured which missing labels actually cost predictive performance.

**What we did.** We developed a measurement protocol and tested pre-registered hypotheses on 34 software projects from four benchmarks, two of which we mined after fixing the hypotheses, and on an advertising-conversion dataset. The protocol uses partial oracles by label age, count-matched oracles, a same-defect timing contrast and a delay-preserving shuffle of the data.

**Main findings.**

- The missing labels that matter are the newest ones.
- The value of a corrected label decays roughly exponentially, with a half-life of weeks for software defects and days for advertising conversions.
- Most of the cost depends on the temporal order of the data.
- We also report, as a negative result, that a delayed-feedback weighting method does not outperform a confidence-based baseline.

**Fit with the journal.** The work addresses learning from delayed labels in data streams, a problem shared by software analytics, fraud detection and online advertising. We believe it suits the journal's readership in machine learning and intelligent systems.

We confirm that this manuscript is original, has not been published elsewhere and is not under consideration by another journal. All authors have approved the manuscript and agree with its submission. The authors declare no competing interests, and the work received no specific funding. The FreshJIT dataset, study plans and all per-run results are provided as supplementary material, and the code is available on reasonable request.

Thank you for considering our manuscript.

Sincerely,

Ragavan K (corresponding author)
School of Computer Science and Engineering, Vellore Institute of Technology, Vellore-632014, Tamil Nadu, India
E-mail: ragavan.k@vit.ac.in

on behalf of P. N. Bhargav Teja
