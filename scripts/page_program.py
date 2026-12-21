"""Shared by the scripts/export_*.py files: load the complete program on a page.

Each export script runs the program shown on a page and saves numbers a
visual needs, so the visual and the code on the page cannot drift apart.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN_GUARD = 'if __name__ == "__main__":'


def program_source(page: Path) -> str:
    """The text of the page's complete Python program."""
    text = page.read_text()
    for m in re.finditer(r'data-lang="python".*?```python\n(.*?)```', text, re.S):
        if MAIN_GUARD in m.group(1):
            return m.group(1)
    raise SystemExit(f"no complete program in {page}")


def load(page: Path) -> dict:
    """Execute the page's complete Python program (without running main) and return its names."""
    ns: dict = {"__name__": "export"}
    exec(compile(program_source(page), str(page), "exec"), ns)
    return ns


def fingerprint(page: Path, script: str) -> str:
    """Identify what a data file was made from: the page's program and the export script.

    A script whose numbers come out of a training run stores this in its file
    under "source" (see write_or_check).
    """
    h = hashlib.sha256()
    h.update(program_source(page).encode())
    h.update(Path(script).read_bytes())
    return h.hexdigest()[:16]


def _close(a, b, rel: float = 2e-3, abs_tol: float = 2e-4) -> bool:
    """Same JSON structure, same strings, numbers equal up to a small tolerance."""
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_close(a[k], b[k], rel, abs_tol) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_close(x, y, rel, abs_tol) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return abs(a - b) <= abs_tol + rel * max(abs(a), abs(b))
    return a == b


def write_or_check(out: Path, data: str, script: str, abs_tol: float = 2e-4) -> int:
    """Write the file, or with --check fail if it differs from what the program produces now.

    Programs that do arithmetic on arrays can differ in the last bits between
    machines (different BLAS builds), so JSON files are compared number by
    number with a small tolerance rather than byte for byte. Measurements
    made by running a trained model on samples (a share of 500 test cases,
    say) can move by a few cases: pass a larger abs_tol for those.

    A long training run amplifies those last bits. The same program, with the
    same seed, ends at visibly different weights on a processor that makes
    NumPy pick another BLAS kernel (AVX2 against AVX-512, for one), although
    the model it trains behaves the same. No tolerance covers that, and a
    check that passes on one CI runner and fails on the next tells nobody
    anything. So a file that carries a "source" key (see fingerprint) is also
    up to date when that key matches: it was made from the program and the
    script as they are now, on a machine whose arithmetic rounds differently.
    """
    if "--check" in sys.argv:
        same = out.exists() and out.read_text() == data
        if not same and out.exists() and out.suffix == ".json":
            old, new = json.loads(out.read_text()), json.loads(data)
            same = _close(old, new, abs_tol=abs_tol)
            if not same and isinstance(new, dict) and new.get("source") and old.get("source") == new["source"]:
                print(f"{out.relative_to(ROOT)} is up to date (made from the current program; "
                      "this machine's arithmetic trains to slightly different numbers)")
                return 0
        if not same:
            print(f"{out.relative_to(ROOT)} is out of date: run python3 {script}")
            return 1
        print(f"{out.relative_to(ROOT)} is up to date")
        return 0
    out.write_text(data)
    print(f"wrote {out.relative_to(ROOT)} ({len(data)} bytes)")
    return 0
