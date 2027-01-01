#!/usr/bin/env python3
"""Content checks for the CS Cookbook.

Checks that run on every page:
  * every page in _data/navigation.yml exists, and every page is in the nav
  * `prereqs:` and `next:` front matter point at real pages
  * every `{% include viz.html type="x" %}` has assets/js/viz/x.js
  * every family of the function plot exists, and no two mathematics pages use the same one
  * in a track that counts its lessons, every "lesson 14.11" in the text exists
    and leads to the page with that number
  * every `{% include drill.html id="x" %}` is a complete click exercise in
    _data/drills.yml, and every exercise there is on a page

Checks for topic pages (Data Structures and Algorithms leaf pages that have
`level:` in front matter, which marks them as written to the current template):
  * required sections are present, in order
  * an interactive visual is included
  * code tabs cover Python, Rust and Go
  * "Build it by hand" builds the complete program: every Python fragment's
    lines appear in it, in order

Technique pages (`kind: technique`: Dynamic Programming and Greedy) teach one
way of thinking on many problems; see TECHNIQUE_SECTIONS. Their exercises are
solved on the page, so that the reader can compare.

Language guides (leaf pages under languages/) and library pages (under
languages/frameworks/) have their own, shorter section lists; see
GUIDE_SECTIONS and LIBRARY_SECTIONS.

Track pages (Distributed Systems, AI) use the `concept` and `survey` kinds,
set by `kind:` in front matter or implied by the folder; see CONCEPT_SECTIONS
and SURVEY_SECTIONS. `kind: list` (reading lists, glossaries) is only checked
for links. Track-wide checks cover papers (_data/papers.yml), glossaries
(_data/glossary/<track>.yml) and learning maps (_data/tracks/<track>.yml).

Mathematics pages use the `lesson` kind (implied by the folder): a lesson
that is worked by hand, with at least eight practice problems, each followed
by a folded solution; see LESSON_SECTIONS. `kind: practice` is a page of
numbered problems with folded solutions (a self-test, mixed practice, a paper
lab). scripts/check_math.py recomputes the answers of both kinds.

Pages without `level:` are reported as "not yet migrated" and do not fail the
run unless --strict is passed.
"""

from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "_docs"
VIZ = ROOT / "assets" / "js" / "viz"

# (label, regex for an H2 heading). Order matters.
TOPIC_SECTIONS = [
    ("The problem", r"^## The problem\b"),
    ("Building the idea", r"^## Building the idea\b"),
    ("What people get wrong", r"^## What people get wrong\b"),
    ("Try it yourself", r"^## Try it yourself\b"),
    ("Cost", r"^## (Operations and their cost|Cost)\b"),
    ("Build it by hand", r"^## Build it by hand\b"),
    ("Implementation", r"^## Implementation\b"),
    ("In your standard library", r"^## In your standard library\b"),
    ("Put it to work", r"^## Put it to work\b"),
    ("Where it is used", r"^## Where\b"),
    ("When to use it", r"^## (When|Choosing)\b"),
    ("Drawbacks", r"^## Drawbacks\b"),
    ("What to use instead", r"^## What to use instead\b"),
    ("How to recognise it", r"^## How to recognise it\b"),
    ("Check yourself", r"^## Check yourself\b"),
    ("Practice", r"^## Practice\b"),
]
TOPIC_ROOTS = ("data-structures", "algorithms")

# Technique pages: one way of thinking, on a family of problems. Complete
# programs take the place of "Build it by hand", and the signs by which the
# reader recognises the family take the place of the reference sections.
TECHNIQUE_SECTIONS = [
    ("The problem", r"^## The problem\b"),
    ("Building the idea", r"^## Building the idea\b"),
    ("What people get wrong", r"^## What people get wrong\b"),
    ("Try it yourself", r"^## Try it yourself\b"),
    ("In code", r"^## In code\b"),
    ("Put it to work", r"^## Put it to work\b"),
    ("How to recognise it", r"^## How to recognise it\b"),
    ("Check yourself", r"^## Check yourself\b"),
    ("Practice", r"^## Practice\b"),
]

# Language guides (leaf pages under languages/, except frameworks/).
GUIDE_SECTIONS = [
    ("Why it matters", r"^## Why it matters\b"),
    ("The mental model", r"^## The mental model\b"),
    ("Mistakes that bite", r"^## Mistakes that bite\b"),
    ("Check yourself", r"^## Check yourself\b"),
]

# Library pages (leaf pages under languages/frameworks/).
LIBRARY_SECTIONS = [
    ("What it's for", r"^## What it's for\b"),
    ("The mental model", r"^## The mental model\b"),
    ("A complete example", r"^## A complete example\b"),
    ("Mistakes that bite", r"^## Mistakes that bite\b"),
    ("When to use it", r"^## When to use it\b"),
    ("Alternatives", r"^## Alternatives\b"),
    ("Check yourself", r"^## Check yourself\b"),
]


# Concept pages (track pages that teach one idea).
CONCEPT_SECTIONS = [
    ("The problem", r"^## The problem\b"),
    ("Building the idea", r"^## Building the idea\b"),
    ("Try it yourself", r"^## Try it yourself\b"),
    ("Build it by hand", r"^## Build it by hand\b"),
    ("In code", r"^## In code\b"),
    ("Where it shows up", r"^## Where\b"),
    ("Limits", r"^## (Limits|Drawbacks|What goes wrong)\b"),
    ("Check yourself", r"^## Check yourself\b"),
]

