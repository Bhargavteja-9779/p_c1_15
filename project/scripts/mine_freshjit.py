#!/usr/bin/env python3
"""Mine one GitHub repository into a JIT-SDP dataset with defect-discovery times (FreshJIT, plan_v6).
Commit Guru-style labelling (as used to build the Cabral et al. data):
  * non-merge commits reachable from the default branch, ordered by author time;
  * fix commit = message matches FIX_RE;
  * SZZ: lines deleted/modified by a fix in source files are blamed (git blame -w) on the fix's parent; blank and
    comment-only lines are ignored; fixes touching > MAX_FIX_FILES source files are skipped (tangled changes);
  * a blamed commit is defect-inducing; discovery time = earliest author time of a fix commit blaming it.
14 Kamei metrics are computed at commit time from history up to (not including) that commit.
Usage: python scripts/mine_freshjit.py owner/repo [--workers 3]
Output: data/freshjit/<repo>.csv and data/freshjit/<repo>.meta.json. Idempotent (skips if output exists)."""
import os, re, sys, json, math, subprocess, argparse, collections, time
from multiprocessing import Pool
import numpy as np, pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "data", "freshjit"); RAW = os.path.join(ROOT, "data", "freshjit_raw")
FIX_RE = re.compile(r"\b(fix(e[sd])?|bug|defect|patch|fault|crash|error|issue|resolve[sd]?)\b", re.I)
SRC_EXT = {".py", ".java", ".js", ".ts", ".rb", ".c", ".h", ".cc", ".cpp", ".hpp", ".go", ".kt", ".scala", ".m",
           ".jsx", ".tsx", ".coffee", ".php", ".rs", ".swift", ".cs", ".pyx", ".erb"}
MAX_FIX_FILES = 50
COMMENT_RE = re.compile(r"^\s*(#|//|/\*|\*|\"\"\"|''')")
HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+\d+(?:,\d+)? @@")

def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, errors="replace").stdout

def is_src(path):
    return os.path.splitext(path)[1].lower() in SRC_EXT

def read_log(repo, rev="HEAD"):
    """Return list of commits (oldest first) with numstat."""
    fmt = "%x00%H%x01%an%x01%ae%x01%at%x01%s"
    txt = git(repo, "log", "--no-merges", "--no-renames", "--numstat", f"--format={fmt}", rev)
    commits = []
    for block in txt.split("\x00")[1:]:
        lines = block.split("\n")
        h, an, ae, at, subj = lines[0].split("\x01", 4)
        files = []
        for ln in lines[1:]:
            parts = ln.split("\t")
            if len(parts) == 3:
                a, d, p = parts
                files.append((p, int(a) if a.isdigit() else 0, int(d) if d.isdigit() else 0))
        commits.append(dict(h=h, author=(ae or an).lower(), t=int(at), msg=subj, files=files))
    commits.sort(key=lambda c: c["t"])  # author time; stable for ties (git log order reversed below)
    return commits

def metrics(commits):
    loc = collections.defaultdict(int); devs = collections.defaultdict(set); last = {}
    changes = collections.defaultdict(list); auth_times = collections.defaultdict(list)
    auth_sub = collections.defaultdict(lambda: collections.defaultdict(int))
    rows = []
    for i, c in enumerate(commits):
        fs = [f for f in c["files"]]
        paths = [f[0] for f in fs]
        subs = {p.split("/")[0] if "/" in p else "" for p in paths}
        dirs = {os.path.dirname(p) for p in paths}
        la = sum(f[1] for f in fs); ld = sum(f[2] for f in fs)
        tot = [f[1] + f[2] for f in fs]; s = sum(tot)
        ent = -sum((x / s) * math.log2(x / s) for x in tot if x > 0) if s > 0 else 0.0
        lt = sum(loc[p] for p in paths)
        ndev = len(set().union(*[devs[p] for p in paths])) if paths else 0
        ages = [(c["t"] - last[p]) / 86400 for p in paths if p in last]
        nuc = len(set().union(*[set(changes[p]) for p in paths])) if paths else 0
        at = auth_times[c["author"]]
        exp = len(at)
        rexp = float(np.sum(1.0 / (1.0 + (c["t"] - np.asarray(at)) / (365.25 * 86400)))) if at else 0.0
        sexp = sum(auth_sub[c["author"]][sb] for sb in subs)
        rows.append(dict(commit_id=c["h"], t=c["t"], fix=int(bool(FIX_RE.search(c["msg"]))), ns=len(subs), nd=len(dirs),
                         nf=len(paths), entrophy=ent, la=la, ld=ld, lt=lt, ndev=ndev, age=float(np.mean(ages)) if ages else 0.0,
                         nuc=nuc, exp=exp, rexp=rexp, sexp=sexp, author=c["author"]))
        for p, a, d in fs:
            loc[p] = max(0, loc[p] + a - d); devs[p].add(c["author"]); last[p] = c["t"]; changes[p].append(i)
        at.append(c["t"])
        for sb in subs: auth_sub[c["author"]][sb] += 1
    return pd.DataFrame(rows)

