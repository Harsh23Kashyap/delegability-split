# Environment setup

1. Install uv (https://docs.astral.sh/uv/). Version used: 0.11.31.
2. From this directory: `uv sync --frozen`. This creates `.venv` with CPython 3.12 and the versions in uv.lock.
3. Clone the data at the pinned commit into the package's private folder:
   ```
   git clone https://github.com/delegability/data ../private/src/delegability-data
   git -C ../private/src/delegability-data checkout d2a800a5d1cd87c7c849ddd91aba128dfc39d1c6
   ```
   Check the two CSV sha256 values against FEASIBILITY.md.
4. From the package root: `environment/.venv/bin/python -m pytest -q tests`.
5. The evaluation runner (scripts/run_eval.py) needs the toolkit's `prt` module one level up (`../../toolkit`) and refuses to start unless results/freeze.json matches the sealed files.