# Survey pages ("where things stand", dated).
SURVEY_SECTIONS = [
    ("Why it matters", r"^## Why it matters\b"),
    ("The mental model", r"^## The mental model\b"),
    ("Where things stand", r"^## Where things stand\b"),
    ("Check yourself", r"^## Check yourself\b"),
]

# Networking pages: an idea, then the real thing on a machine, then how it
# fails.
NETWORK_SECTIONS = [
    ("The problem", r"^## The problem\b"),
    ("Building the idea", r"^## Building the idea\b"),
    ("What people get wrong", r"^## What people get wrong\b"),
    ("Try it yourself", r"^## Try it yourself\b"),
    ("See it for real", r"^## See it for real\b"),
    ("Build it by hand", r"^## Build it by hand\b"),
    ("In code", r"^## In code\b"),
    ("When it breaks", r"^## When it breaks\b"),
    ("Check yourself", r"^## Check yourself\b"),
]

# Pages about one command-line tool. The options live in _data/nettools/.
TOOL_SECTIONS = [
    ("What it is for", r"^## What it is for\b"),
    ("Your first run", r"^## Your first run\b"),
    ("What people get wrong", r"^## What people get wrong\b"),
    ("Practise", r"^## Practise\b"),
    ("Check yourself", r"^## Check yourself\b"),
]

# Diagnosis pages: a symptom, and the way through it.
PLAYBOOK_SECTIONS = [
    ("The situation", r"^## The situation\b"),
    ("The way through", r"^## The way through\b"),
    ("Practise", r"^## Practise\b"),
    ("Check yourself", r"^## Check yourself\b"),
]

# Mathematics lessons: the idea, where its formula comes from, examples
# worked by hand, and problems that the reader works, each with a solution.
LESSON_SECTIONS = [
    ("The problem", r"^## The problem\b"),
    ("Building the idea", r"^## Building the idea\b"),
    ("Where the formula comes from", r"^## (Where the (formula|formulas|rule|rules) comes? from|Why it works)\b"),
    ("Worked by hand", r"^## Worked by hand\b"),
    ("What people get wrong", r"^## What people get wrong\b"),
    ("Your turn", r"^## Your turn\b"),
    ("In a paper", r"^## In a paper\b"),
]
LESSON_MIN_PROBLEMS = 8

# Folders whose pages default to a kind of their own.
CONCEPT_ROOTS = ("distributed-systems", "ai")
KINDS = ("topic", "technique", "guide", "library", "concept", "network", "tool", "playbook", "survey", "list", "lesson", "practice")
MAIN_GUARD = 'if __name__ == "__main__":'


def page_kind(path: Path, fm: dict[str, object] | None = None) -> str | None:
    parts = path.relative_to(DOCS).parts
    if path.name == "index.md":
        return None
    if fm and fm.get("kind"):
        return str(fm["kind"])
    if parts[0] in CONCEPT_ROOTS:
        return "concept"
    if parts[0] == "networking":
        return "network"
    if parts[0] == "math":
        return "lesson"
    if parts[0] in TOPIC_ROOTS:
        return "topic"
    if parts[0] == "languages":
        return "library" if len(parts) > 1 and parts[1] == "frameworks" else "guide"
    return None


def check_sections(rel, body: str, sections, errors: list[str]) -> None:
    last = -1
    for label, pattern in sections:
        m = re.search(pattern, body, re.M)
        if not m:
            errors.append(f"{rel}: missing section '{label}'")
            continue
        if m.start() < last:
            errors.append(f"{rel}: section '{label}' is out of order")
        last = m.start()


def front_matter(text: str) -> dict[str, object]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    data: dict[str, object] = {}
    key = None
    for line in m.group(1).splitlines():
        item = re.match(r"^\s+-\s+(.*)$", line)
        if item and key:
            existing = data.get(key)
            if not isinstance(existing, list):
                existing = []
            existing.append(item.group(1).strip().strip("\"'"))
            data[key] = existing
            continue
        kv = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if kv:
            key = kv.group(1)
            data[key] = kv.group(2).strip().strip("\"'")
    return data


def h2_section(body: str, title_re: str) -> str:
    """Text of the H2 section whose heading matches title_re, up to the next H2."""
    m = re.search(rf"^## {title_re}.*$", body, re.M)
    if not m:
        return ""
    rest = body[m.end():]
    end = re.search(r"^## ", rest, re.M)
    return rest[: end.start()] if end else rest


def complete_program(text: str) -> str | None:
    """The page's complete Python program: the python tab with a main guard."""
    for m in re.finditer(r'data-lang="python".*?```python\n(.*?)```', text, re.S):
        if MAIN_GUARD in m.group(1):
            return m.group(1)
    return None


