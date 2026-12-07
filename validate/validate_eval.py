"""Independent validator for results/eval/eval.json.

Recomputes the primary endpoint and every reported count from the raw CSVs, following
PROTOCOL.md and the paper's coding (delegation level = 5 minus the CSV label). Imports no
package code. Writes results/eval-validation.json.
"""
import copy
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(PKG, "private", "src", "delegability-data")
SURVEYS = ("personal", "expert")
CSV_SHA = {  # FEASIBILITY.md
    "personal": "890c01a5fa64b7ff6b3eeb344d2a93c52f39d3aceafb6d7bc925074cc411472b",
    "expert": "58d63c1225a6bfb5820494cbbe303b6162ea99103eafc8a326558ad7179ba6d2",
}
TOL = 1e-9
META = {"task", "gender", "gender-input", "age", "tech-level", "edu-level", "label"}


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load():
    out = {}
    for s in SURVEYS:
        df = pd.read_csv(os.path.join(DATA, f"anon-cleaned-results-{s}.csv"))
        df["level"] = 5 - df["label"]
        out[s] = df
    return out


def cohort_of(frames):
    tasks = sorted(set(frames["personal"]["task"]),
                   key=lambda t: hashlib.sha256(("delegability-split-v1" + t).encode()).hexdigest())
    return tasks[:20], tasks[20:70]


def within_r(frames, comp):
    xs, ys = [], []
    for df in frames.values():
        g = df.groupby("task")
        xs.append(df[comp] - g[comp].transform("mean"))
        ys.append(df["level"] - g["level"].transform("mean"))
    return float(np.corrcoef(np.concatenate(xs), np.concatenate(ys))[0, 1])


def endpoint(frames):
    t, s = within_r(frames, "t_machine_ability"), within_r(frames, "s_social_skills")
    return t, s, t - abs(s)


def between_r(frames, comp):
    xs, ys = [], []
    for df in frames.values():
        m = df.groupby("task")[[comp, "level"]].mean()
        z = (m - m.mean()) / m.std(ddof=0)
        xs.append(z[comp].to_numpy())
        ys.append(z["level"].to_numpy())
    return float(np.corrcoef(np.concatenate(xs), np.concatenate(ys))[0, 1])


def kalpha(df, level):
    """Krippendorff alpha from the coincidence matrix; units are tasks, levels 1 to 4 (bin 0 stays empty)."""
    vals = np.arange(5)
    o = np.zeros((5, 5))
    for _, g in df.groupby("task"):
        v = g["level"].to_numpy()
        m = len(v)
        if m < 2:
            continue
        c = np.bincount(v, minlength=5).astype(float)
        o += (np.outer(c, c) - np.diag(c)) / (m - 1)
    n_c = o.sum(axis=1)
    n = n_c.sum()
    d = np.zeros((5, 5))
    for i in vals:
        for j in vals:
            if level == "nominal":
                d[i, j] = float(i != j)
            elif level == "interval":
                d[i, j] = float((i - j) ** 2)
            else:
                lo, hi = min(i, j), max(i, j)
                d[i, j] = (n_c[lo:hi + 1].sum() - (n_c[lo] + n_c[hi]) / 2) ** 2
    e = np.outer(n_c, n_c) / (n - 1)
    return float(1 - (o * d).sum() / (e * d).sum())


def boot_ci(frames, n=2000, seed=12345):
    """Independent task-cluster bootstrap (different seed and draw order from the producer)."""
    rng = np.random.default_rng(seed)
    tasks = sorted(set(frames["personal"]["task"]))
    pre = {s: {t: g for t, g in df.groupby("task")} for s, df in frames.items()}
    ds = []
    for _ in range(n):
        pick = rng.choice(len(tasks), len(tasks), replace=True)
        fr = {}
        for s in SURVEYS:
            parts = []
            for k, i in enumerate(pick):
                g = pre[s][tasks[i]].copy()
                g["task"] = f"b{k}"
                parts.append(g)
            fr[s] = pd.concat(parts, ignore_index=True)
        ds.append(endpoint(fr)[2])
    return float(np.quantile(ds, 0.025)), float(np.quantile(ds, 0.975))


