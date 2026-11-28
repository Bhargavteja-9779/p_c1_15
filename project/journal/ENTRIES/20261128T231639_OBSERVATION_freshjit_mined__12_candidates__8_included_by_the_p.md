# OBSERVATION: FreshJIT mined: 12 candidates, 8 included by the pre-registered rule

*Written 2026-11-28T23:16:39+00:00*

All 12 plan_v6 candidates cloned and mined (scripts/mine_freshjit.py; data/freshjit/*.csv, *.meta.json):
- celery/celery: 12598 commits, 2147 defect-inducing, 17.6 years, HEAD acb1428d2e
- expressjs/express: 5701 commits, 769 defect-inducing, 17.35 years, HEAD 43fca52d28
- pallets/flask: 3832 commits, 459 defect-inducing, 16.57 years, HEAD 49943b5a94
- google/gson: 2142 commits, 445 defect-inducing, 18.24 years, HEAD 2bc8b5ea5b
- jekyll/jekyll: 9870 commits, 913 defect-inducing, 17.98 years, HEAD 97c3bdc822
- mochajs/mocha: 3678 commits, 649 defect-inducing, 15.24 years, HEAD 04eb516fe7
- square/okhttp: 4667 commits, 836 defect-inducing, 15.51 years, HEAD a8497496e4
- redis/redis-py: 2819 commits, 597 defect-inducing, 17.06 years, HEAD 7ec0553cdb
- psf/requests: 4884 commits, 583 defect-inducing, 15.7 years, HEAD 3c7baaa05a
- scrapy/scrapy: 9663 commits, 1677 defect-inducing, 18.42 years, HEAD d2052b866c
- sinatra/sinatra: 3739 commits, 574 defect-inducing, 19.19 years, HEAD 2e3f791391
- tornadoweb/tornado: 4236 commits, 748 defect-inducing, 17.21 years, HEAD dbaa6c5bc9
Inclusion rule (first 8 in order with >= 2500 commits, >= 5 years, >= 300 defect-inducing): flask, requests, tornado, celery, okhttp, express, mocha, jekyll. Not used: sinatra, scrapy, redis-py (qualified but beyond the first 8), gson (2142 commits < 2500). I looked only at the mining summaries above, no model results. Sanity check on flask: 12% defect-inducing, median discovery delay 158 days, p90 1138 days.
