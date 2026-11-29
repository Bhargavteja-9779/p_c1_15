# RESULT: Novelty after cycle 4: 17/25 (blind), my score 19

*Written 2026-11-29T01:31:45+00:00*

Blind reviewer: differentiation 3, mechanism 3, evidence 4, breadth 4, significance 3. Main objections: the recency effect may be partly structural (proximity), the drift-free residual is unexplained (Criteo is barely changed by the shuffle), and a single cumulative-retraining learner. My own hypothesis for the residual, written now before testing: a learning-curve artefact. Early in every stream training data are scarce, so each label matters more, and only young labels exist then (old labels need 180 days of history). Scoring only the later half of each stream should remove most of the residual in shuffled data but not the drift part in real order.
