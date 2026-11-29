# HYPOTHESIS: H14-H17: timing vs defect type, a dose-response for drift, fast feedback, and a dataset outside software

*Written 2026-11-29T00:08:10+00:00*

Written before running anything and before the Criteo file was inspected (plan_v9). H14: revealing the same long-dormant defects at commit time helps much more than revealing them at 180 days. H15: the recency advantage falls steadily as more drift is destroyed (blocks of 500, 2000 commits, full). H16: if a random quarter of all defects were found within a week, more than a quarter of the latency cost would disappear. H17: on 8 Criteo campaigns (post-click conversion), labels younger than a day are worth more per label than labels older than a week.
