#!/usr/bin/env python3
"""Write the static figures of the Mathematics track.

    python3 scripts/export_math_figures.py           # write _includes/figures/math/*.svg
    python3 scripts/export_math_figures.py --check   # fail if a file is missing, stale or left over

The figures are defined in scripts/math_figures/stage_NN.py (see that
package's docstring). CI runs the check, so a figure that was changed there
and not written again stops the build.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import math_figures  # noqa: E402

OUT = HERE.parent / "_includes" / "figures" / "math"


def main() -> int:
    check = "--check" in sys.argv
    for path in sorted((HERE / "math_figures").glob("stage_*.py")):
        importlib.import_module(f"math_figures.{path.stem}")
    OUT.mkdir(parents=True, exist_ok=True)
    wrong = 0
    wanted = set()
    for name, fn in sorted(math_figures.FIGURES.items()):
        target = OUT / f"{name}.svg"
        wanted.add(target.name)
        svg = fn().svg()
        if check:
            if not target.exists() or target.read_text() != svg:
                wrong += 1
                print(f"stale: {target.relative_to(HERE.parent)} (run scripts/export_math_figures.py)")
        elif not target.exists() or target.read_text() != svg:
            target.write_text(svg)
            print(f"wrote {target.relative_to(HERE.parent)}")
    for left in sorted(p.name for p in OUT.glob("*.svg") if p.name not in wanted):
        if check:
            wrong += 1
            print(f"left over: _includes/figures/math/{left} has no definition")
        else:
            (OUT / left).unlink()
            print(f"removed _includes/figures/math/{left}")
    print(f"{len(wanted)} figures" + (f", {wrong} not up to date" if check else ""))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
