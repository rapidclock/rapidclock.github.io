#!/usr/bin/env python3
"""Check the Cybersecurity workbook's printed commands and case evidence.

Run alongside check_examples.py (which runs the complete Python programs).
Requires PyYAML, also used by the other case checks.
"""
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys

import yaml


ROOT = Path(__file__).resolve().parents[1]
TRACK = ROOT / "_docs/cybersecurity"
LAB = ROOT / "assets/labs/harbor.py"


def check_commands():
    # Expected results from the lessons, in order of appearance. A number
    # checks row count, a string the first column, and a list exact rows.
    expected = {
        "lab": [7, 20, ["e12 | 09:06 | a2"], ["R4 | new | 1200"],
                ["09:03 | e09 | login | ok", "09:04 | e10 | forward | ok",
                 "09:05 | e11 | export | denied", "09:06 | e12 | receipt | ok",
                 "09:07 | e13 | revoke | ok", "09:08 | e14 | receipt | denied"],
                ["app | 6", "id | 11", "mail | 3"]],
        "inventory": [5, 6, "kiosk preview", "desk"],
        "permissions": [["tom | refund"], "al lea"],
        "sessions": ["e09 e10 e11 e12 e13 e14 e15", ["e10 | rule7 | outside | 0", "e14 | R4 | new | 0",
                         "e15 | M8 | outside | 800"]],
        "paths": [["preview | 445 | 120", "web | 445 | 7600"]],
        "processes": [5, ["worker | viewer | 380", "backup | session | 440"]],
        "patches": ["kiosk preview web"],
        "telemetry": ["e10 e11", "e09 e10 e11 e12 e13", ["e09 | 4"]],
        "thresholds": ["C D E H"],
        "hunt": ["e09 e10 e11 e12 e13 e14 e15", ["e15 | M8 | 800"]],
    }
    total = 0
    for path in TRACK.rglob("*.md"):
        commands = re.findall(r"^python3 harbor\.py(?: .*)?$", path.read_text(), re.M)
        if not commands:
            continue
        answers = expected.pop(path.stem)
        assert len(commands) == len(answers), path
        for command, answer in zip(commands, answers):
            args = shlex.split(command)[2:]
            output = subprocess.check_output([sys.executable, LAB, *args], text=True)
            rows = output.splitlines()[1 if args else 0:]
            if isinstance(answer, int):
                actual = len(rows)
            elif isinstance(answer, str):
                actual = " ".join(row.split(" | ")[0] for row in rows)
            else:
                actual = rows
            assert actual == answer, (command, actual, answer)
            total += 1
    assert not expected, f"Missing examples for {list(expected)}"
    return total


def check_cases():
    data = yaml.safe_load((ROOT / "_data/securitycases.yml").read_text())
    folder = ROOT / "assets/data/security-cases"
    choices = {item for _, items in data["groups"] for item in items}
    ids = [case["id"] for case in data["cases"]]
    assert len(ids) == len(set(ids))
    assert set(ids) == {p.stem for p in folder.glob("*.json")}
    assert set(data["causes"]) == set(data["signs"])
    labels = {}
    for case in data["cases"]:
        name = case["id"]
        records = json.loads((folder / f"{name}.json").read_text())
        assert set(records) == choices, name
        for key, (label, body) in records.items():
            assert label and body and labels.setdefault(key, label) == label, name
        assert case["cause"] in data["causes"] and case["level"] in (1, 2, 3)
        assert case["fix"] and case["lesson"] and case["hints"] and case["proof"]
        for key, reason in case["proof"]:
            assert key in records and reason, name
    return len(ids)


if __name__ == "__main__":
    print(f"Checked {check_commands()} Harbor commands and {check_cases()} cases.")
