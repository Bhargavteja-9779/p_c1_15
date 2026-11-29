# HYPOTHESIS: H27, H28, H30: does measured drift predict where the cost of latency sits?

*Written 2026-11-29T11:22:16+00:00*

Written before computing anything (plan_v13). If the recency advantage is caused by drift, a direct measure of how fast old labelled data lose relevance (AUC of a model trained on recent vs old data with true labels, equal sizes) should predict, across 34 projects, how much more a young label is worth than an old one, both in the volume-normalised (H27) and count-matched (H28) form. H30: with a 20% inspection budget, inspecting new commits should beat inspecting old ones on effort-aware recall and add at least 0.02 G-mean over ODaSC alone.
