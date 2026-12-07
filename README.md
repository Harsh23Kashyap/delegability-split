# Delegability split: does machine ability still matter within a task?

A reproduction and one preregistered extension of Lubars and Tan, "Ask not what AI can do, but what AI should do: Towards a framework of task delegability", NeurIPS 2019 (arXiv 1902.03245v2), using the authors' released survey data (https://github.com/delegability/data, commit d2a800a5).

## The question

The paper finds that people delegate more to AI when they rate machine ability and value alignment high, and less when a task needs social skills or creativity. Those correlations pool two kinds of variation: differences between tasks and differences between people rating the same task. This project asks whether machine ability still tracks the delegation level among people rating the same task, while social skills does not.

## Finding

On the 50-task evaluation cohort (247 personal and 249 expert responses), the pooled within-task correlation is 0.509 for machine ability and -0.226 for social skills. The primary endpoint D = 0.509 minus |-0.226| = 0.283, with a 95% task bootstrap interval of 0.185 to 0.372 (2000 resamples). The lower bound clears the 0.10 target set before the run, so the sealed verdict is "supports".

Control: shuffling the delegation label among responses to the same task 1000 times keeps every task mean and removes only the within-task link. None of the 1000 shuffles reached 0.283, so the permutation p is 1/1001 = 0.001, the smallest value 1000 shuffles allow.

Social skills does not vanish within tasks: -0.226 is about half its between-task value of -0.456. The result is a difference in degree.

## What was reproduced, extended and built

- Reproduced: the paper's Table 2 correlations and Krippendorff alpha on the cohort. The trust ordering holds in both surveys; across the 8 factor and survey pairs the cohort values sit within 0.047 of the paper's all-task values (FINDINGS.md lists each pair). The 20-task development baseline passed 6 of 8 preset checks; both failures were in the expert survey.
- Extended and measured: the within-task versus between-task split above, sealed before the cohort was seen (PROTOCOL.md, results/freeze.json).
- Checked: an independent validator passed 29 of 29 checks and rejected 6 of 6 planted corruptions; a clean rerun reproduced all 70 fields byte for byte.
- Site: one page with the finding, the control and a factor bench that compares Table 2 factors across the two surveys and exports the shown values with their provenance.

## Run it

Python (needs uv, https://docs.astral.sh/uv/):

```
cd environment && uv sync --frozen && cd ..
git clone https://github.com/delegability/data private/src/delegability-data
git -C private/src/delegability-data checkout d2a800a5d1cd87c7c849ddd91aba128dfc39d1c6
environment/.venv/bin/python -B -m pytest -q tests
environment/.venv/bin/python -B validate/validate_eval.py results/eval/eval.json "$(mktemp -d)/validation.json"
```

The sealed runner, scripts/run_eval.py, refuses to start unless results/freeze.json matches the sealed files. To rerun it into a new folder:

```
environment/.venv/bin/python -B -c "import sys; sys.path.insert(0, 'scripts'); import run_eval; run_eval.run(out_dir='results/rerun-2')"
cmp results/rerun-2/eval.json results/eval/eval.json
```

Site (needs Node and npm):

```
cd website
npm ci
npm run build
npm run check
npm run preview
```

`SITE_BASE` sets the base path at build time (default `./`). The preview binds 127.0.0.1.

## Evidence labels

Each claim in CLAIMS.md and claims.json carries one label. The primary result, the control and the mechanism check are `actual local execution`, checked by `separately implemented local validation` and a `clean rerun`. The site is `locally QA checked` (41 of 41 checks). The full 100-task Table 2 reproduction and the per-survey within-task correlations are `unrun`. Deployment is `awaiting deployment`.

## Limits

- Each respondent rated one task, so within-task variation mixes a person's general trust in AI with that person's reading of the task. The design cannot separate the two.
- The result covers the 50-task cohort of the 2019 Mechanical Turk data from US respondents, not other populations or task lists.
- The rerun used the same locked environment, so it shows determinism, not independence from the environment.
- Novelty of the within-task split was not searched.

## Licenses and credits

Our code is MIT licensed (LICENSE). The survey data has no license file; it is not redistributed here, and the site carries only derived statistics. See DATA_AND_LICENSES.md and THIRD_PARTY_NOTICES.md.

Prepared by Harsh Kashyap with AI assistance. Not affiliated with or endorsed by the paper's authors, the University of Chicago or the University of Colorado Boulder.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
