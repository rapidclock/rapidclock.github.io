#!/usr/bin/env python3
"""Compile and run the complete programs embedded in topic pages.

Any fenced ```python, ```rust or ```go block that defines a main entry point
(`if __name__ == "__main__":`, `fn main()`, `func main()`) is treated as a
complete program. The script writes it to a temp dir, runs it, and reports
failures. Languages whose toolchain is missing are skipped with a note.

    python3 scripts/check_examples.py                 # every page
    python3 scripts/check_examples.py _docs/data-structures/trees/heaps.md
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^```(python|rust|go)\s*\n(.*?)^```", re.M | re.S)
MAIN = {
    "python": re.compile(r'if __name__ == "__main__":'),
    "rust": re.compile(r"^fn main\(\)", re.M),
    "go": re.compile(r"^func main\(\)", re.M),
}
TOOLS = {"python": "python3", "rust": "rustc", "go": "go"}


def run(lang: str, code: str, workdir: Path) -> subprocess.CompletedProcess:
    if lang == "python":
        src = workdir / "main.py"
        src.write_text(code)
        return subprocess.run([sys.executable, "-I", str(src)], capture_output=True, text=True, timeout=60)
    if lang == "rust":
        src = workdir / "main.rs"
        src.write_text(code)
        exe = workdir / "main_rs"
        built = subprocess.run(
            ["rustc", "--edition", "2021", "-O", "-o", str(exe), str(src)],
            capture_output=True,
            text=True,
            timeout=180,
        )
        if built.returncode != 0:
            return built
        return subprocess.run([str(exe)], capture_output=True, text=True, timeout=60)
    src = workdir / "main.go"
    src.write_text(code)
    return subprocess.run(["go", "run", str(src)], capture_output=True, text=True, timeout=180, cwd=workdir)


def main() -> int:
    targets = [Path(p) for p in sys.argv[1:]] or sorted((ROOT / "_docs").rglob("*.md"))
    available = {lang: shutil.which(tool) is not None for lang, tool in TOOLS.items()}
    for lang, ok in available.items():
        if not ok:
            print(f"note: {TOOLS[lang]} not found, skipping {lang} examples")
    failures = 0
    checked = 0
    for page in targets:
        text = page.read_text()
        for i, m in enumerate(FENCE.finditer(text)):
            lang, code = m.group(1), m.group(2)
            if not MAIN[lang].search(code) or not available[lang]:
                continue
            checked += 1
            with tempfile.TemporaryDirectory() as tmp:
                result = run(lang, code, Path(tmp))
            rel = page.relative_to(ROOT) if page.is_absolute() else page
            if result.returncode != 0:
                failures += 1
                print(f"FAIL {rel} [{lang} block {i}]")
                print((result.stderr or result.stdout)[-2000:])
            else:
                print(f"ok   {rel} [{lang}]")
    print(f"\n{checked} programs checked, {failures} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
