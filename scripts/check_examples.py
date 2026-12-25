#!/usr/bin/env python3
"""Compile and run the complete programs embedded in topic pages.

Any fenced ```python, ```rust or ```go block that defines a main entry point
(`if __name__ == "__main__":`, `fn main()` or `async fn main()`, `func main()`) is treated as a
complete program. The script writes it to a temp dir, runs it, and reports
failures. Languages whose toolchain is missing are skipped with a note.

    python3 scripts/check_examples.py                 # every page
    python3 scripts/check_examples.py _docs/data-structures/trees/heaps.md

A Python block whose first line is one of these continues another program of its
page, as the solutions of the exercises do. It runs below that program, which
loses its own `if __name__ == "__main__":` part:

    # Goes below the program above.                  (the one under "Implementation")
    # Goes below the program from "Who is first?".   (the one under that heading)

A Python block in "Build it by hand" whose first line is

    # Try what you have so far.

runs below all pieces that stand before it in that section.

Pages that use third-party packages declare them in front matter:

    requires:
      python: [pandas, numpy]        # import names; skipped if not installed
      rust: [serde+derive, serde_json, tokio+full]   # crate[+feature...]
      go: [github.com/gin-gonic/gin] # resolved with `go mod tidy`

A page whose program is one file of a project with several files names the
project's folder under assets/labs/ in front matter:

    lab: llm        # the program may import the other files of assets/labs/llm/

Rust programs with requirements are built as a Cargo project (sharing one
target directory, so each crate compiles once per run) and Go programs as a
module. Both need network access the first time.
"""

from __future__ import annotations

import importlib.util
import os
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
    "rust": re.compile(r"^(?:async )?fn main\(\)", re.M),
    "go": re.compile(r"^func main\(\)", re.M),
}
TOOLS = {"python": "python3", "rust": "rustc", "go": "go"}
CARGO_TARGET = Path(tempfile.gettempdir()) / "check-examples-target"


BELOW = re.compile(r'# Goes below the program (?:above|from "(.+)")\.\n')


def with_program_above(text: str, code: str) -> str:
    """Put the program that a block continues in front of it. Other blocks stay as they are."""
    marker = BELOW.match(code)
    if not marker:
        return code
    title = marker.group(1) or "Implementation or In code"  # topic pages or technique pages
    names = re.escape(marker.group(1)) if marker.group(1) else "(?:Implementation|In code)"
    prose = FENCE.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)  # comments are not headings
    heading = re.search(rf"^(##+) {names}\s*$", prose, re.M)
    if not heading:
        raise ValueError(f"goes below the program from {title!r}, but the page has no such heading")
    end = re.compile(rf"^#{{2,{len(heading.group(1))}}} ", re.M).search(prose, heading.end())
    for m in FENCE.finditer(text, heading.end(), end.start() if end else len(text)):
        main_part = MAIN["python"].search(m.group(2))
        if m.group(1) == "python" and main_part:
            return m.group(2)[: main_part.start()].rstrip() + "\n\n\n" + code
    raise ValueError(f"goes below the program from {title!r}, but there is no complete Python program")


TRY = "# Try what you have so far.\n"


def with_pieces_before(text: str, block: re.Match) -> str:
    """Put the pieces of "Build it by hand" that stand before a first try in front of it."""
    start = text.rfind("\n## Build it by hand\n", 0, block.start())
    pieces = [m.group(2) for m in FENCE.finditer(text, max(start, 0), block.start()) if m.group(1) == "python"]
    if start < 0 or not pieces:
        raise ValueError("a first try needs pieces before it, under '## Build it by hand'")
    return "\n".join(p for p in pieces if not p.startswith(TRY) and not MAIN["python"].search(p)) + "\n" + block.group(2)


def requirements(text: str) -> dict[str, list[str]]:
    """Read `requires:` from front matter without needing a YAML library."""
    head = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    out: dict[str, list[str]] = {}
    if not head:
        return out
    block = re.search(r"^requires:\n((?:[ \t]+.*\n?)*)", head.group(1) + "\n", re.M)
    if not block:
        return out
    for line in block.group(1).splitlines():
        m = re.match(r"\s+(python|rust|go):\s*\[(.*)\]", line)
        if m:
            out[m.group(1)] = [x.strip().strip("'\"") for x in m.group(2).split(",") if x.strip()]
    return out


def lab_folders(text: str) -> list[str]:
    """Folders a page's Python program may import from: `lab: name` in front matter, and assets/labs itself."""
    head = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    lab = re.search(r"^lab:\s*([\w-]+)\s*$", head.group(1), re.M) if head else None
    return [str(ROOT / "assets/labs" / lab.group(1)), str(ROOT / "assets/labs")] if lab else []


