# scripts

- baseline_dev.py: Table 2 ordering and alpha on the 20 development tasks only (results/baseline-dev).
- power_dev.py: endpoint and bootstrap SE on the development tasks, and the cohort size for the precision target (results/power-dev).
- run_eval.py: the sealed evaluation on the 50-task cohort. It refuses to start unless results/freeze.json matches the sealed files. Call `run_eval.run(out_dir=...)` to write elsewhere.
- launch_eval.py: runs run_eval.py once with a gzip receipt and JSONL progress (results/eval).

All of them read the data from private/src/delegability-data (see environment/README.md).
