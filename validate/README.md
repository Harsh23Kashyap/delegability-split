# validate

validate_eval.py is a separate check of results/eval/eval.json. It imports only numpy, pandas and scipy (no package code), recomputes every reported value from the raw CSVs, checks the CSV sha256 values, runs its own bootstrap with another seed, and confirms that 6 planted corruptions of the output are rejected. It does not recompute the permutation null; the clean rerun covers that.

```
environment/.venv/bin/python -B validate/validate_eval.py results/eval/eval.json "$(mktemp -d)/validation.json"
```

With no arguments it writes results/eval-validation.json.