def check_build_by_hand(rel, text: str, body: str, errors: list[str], closing=("Check it", "Take it further")) -> None:
    sec = h2_section(body, r"Build it by hand\b")
    if not sec:
        return  # the missing section is reported by check_sections
    plain = re.sub(r"^```.*?^```", "", sec, flags=re.S | re.M)
    builds = re.findall(r"^### Build \d+", plain, re.M)
    if len(builds) < 3:
        errors.append(f"{rel}: 'Build it by hand' needs at least three '### Build n:' steps (found {len(builds)})")
    for head in closing:
        if not re.search(rf"^### {head}\b", plain, re.M):
            errors.append(f"{rel}: 'Build it by hand' is missing '### {head}'")
    program = complete_program(text)
    if program is None:
        errors.append(f"{rel}: no complete Python program (a python tab with {MAIN_GUARD!r}) for 'Build it by hand' to build")
        return
    # Every fragment's lines appear in the program, in order. Lines from the
    # main block are compared with its indentation removed.
    prog: list[tuple[str, str]] = []
    in_main = False
    for line in program.splitlines():
        if not line.strip():
            continue
        if line.startswith(MAIN_GUARD):
            in_main = True
            continue
        dedented = line[4:] if in_main and line.startswith("    ") else line
        prog.append((line.rstrip(), dedented.rstrip()))
    def first_missing(lines: list[str]) -> str | None:
        i = 0
        for line in lines:
            while i < len(prog) and line not in prog[i]:
                i += 1
            if i == len(prog):
                return line
            i += 1
        return None

    # What stands under "Take it further" does not belong to the program. The
    # solutions there are programs of their own, or go below the page's program
    # ("# Goes below the program from "In code"."), and check_examples.py runs both.
    sec = re.split(r"^### Take it further\b", sec, maxsplit=1, flags=re.M)[0]
    for n, frag in enumerate(re.findall(r"^```python\n(.*?)^```", sec, re.S | re.M), 1):
        if frag.startswith("# Goes below the program"):
            continue    # the solutions of "Take it further": check_examples.py runs them below the page's program
        if MAIN_GUARD in frag:
            if frag.startswith('"""'):
                continue    # a second complete program: it stands alone, and check_examples.py runs it
            errors.append(f"{rel}: Build fragment {n} contains the main guard; check_examples.py would run it as a program")
        if frag.startswith("# Try what you have so far.\n"):
            continue    # a look at the pieces so far, not a part of the program: check_examples.py runs it
        lines = [l.rstrip() for l in frag.splitlines() if l.strip()]
        # A fragment may also be shown with a fixed indentation removed, for
        # code from inside a function such as main(): every line must then
        # match at that same extra indentation.
        missing = first_missing(lines)
        for pad in ("    ", "        "):
            if missing is not None and first_missing([pad + l for l in lines]) is None:
                missing = None
        if missing is not None:
            errors.append(f"{rel}: Build fragment {n} line {missing.strip()!r} is not in the complete program (or is out of order)")


PROBLEM = re.compile(r"^\*\*(\d+)\.\*\*", re.M)


def problems(text: str) -> list[tuple[int, str]]:
    """The numbered problems of a text, written `**3.**` at the start of a line: (number, everything up to the next one)."""
    plain = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    marks = list(PROBLEM.finditer(plain))
    return [(int(m.group(1)), plain[m.end(): marks[i + 1].start() if i + 1 < len(marks) else len(plain)]) for i, m in enumerate(marks)]


def check_problems(rel, text: str, where: str, least: int, errors: list[str]) -> None:
    """Problems are numbered 1, 2, 3 ... and each one has a folded solution before the next one starts."""
    found = problems(text)
    numbers = [n for n, _ in found]
    if numbers != list(range(1, len(numbers) + 1)):
        errors.append(f"{rel}: the problems {where} are numbered {numbers}; number them 1, 2, 3, ... as **1.** at the start of a line")
    if len(found) < least:
        errors.append(f"{rel}: {where} needs at least {least} problems written as **1.** at the start of a line (found {len(found)})")
    for n, part in found:
        if '<details class="check"' not in part:
            errors.append(f'{rel}: problem {n} {where} has no folded solution (<details class="check" markdown="1">) before the next problem')


def check_lesson(rel, text: str, body: str, body_no_code: str, errors: list[str]) -> None:
    check_sections(rel, body_no_code, LESSON_SECTIONS, errors)
    plain = lambda sec: re.sub(r"^```.*?^```", "", sec, flags=re.S | re.M)
    steps = re.findall(r"^### Step \d+", plain(h2_section(body, r"Building the idea\b")), re.M)
    if len(steps) < 2:
        errors.append(f"{rel}: 'Building the idea' needs at least two '### Step n:' headings (found {len(steps)})")
    examples = re.findall(r"^### Example \d+", plain(h2_section(body, r"Worked by hand\b")), re.M)
    if len(examples) < 3:
        errors.append(f"{rel}: 'Worked by hand' needs at least three '### Example n:' headings (found {len(examples)})")
    check_problems(rel, h2_section(body, r"Your turn\b"), "under 'Your turn'", LESSON_MIN_PROBLEMS, errors)
    in_code = h2_section(body, r"In code\b")
    if in_code and MAIN_GUARD not in in_code:
        errors.append(f"{rel}: the program under 'In code' needs {MAIN_GUARD!r}, so that check_examples.py runs it")


def yaml_value(raw: str):
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        try:
            return json.loads(raw)
        except ValueError:
            return [x.strip().strip("\"'") for x in inner.split(",") if x.strip()]
    if raw[:1] == '"':
        try:
            return json.loads(raw)
        except ValueError:
            pass
    return raw.strip("\"'")


