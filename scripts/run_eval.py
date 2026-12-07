"""Sealed evaluation run: primary endpoint D on the evaluation cohort. Refuses to start if the seal does not match."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, os.path.join(PKG, "..", "..", "toolkit"))

import numpy as np  # noqa: E402
import delegability as dg  # noqa: E402
from prt import integrity  # noqa: E402

COHORT_TASKS = 50
MARGIN = 0.10


def run(pkg=PKG, out_dir=None, data_dir=dg.DATA_DIR, n_boot=2000, n_perm=1000):
    if not os.path.exists(os.path.join(pkg, "results", "freeze.json")):
        raise SystemExit("no seal: results/freeze.json is missing")
    changed = integrity.check_seal(pkg)
    if changed:
        raise SystemExit(f"seal mismatch: {changed}")
    out_dir = out_dir or os.path.join(pkg, "results", "eval")
    out_path = os.path.join(out_dir, "eval.json")
    if os.path.exists(out_path):
        raise SystemExit(f"refusing to overwrite {out_path}")
    frames = [dg.load(s, data_dir) for s in ("personal", "expert")]
    _, held = dg.split_tasks(frames[0]["task"])
    cohort = held[:COHORT_TASKS]
    ev = [df[df["task"].isin(cohort)] for df in frames]
    ep = dg.endpoint(ev)
    boot = dg.bootstrap_endpoint(ev, n_boot=n_boot, seed=0)
    perm = dg.permute_within_tasks(ev, n_perm=n_perm, seed=1)
    lo, hi = float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))
    if lo > MARGIN:
        verdict = "supports"
    elif lo > -MARGIN and hi < MARGIN:
        verdict = "tie"
    elif hi < -MARGIN:
        verdict = "reversed"
    else:
        verdict = "inconclusive"
    table2 = {s: {row.component: {"r": row.r, "p_bonf": row.p_bonf} for row in dg.correlations(df, s).itertuples()}
              for s, df in zip(("personal", "expert"), ev)}
    out = {
        "cohort_tasks": len(cohort), "rows": [len(df) for df in ev], "endpoint": ep, "ci95": [lo, hi],
        "half_width": (hi - lo) / 2, "perm_p": float((1 + np.sum(perm >= ep["D"])) / (1 + len(perm))),
        "verdict": verdict, "mechanism_check": dg.mechanism_check(ev), "table2": table2,
        "alpha": {s: {lvl: dg.krippendorff_alpha(df, lvl) for lvl in ("nominal", "ordinal", "interval")}
                  for s, df in zip(("personal", "expert"), ev)},
    }
    with integrity.open_new(out_path) as f:
        json.dump(out, f, indent=1)
    return out


if __name__ == "__main__":
    print(json.dumps(run(), indent=1))
