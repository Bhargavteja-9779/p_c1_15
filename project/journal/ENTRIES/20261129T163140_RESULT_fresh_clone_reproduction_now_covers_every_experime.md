# RESULT: Fresh-clone reproduction now covers every experiment

*Written 2026-11-29T16:31:40+00:00*

Cloned the pushed branch into an empty directory, downloaded all three datasets with sha256 checks, rebuilt the Criteo streams, ran the tests and re-ran one stored job per experiment x variant: 195 jobs across D1 and E0-E28, including FreshJIT, FreshJIT-2, Criteo, shuffles, band and count-matched oracles and inspection. 0 mismatches (results/reproduce_check_fresh_clone_v2.json, logs/fresh_clone_test_v2.log). The run also exposed a bug (prep_criteo treated the committed meta.json as 'already built'), fixed in the main repository.
