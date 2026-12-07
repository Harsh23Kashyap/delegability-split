# Claims

Every sentence and number that may appear on the site or in the email. Machine-readable copy: claims.json.

## C1
On 50 tasks (247 personal and 249 expert responses), the within-task correlation of machine ability with the delegation level is 0.509 and of social skills is -0.226.

- Label: actual local execution
- Evidence: results/eval/eval.json#/endpoint/t_machine_ability, results/eval/eval.json#/endpoint/s_social_skills, results/eval/eval.json#/rows, results/eval/eval.json#/cohort_tasks
- Display values: 50, 247, 249, 0.509, -0.226

## C2
The primary endpoint D is 0.283, with a 95% task bootstrap interval of 0.185 to 0.372 (2000 resamples), so the lower bound clears the preset 0.10 target and the verdict is supports.

- Label: actual local execution
- Evidence: results/eval/eval.json#/endpoint/D, results/eval/eval.json#/ci95, results/eval/eval.json#/verdict, PROTOCOL.md
- Display values: 0.283, 95%, 0.185, 0.372, 2000, 0.10

## C3
None of 1000 within-task label shuffles reached the observed D, giving a permutation p of 1/1001 = 0.001, the smallest possible.

- Label: actual local execution
- Evidence: results/eval/eval.json#/perm_p, PROTOCOL.md
- Display values: 1000, 1/1001, 0.001

## C4
For social skills the between-task correlation is -0.456 against -0.226 within tasks, so it behaves more like a task property.

- Label: actual local execution
- Evidence: results/eval/eval.json#/mechanism_check
- Display values: -0.456, -0.226

## C5
Social skills keeps a within-task correlation of -0.226, about half its between-task value, so the split is a difference in degree.

- Label: actual local execution
- Evidence: results/eval/eval.json#/mechanism_check
- Display values: -0.226

## C6
An independent validator passed 29 of 29 checks, matched D to 1e-9 and rejected 6 of 6 planted corruptions; its own bootstrap gave 0.182 to 0.377.

- Label: separately implemented local validation
- Evidence: results/eval-validation.json
- Display values: 29, 1e-9, 6, 0.182, 0.377

## C7
A clean rerun reproduced all 70 fields and wrote a byte-identical file.

- Label: clean rerun
- Evidence: results/rerun.json
- Display values: 70

## C8
On the cohort, machine ability correlates 0.549 (paper 0.520) personal and 0.564 (paper 0.593) expert; value alignment 0.528 (0.481) and 0.484 (0.522).

- Label: actual local execution
- Evidence: results/eval/eval.json#/table2, BASELINE_FIDELITY.md, SOURCES.md
- Display values: 0.549, 0.520, 0.564, 0.593, 0.528, 0.481, 0.484, 0.522

## C9
Social skills correlates -0.277 (paper -0.303) personal and -0.336 (paper -0.294) expert; creativity -0.215 (-0.223) and -0.256 (-0.290).

- Label: actual local execution
- Evidence: results/eval/eval.json#/table2, BASELINE_FIDELITY.md
- Display values: -0.277, -0.303, -0.336, -0.294, -0.215, -0.223, -0.256, -0.290

## C10
Krippendorff alpha nominal / ordinal / interval is 0.029 / 0.110 / 0.107 personal and 0.097 / 0.182 / 0.174 expert, against the paper's 0.063 and 0.174 on all tasks with the level not stated.

- Label: actual local execution
- Evidence: results/eval/eval.json#/alpha, BASELINE_FIDELITY.md
- Display values: 0.029, 0.110, 0.107, 0.097, 0.182, 0.174, 0.063

## C11
The 20-task development baseline passed 6 of 8 preset checks; both failures were in the expert survey.

- Label: actual local execution
- Evidence: BASELINE_FIDELITY.md, results/baseline-dev/baseline.json
- Display values: 20, 6, 8

## C12
The full 100-task Table 2 reproduction and the per-survey within-task correlations are unrun.

- Label: unrun
- Evidence: PROTOCOL.md, results/eval/eval.json
- Display values: 100

