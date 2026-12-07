# tests

test_delegability.py has 9 unit tests for src/delegability.py (alpha on perfect agreement and a known value, the reversed label, a deterministic disjoint split, the endpoint separating within-task from between-task signal, the bootstrap scale, and the runner refusing to start without a seal, with a changed seal or over existing outputs). Run from the package folder:

```
environment/.venv/bin/python -B -m pytest -q -p no:cacheprovider tests
```

This file is sealed in results/freeze.json.
