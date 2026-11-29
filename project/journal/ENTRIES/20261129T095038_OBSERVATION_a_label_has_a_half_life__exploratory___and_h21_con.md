# OBSERVATION: A label has a half-life (exploratory), and H21 confirms the age curve

*Written 2026-11-29T09:50:38+00:00*

H21 (E22, pre-registered) is supported: value per corrected label falls with age, median per-project Spearman -0.943, p = 9.7e-6. Medians over 26 projects: 0-7 days 10.5842, 7-30 days 4.9401, 30-90 days 1.6704, 90-180 days 0.4228, 180-365 days 0.1586, over a year 0.0168; labels older than a year are 0.4627 of the wrong labels and recover 0.0044 of the gap.
Exploratory, after seeing E22: the decline is close to exponential. A log-linear fit per project gives a median label half-life of 48.8 days (IQR 35.1-90.2), median R2 0.88 (results/label_halflife.json); fits are poor on sparse ApacheJIT projects. Because I found this after looking, I pre-registered tests on new data (plan_v11): a second mined benchmark (FreshJIT-2) and the Criteo streams, where I predict a much shorter half-life (< 7 days).
