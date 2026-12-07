# Findings

Paper: Lubars and Tan, "Ask not what AI can do, but what AI should do: Towards a framework of task delegability", NeurIPS 2019 (arXiv 1902.03245v2), using the authors' released survey data (github.com/delegability/data at commit d2a800a5).

## Primary result

Question: among people rating the same task, does machine ability still track how much they would delegate, while social skills does not?

On the 50-task evaluation cohort (247 personal and 249 expert responses), the pooled within-task correlation of machine ability with the delegation level is 0.509, and the pooled within-task correlation of social skills is -0.226. The primary endpoint, D = 0.509 minus |-0.226|, is 0.283. The 95% task bootstrap interval (2000 resamples over the 50 tasks) is 0.185 to 0.372, a half-width of 0.094. The lower bound clears the preregistered target of 0.10, so the sealed verdict is "supports". Label: actual local execution, separately implemented local validation, clean rerun.

## Control

Within-task permutation null: the delegation label was shuffled among responses to the same task 1000 times, which keeps every task mean and removes only the within-task link. None of the 1000 shuffled D values reached the observed 0.283, so the permutation p is 1/1001 = 0.001, the smallest value 1000 shuffles can give.

Mechanism check: for social skills, the between-task correlation (task means) is -0.456 against -0.226 within tasks, so it behaves more like a property of the task, as the hypothesis predicts. The check passes.

## What did not go as stated

- Social skills does not vanish within tasks. Its within-task correlation of -0.226 is about half its between-task value, not zero. The result is a difference in degree: machine ability survives within tasks much better than social skills does, but both carry some within-task signal.
- The baseline on the 20-task development slice passed 6 of 8 preset checks. Both failures were in the expert survey: social skills (-0.113) and creativity (-0.197) ranked lower than in the paper, and process came out at 0.215, over the 0.20 limit. The tolerance was not changed after the run.
- The protocol listed within-task r for each survey separately as a secondary measure. The runner pooled the two surveys and did not write the per-survey values, so they are not reported.

## Secondary measures on the cohort

- Table 2 correlations (response level, 50 tasks) against the paper's values on all 100 tasks. Personal: machine ability 0.549 (paper 0.520), value alignment 0.528 (0.481), social skills -0.277 (-0.303), creativity -0.215 (-0.223). Expert: machine ability 0.564 (0.593), value alignment 0.484 (0.522), social skills -0.336 (-0.294), creativity -0.256 (-0.290). The trust ordering holds in both surveys: machine ability and value alignment are the two largest positive values.
- Krippendorff alpha on the label, nominal / ordinal / interval: personal 0.029 / 0.110 / 0.107, expert 0.097 / 0.182 / 0.174. The paper reports 0.063 personal and 0.174 expert on all tasks and does not say which level. The expert interval value matches 0.174; no level matches the personal 0.063 on this cohort. This is a difference in task set and possibly in alpha level, not a test of the paper.

## Checks on the result

- An independent validator recomputed every reported value from the raw CSVs and passed 29 of 29 checks, matching D to 1e-9. It rejected 6 of 6 planted corruptions. Its own bootstrap (different seed) gave 0.182 to 0.377.
- A clean rerun in the same locked environment, in a new output directory, reproduced all 70 fields; the output file is byte-identical to the first run.

## Limits

- Each respondent rated one task, so within-task variation mixes a person's general trust in AI with that person's own reading of the task. The design cannot separate the two.
- The result covers the 50-task cohort of the released 2019 Mechanical Turk data with US respondents. It says nothing about other populations, other task lists, or the 30 unused tasks.
- The rerun used the same environment, and a cached bytecode file from the first run may have been read, so it shows determinism, not independence from the environment.
- The validator checks the permutation p only for lying on the 1/1001 grid; the clean rerun is what reproduces it.
- Novelty of the within-task split was not searched (quick depth).

## Unrun

- Full 100-task Table 2 reproduction (held back so the cohort stayed unseen before the seal).
- Within-task r per survey, the secondary measure the runner did not write.
- Candidates 2 and 3 in IDEAS.md.
- Novelty search.