def recompute(frames_all):
    dev, coh = cohort_of(frames_all)
    ev = {s: df[df["task"].isin(coh)].copy() for s, df in frames_all.items()}
    t, s_, d = endpoint(ev)
    table2 = {}
    for s, df in ev.items():
        comps = [c for c in df.columns if c not in META | {"level"}]
        m = 25
        table2[s] = {}
        for c in comps:
            r, p = stats.pearsonr(df[c], df["level"])
            table2[s][c] = {"r": float(r), "p_bonf": float(min(1.0, p * m))}
    return {
        "dev": dev, "cohort": coh, "ev": ev,
        "cohort_tasks": len(coh), "rows": [len(ev[s]) for s in SURVEYS],
        "endpoint": {"t_machine_ability": t, "s_social_skills": s_, "D": d},
        "between": between_r(ev, "s_social_skills"), "table2": table2,
        "alpha": {s: {lv: kalpha(ev[s], lv) for lv in ("nominal", "ordinal", "interval")} for s in SURVEYS},
    }


def check(rep, rc, boot=None):
    out = []

    def add(name, ok, detail=""):
        out.append({"name": name, "ok": bool(ok), "detail": detail})

    def close(a, b, tol=TOL):
        return a is not None and b is not None and abs(a - b) <= tol

    add("cohort size 50 tasks", rep.get("cohort_tasks") == rc["cohort_tasks"] == 50,
        f"reported {rep.get('cohort_tasks')}, recomputed {rc['cohort_tasks']}")
    add("rows per survey", rep.get("rows") == rc["rows"], f"reported {rep.get('rows')}, recomputed {rc['rows']}")
    for k in ("t_machine_ability", "s_social_skills", "D"):
        a, b = rep.get("endpoint", {}).get(k), rc["endpoint"][k]
        add(f"endpoint {k}", close(a, b), f"reported {a}, recomputed {b}")
    e = rep.get("endpoint", {})
    add("identity D = t - |s|", close(e.get("D"), e.get("t_machine_ability", 0) - abs(e.get("s_social_skills", 0))))
    ci = rep.get("ci95", [None, None])
    add("ci ordered and contains D", ci[0] is not None and ci[0] < e.get("D", np.nan) < ci[1], str(ci))
    add("half_width = (hi - lo) / 2", close(rep.get("half_width"), (ci[1] - ci[0]) / 2))
    lo = ci[0]
    v = "supports" if lo > 0.1 else "tie" if (lo > -0.1 and ci[1] < 0.1) else "reversed" if ci[1] < -0.1 else "inconclusive"
    add("verdict follows protocol rule", rep.get("verdict") == v, f"reported {rep.get('verdict')}, rule gives {v}")
    p = rep.get("perm_p")
    add("perm_p on the 1/1001 grid", p is not None and abs(p * 1001 - round(p * 1001)) < 1e-6 and 1 <= round(p * 1001) <= 1001, str(p))
    if boot is not None:
        add("ci bounds within 0.02 of an independent bootstrap", close(ci[0], boot[0], 0.02) and close(ci[1], boot[1], 0.02),
            f"independent {boot}, seed 12345, 2000 resamples")
    mc = rep.get("mechanism_check", {})
    add("mechanism within = social within-task r", close(mc.get("within"), rc["endpoint"]["s_social_skills"]))
    add("mechanism between-task r", close(mc.get("between"), rc["between"]), f"reported {mc.get('between')}, recomputed {rc['between']}")
    add("mechanism passes flag", mc.get("passes") == (abs(rc["between"]) > abs(rc["endpoint"]["s_social_skills"])))
    t2 = rep.get("table2", {})
    for s in SURVEYS:
        add(f"table2 {s} component set", set(t2.get(s, {})) == set(rc["table2"][s]),
            f"{len(t2.get(s, {}))} reported, {len(rc['table2'][s])} recomputed")
        bad = [c for c in rc["table2"][s] if not (close(t2.get(s, {}).get(c, {}).get("r"), rc["table2"][s][c]["r"])
                                                   and close(t2.get(s, {}).get(c, {}).get("p_bonf"), rc["table2"][s][c]["p_bonf"], 1e-9 + 1e-6 * rc["table2"][s][c]["p_bonf"]))]
        add(f"table2 {s} r and Bonferroni p (m = 25)", not bad, f"mismatched: {bad}")
        for lv in ("nominal", "ordinal", "interval"):
            a, b = rep.get("alpha", {}).get(s, {}).get(lv), rc["alpha"][s][lv]
            add(f"alpha {s} {lv}", close(a, b), f"reported {a}, recomputed {b}")
    add("dev slice and cohort disjoint", not set(rc["dev"]) & set(rc["cohort"]))
    add("cohort tasks present in both surveys", all(set(rc["cohort"]) <= set(rc["ev"][s]["task"]) for s in SURVEYS))
    add("each survey has >= 40 cohort tasks with >= 2 responses",
        all((rc["ev"][s].groupby("task").size() >= 2).sum() >= 40 for s in SURVEYS))
    return out


