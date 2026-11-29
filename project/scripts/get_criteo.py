#!/usr/bin/env python3
"""Download the Criteo Attribution Modeling for Bidding dataset (Diemert et al., AdKDD 2017; CC BY-NC-SA 4.0) from
Hugging Face into data/criteo_raw/ and verify the sha256 recorded in literature/data_sha256.txt. Idempotent.
Then run scripts/prep_criteo.py to build the 8 campaign streams."""
import os, sys, hashlib, urllib.request
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
dst = os.path.join(ROOT, "data", "criteo_raw", "criteo_attribution_dataset.tsv.gz"); os.makedirs(os.path.dirname(dst), exist_ok=True)
SHA = "94ac7a465564349bc7ba008602211d5990a3c53cc133abc0aadef61ea2391a98"
if not os.path.exists(dst):
    urllib.request.urlretrieve("https://huggingface.co/datasets/criteo/criteo-attribution-dataset/resolve/main/criteo_attribution_dataset.tsv.gz", dst)
h = hashlib.sha256(open(dst, "rb").read()).hexdigest(); print("sha256", h)
if h != SHA: sys.exit("sha256 mismatch: the file differs from the one used in the study")
print("ok", dst)
