"""Discriminating-power check on the development slice: endpoint, task-bootstrap SE, cohort size for the precision floor."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, os.path.join(PKG, "..", "..", "toolkit"))

import numpy as np  # noqa: E402
import delegability as dg  # noqa: E402
from prt import integrity  # noqa: E402

OUT = os.path.join(PKG, "results", "power-dev", "power.json")
HALF_WIDTH_FLOOR = 0.10


def main():
    frames = [dg.load(s) for s in ("personal", "expert")]
    dev, held = dg.split_tasks(frames[0]["task"])
    d = [df[df["task"].isin(dev)] for df in frames]
    ep = dg.endpoint(d)
    draws = dg.bootstrap_endpoint(d, n_boot=2000, seed=0)
    se = float(np.std(draws, ddof=1))
    # SE scales as 1/sqrt(tasks); smallest task count whose 95% half-width clears the floor, rounded up to 10.
    need = math.ceil((1.96 * se / HALF_WIDTH_FLOOR) ** 2 * len(dev))
    need10 = min(len(held), 10 * math.ceil(need / 10))
    decomp = {s: {c: dg.decompose(df, c) for c in ("t_machine_ability", "s_social_skills")}
              for s, df in zip(("personal", "expert"), d)}
    out = {"dev_tasks": len(dev), "endpoint": ep, "boot_se": se, "boot_ci95": [float(np.quantile(draws, 0.025)), float(np.quantile(draws, 0.975))],
           "half_width_floor": HALF_WIDTH_FLOOR, "tasks_needed": need, "cohort_tasks": need10, "held_out_tasks": len(held),
           "projected_half_width_at_cohort": 1.96 * se * math.sqrt(len(dev) / need10), "decompose_dev": decomp}
    with integrity.open_new(OUT) as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
