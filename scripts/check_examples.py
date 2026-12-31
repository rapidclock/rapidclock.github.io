#!/usr/bin/env python3
"""Compile and run the complete programs embedded in topic pages.

Any fenced ```python, ```rust or ```go block that defines a main entry point
(`if __name__ == "__main__":`, `fn main()` or `async fn main()`, `func main()`) is treated as a
complete program. The script writes it to a temp dir, runs it, and reports
failures. Languages whose toolchain is missing are skipped with a note.

    python3 scripts/check_examples.py                 # every page
    python3 scripts/check_examples.py _docs/data-structures/trees/heaps.md

As many programs run at once as the machine has processors (--jobs changes
that). CI also splits the pages over several machines, and then makes sure that
together they ran every program of every page exactly once:

    python3 scripts/check_examples.py --part 1/4 --report reports/1.json
    python3 scripts/check_examples.py --join reports

scripts/example_seconds.json says how long the slow pages take, so that every
machine gets its share. A page that is missing there, or has changed, is still
run; only the split gets less even. To measure again, on all pages:

    python3 scripts/check_examples.py --save-seconds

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

import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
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
SECONDS = ROOT / "scripts" / "example_seconds.json"
SLOW = 3  # seconds; faster pages are not worth a line in that file
STUCK = 240  # seconds; the slowest program needs about 110 when the machine is busy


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
        return subprocess.run(command, capture_output=True, text=True, timeout=STUCK)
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


@dataclass
class Program:
    """One complete program of a page, and what came of it."""

    page: str
    block: int  # which code block of the page
    lang: str
    code: str
    text: str  # the whole page
    needs: dict[str, list[str]]
    status: str = ""  # ok, failed, no tool, no package
    says: str = ""
    seconds: float = 0.0

    @property
    def builds_crates(self) -> bool:
        return self.lang == "rust" and bool(self.needs.get("rust"))


def programs_of(page: Path) -> list[Program]:
    text = page.read_text()
    rel = str(page.relative_to(ROOT) if page.is_absolute() else page)
    needs = requirements(text)
    return [
        Program(rel, i, m.group(1), m.group(2), text, needs)
        for i, m in enumerate(FENCE.finditer(text))
        if MAIN[m.group(1)].search(m.group(2)) or (m.group(1) == "python" and m.group(2).startswith(TRY))
    ]


def check(p: Program) -> None:
    """Run one program and note the result on it."""
    tool = "cargo" if p.builds_crates else TOOLS[p.lang]
    missing = [m for m in p.needs.get("python", []) if importlib.util.find_spec(m) is None] if p.lang == "python" else []
    if not shutil.which(tool):
        p.status, p.says = "no tool", f"{tool} not found"
        return
    if missing:
        p.status, p.says = "no package", f"not installed: {', '.join(missing)}"
        return
    started = time.monotonic()
    try:
        code = p.code
        if p.lang == "python":
            block = list(FENCE.finditer(p.text))[p.block]
            code = with_pieces_before(p.text, block) if code.startswith(TRY) else with_program_above(p.text, code)
        with tempfile.TemporaryDirectory() as tmp:
            result = run(p.lang, code, Path(tmp), p.needs.get(p.lang, []) if p.lang != "python" else [], lab_folders(p.text))
        p.status = "failed" if result.returncode else "ok"
        p.says = (result.stderr or result.stdout)[-2000:] if result.returncode else result.stdout.rstrip()
    except ValueError as wrong:
        p.status, p.says = "failed", str(wrong)
    except subprocess.TimeoutExpired as slow:  # say which program, and check the rest
        p.status, p.says = "failed", f"did not end within {slow.timeout:.0f} seconds"
    p.seconds = time.monotonic() - started


def expected_seconds(programs: list[Program]) -> dict[str, float]:
    """How long each page should take: as measured before, or half a second for each program."""
    known = json.loads(SECONDS.read_text()) if SECONDS.exists() else {}
    return {page: known.get(page, n / 2) for page, n in Counter(p.page for p in programs).items()}


def part_of(programs: list[Program], part: int, parts: int) -> list[Program]:
    """The programs that machine number `part` runs. Every page goes to exactly one machine.

    Pages whose Rust programs build crates all go to the first one, which is
    the only one that has to keep the built crates. After that, the slowest
    page left always goes to the machine with the least to do.
    """
    seconds = expected_seconds(programs)
    crates = {p.page for p in programs if p.builds_crates}
    load = [0.0] * parts
    machine = {}
    for page in sorted(seconds, key=lambda page: (page not in crates, -seconds[page], page)):
        machine[page] = 0 if page in crates else load.index(min(load))
        load[machine[page]] += seconds[page]
    return [p for p in programs if machine[p.page] == part - 1]


def run_all(programs: list[Program], jobs: int, show: bool) -> None:
    """Run the programs, `jobs` at a time and the slowest pages first. Print them in the order of the pages."""
    seconds = expected_seconds(programs)
    # Cargo lets only one build at a time into the shared target folder. So the
    # programs that build crates wait for each other in one lane, not in all of them.
    crates = [p for p in programs if p.builds_crates]
    alone = sorted((p for p in programs if not p.builds_crates), key=lambda p: -seconds[p.page])
    lanes = ([crates] if crates else []) + [[p] for p in alone]
    jobs = max(1, min(jobs, len(lanes)))
    # A maths library starts one thread for each processor. With several
    # programs at once these would get in each other's way.
    for name in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ.setdefault(name, str(max(1, (os.cpu_count() or 1) // jobs)))
    printed = 0
    with ThreadPoolExecutor(jobs) as pool:
        for lane in as_completed([pool.submit(lambda lane: [check(p) for p in lane], lane) for lane in lanes]):
            lane.result()  # an error in this script itself must stop the run, not leave a program out
            while printed < len(programs) and programs[printed].status:
                tell(programs[printed], show)
                printed += 1


def tell(p: Program, show: bool) -> None:
    if p.status == "ok":
        print(f"ok   {p.page} [{p.lang}]", flush=True)
        if show:
            print(p.says, flush=True)
    elif p.status == "failed":
        print(f"FAIL {p.page} [{p.lang} block {p.block}]\n{p.says}", flush=True)
    else:
        print(f"skip {p.page} [{p.lang}]: {p.says}", flush=True)


def save_seconds(programs: list[dict]) -> None:
    pages = Counter()
    for p in programs:
        pages[p["page"]] += p["seconds"]
    slow = {page: round(s) for page, s in sorted(pages.items()) if s >= SLOW}
    SECONDS.write_text(json.dumps(slow, indent=0) + "\n")
    print(f"wrote {SECONDS.relative_to(ROOT)} ({len(slow)} pages)")


def join(folder: Path, programs: list[Program], save: bool) -> int:
    """Check the reports of all machines: every program ran on exactly one of them, and passed."""
    reports = {path.stem: json.loads(path.read_text()) for path in sorted(folder.rglob("*.json"))}
    ran = [p for report in reports.values() for p in report]
    times = Counter((p["page"], p["block"], p["lang"]) for p in ran)
    wanted = {(p.page, p.block, p.lang) for p in programs}
    errors = [f"never ran: {page} [{lang} block {block}]" for page, block, lang in sorted(wanted - times.keys())]
    errors += [f"not on any page: {page} [{lang} block {block}]" for page, block, lang in sorted(times.keys() - wanted)]
    errors += [f"ran {n} times: {page} [{lang} block {block}]" for (page, block, lang), n in sorted(times.items()) if n > 1]
    for p in ran:
        where = f"{p['page']} [{p['lang']} block {p['block']}]"
        if p["status"] == "no package":
            print(f"skip {where}: {p['says']}")
        elif p["status"] != "ok":
            errors.append(f"{p['status']}: {where}")
    for name, report in reports.items():
        print(f"machine {name}: {len(report)} programs, {sum(p['seconds'] for p in report):.0f} seconds of work")
    print("slowest: " + ", ".join(f"{p['page']} {p['seconds']:.0f} s" for p in sorted(ran, key=lambda p: -p["seconds"])[:5]))
    for error in errors:
        print("error:", error)
    print(f"\n{len(wanted)} programs on the pages, {len(ran)} in the reports, {len(errors)} errors")
    if save:
        save_seconds(ran)
    return 1 if errors else 0


def main() -> int:
    ask = argparse.ArgumentParser(description="Compile and run the programs of the pages.")
    ask.add_argument("pages", nargs="*", type=Path, help="only these pages")
    ask.add_argument("--show", action="store_true", help="print each program's output, to compare languages")
    ask.add_argument("--jobs", type=int, default=os.cpu_count() or 1, help="how many programs run at once")
    ask.add_argument("--part", metavar="K/N", help="run only the share of machine K of N")
    ask.add_argument("--report", type=Path, help="write the results to this file, for --join")
    ask.add_argument("--join", type=Path, metavar="FOLDER", help="run nothing, check the reports in this folder")
    ask.add_argument("--save-seconds", action="store_true", help=f"write {SECONDS.name} from this run")
    args = ask.parse_args()

    programs = [p for page in args.pages or sorted((ROOT / "_docs").rglob("*.md")) for p in programs_of(page)]
    if args.join:
        return join(args.join, programs, args.save_seconds)
    if args.part:
        part, parts = map(int, args.part.split("/"))
        if not 1 <= part <= parts:
            ask.error("--part needs K/N with K from 1 to N")
        programs = part_of(programs, part, parts)
    run_all(programs, args.jobs, args.show)

    results = [{"page": p.page, "block": p.block, "lang": p.lang, "status": p.status, "seconds": round(p.seconds, 2),
                "says": "" if p.status == "ok" else p.says} for p in programs]
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(results, indent=1) + "\n")
    if args.save_seconds:
        save_seconds(results)
    count = Counter(p.status for p in programs)
    print(f"\n{count['ok'] + count['failed']} programs checked, {count['failed']} failed")
    return 1 if count["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
