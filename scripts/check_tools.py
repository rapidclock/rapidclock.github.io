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
import re
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "_data" / "nettools"
NEEDED = ("name", "short", "question", "layer", "root", "get", "versions", "example", "tasks", "options", "see")
TASK_KEYS = {"group", "want", "linux", "macos", "linux_note", "macos_note", "note"}
OPTION_KEYS = {"group", "commands", "values", "arity", "flag", "long", "arg", "optional", "only", "does", "linux", "macos", "eg"}


def commands(tool: dict) -> list[tuple[str, str]]:
    """Every command of this tool, with the system it is meant for."""
    out = [(tool["example"], "macos" if tool.get("macos_only") else "linux")]
    for task in tool["tasks"]:
        linux, macos = task.get("linux"), task.get("macos", task.get("linux"))
        out += [(cmd, os) for cmd, os in ((linux, "linux"), (macos, "macos")) if cmd and cmd != "none"]
    for option in tool["options"]:
        if option.get("eg"):
            out.append((option["eg"], option.get("only") or "linux"))
    return out


def lesson_commands(path: pathlib.Path, tool: dict) -> list[tuple[str, str]]:
    """Also exercise runnable Bash examples in the expanded Learn views."""
    if path.stem not in {"ss", "netstat", "dscacheutil", "curl", "tcpdump", "wireshark", "dig"}:
        return []
    page = ROOT / "_docs" / "networking" / "tools" / path.with_suffix(".md").name
    names = {tool["name"], *tool.get("aliases", [])}
    out = []
    source = page.read_text()
    for match in re.finditer(r"```bash\n(.*?)\n```", source, re.S):
        block = match.group(1)
        # The OS tab may contain explanatory paragraphs before the command.
        prefix = source[:match.start()]
        os = "macos" if tool.get("macos_only") or prefix.rfind('data-lang="macos"') > prefix.rfind("</div>") else "linux"
        for line in block.replace("\\\n", " ").splitlines():
            if line.removeprefix("sudo ").partition(" ")[0] in names:
                out.append((line, os))
    return out


def shape(path: pathlib.Path, tool: dict) -> list[str]:
    errors = [f"{path.name}: '{key}' is missing" for key in NEEDED if key not in tool]
    system = "macos" if tool.get("macos_only") else "linux"
    if set(tool.get("alias_notes", {})) - set(tool.get("aliases", [])):
        errors.append(f"{path.name}: alias_notes must describe known aliases")
    for task in tool.get("tasks", []):
        if not {"want", system} <= task.keys() or task.keys() - TASK_KEYS:
            errors.append(f"{path.name}: task {task.get('want')!r} needs want and {system}, and may only have {sorted(TASK_KEYS)}")
        for os in ("linux", "macos"):
            if task.get(os) == "none" and os == "linux" and "linux_note" not in task:
                errors.append(f"{path.name}: task {task['want']!r} says none for Linux without a linux_note")
    for option in tool.get("options", []):
        if "flag" not in option or not {"does", "linux", "macos"} & option.keys() or option.keys() - OPTION_KEYS:
            errors.append(f"{path.name}: option {option.get('flag')!r} needs flag and does, and may only have {sorted(OPTION_KEYS)}")
        if "arity" in option and (not option.get("arg") or option["arity"] != 2 or option.get("optional")):
            errors.append(f"{path.name}: arity 2 needs a required pair of arguments")
        if "values" in option and (not option.get("arg") or not isinstance(option["values"], dict)
                                   or not all(isinstance(v, str) for v in option["values"].values())):
            errors.append(f"{path.name}: values needs an option argument and a map of explanations")
        if option.get("only") not in (None, "linux", "macos"):
            errors.append(f"{path.name}: option {option['flag']!r}: only is linux or macos")
    for entry in tool.get("options", []) + tool.get("words", []):
        if "commands" in entry:
            names = entry["commands"]
            if not isinstance(names, list) or not names or set(names) - {tool["name"], *tool.get("aliases", [])}:
                errors.append(f"{path.name}: invalid command scope {names!r}")
    return errors


def cases() -> list[str]:
    """The two sets of case files: every case has recordings, a known cause and a proof."""
    return case_set("netcases", "net-cases") + case_set("guardcases", "net-guard-cases")


def case_set(name: str, folder: str) -> list[str]:
    data = yaml.safe_load((ROOT / "_data" / f"{name}.yml").read_text())
    errors = [f"repairs: {cause!r} is not in causes" for cause in data["repairs"] if cause not in data["causes"]]
    errors += [f"{name}, signs: {cause!r} is not in causes" for cause in data.get("signs", {}) if cause not in data["causes"]]
    for case in data["cases"]:
        path = ROOT / "assets" / "data" / folder / f"{case['id']}.json"
        if case["cause"] not in data["causes"]:
            errors.append(f"case {case['id']}: cause {case['cause']!r} is not in causes")
        if not path.exists():
            errors.append(f"case {case['id']}: no recordings at {path.relative_to(ROOT)}")
            continue
        recorded = json.loads(path.read_text())
        for command, _ in case["proof"]:
            if command not in recorded:
                errors.append(f"case {case['id']}: the proof uses {command!r}, which was not recorded")
        for command in {c for _, ids in data.get("groups", []) for c in ids} - set(recorded):
            errors.append(f"case {case['id']}: the menu offers {command!r}, which was not recorded")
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
            companions = []
            for name in tool.get("companions", []):
                partner = DATA / f"{name}.yml"
                if not partner.is_file():
                    errors.append(f"{path.name}: unknown companion {name}")
                else:
                    companions.append(yaml.safe_load(partner.read_text()))
            jobs.append({"tool": tool, "companions": companions, "cmds": commands(tool) + lesson_commands(path, tool)})
    script = ROOT / "scripts" / "check_explainer.mjs"
    done = subprocess.run(["node", str(script)], input=json.dumps(jobs), capture_output=True, text=True, check=False)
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
