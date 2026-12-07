"""Launch the sealed evaluation once: one gzip receipt for the call, progress lines in JSONL."""
import datetime
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "..", "..", "toolkit"))
from prt import integrity  # noqa: E402

OUT = os.path.join(PKG, "results", "eval")
PROGRESS = os.path.join(OUT, "progress.jsonl")
CMD = ["environment/.venv/bin/python", "scripts/run_eval.py"]


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def main():
    os.makedirs(OUT, exist_ok=True)
    integrity.append_progress(PROGRESS, {"event": "start", "at": now(), "cmd": CMD})
    rec = integrity.run_with_receipt(CMD, os.path.join(OUT, "receipt.json.gz"), cwd=PKG, timeout=1800)
    integrity.append_progress(PROGRESS, {"event": "end", "at": now(), "returncode": rec["returncode"],
                                         "seconds": rec["seconds"], "timed_out": rec["timed_out"]})
    sys.stdout.write(rec["stdout"])
    sys.stderr.write(rec["stderr"])
    return 1 if rec["returncode"] is None else rec["returncode"]


if __name__ == "__main__":
    sys.exit(main())
