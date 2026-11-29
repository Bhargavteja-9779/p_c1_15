# RESULT: H24: the half-life is a property of the setting (2.57 days for ad conversions)

*Written 2026-11-29T10:28:38+00:00*

E24 complete (Criteo, 8 campaigns, six age bands, seeds 100-102; results/cycle5b_stats.json H24; tables/cycle5b_E24_criteo_age_curve.csv). Pre-registered in plan_v11.
The age curve is monotone on every campaign (median Spearman -1, p = 0.0039) and the label half-life is 2.57 days (per campaign 1.25-19.45; median R2 0.95), below the predicted 7 days. Supported. Labels older than 14 days recover nothing (median -0.0076). All plan_v11 hypotheses (H22, H23, H24) passed; Holm over H22 and H24: 0.0078.
Exploratory observation, not tested: the half-life seems to scale with the discovery-delay time scale (software median delays of months, half-lives of 7-10 weeks; ad conversions median delay of days, half-life of 2.6 days).
