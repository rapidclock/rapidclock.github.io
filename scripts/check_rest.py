#!/usr/bin/env python3
"""Run the smaller Python checks of scripts/ side by side.

These are every check_*.py, except check_examples.py (CI gives it machines of
its own), and every export_*.py with --check. A new script with such a name is
picked up without a change here or in the workflow.

    python3 scripts/check_rest.py             # all of them
    python3 scripts/check_rest.py harbor      # those with this in their name

Every check runs to its end, also when another one has failed.
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ELSEWHERE = {
    "check_examples.py",
    Path(__file__).name,
    "check_station.py",  # export_pretraining.py --check runs this one
    "check_story_pretraining.py",  # and this one
}


def run(script: Path) -> tuple[Path, subprocess.CompletedProcess, float]:
    started = time.monotonic()
    command = [sys.executable, str(script)] + (["--check"] if script.name.startswith("export_") else [])
    done = subprocess.run(command, cwd=SCRIPTS.parent, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return script, done, time.monotonic() - started


def main() -> int:
    scripts = [*SCRIPTS.glob("check_*.py"), *SCRIPTS.glob("export_*.py")]
    scripts = [s for s in sorted(scripts) if s.name not in ELSEWHERE and all(word in s.name for word in sys.argv[1:])]
    if not scripts:
        sys.exit("no such check")
    jobs = min(len(scripts), os.cpu_count() or 1)
    if jobs > 1:  # one thread for each, or the maths libraries get in each other's way
        for name in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
            os.environ.setdefault(name, "1")
    failed = []
    with ThreadPoolExecutor(jobs) as pool:
        for future in as_completed([pool.submit(run, s) for s in scripts]):
            script, done, seconds = future.result()
            print(f"--- {script.name}: {'FAILED' if done.returncode else 'ok'} in {seconds:.0f} s\n{done.stdout.rstrip()}\n", flush=True)
            if done.returncode:
                failed.append(script.name)
    print(f"{len(scripts)} checks, {len(failed)} failed" + (f": {', '.join(sorted(failed))}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
