"""Table 2 ordering check and label alpha on the development slice only (20 of 100 tasks)."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, os.path.join(PKG, "..", "..", "toolkit"))

import delegability as dg  # noqa: E402
from prt import integrity  # noqa: E402

OUT = os.path.join(PKG, "results", "baseline-dev", "baseline.json")


def main():
    frames = {s: dg.load(s) for s in dg.FILES}
    counts = {s: len(df) for s, df in frames.items()}
    dev, _ = dg.split_tasks(frames["personal"]["task"])
    assert set(dev) <= set(frames["expert"]["task"])
    out = {"full_row_counts": counts, "dev_tasks": len(dev), "surveys": {}}
    for s, df in frames.items():
        d = df[df["task"].isin(dev)]
        corr = dg.correlations(d, s)
        out["surveys"][s] = {
            "n": len(d),
            "r": {row.component: round(row.r, 4) for row in corr.itertuples()},
            "p_bonf": {row.component: float(f"{row.p_bonf:.3g}") for row in corr.itertuples()},
            "alpha": {lvl: round(dg.krippendorff_alpha(d, lvl), 4) for lvl in ("nominal", "ordinal", "interval")},
        }
    with integrity.open_new(OUT) as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
