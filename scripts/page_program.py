"""Shared by the scripts/export_*.py files: load the complete program on a page.

Each export script runs the program shown on a page and saves numbers a
visual needs, so the visual and the code on the page cannot drift apart.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN_GUARD = 'if __name__ == "__main__":'


def load(page: Path) -> dict:
    """Execute the page's complete Python program (without running main) and return its names."""
    text = page.read_text()
    for m in re.finditer(r'data-lang="python".*?```python\n(.*?)```', text, re.S):
        if MAIN_GUARD in m.group(1):
            ns: dict = {"__name__": "export"}
            exec(compile(m.group(1), str(page), "exec"), ns)
            return ns
    raise SystemExit(f"no complete program in {page}")


def write_or_check(out: Path, data: str, script: str) -> int:
    """Write the file, or with --check fail if it differs from what the program produces now."""
    if "--check" in sys.argv:
        if not out.exists() or out.read_text() != data:
            print(f"{out.relative_to(ROOT)} is out of date: run python3 {script}")
            return 1
        print(f"{out.relative_to(ROOT)} is up to date")
        return 0
    out.write_text(data)
    print(f"wrote {out.relative_to(ROOT)} ({len(data)} bytes)")
    return 0