def szz_one(args):
    repo, h, paths = args
    out = set()
    diff = git(repo, "show", "-U0", "--no-renames", "--format=", h, "--", *paths)
    cur, ranges = None, collections.defaultdict(list)
    for ln in diff.split("\n"):
        if ln.startswith("--- "):
            cur = ln[6:] if ln.startswith("--- a/") else None
        elif ln.startswith("@@") and cur:
            m = HUNK_RE.match(ln)
            if m:
                start, cnt = int(m.group(1)), int(m.group(2) or "1")
                if cnt > 0: ranges[cur].append((start, cnt))
    for path, rs in ranges.items():
        args_l = []
        for s, n in rs: args_l += ["-L", f"{s},+{n}"]
        bl = git(repo, "blame", "-w", "--porcelain", *args_l, f"{h}^", "--", path)
        sha = None
        for ln in bl.split("\n"):
            if re.match(r"^[0-9a-f]{40} \d+ \d+", ln):
                sha = ln.split()[0]
            elif ln.startswith("\t") and sha:
                code = ln[1:]
                if code.strip() and not COMMENT_RE.match(code):
                    out.add(sha)
                sha = None
    return h, sorted(out)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("repo"); ap.add_argument("--workers", type=int, default=3); ap.add_argument("--rev", default="HEAD", help="commit to mine (use the HEAD recorded in *.meta.json to re-mine exactly)"); a = ap.parse_args()
    name = a.repo.split("/")[1]; os.makedirs(OUT, exist_ok=True); os.makedirs(RAW, exist_ok=True)
    out_csv = os.path.join(OUT, f"{name}.csv")
    if os.path.exists(out_csv):
        print("exists", out_csv); return
    t0 = time.time(); repo = os.path.join(RAW, name + ".git")
    if not os.path.exists(repo):
        r = subprocess.run(["git", "clone", "-q", "--bare", f"https://github.com/{a.repo}.git", repo], capture_output=True, text=True)
        if r.returncode: print("clone failed", r.stderr[-300:]); sys.exit(2)
    head = git(repo, "rev-parse", a.rev).strip()
    commits = read_log(repo, head)
    df = metrics(commits)
    fixes = [(repo, c["h"], [f[0] for f in c["files"] if is_src(f[0])]) for c in commits if FIX_RE.search(c["msg"])]
    fixes = [f for f in fixes if 0 < len(f[2]) <= MAX_FIX_FILES]
    with Pool(a.workers) as pool:
        res = pool.map(szz_one, fixes, chunksize=8)
    t_of = dict(zip(df.commit_id, df.t)); found = {}
    for fh, blamed in res:
        for b in blamed:
            if b in t_of and t_of[b] <= t_of[fh]:
                found[b] = min(found.get(b, np.inf), t_of[fh])
    df["y"] = df.commit_id.map(lambda h: int(h in found))
    df["t_found"] = df.commit_id.map(lambda h: float(found.get(h, np.inf)))
    df.drop(columns=["author"]).to_csv(out_csv, index=False)
    meta = dict(repo=a.repo, head=head, n_commits=len(df), n_fix=int(df.fix.sum()), n_fix_blamed=len(fixes),
                n_bug_inducing=int(df.y.sum()), years=round((df.t.max() - df.t.min()) / 86400 / 365.25, 2),
                fix_regex=FIX_RE.pattern, mined_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), max_fix_files=MAX_FIX_FILES, seconds=round(time.time() - t0, 1))
    json.dump(meta, open(os.path.join(OUT, f"{name}.meta.json"), "w"), indent=1); print(json.dumps(meta))

if __name__ == "__main__":
    main()