def load_papers() -> dict[str, dict[str, object]]:
    path = ROOT / "_data" / "papers.yml"
    papers: dict[str, dict[str, object]] = {}
    if not path.exists():
        return papers
    current = None
    for line in path.read_text().splitlines():
        top = re.match(r"^([a-z0-9-]+):\s*$", line)
        if top:
            current = papers.setdefault(top.group(1), {})
            continue
        kv = re.match(r"^  ([a-z_]+):\s*(.*)$", line)  # two spaces: deeper lines are note text
        if kv and current is not None:
            current[kv.group(1)] = yaml_value(kv.group(2))
    return papers


def load_drills() -> dict[str, dict[str, object]]:
    """The click exercises: their keys, and those of every line (texts only as far as they fit on one line)."""
    drills: dict[str, dict[str, object]] = {}
    lines: list[dict[str, object]] = []
    for raw in (ROOT / "_data" / "drills.yml").read_text().splitlines():
        if top := re.match(r"^([a-z0-9-]+):\s*$", raw):
            lines = []
            drills[top.group(1)] = {"lines": lines}
        elif kv := re.match(r"^  ([a-z]+):\s*(\S.*)$", raw):
            drills[next(reversed(drills))][kv.group(1)] = yaml_value(kv.group(2))
        elif group := re.match(r"^    ([a-z]+):\s*(\S.*)$", raw):
            drills[next(reversed(drills))].setdefault("bins", {})[group.group(1)] = yaml_value(group.group(2))
        elif item := re.match(r"^    - ([a-z]+):\s*(.*)$", raw):
            lines.append({item.group(1): yaml_value(item.group(2))})
        elif kv := re.match(r"^      ([a-z]+):\s*(.*)$", raw):
            lines[-1][kv.group(1)] = yaml_value(kv.group(2))
    return drills


def load_glossary(path: Path) -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []
    for line in path.read_text().splitlines():
        start = re.match(r"^- ([a-z_]+):\s*(.*)$", line)
        kv = re.match(r"^\s+([a-z_]+):\s*(.*)$", line)
        if start:
            entries.append({start.group(1): yaml_value(start.group(2))})
        elif kv and entries:
            entries[-1][kv.group(1)] = yaml_value(kv.group(2))
    return entries


def load_track(path: Path) -> dict[str, object]:
    """The parts of a track file the checks need: root and routes."""
    text = path.read_text()
    root = re.search(r"^root:\s*(\S+)", text, re.M)
    routes: list[dict[str, object]] = []
    in_routes = False
    key = None
    for line in text.splitlines():
        if re.match(r"^routes:", line):
            in_routes = True
            continue
        if in_routes and re.match(r"^\S", line):
            in_routes = False
        if not in_routes:
            continue
        rid = re.match(r"^\s+- id:\s*(\S+)", line)
        if rid:
            routes.append({"id": rid.group(1), "pages": []})
            continue
        kv = re.match(r"^\s+([a-z_]+):\s*(.*)$", line)
        if kv and routes:
            key = kv.group(1)
            if kv.group(2):
                routes[-1][key] = yaml_value(kv.group(2))
            continue
        item = re.match(r"^\s+-\s+(\S+)$", line)
        if item and routes and key == "pages":
            routes[-1]["pages"].append(item.group(1))
    return {"root": root.group(1) if root else None, "routes": routes}


def check_tracks(pages, errors: list[str], warnings: list[str]) -> None:
    known = set(pages)
    prereqs = {}
    for url, (_, _, fm) in pages.items():
        p = fm.get("prereqs") or []
        prereqs[url] = [p] if isinstance(p, str) and p else (p if isinstance(p, list) else [])

    # The prerequisite graph has no cycles.
    state: dict[str, int] = {}

    def visit(u: str, trail: list[str]) -> None:
        if state.get(u) == 2:
            return
        if state.get(u) == 1:
            errors.append(f"prerequisite cycle: {' -> '.join(trail + [u])}")
            return
        state[u] = 1
        for v in prereqs.get(u, []):
            if v in known:
                visit(v, trail + [u])
        state[u] = 2

    for u in prereqs:
        visit(u, [])

    def ancestors(u: str, acc: set[str]) -> set[str]:
        for v in prereqs.get(u, []):
            if v not in acc:
                acc.add(v)
                ancestors(v, acc)
        return acc

    for path in sorted((ROOT / "_data" / "tracks").glob("*.yml")):
        rel = path.relative_to(ROOT)
        track = load_track(path)
        if track["root"] not in known:
            errors.append(f"{rel}: root {track['root']} is not a page")
        for route in track["routes"]:
            pages_on = route["pages"]
            if pages_on == "all" or not pages_on:
                continue
            for u in pages_on:
                if u not in known:
                    errors.append(f"{rel}: route '{route['id']}' lists {u}, which does not exist")
            # Pages on a route are in an order that respects the
            # prerequisites between them (prerequisites off the route are fine).
            pos = {u: i for i, u in enumerate(pages_on)}
            for u in pages_on:
                for a in ancestors(u, set()):
                    if a in pos and pos[a] > pos[u]:
                        errors.append(f"{rel}: route '{route['id']}' puts {u} before {a}, which it builds on")