def main(eval_path=os.path.join(PKG, "results", "eval", "eval.json"),
         out_path=os.path.join(PKG, "results", "eval-validation.json")):
    frames = load()
    rep = json.load(open(eval_path))
    rc = recompute(frames)
    boot = boot_ci(rc["ev"])
    checks = [{"name": f"sha256 {s} csv matches FEASIBILITY.md",
               "ok": sha(os.path.join(DATA, f"anon-cleaned-results-{s}.csv")) == CSV_SHA[s], "detail": ""} for s in SURVEYS]
    checks += check(rep, rc, boot)

    def rejected(rep2, frames2=None):
        rc2 = recompute(frames2) if frames2 is not None else rc
        return not all(c["ok"] for c in check(rep2, rc2))

    corr = []
    r1 = copy.deepcopy(rep); r1["ci95"] = r1["ci95"][::-1]; r1["rows"] = r1["rows"][::-1]
    corr.append({"name": "reorder: swap ci95 bounds and survey row counts", "rejected": rejected(r1)})
    r2 = copy.deepcopy(rep); r2["endpoint"]["D"] += 1e-4
    corr.append({"name": "score change: D + 0.0001", "rejected": rejected(r2)})
    r3 = copy.deepcopy(rep); k = "s_social_skills"; r3["table2"]["expert"][k]["r"] += 1e-3
    corr.append({"name": "score change: one Table 2 r + 0.001", "rejected": rejected(r3)})
    f4 = {s: df.copy() for s, df in frames.items()}
    drop = rc["cohort"][0]
    f4 = {s: df[df["task"] != drop].copy() for s, df in f4.items()}
    corr.append({"name": "membership change: one cohort task removed from the data", "rejected": rejected(rep, f4)})
    f5 = {s: df.copy() for s, df in frames.items()}
    idx = f5["personal"].index[f5["personal"]["task"] == rc["cohort"][5]][0]
    f5["personal"].loc[idx, "label"] = 5 - f5["personal"].loc[idx, "label"]
    f5["personal"]["level"] = 5 - f5["personal"]["label"]
    corr.append({"name": "label flip: one cohort response label mirrored (label -> 5 - label, labels 1 to 4)", "rejected": rejected(rep, f5)})
    r6 = copy.deepcopy(rep); r6["verdict"] = "inconclusive"
    corr.append({"name": "verdict changed", "rejected": rejected(r6)})

    passed = all(c["ok"] for c in checks) and all(c["rejected"] for c in corr)
    rec = {
        "validator": "validate/validate_eval.py",
        "inputs": {os.path.relpath(eval_path, PKG): sha(eval_path),
                   **{f"private/src/delegability-data/anon-cleaned-results-{s}.csv": sha(os.path.join(DATA, f"anon-cleaned-results-{s}.csv")) for s in SURVEYS}},
        "passed": passed, "tolerance": "1e-9 absolute for recomputed values; 0.02 for the independent bootstrap bounds",
        "checks": checks, "corruption_tests": corr,
        "recomputed": {"primary_endpoint": rc["endpoint"]["D"], "endpoint": rc["endpoint"], "rows": rc["rows"],
                       "cohort_tasks": rc["cohort_tasks"], "independent_bootstrap_ci95": list(boot),
                       "mechanism_between": rc["between"], "alpha": rc["alpha"]},
    }
    if out_path:
        if os.path.exists(out_path):
            raise SystemExit(f"refusing to overwrite {out_path}")
        with open(out_path, "w") as f:
            json.dump(rec, f, indent=1)
    return rec


if __name__ == "__main__":
    args = sys.argv[1:]
    rec = main(*args) if args else main()
    print(json.dumps({"passed": rec["passed"], "failed": [c for c in rec["checks"] if not c["ok"]],
                      "corruption": rec["corruption_tests"], "D": rec["recomputed"]["primary_endpoint"]}, indent=1))
