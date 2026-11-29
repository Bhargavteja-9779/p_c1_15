"""Job registry: every queue job's `kind` is a function name in this module.
Signature: fn(params: dict, ctx: runner.Ctx) -> None (results via ctx.write_result)."""

def smoke(params, ctx):
    """Infrastructure self-test job."""
    import time
    for i in range(3):
        ctx.heartbeat(f"smoke {i}"); time.sleep(0.2)
    ctx.write_result({"kind": "smoke", "ok": True, "seed": params.get("seed", 0)})

def jit_run(params, ctx):
    """One prequential simulation: params = {experiment, project, method, seed, W, delay_est, prior,
    delay_scale, label_noise_log, variant}. quick=True -> first 3000 commits only."""
    import numpy as np, json
    from .data import load_any as load_project
    from .jit import simulate
    df = load_project(params["project"])
    if params.get("quick"):
        df = df.iloc[:3000]
    if params.get("shuffle_xy"):   # plan_v7 drift-destroying control
        from .data import shuffle_xy
        df = shuffle_xy(df, params["seed"])
    if params.get("block_shuffle"):   # plan_v9 graded drift control
        from .data import block_shuffle_xy
        df = block_shuffle_xy(df, params["seed"], int(params["block_shuffle"]))
    if params.get("reveal_min_delay") is not None:   # plan_v9 same-commit timing contrast
        from .data import reveal_long_dormant
        df = reveal_long_dormant(df, params["reveal_min_delay"], params["reveal_at_age"])
    if params.get("fast_frac"):   # plan_v9 fast feedback
        from .data import fast_feedback
        df = fast_feedback(df, params["seed"], params["fast_frac"])
    if params.get("update_frac"):   # plan_v9 Criteo: retrain every 2% of the stream, warm-up 5%
        params = dict(params, update_every=max(100, int(len(df) * params["update_frac"])), warmup=int(len(df) * params.get("warmup_frac", 0.05)))
    kw = {k: params[k] for k in ["W", "delay_est", "prior", "delay_scale", "label_noise_log", "odasc_delta", "thr_policy", "oracle_H", "insp_policy", "insp_budget", "learner", "update_every", "warmup", "eval_start_frac", "train_window", "oracle_lo", "oracle_hi"] if k in params}
    ctx.heartbeat(f"{params['project']} {params['method']}")
    out = simulate(df, params["method"], seed=params["seed"],
                   eval_end_gap_days=0 if params.get("quick") else params.get("eval_gap_days", 365), **kw)
    row = {"experiment": params["experiment"], "project": params["project"], "method": params["method"],
           "variant": params.get("variant", params["method"]), "seed": params["seed"],
           "split": params.get("split"), "shuffle_xy": bool(params.get("shuffle_xy", False)), **{k: params[k] for k in ["block_shuffle", "reveal_min_delay", "reveal_at_age", "fast_frac"] if k in params}, **{k: v for k, v in kw.items()}, **out["metrics"]}
    if "diag" in out:
        d = out["diag"]
        for key in ("frac_false_clean", "mean_q_true_bug", "mean_q_clean"):
            vals = [x[key] for x in d if key in x and x[key] == x[key]]
            if vals: row[key + "_mean"] = float(np.mean(vals))
        (ctx.res_dir / "diag").mkdir(exist_ok=True)
        json.dump(d, open(ctx.res_dir / "diag" / f"{ctx.job['id']}.json", "w"))
    ctx.write_result(row)