def lesson_numbers(track_text: str) -> dict[str, str]:
    """Address => number ("14.11") for a track that counts its lessons, in the order of
    _data/navigation.yml. The site build does the same in _plugins/lesson_numbers.rb."""
    skip = re.search(r"^numbering:\n  skip: \[(.*)\]", track_text, re.M)
    root = re.search(r"^root:\s*(\S+)", track_text, re.M)
    if not skip or not root:
        return {}
    unnumbered = {name.strip() for name in skip.group(1).split(",")}
    numbers: dict[str, str] = {}
    stage = lesson = 0
    for url in re.findall(r"^\s*url:\s*(\S+)", (ROOT / "_data" / "navigation.yml").read_text(encoding="utf-8"), re.M):
        parts = url.removeprefix(root.group(1)).strip("/").split("/") if url.startswith(root.group(1)) else []
        if len(parts) == 1 and parts[0]:
            stage, lesson = stage + 1, 0
        elif len(parts) == 2 and parts[1] not in unnumbered:
            lesson += 1
            numbers[url] = f"{stage}.{lesson}"
    return numbers


def check_lesson_numbers(pages, errors: list[str]) -> None:
    """Every "lesson 14.11" in the text of such a track exists, and where it is a link, the
    number is the one of the page it leads to."""
    for path in sorted((ROOT / "_data" / "tracks").glob("*.yml")):
        text = path.read_text(encoding="utf-8")
        numbers = lesson_numbers(text)
        if not numbers:
            continue
        root = re.search(r"^root:\s*(\S+)", text, re.M).group(1)
        known = set(numbers.values())
        for url, (page, body, _) in pages.items():
            if not url.startswith(root):
                continue
            rel = page.relative_to(ROOT)
            for number in re.findall(r"\b[Ll]essons?\s+(\d{1,2}\.\d{1,2})\b", body):
                if number not in known:
                    errors.append(f"{rel}: there is no lesson {number}")
            for number, target in re.findall(r"\[[Ll]esson\s+(\d{1,2}\.\d{1,2})\]\((/[^)#]+)", body):
                if numbers.get(target) != number:
                    errors.append(f"{rel}: 'lesson {number}' links to {target}, which is lesson {numbers.get(target)}")


PAPER_NOTES = ("problem", "idea", "impact", "read")


def check_families(pages, errors: list[str]) -> None:
    """The function plots share one list of families, so a new family with a name that is
    already in use would silently replace the picture of another page."""
    js = (VIZ / "function-plot.js").read_text(encoding="utf-8")
    block = js[js.index("const FAMILIES = {"):js.index("\nconst pick =")]
    names = re.findall(r'^  "?([\w-]+)"?: \{$', block, re.M)
    for name in {n for n in names if names.count(n) > 1}:
        errors.append(f"assets/js/viz/function-plot.js: the family '{name}' is there twice")
    users: dict[str, set[str]] = {}
    for path, text, _ in pages.values():
        for tag in re.findall(r'\{%\s*include\s+viz\.html\s[^%]*type="function-plot"[^%]*%\}', text):
            found = re.search(r'family="([^"]+)"', tag)
            users.setdefault(found.group(1) if found else "line", set()).add(str(path.relative_to(ROOT)))
    for name, where in sorted(users.items()):
        if name not in names:
            errors.append(f"{min(where)}: the family '{name}' is not in assets/js/viz/function-plot.js")
        if len(where) > 1 and any("/math/" in w for w in where):
            errors.append(f"{', '.join(sorted(where))}: both use the family '{name}'; give one of them a new name")


def check_papers(pages, errors: list[str]) -> None:
    papers = load_papers()
    used: set[str] = set()
    for url, (path, text, fm) in pages.items():
        rel = path.relative_to(ROOT)
        ids = re.findall(r'\{%\s*include\s+paper\.html\s+id="([^"]+)"', text)
        used |= set(ids)
        for pid in ids:
            if pid not in papers:
                errors.append(f"{rel}: paper '{pid}' is not in _data/papers.yml")
        listed = fm.get("papers")
        if listed is not None:
            listed = [listed] if isinstance(listed, str) else listed
            if set(listed) != set(ids):
                errors.append(f"{rel}: front matter papers: {sorted(set(listed))} does not match the paper.html includes {sorted(set(ids))}")
    for pid, p in papers.items():
        if pid not in used:
            errors.append(f"_data/papers.yml: '{pid}' is not explained on any page")
        for field in ("title", "authors", "year", "url"):
            if not p.get(field):
                errors.append(f"_data/papers.yml: '{pid}' has no {field}")
        # Every paper is explained: what was stuck, what it says, what it
        # changed and how to read it.
        missing = [f for f in PAPER_NOTES if not str(p.get(f) or "").strip()]
        if missing:
            errors.append(f"_data/papers.yml: '{pid}' has no notes for: {', '.join(missing)}")
        if p.get("tier") and p["tier"] != "landmark":
            errors.append(f"_data/papers.yml: '{pid}' has tier '{p['tier']}' (the only tier is landmark)")


