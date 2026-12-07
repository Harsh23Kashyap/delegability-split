# Exposure ledger

Every look at outcome data before the seal. Task split: sha256("delegability-split-v1" + task text); first 20 tasks are the development slice, the next 50 the evaluation cohort, the last 30 unused.

| Date | Script | Tasks seen | Outcome statistics seen |
|---|---|---|---|
| 2026-12-02 | scripts/baseline_dev.py | development slice, 20 tasks | Table 2 correlations, Bonferroni p, alpha (three levels), both surveys |
| 2026-12-02 | scripts/power_dev.py | development slice, 20 tasks | primary endpoint D = 0.290, bootstrap SE 0.074, within and between r for machine ability and social skills |
| 2026-12-02 | scripts/baseline_dev.py | all 100 tasks | row counts only (495, 497), no outcome statistic |

Reading the paper exposed the full-data Table 2 and alpha values as published. No statistic was computed on the 50-task evaluation cohort or the 30 unused tasks.

After the seal (2026-12-02 run, recorded 2026-12-05):

| Date | Script | Tasks seen | Outcome statistics seen |
|---|---|---|---|
| 2026-12-05 | validate/validate_eval.py | evaluation cohort, 50 tasks | recomputed D, Table 2, alpha, mechanism check, independent bootstrap interval; written to results/eval-validation.json |
| 2026-12-05 | scripts/run_eval.py (clean rerun) | evaluation cohort, 50 tasks | same fields as results/eval/eval.json, written to results/rerun/eval.json |

The validator was written in the earlier session that ended before reporting; it had not been run (no validation record existed). No sealed run was repeated into results/eval/. The unused 30 tasks were not touched.

Stages 18 and 19 (2026-12-05): no script was run on the cohort or the unused 30 tasks. Unit tests (9 passed) ran; they use synthetic data and the seal check only.

- 2026-12-05, stages 17 and 20 (Auditor, verifier): no sealed run started or repeated; read outputs, claims and gate results only.
