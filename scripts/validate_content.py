#!/usr/bin/env python3
"""Content checks for the CS Cookbook.

Checks that run on every page:
  * every page in _data/navigation.yml exists, and every page is in the nav
  * `prereqs:` and `next:` front matter point at real pages
  * every `{% include viz.html type="x" %}` has assets/js/viz/x.js

Checks for topic pages (Data Structures and Algorithms leaf pages that have
`level:` in front matter, which marks them as written to the current template):
  * required sections are present, in order
  * an interactive visual is included
  * code tabs cover Python, Rust and Go

Pages without `level:` are reported as "not yet migrated" and do not fail the
run unless --strict is passed.
"""

from __future__ import annotations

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
    ("Try it yourself", r"^## Try it yourself\b"),
    ("Cost", r"^## (Operations and their cost|Cost)\b"),
    ("Implementation", r"^## Implementation\b"),
    ("Where it is used", r"^## Where\b"),
    ("When to use it", r"^## (When|Choosing)\b"),
    ("Drawbacks", r"^## Drawbacks\b"),
    ("What to use instead", r"^## What to use instead\b"),
    ("Check yourself", r"^## Check yourself\b"),
]
TOPIC_ROOTS = ("data-structures", "algorithms")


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
    for url, (path, _, _) in pages.items():
        if url not in nav:
            errors.append(f"{path.relative_to(ROOT)} is not listed in _data/navigation.yml")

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

        # Jekyll runs Liquid over code blocks too, so "{{" or "{%" in code
        # (a Go or Rust literal like []Point{{1, 2}}) breaks the build.
        for block in re.findall(r"^```[a-z]*\n(.*?)^```", text, flags=re.S | re.M):
            if "{% raw %}" in block:
                continue
            for n, line in enumerate(block.splitlines(), 1):
                if "{{" in line or "{%" in line:
                    errors.append(f"{rel}: code block line '{line.strip()}' contains '{{{{' or '{{%', which Liquid will try to run. Add a space ('{{ {{') or a line break.")
                    break

        is_topic = path.name != "index.md" and path.relative_to(DOCS).parts[0] in TOPIC_ROOTS
        if not is_topic:
            continue
        if not fm.get("level"):
            pending.append(str(rel))
            continue

        body = text.split("\n---\n", 1)[-1]
        # Ignore headings inside fenced code.
        body_no_code = re.sub(r"^```.*?^```", "", body, flags=re.S | re.M)
        last = -1
        for label, pattern in TOPIC_SECTIONS:
            m = re.search(pattern, body_no_code, re.M)
            if not m:
                errors.append(f"{rel}: missing section '{label}'")
                continue
            if m.start() < last:
                errors.append(f"{rel}: section '{label}' is out of order")
            last = m.start()
        if "include viz.html" not in text:
            errors.append(f"{rel}: topic pages need an interactive visual ({{% include viz.html ... %}})")
        for lang in ("python", "rust", "go"):
            if f'data-lang="{lang}"' not in text:
                errors.append(f"{rel}: implementation is missing a {lang} tab")
        # check_examples.py only runs programs with an entry point, so a
        # Python tab without one would silently go untested.
        py = re.search(r'data-lang="python".*?```python\n(.*?)```', text, re.S)
        if py and 'if __name__ == "__main__":' not in py.group(1):
            errors.append(f'{rel}: the Python tab needs an `if __name__ == "__main__":` block so check_examples.py runs it')
        if not fm.get("description"):
            errors.append(f"{rel}: front matter needs a description")

    for p in pending:
        print(f"not yet migrated: {p}")
    for e in errors:
        print(f"error: {e}")
    if strict and pending:
        errors.append("unmigrated pages present")
    print(f"\n{len(pages)} pages, {len(pending)} not yet migrated, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
