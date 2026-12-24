#!/usr/bin/env python3
"""Check the case files of the lamp shop (_data/dscases.yml), or record them again.

    python3 scripts/check_ds_cases.py            are the recordings what the shop prints today?
    python3 scripts/check_ds_cases.py --write    record them again, after a change of the shop

Every case is one hour in assets/labs/lampshop.py with the fault `cause`. The shop uses its own
dice, so the same fault always gives the same hour. What stands in `backticks` in a proof must
stand in the recorded screen, so that text and numbers can't drift apart.
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SHOP = ROOT / "assets" / "labs" / "lampshop.py"
DATA = ROOT / "_data" / "dscases.yml"
RECORDED = ROOT / "assets" / "data" / "ds-cases"


def shop():
    spec = importlib.util.spec_from_file_location("lampshop", SHOP)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def play(cause: str) -> str:
    lab = shop()
    screens = lab.Screens(lab.Shop(cause).play()).all()
    return json.dumps(screens, indent=1, ensure_ascii=False) + "\n"


def check(data: dict, recorded: dict[str, dict]) -> list[str]:
    errors = []
    causes, faults = data["causes"], shop().FAULTS
    menu = [look for group in data["groups"] for look in group[1]]
    for name in causes.keys() ^ data["signs"].keys():
        errors.append(f"{name}: every cause needs a sign, and every sign a cause")
    for name in faults.keys() - {case["cause"] for case in data["cases"]}:
        errors.append(f"{name}: the shop knows this fault, but there is no case for it")
    for case in data["cases"]:
        name, screens = case["id"], recorded[case["id"]]
        if case["cause"] not in causes:
            errors.append(f"{name}: cause {case['cause']!r} is not in causes")
        if sorted(menu) != sorted(screens):
            errors.append(f"{name}: the menu and the recorded screens differ: {sorted(set(menu) ^ screens.keys())}")
        for look, text in case["proof"]:
            if look not in screens:
                errors.append(f"{name}: the proof uses {look!r}, which was not recorded")
                continue
            seen = " ".join("\n".join(screens[look]).split())
            for quote in re.findall(r"`([^`]+)`", text):
                if " ".join(quote.split()) not in seen:
                    errors.append(f"{name}: `{quote}` is not on the screen {look!r}")
    return errors


def main() -> int:
    data = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    names = [case["id"] for case in data["cases"]]
    with ProcessPoolExecutor() as pool:
        now = dict(zip(names, pool.map(play, [case["cause"] for case in data["cases"]])))
    errors = []
    if "--write" in sys.argv[1:]:
        RECORDED.mkdir(parents=True, exist_ok=True)
        for name, text in now.items():
            (RECORDED / f"{name}.json").write_text(text, encoding="utf-8")
    for name, text in now.items():
        path = RECORDED / f"{name}.json"
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            errors.append(f"{name}: the recording is not what the shop prints today (run with --write)")
    for path in RECORDED.glob("*.json"):
        if path.stem not in names:
            errors.append(f"{path.name}: belongs to no case")
    errors += check(data, {name: json.loads(text) for name, text in now.items()})
    for error in errors:
        print("error:", error)
    print(f"{len(names)} cases, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
