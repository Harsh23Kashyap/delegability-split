# Protocol: do trust components act within tasks and task-property components between tasks?

## Status at registration
UNRUN; locally frozen on 2026-12-02 by `python3 -m prt seal` (results/freeze.json). Only the 20-task development slice was analysed before the seal (results/exposure-ledger.md).

## Question
In the Lubars and Tan (NeurIPS 2019) delegability surveys, does the correlation of machine ability with the delegation level survive among respondents rating the same task, while the correlation of social skills does not?

## Hypothesis
Machine ability is a statement about the respondent's own trust in AI, which varies among people rating the same task; social skills is a statement about the task, which people rating it should share. So the pooled within-task correlation of machine ability with the label exceeds the pooled within-task absolute correlation of social skills: D > 0.

## Data
- anon-cleaned-results-personal.csv (495 rows) and anon-cleaned-results-expert.csv (497 rows), https://github.com/delegability/data at d2a800a5, sha256 in FEASIBILITY.md.
- Delegation level = 5 minus the CSV label (paper coding, larger is more delegable).

## Evaluation cohort
- Tasks ordered by sha256("delegability-split-v1" + task text). Positions 1 to 20 are the development slice (used before the seal). Positions 21 to 70, 50 tasks, are the evaluation cohort: all their responses in both surveys (about 250 per survey). Positions 71 to 100 are not used.
- Size rule: the smallest multiple of 10 tasks whose projected 95% half-width for D is at most 0.10, from the development-slice bootstrap SE 0.074 at 20 tasks scaled by the square root of the task ratio (42 needed, 50 taken, projected half-width 0.092; results/power-dev/power.json).

## Methods
- Within-task deviations: for each survey and task, subtract the task mean from the component and from the label. Stack both surveys and take the Pearson r of the stacked deviations, for machine ability and for social skills.
- D = r_within(machine ability) minus |r_within(social skills)|.
- Code: src/delegability.py, runner scripts/run_eval.py, tests tests/test_delegability.py, environment/uv.lock.

## Control
- Within-task permutation null: shuffle the label among responses to the same task, 1000 times (seed 1), keeping every task mean, and recompute D. This is the strongest equally informed control: it has the same tasks, the same between-task structure and the same marginal distributions, and removes only the within-task link the hypothesis is about.
- Comparison component: social skills, the strongest negative component in the paper's Table 2 in both surveys, is the task-property contrast for machine ability.

## Primary endpoint
D on the evaluation cohort, with a 95% task-cluster bootstrap interval. Numerical target: lower bound of the interval above 0.10.

## Analysis plan
- Independent unit: the task (50). Responses are clustered within task; the bootstrap resamples tasks with replacement, the same draw for both surveys, 2000 resamples, seed 0, percentile interval.
- Minimum detectable effect and sample size: with SE about 0.074 at 20 tasks, 50 tasks give SE about 0.047; a true D of 0.20 or more puts the lower bound above 0.10 with about 0.5 probability at D = 0.19 and above 0.8 at D = 0.24 (normal approximation).
- Discordant-pair floor: not applicable (no paired binary outcome). In its place, each survey needs at least 40 of the 50 cohort tasks with 2 or more responses, which the data already meet (every task has 4 or 5).
- Equivalence margin for a tie: 0.10. Verdicts: supports (lower bound above 0.10); tie (interval inside -0.10 to 0.10); reversed (upper bound below -0.10); inconclusive (anything else). At a projected half-width of 0.092 a tie needs |D| under about 0.01, so a near-zero result is more likely to be inconclusive than a tie.
- Permutation p-value: (1 + number of null D at or above observed) / 1001, reported, not used for the verdict.
- Mechanism check: social skills should show the task-property signature, pooled between-task |r| (task means standardised per survey) above pooled within-task |r|. If D supports the hypothesis but this check fails, the result is reported as not explained by the stated mechanism.

## Secondary measures
- Table 2 correlations and Bonferroni p (m = 25) on the evaluation cohort, both surveys, compared with the paper's ordering.
- Krippendorff alpha on the label (nominal, ordinal, interval) on the evaluation cohort.
- Within-task r for machine ability and social skills in each survey separately.

## Costs
CPU only, under one minute expected (development slice runs took 27 s and 2.8 s). No API calls, no downloads beyond the pinned data.

## Rerun tolerance
A clean rerun from the sealed files must reproduce D, the interval bounds and the permutation p to 1e-9 (fixed seeds, deterministic code). Any larger difference is a failure of the rerun, not a new result.

## Failure handling
- Seal mismatch or an existing results/eval/eval.json: the runner stops and writes nothing. Fixes go in AMENDMENT-1.md and a new output directory.
- A crash keeps its log and receipt; no partial result is reported as a finding.
- If a task in the cohort has a zero-variance component the deviations still compute; if a whole stacked column has zero variance the endpoint is undefined and the verdict is inconclusive.

## Validation scope
- Covers: the 50-task evaluation cohort of the released Mechanical Turk data, US respondents, 2019 survey wording.
- Does not cover: other populations, other task lists, causal claims about why respondents differ, or the 30 unused tasks.
- The within-task variance mixes respondent disposition with respondent-specific reading of the task; the design cannot tell these apart, since each respondent rated one task.

## Unrun
- The evaluation itself: `cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python ./scripts/run_eval.py`
- Full 100-task Table 2 reproduction, not run because it would expose the evaluation cohort before the extension runs.
- Candidates 2 and 3 in IDEAS.md.
- Novelty search (quick depth).
