"""Reimplementation of the Table 2 statistics in Lubars and Tan (NeurIPS 2019) plus the within/between task split."""
import hashlib
import os

import numpy as np
import pandas as pd
from scipy import stats

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "private", "src", "delegability-data")
FILES = {"personal": "anon-cleaned-results-personal.csv", "expert": "anon-cleaned-results-expert.csv"}
SPLIT_KEY = "delegability-split-v1"
DEV_TASKS = 20
N_TESTS = 25  # 14 personal plus 11 expert components, as in the paper

COMPONENTS = {
    "personal": ["m_important", "m_intrinsic", "m_learning", "s_social_skills", "s_creativity", "d_abilities",
                 "d_effort", "d_expertise", "r_uncertainty", "r_accountable", "r_impact", "t_machine_ability",
                 "t_values", "t_process"],
    "expert": ["s_social_skills", "s_creativity", "d_abilities", "d_effort", "d_expertise", "r_uncertainty",
               "r_accountable", "r_impact", "t_machine_ability", "t_values", "t_process"],
}


def load(survey, data_dir=DATA_DIR):
    df = pd.read_csv(os.path.join(data_dir, FILES[survey]))
    # The CSV codes 4 as Human only; the paper codes 1 as Human only, so larger means more delegable.
    df["delegability"] = 5 - df["label"]
    return df


def task_order(tasks):
    return sorted(set(tasks), key=lambda t: hashlib.sha256((SPLIT_KEY + t).encode()).hexdigest())


def split_tasks(tasks, n_dev=DEV_TASKS):
    order = task_order(tasks)
    return order[:n_dev], order[n_dev:]


def correlations(df, survey):
    rows = []
    for c in COMPONENTS[survey]:
        r, p = stats.pearsonr(df[c], df["delegability"])
        rows.append({"survey": survey, "component": c, "r": r, "p": p, "p_bonf": min(1.0, p * N_TESTS), "n": len(df)})
    return pd.DataFrame(rows)


def krippendorff_alpha(df, level="nominal", col="delegability"):
    """Alpha with tasks as units and responses as coders' values; levels nominal, ordinal or interval."""
    groups = [g[col].to_numpy() for _, g in df.groupby("task") if len(g) >= 2]
    values = np.sort(np.unique(np.concatenate(groups)))
    idx = {v: i for i, v in enumerate(values)}
    k = len(values)
    o = np.zeros((k, k))
    for g in groups:
        m = len(g)
        counts = np.bincount([idx[v] for v in g], minlength=k).astype(float)
        o += (np.outer(counts, counts) - np.diag(counts)) / (m - 1)
    n_c = o.sum(axis=1)
    n = n_c.sum()
    if level == "nominal":
        delta = 1.0 - np.eye(k)
    elif level == "interval":
        delta = (values[:, None] - values[None, :]) ** 2
    elif level == "ordinal":
        delta = np.zeros((k, k))
        for i in range(k):
            for j in range(k):
                lo, hi = min(i, j), max(i, j)
                delta[i, j] = (n_c[lo:hi + 1].sum() - (n_c[lo] + n_c[hi]) / 2) ** 2
    else:
        raise ValueError(level)
    d_o = (o * delta).sum()
    d_e = (np.outer(n_c, n_c) * delta).sum() / (n - 1)
    return 1.0 - d_o / d_e


def decompose(df, component):
    """Between-task r (task means) and within-task r (deviations from task means), response level for within."""
    g = df.groupby("task")
    mx, my = g[component].transform("mean"), g["delegability"].transform("mean")
    wx, wy = df[component] - mx, df["delegability"] - my
    within = float(np.corrcoef(wx, wy)[0, 1]) if wx.std() > 0 and wy.std() > 0 else float("nan")
    tm = g[[component, "delegability"]].mean()
    between = float(np.corrcoef(tm[component], tm["delegability"])[0, 1])
    return {"within": within, "between": between}


def endpoint(frames):
    """Primary endpoint: pooled within-task r of machine ability minus pooled within-task |r| of social skills.

    Pooling stacks within-task deviations from both surveys; each survey is centred per task separately.
    """
    out = {}
    for comp in ("t_machine_ability", "s_social_skills"):
        xs, ys = [], []
        for df in frames:
            g = df.groupby("task")
            xs.append(df[comp] - g[comp].transform("mean"))
            ys.append(df["delegability"] - g["delegability"].transform("mean"))
        out[comp] = float(np.corrcoef(pd.concat(xs), pd.concat(ys))[0, 1])
    out["D"] = out["t_machine_ability"] - abs(out["s_social_skills"])
    return out


def task_moments(frames, comp):
    """Per-task sums of squared and crossed within-task deviations, summed over surveys."""
    acc = {}
    for df in frames:
        g = df.groupby("task")
        wx = df[comp] - g[comp].transform("mean")
        wy = df["delegability"] - g["delegability"].transform("mean")
        m = pd.DataFrame({"task": df["task"], "xx": wx * wx, "yy": wy * wy, "xy": wx * wy}).groupby("task").sum()
        for t, row in m.iterrows():
            acc[t] = acc.get(t, np.zeros(3)) + row[["xx", "yy", "xy"]].to_numpy()
    return acc


def bootstrap_endpoint(frames, n_boot=2000, seed=0):
    """Resample tasks with replacement (the task is the independent unit), same draw for both surveys.

    Within-task deviations depend only on a task's own rows, so a resample is a weighted sum of per-task moments.
    """
    rng = np.random.default_rng(seed)
    tasks = sorted(set(frames[0]["task"]) & set(frames[1]["task"]))
    mom = {c: np.array([task_moments(frames, c)[t] for t in tasks]) for c in ("t_machine_ability", "s_social_skills")}
    draws = np.empty(n_boot)
    for b in range(n_boot):
        w = np.bincount(rng.integers(0, len(tasks), len(tasks)), minlength=len(tasks))
        r = {}
        for c, m in mom.items():
            xx, yy, xy = w @ m
            r[c] = xy / np.sqrt(xx * yy)
        draws[b] = r["t_machine_ability"] - abs(r["s_social_skills"])
    return draws


def permute_within_tasks(frames, n_perm=1000, seed=1):
    """Null for D: shuffle the label among responses to the same task, which keeps every task mean."""
    rng = np.random.default_rng(seed)
    draws = np.empty(n_perm)
    for b in range(n_perm):
        shuffled = []
        for df in frames:
            d = df.copy()
            d["delegability"] = d.groupby("task")["delegability"].transform(lambda s: rng.permutation(s.to_numpy()))
            shuffled.append(d)
        draws[b] = endpoint(shuffled)["D"]
    return draws


def mechanism_check(frames):
    """Task-property signature: pooled between-task |r| of social skills exceeds its pooled within-task |r|."""
    means = []
    for df in frames:
        tm = df.groupby("task")[["s_social_skills", "delegability"]].mean()
        tm = (tm - tm.mean()) / tm.std(ddof=0)
        means.append(tm)
    tm = pd.concat(means)
    between = float(np.corrcoef(tm["s_social_skills"], tm["delegability"])[0, 1])
    within = endpoint(frames)["s_social_skills"]
    return {"between": between, "within": within, "passes": abs(between) > abs(within)}
