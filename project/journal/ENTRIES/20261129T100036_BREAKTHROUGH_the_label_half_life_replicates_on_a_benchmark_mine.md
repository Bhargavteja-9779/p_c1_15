# BREAKTHROUGH: The label half-life replicates on a benchmark mined after it was predicted

*Written 2026-11-29T10:00:36+00:00*

E23 complete (FreshJIT-2: sinatra, scrapy, redis-py, aiohttp, pytest, fastify, black, junit5; seeds 100-101; results/cycle5b_stats.json H22, H23; tables/cycle5b_E23_freshjit2_age_curve.csv). Pre-registered in plan_v11 after the half-life was found post hoc on 26 projects.
H22: value per corrected label falls with label age on every project (median Spearman -1, p = 0.0039). Medians: 0-7 days 14.0685, 7-30 days 8.3131, 30-90 days 3.7753, 90-180 days 2.1029, 180-365 days 0.7054, over a year 0.0241. Labels older than a year are 0.5681 of the wrong labels and recover 0.0136 of the gap.
H23: per-project half-lives 60.3, 139.8, 87.9, 70.3, 60.0, 67.2, 78.0, 48.6 days; median 68.8 days, inside the pre-registered 20-120 interval; median R2 0.907. Supported.
Evidence it is not luck: the half-life was predicted before these 8 repositories were mined and the exponential fit holds on each of them.
