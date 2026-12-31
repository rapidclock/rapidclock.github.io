#!/usr/bin/env python3
"""Recompute the answers of the Mathematics track.

    python3 scripts/check_math.py                    # every page of the track
    python3 scripts/check_math.py algebra-refresher  # pages whose URL contains this

For every lesson and practice page under _docs/math/ there is a function in
scripts/math_answers/stage_NN.py that computes the page's answers again (see
the package's docstring). This script runs them and fails when

  * a computed check is false,
  * the text that a check says is on the page is not in that problem's solution,
  * a numbered problem of a page has no check at all.

Needs sympy.
"""

from __future__ import annotations

import importlib
import re
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import math_answers  # noqa: E402
from validate_content import DOCS, ROOT, front_matter, h2_section, page_kind, page_url, problems  # noqa: E402


# How a formula is broken into lines, and the gaps in it, say nothing about the answer.
LAYOUT = re.compile(r"\\begin\{aligned\}|\\end\{aligned\}|\\\\(?:\[\d+pt\])?|(?<!\\)&|\\q?quad\b|\{\}|\s+")


def squeeze(text: str) -> str:
    return LAYOUT.sub("", text)


def main() -> int:
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    for path in sorted((Path(__file__).resolve().parent / "math_answers").glob("stage_*.py")):
        importlib.import_module(f"math_answers.{path.stem}")

    failures = 0
    seen: set[str] = set()
    pages = 0
    checks = 0
    for path in sorted((DOCS / "math").rglob("*.md")):
        text = path.read_text()
        fm = front_matter(text)
        kind = page_kind(path, fm)
        if kind not in ("lesson", "practice"):
            continue
        url = page_url(path, fm)
        seen.add(url)
        if only and not any(part in url for part in only):
            continue
        pages += 1
        rel = path.relative_to(ROOT)
        body = text.split("\n---\n", 1)[-1]
        found = dict(problems(h2_section(body, r"Your turn\b") if kind == "lesson" else body))
        fn = math_answers.PAGES.get(url)
        if fn is None:
            failures += 1
            print(f"FAIL {rel}: no function in scripts/math_answers/ checks {url}")
            continue
        answers = math_answers.Answers()
        try:
            fn(answers)
        except Exception:
            failures += 1
            print(f"FAIL {rel}: the checks stopped with an error\n{traceback.format_exc(limit=-2)}")
            continue
        wrong: list[str] = []
        covered = set(answers.in_words)
        whole = squeeze(body)
        for ident, good, says in answers.items:
            checks += 1
            if isinstance(ident, int):
                covered.add(ident)
            if not good:
                wrong.append(f"check {ident!r} is false")
            if isinstance(ident, int) and ident not in found:
                wrong.append(f"check {ident!r}: the page has no problem {ident}")
                continue
            where = squeeze(found[ident].split('<details class="check"', 1)[-1]) if isinstance(ident, int) else whole
            for phrase in says:
                if squeeze(phrase) not in where:
                    place = f"the solution of problem {ident}" if isinstance(ident, int) else "the page"
                    wrong.append(f"check {ident!r}: {place} does not say {phrase!r}")
        for n in sorted(set(found) - covered):
            wrong.append(f"problem {n} has no check (compute its answer, or mark it with a.words({n}))")
        for n in sorted(answers.in_words - set(found)):
            wrong.append(f"a.words({n}): the page has no problem {n}")
        if wrong:
            failures += 1
            print(f"FAIL {rel}")
            for w in wrong:
                print(f"     {w}")
        else:
            print(f"ok   {rel}: {len(found)} problems, {len(answers.items)} checks")

    for url in sorted(set(math_answers.PAGES) - seen):
        failures += 1
        print(f"FAIL scripts/math_answers: checks for {url}, which is not a lesson or practice page")
    print(f"\n{pages} pages, {checks} checks, {failures} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