def check_drills(pages, errors: list[str]) -> None:
    drills = load_drills()
    used: set[str] = set()
    for path, text, _ in pages.values():
        for did in re.findall(r'\{%\s*include\s+drill\.html\s+id="([^"]+)"', text):
            used.add(did)
            if did not in drills:
                errors.append(f"{path.relative_to(ROOT)}: exercise '{did}' is not in _data/drills.yml")
    for did, d in drills.items():
        where = f"_data/drills.yml: '{did}'"
        lines = d["lines"]
        if did not in used:
            errors.append(f"{where} is not on any page")
        missing = [key for key in ("ask", "done") if not d.get(key)]
        if missing or not all(line.get("text") for line in lines):
            errors.append(f"{where} needs {', '.join(missing) or 'a text for every line'}")
        if d.get("kind") in ("pick", "flaw"):
            if sum("right" in line for line in lines) != 1:
                errors.append(f"{where}: exactly one line is marked with right: true")
            if not all(line.get("reply") for line in lines):
                errors.append(f"{where}: every line needs a reply, the wrong ones most of all")
        elif d.get("kind") == "order":
            ids = [line.get("id") for line in lines]
            if sorted(map(str, d.get("mixed", []))) != sorted(map(str, ids)) or d.get("mixed") == ids:
                errors.append(f"{where}: mixed needs the id of every line once, in another order")
            said: set[object] = set()
            for line in lines:
                if line.get("reply"):
                    continue  # it does not belong in the argument
                if not set(line.get("after", [])) <= said:
                    errors.append(f"{where}: line '{line.get('id')}' stands before a line that it builds on (after)")
                said.add(line.get("id"))
        elif d.get("kind") == "sort":
            bins = d.get("bins") or {}
            if len(bins) < 2 or not all(line.get("bin") in bins and line.get("reply") for line in lines):
                errors.append(f"{where}: sort needs at least two bins, and for every line a bin and a reply")
        else:
            errors.append(f"{where}: unknown kind '{d.get('kind')}' (one of pick, flaw, order, sort)")


def bold_phrases(text: str) -> set[str]:
    # Code is not prose: `x ** 2` in a program must not pair with a later **.
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    text = re.sub(r"`[^`\n]*`", "", text)
    return {re.sub(r"\s+", " ", b).strip().strip(".:,;").lower() for b in re.findall(r"\*\*([^*]+?)\*\*", text)}


def check_home(pages, errors: list[str]) -> None:
    """The home page: its links, its routes, and a drawing and a sign for every track it describes."""
    rel = "_data/home.yml"
    text = (ROOT / rel).read_text()
    for url in re.findall(r"^\s+(?:- )?(?:url|lesson): (\S+)", text, re.M) + re.findall(r"^  (/\S+/):$", text, re.M):
        if url not in pages:
            errors.append(f"{rel} links to {url}, but no page has that URL")
    for track, route in re.findall(r"^    track: (\S+)\n    route: (\S+)", text, re.M):
        path = ROOT / "_data" / "tracks" / f"{track}.yml"
        routes = load_track(path)["routes"] if path.exists() else []
        if not any(r["id"] == route and re.search(r"\babout [\d.]+ hours", str(r.get("blurb")), re.I) for r in routes):
            errors.append(f"{rel}: _data/tracks/{track}.yml has no route '{route}' whose blurb says 'about <n> hours'")
    scenes = (ROOT / "assets" / "js" / "home-drawings.js").read_text()
    signs = (ROOT / "_includes" / "home-sign.html").read_text()
    for name in re.findall(r"^    drawing: (\S+)", text, re.M):
        if f"\n  {name}: {{ scene:" not in scenes:
            errors.append(f"{rel}: drawing '{name}' is not in assets/js/home-drawings.js")
        if f'when "{name}"' not in signs:
            errors.append(f"{rel}: drawing '{name}' has no sign in _includes/home-sign.html")


def check_glossaries(pages, errors: list[str], warnings: list[str]) -> None:
    for path in sorted((ROOT / "_data" / "glossary").glob("*.yml")):
        rel = path.relative_to(ROOT)
        track = path.stem
        entries = load_glossary(path)
        known_terms: set[str] = set()
        for e in entries:
            forms = [str(e.get("term", ""))] + list(e.get("also") or []) + list(e.get("local") or [])
            known_terms |= {f.lower() for f in forms}
            home = e.get("home")
            if not str(home).startswith(f"/{track}/") or home not in pages:
                errors.append(f"{rel}: '{e.get('term')}' has home {home}, which is not a page in the {track} track")
                continue
            if not e.get("definition"):
                errors.append(f"{rel}: '{e.get('term')}' has no definition")
            body = pages[home][1].split("\n---\n", 1)[-1]
            bolds = bold_phrases(body)
            # The term, or one of its forms, is a whole word inside some bold phrase.
            if not any(re.search(rf"(?<![\w-]){re.escape(f.lower())}(?![\w-])", b) for f in forms if f for b in bolds):
                errors.append(f"{rel}: '{e.get('term')}' is not in bold on its home page {home}")
        # Hint, not a failure: short bold phrases in the teaching sections
        # that are not glossary terms, so an author sees new terms.
        hints = 0
        for url, (p, text, fm) in pages.items():
            if not url.startswith(f"/{track}/") or page_kind(p, fm) not in ("concept", "network", "tool", "playbook"):
                continue
            body = text.split("\n---\n", 1)[-1]
            for sec in ("Building the idea", "Build it by hand"):
                for b in bold_phrases(h2_section(body, re.escape(sec))):
                    if len(b.split()) <= 4 and b not in known_terms:
                        hints += 1
                        if "--glossary-hints" in sys.argv:
                            warnings.append(f"{p.relative_to(ROOT)}: bold phrase '{b}' is not a glossary term")
        if hints and "--glossary-hints" not in sys.argv:
            warnings.append(f"{rel}: {hints} short bold phrases in teaching sections are not glossary terms (run with --glossary-hints to list them)")