# Runs a program with extra import folders. -I keeps the user's own packages and the current folder out, as before.
WITH_FOLDERS = "import runpy, sys; sys.path[:0] = sys.argv[1:-1]; sys.argv = sys.argv[-1:]; runpy.run_path(sys.argv[0], run_name='__main__')"


def cargo_toml(crates: list[str]) -> str:
    lines = ['[package]', 'name = "example"', 'version = "0.1.0"', 'edition = "2021"', "", "[dependencies]"]
    for spec in crates:
        name, *features = spec.split("+")
        feats = ", ".join(f'"{f}"' for f in features)
        lines.append(f'{name} = {{ version = "*", features = [{feats}] }}' if features else f'{name} = "*"')
    return "\n".join(lines) + "\n"


def run(lang: str, code: str, workdir: Path, needs: list[str], folders: list[str] | None = None) -> subprocess.CompletedProcess:
    if lang == "python":
        src = workdir / "main.py"
        src.write_text(code)
        command = [sys.executable, "-I", "-c", WITH_FOLDERS, *folders, str(src)] if folders else [sys.executable, "-I", str(src)]
        return subprocess.run(command, capture_output=True, text=True, timeout=120)
    if lang == "rust" and needs:
        (workdir / "src").mkdir()
        (workdir / "src" / "main.rs").write_text(code)
        (workdir / "Cargo.toml").write_text(cargo_toml(needs))
        env = {**os.environ, "CARGO_TARGET_DIR": str(CARGO_TARGET)}
        return subprocess.run(["cargo", "run", "-q", "--release"], cwd=workdir, capture_output=True, text=True, timeout=900, env=env)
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
    if needs:
        subprocess.run(["go", "mod", "init", "example"], cwd=workdir, capture_output=True, text=True)
        tidy = subprocess.run(["go", "mod", "tidy"], cwd=workdir, capture_output=True, text=True, timeout=600)
        if tidy.returncode != 0:
            return tidy
        return subprocess.run(["go", "run", "."], capture_output=True, text=True, timeout=600, cwd=workdir)
    return subprocess.run(["go", "run", str(src)], capture_output=True, text=True, timeout=180, cwd=workdir)


def main() -> int:
    args = sys.argv[1:]
    show = "--show" in args  # print each program's output, to compare languages
    targets = [Path(p) for p in args if p != "--show"] or sorted((ROOT / "_docs").rglob("*.md"))
    available = {lang: shutil.which(tool) is not None for lang, tool in TOOLS.items()}
    for lang, ok in available.items():
        if not ok:
            print(f"note: {TOOLS[lang]} not found, skipping {lang} examples")
    failures = 0
    checked = 0
    for page in targets:
        text = page.read_text()
        needs = requirements(text)
        rel = page.relative_to(ROOT) if page.is_absolute() else page
        missing_py = [m for m in needs.get("python", []) if importlib.util.find_spec(m) is None]
        for i, m in enumerate(FENCE.finditer(text)):
            lang, code = m.group(1), m.group(2)
            first_try = lang == "python" and code.startswith(TRY)
            if not (MAIN[lang].search(code) or first_try) or not available[lang]:
                continue
            if lang == "python" and missing_py:
                print(f"skip {rel} [python]: not installed: {', '.join(missing_py)}")
                continue
            if lang == "rust" and needs.get("rust") and not shutil.which("cargo"):
                print(f"skip {rel} [rust]: cargo not found")
                continue
            checked += 1
            if lang == "python":
                try:
                    code = with_pieces_before(text, m) if first_try else with_program_above(text, code)
                except ValueError as wrong:
                    failures += 1
                    print(f"FAIL {rel} [{lang} block {i}]\n{wrong}")
                    continue
            with tempfile.TemporaryDirectory() as tmp:
                try:
                    result = run(lang, code, Path(tmp), needs.get(lang, []) if lang != "python" else [], lab_folders(text))
                except subprocess.TimeoutExpired as slow:  # say which program, and check the rest
                    failures += 1
                    print(f"FAIL {rel} [{lang} block {i}]\ndid not end within {slow.timeout:.0f} seconds")
                    continue
            if result.returncode != 0:
                failures += 1
                print(f"FAIL {rel} [{lang} block {i}]")
                print((result.stderr or result.stdout)[-2000:])
            else:
                print(f"ok   {rel} [{lang}]")
                if show:
                    print(result.stdout.rstrip())
    print(f"\n{checked} programs checked, {failures} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
