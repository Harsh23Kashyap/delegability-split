# Feasibility

Checked 2026-12-02 on an Apple silicon Mac (macOS 26), CPU only.

## Tools
- uv 0.11.31 (Homebrew). CPython 3.12.13, chosen by uv from `requires-python = ">=3.12,<3.13"`.
- Pinned in environment/pyproject.toml and locked in environment/uv.lock: numpy 2.1.3, pandas 2.2.3, scipy 1.14.1, pytest 8.3.4 (12 packages resolved with dependencies).

## Install commands used
```
cd environment
uv lock
uv sync
```

## Inputs
| File | Source | sha256 |
|---|---|---|
| anon-cleaned-results-personal.csv | https://github.com/delegability/data at d2a800a5d1cd87c7c849ddd91aba128dfc39d1c6 | 890c01a5fa64b7ff6b3eeb344d2a93c52f39d3aceafb6d7bc925074cc411472b |
| anon-cleaned-results-expert.csv | same | 58d63c1225a6bfb5820494cbbe303b6162ea99103eafc8a326558ad7179ba6d2 |

The repository has no license, so the CSVs stay in private/src/delegability-data and are not redistributed. A fresh machine clones them from the URL above.

## Preflight
- 9 of 9 unit tests pass (`environment/.venv/bin/python -m pytest -q tests`, 4.6 s).
- Development-slice baseline: 27 s wall clock. Discriminating-power check: 2.8 s. Both well under the 15 minute budget per run; no heavy job is needed.
- 100 tasks in each file; 95 personal and 97 expert tasks have 5 responses, the rest 4.