def page_url(path: Path, fm: dict[str, object]) -> str:
    if fm.get("permalink"):
        return str(fm["permalink"])
    rel = path.relative_to(DOCS).with_suffix("")
    # Mirrors the collection permalink (/:path/). Jekyll does not drop
    # "index" here, so index pages need an explicit permalink.
    return "/" + "/".join(rel.parts) + "/"


def nav_urls() -> list[str]:
    text = (ROOT / "_data" / "navigation.yml").read_text()
    return re.findall(r"url:\s*(\S+)", text)


def main() -> int:
    strict = "--strict" in sys.argv
    errors: list[str] = []
    warnings: list[str] = []
    pending: list[str] = []

    pages = {}
    for path in sorted(DOCS.rglob("*.md")):
        text = path.read_text()
        fm = front_matter(text)
        pages[page_url(path, fm)] = (path, text, fm)
        # A colon followed by a space inside an unquoted value is invalid
        # YAML, and Jekyll then silently renders the page without a layout.
        head = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        for line in head.group(1).splitlines() if head else []:
            kv = re.match(r"^([A-Za-z_]+):\s+([^\"'\[{|>].*)$", line)
            if kv and ": " in kv.group(2):
                errors.append(f"{path.relative_to(ROOT)}: front matter '{kv.group(1)}' contains ': '; wrap the value in quotes")

    known = set(pages) | {"/"}
    nav = nav_urls()
    for url in nav:
        if url not in known:
            errors.append(f"navigation.yml links to {url}, but no page has that URL")
    for url in re.findall(r"^\s*read_before:\s*(\S+)", (ROOT / "_data" / "navigation.yml").read_text(), re.M):
        if url not in nav:
            errors.append(f"navigation.yml: read_before points at {url}, which is not in the navigation")
    for url, (path, _, _) in pages.items():
        if url not in nav:
            errors.append(f"{path.relative_to(ROOT)} is not listed in _data/navigation.yml")

    # A page of the site must not lead to a track that is left out of it.
    config = (ROOT / "_config.yml").read_text()
    listed = re.search(r"^hidden_tracks:\n((?:  - .*\n)*)", config, re.M)
    hidden = tuple(f"/{name}/" for name in re.findall(r"- (\S+)", listed.group(1))) if listed else ()
    for root in hidden:
        if f"\n  - _docs{root.rstrip('/')}\n" not in config:
            errors.append(f"_config.yml hides {root} from the menus, but does not list _docs{root.rstrip('/')} under exclude")
    for url, (path, text, _) in pages.items():
        for root in hidden:
            if not url.startswith(root) and re.search(rf"(?:\]\(|['\"]|^  - ){re.escape(root)}", text, re.M):
                errors.append(f"{path.relative_to(ROOT)} links to {root}, a track that _config.yml hides")

    for url, (path, text, fm) in pages.items():
        rel = path.relative_to(ROOT)
        for field in ("prereqs", "next"):
            links = fm.get(field) or []
            if isinstance(links, str):
                links = [links] if links else []
            for link in links:
                if link not in known:
                    errors.append(f"{rel}: {field} points at {link}, which does not exist")

        for viz in re.findall(r'\{%\s*include\s+viz\.html\s+type="([a-z0-9-]+)"', text):
            if not (VIZ / f"{viz}.js").exists():
                errors.append(f"{rel}: visual type '{viz}' has no assets/js/viz/{viz}.js")

        for fig in re.findall(r'\{%\s*include\s+figure\.html\s+name="([a-z0-9-]+)"', text):
            if not (ROOT / "_includes" / "figures" / "math" / f"{fig}.svg").exists():
                errors.append(f"{rel}: figure '{fig}' has no _includes/figures/math/{fig}.svg (define it in scripts/math_figures/ and run scripts/export_math_figures.py)")

        # kramdown reads a paragraph whose first line holds a "|" as a table,
        # also when the bar stands inside $$...$$. Then |x| < 3 becomes a
        # table with three cells. \lvert x \rvert is safe everywhere.
        if rel.parts[1] == "math":
            prose = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
            for span in re.findall(r"\$\$(.*?)\$\$", prose, flags=re.S):
                if re.search(r"(?<!\\)\|", span):
                    errors.append(f"{rel}: a bare '|' in the formula $${span.strip()[:50]}$$; write \\lvert x \\rvert (or \\mid), because kramdown takes the bar for a table")
                    break

        # Jekyll runs Liquid over code blocks too, so "{{" or "{%" in code
        # (a Go or Rust literal like []Point{{1, 2}}) breaks the build.
        # Code inside {% raw %} ... {% endraw %} is safe.
        no_raw = re.sub(r"\{% raw %\}.*?\{% endraw %\}", "", text, flags=re.S)
        for block in re.findall(r"^```[a-z]*\n(.*?)^```", no_raw, flags=re.S | re.M):
            for n, line in enumerate(block.splitlines(), 1):
                if "{{" in line or "{%" in line:
                    errors.append(f"{rel}: code block line '{line.strip()}' contains '{{{{' or '{{%', which Liquid will try to run. Add a space ('{{ {{') or a line break, or wrap the tabs in raw tags.")
                    break

        # kramdown keeps the backslash of \| inside a code span in a table.
        for line in text.splitlines():
            if line.startswith("|") and re.search(r"`[^`]*\\\|[^`]*`", line):
                errors.append(f"{rel}: table cell has \\| inside backticks, which renders with the backslash. Use <code>a &#124; b</code>.")
                break

        kind = page_kind(path, fm)
        if kind and kind not in KINDS:
            errors.append(f"{rel}: unknown kind '{kind}' (one of {', '.join(KINDS)})")
            continue
        if fm.get("as_of"):
            m = re.match(r"^(\d{4})-(\d{2})$", str(fm["as_of"]))
            if not m:
                errors.append(f"{rel}: as_of must look like 2026-12")
            else:
                today = datetime.date.today()
                age = (today.year - int(m.group(1))) * 12 + today.month - int(m.group(2))
                if age > 12:
                    warnings.append(f"{rel}: as_of {fm['as_of']} is {age} months old; re-check the dated facts")
        if not kind or kind == "list":
            continue
        if not fm.get("level"):
            pending.append(str(rel))
            continue
        if not fm.get("description"):
            errors.append(f"{rel}: front matter needs a description")

        body = text.split("\n---\n", 1)[-1]
        # Ignore headings inside fenced code.
        body_no_code = re.sub(r"^```.*?^```", "", body, flags=re.S | re.M)
        # check_examples.py only runs programs with an entry point, so a
        # Python program without one would silently go untested.
        py = re.search(r'data-lang="python".*?```python\n(.*?)```', text, re.S)
        if complete_program(text) is None and py and "print(" in py.group(1) and 'if __name__ == "__main__":' not in py.group(1):
            errors.append(f'{rel}: the first Python tab needs an `if __name__ == "__main__":` block so check_examples.py runs it')
        if kind == "guide":
            check_sections(rel, body_no_code, GUIDE_SECTIONS, errors)
            continue
        if kind == "library":
            check_sections(rel, body_no_code, LIBRARY_SECTIONS, errors)
            continue
        if kind == "survey":
            check_sections(rel, body_no_code, SURVEY_SECTIONS, errors)
            if not fm.get("as_of"):
                errors.append(f"{rel}: survey pages need as_of in front matter")
            continue
        if kind == "tool":
            check_sections(rel, body_no_code, TOOL_SECTIONS, errors)
            if not (ROOT / "_data" / "nettools" / f"{fm.get('tool')}.yml").exists():
                errors.append(f"{rel}: tool pages name their data file in front matter (tool: ping reads _data/nettools/ping.yml)")
            continue
        if kind == "playbook":
            check_sections(rel, body_no_code, PLAYBOOK_SECTIONS, errors)
            continue
        if kind == "lesson":
            check_lesson(rel, text, body, body_no_code, errors)
            continue
        if kind == "practice":
            check_problems(rel, body, "on the page", 1, errors)
            continue
        if kind in ("concept", "network"):
            check_sections(rel, body_no_code, CONCEPT_SECTIONS if kind == "concept" else NETWORK_SECTIONS, errors)
            if "include viz.html" not in text:
                errors.append(f"{rel}: concept pages need an interactive visual ({{% include viz.html ... %}})")
            for lang in ("pseudocode", "python"):
                if f'data-lang="{lang}"' not in text:
                    errors.append(f"{rel}: 'In code' is missing a {lang} tab")
            check_build_by_hand(rel, text, body, errors)
            continue

        check_sections(rel, body_no_code, TOPIC_SECTIONS if kind == "topic" else TECHNIQUE_SECTIONS, errors)
        if "include viz.html" not in text:
            errors.append(f"{rel}: {kind} pages need an interactive visual ({{% include viz.html ... %}})")
        for lang in ("python", "rust", "go"):
            if f'data-lang="{lang}"' not in text:
                errors.append(f"{rel}: implementation is missing a {lang} tab")
        if MAIN_GUARD not in h2_section(body, r"Practice\b"):
            errors.append(f"{rel}: the exercises under 'Practice' need a solution: a complete Python program in a details block")
        if kind == "technique":
            if '<div class="recipe"' not in body:
                errors.append(f'{rel}: technique pages need a recipe card (<div class="recipe" markdown="1">)')
            continue
        # Extensions live under "Practice" on topic pages.
        check_build_by_hand(rel, text, body, errors, closing=("Check it",))

    check_papers(pages, errors)
    check_families(pages, errors)
    check_drills(pages, errors)
    check_home(pages, errors)
    check_glossaries(pages, errors, warnings)
    check_tracks(pages, errors, warnings)
    check_lesson_numbers(pages, errors)

    for p in pending:
        print(f"not yet migrated: {p}")
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    if strict and pending:
        errors.append("unmigrated pages present")
    print(f"\n{len(pages)} pages, {len(pending)} not yet migrated, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
