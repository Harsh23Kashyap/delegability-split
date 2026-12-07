import json
import os
import sys

import numpy as np
import pandas as pd
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, os.path.join(PKG, "scripts"))
sys.path.insert(0, os.path.join(PKG, "..", "..", "toolkit"))

import delegability as dg  # noqa: E402
import run_eval  # noqa: E402


def frame(rows):
    return pd.DataFrame(rows, columns=["task", "t_machine_ability", "s_social_skills", "delegability"])


def test_alpha_perfect_agreement_is_one():
    df = frame([("a", 1, 1, 1), ("a", 1, 1, 1), ("b", 1, 1, 3), ("b", 1, 1, 3), ("c", 1, 1, 2), ("c", 1, 1, 2)])
    for lvl in ("nominal", "ordinal", "interval"):
        assert dg.krippendorff_alpha(df, lvl) == pytest.approx(1.0)


def test_alpha_known_value():
    # o = [[0,2],[2,0]], n_c = [2,2], n = 4, D_o = 4, D_e = (2*2*2)/3 = 8/3, alpha = 1 - 4/(8/3) = -0.5
    df = frame([("a", 1, 1, 1), ("a", 1, 1, 2), ("b", 1, 1, 1), ("b", 1, 1, 2)])
    assert dg.krippendorff_alpha(df, "nominal") == pytest.approx(-0.5)


def test_label_reversed(tmp_path):
    cols = ["task", "label"] + dg.COMPONENTS["expert"]
    pd.DataFrame([["x", 4] + [3] * 11, ["x", 1] + [3] * 11], columns=cols).to_csv(tmp_path / dg.FILES["expert"], index=False)
    df = dg.load("expert", str(tmp_path))
    assert list(df["delegability"]) == [1, 4]


def test_split_is_deterministic_and_disjoint():
    tasks = [f"t{i}" for i in range(100)]
    dev, held = dg.split_tasks(tasks)
    assert len(dev) == 20 and len(held) == 80 and not set(dev) & set(held)
    assert dg.split_tasks(list(reversed(tasks))) == (dev, held)


def test_endpoint_separates_within_from_between():
    rng = np.random.default_rng(3)
    rows = []
    for t in range(40):
        ss = rng.integers(1, 6)
        for _ in range(5):
            ma = rng.integers(1, 6)
            rows.append((f"t{t}", ma, ss, ma))  # label follows machine ability within task; social skills is constant
    df = frame(rows)
    df.loc[0, "s_social_skills"] += 1  # avoid a zero-variance column
    ep = dg.endpoint([df, df])
    assert ep["t_machine_ability"] == pytest.approx(1.0)
    assert ep["D"] > 0.8


def test_bootstrap_matches_endpoint_scale():
    rng = np.random.default_rng(4)
    df = frame([(f"t{t}", rng.integers(1, 6), rng.integers(1, 6), rng.integers(1, 5)) for t in range(30) for _ in range(5)])
    draws = dg.bootstrap_endpoint([df, df], n_boot=200, seed=0)
    assert abs(np.median(draws) - dg.endpoint([df, df])["D"]) < 0.15


def test_runner_refuses_without_seal(tmp_path):
    with pytest.raises(SystemExit, match="no seal"):
        run_eval.run(pkg=str(tmp_path))


def test_runner_refuses_changed_seal(tmp_path):
    (tmp_path / "results").mkdir()
    (tmp_path / "f.txt").write_text("a")
    (tmp_path / "results" / "freeze.json").write_text(json.dumps({"files": {"f.txt": "0" * 64}}))
    with pytest.raises(SystemExit, match="seal mismatch"):
        run_eval.run(pkg=str(tmp_path))


def test_runner_refuses_overwrite(tmp_path):
    from prt import integrity
    (tmp_path / "f.txt").write_text("a")
    (tmp_path / "results").mkdir()
    integrity.seal(str(tmp_path), ["f.txt"])
    out = tmp_path / "out"
    out.mkdir()
    (out / "eval.json").write_text("{}")
    with pytest.raises(SystemExit, match="refusing to overwrite"):
        run_eval.run(pkg=str(tmp_path), out_dir=str(out))
