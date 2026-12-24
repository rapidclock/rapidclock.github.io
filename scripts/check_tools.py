#!/usr/bin/env python3
"""Check the reference data of the tool pages (_data/nettools/*.yml) and the
case files (_data/netcases.yml).

Every command in "I want to", every option example and the page's sample
command are taken apart by the same code that the page uses in the browser
(assets/js/explain-core.js). A piece that it cannot explain is an error: the
option is missing from the list, or the command has a typing mistake.

Every case file must have its recordings in assets/data/net-cases/, a cause
that is on the list, and a proof made of commands that were recorded.

Needs PyYAML and Node.  Usage: python3 scripts/check_tools.py [tool ...]
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "_data" / "nettools"
NEEDED = ("name", "short", "question", "layer", "root", "get", "versions", "example", "tasks", "options", "see")
TASK_KEYS = {"group", "want", "linux", "macos", "linux_note", "macos_note", "note"}
OPTION_KEYS = {"group", "flag", "long", "arg", "optional", "only", "does", "linux", "macos", "eg"}

RUNNER = """
import { explain } from "%s";
let text = "";
for await (const chunk of process.stdin) text += chunk;
const out = [];
for (const { tool, cmds } of JSON.parse(text))
  for (const [cmd, os] of cmds)
    out.push([tool.name, cmd, os, explain(cmd, tool, os).filter((p) => p.kind === "unknown").map((p) => p.text)]);
console.log(JSON.stringify(out));
"""


def commands(tool: dict) -> list[tuple[str, str]]:
    """Every command of this tool, with the system it is meant for."""
    out = [(tool["example"], "linux")]
    for task in tool["tasks"]:
        linux, macos = task.get("linux"), task.get("macos", task.get("linux"))
        out += [(cmd, os) for cmd, os in ((linux, "linux"), (macos, "macos")) if cmd != "none"]
    for option in tool["options"]:
        if option.get("eg"):
            out.append((option["eg"], option.get("only") or "linux"))
    return out


def shape(path: pathlib.Path, tool: dict) -> list[str]:
    errors = [f"{path.name}: '{key}' is missing" for key in NEEDED if key not in tool]
    for task in tool.get("tasks", []):
        if not {"want", "linux"} <= task.keys() or task.keys() - TASK_KEYS:
            errors.append(f"{path.name}: task {task.get('want')!r} needs want and linux, and may only have {sorted(TASK_KEYS)}")
        for os in ("linux", "macos"):
            if task.get(os) == "none" and os == "linux" and "linux_note" not in task:
                errors.append(f"{path.name}: task {task['want']!r} says none for Linux without a linux_note")
    for option in tool.get("options", []):
        if "flag" not in option or not {"does", "linux", "macos"} & option.keys() or option.keys() - OPTION_KEYS:
            errors.append(f"{path.name}: option {option.get('flag')!r} needs flag and does, and may only have {sorted(OPTION_KEYS)}")
        if option.get("only") not in (None, "linux", "macos"):
            errors.append(f"{path.name}: option {option['flag']!r}: only is linux or macos")
    return errors


def cases() -> list[str]:
    """The case files: every case has recordings, a known cause and a proof."""
    data = yaml.safe_load((ROOT / "_data" / "netcases.yml").read_text())
    errors = [f"repairs: {cause!r} is not in causes" for cause in data["repairs"] if cause not in data["causes"]]
    for case in data["cases"]:
        path = ROOT / "assets" / "data" / "net-cases" / f"{case['id']}.json"
        if case["cause"] not in data["causes"]:
            errors.append(f"case {case['id']}: cause {case['cause']!r} is not in causes")
        if not path.exists():
            errors.append(f"case {case['id']}: no recordings at {path.relative_to(ROOT)}")
            continue
        recorded = json.loads(path.read_text())
        for command, _ in case["proof"]:
            if command not in recorded:
                errors.append(f"case {case['id']}: the proof uses {command!r}, which was not recorded")
    return errors


def main() -> int:
    paths = [DATA / f"{name}.yml" for name in sys.argv[1:]] or sorted(DATA.glob("*.yml"))
    errors: list[str] = []
    jobs = []
    for path in paths:
        tool = yaml.safe_load(path.read_text())
        problems = shape(path, tool)
        errors += problems
        if not problems:
            jobs.append({"tool": tool, "cmds": commands(tool)})
    script = RUNNER % (ROOT / "assets" / "js" / "explain-core.js").as_uri()
    done = subprocess.run(["node", "--input-type=module", "-e", script], input=json.dumps(jobs), capture_output=True, text=True, check=False)
    if done.returncode:
        print(done.stderr)
        return 1
    results = json.loads(done.stdout)
    for name, cmd, os, unknown in results:
        if unknown:
            errors.append(f"{name} ({os}): cannot explain {', '.join(map(repr, unknown))} in: {cmd}")
    if len(sys.argv) == 1:
        errors += cases()
    for error in errors:
        print("error:", error)
    print(f"{len(paths)} tools, {len(results)} commands explained, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
