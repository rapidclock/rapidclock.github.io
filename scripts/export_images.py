#!/usr/bin/env python3
"""Export the small trained models behind visuals in the Image Models section.

    images-latent-map.json   what three autoencoders with a two-number latent draw at every
                             point of the map (latent-map.js)

Needs PyTorch, like the pages themselves. Without it the script says so and does nothing.

    python3 scripts/export_images.py          # write the file
    python3 scripts/export_images.py --check  # fail if it is out of date
"""

from __future__ import annotations

import json
import sys

from page_program import ROOT, fingerprint, load, write_or_check

try:
    import torch
except ImportError:
    print("PyTorch is not installed: skipping the Image Models exports")
    sys.exit(0)

SCRIPT = "scripts/export_images.py"
PAGE = ROOT / "_docs" / "ai" / "images" / "image-autoencoders.md"
SIDE = 15                                                    # the map is SIDE x SIDE pictures


def latent_map() -> dict:
    p = load(PAGE)
    maps = {}
    for name, weight in (("none", 0.0), ("some", 0.03), ("much", 30.0)):
        model = p["train"](weight, narrow=2)
        with torch.no_grad():
            z = model.encode(p["random_discs"](90, torch.Generator().manual_seed(3)))[0]
            low, high = z.min(0).values, z.max(0).values
            middle, half = (low + high) / 2, max(float((high - low).max()) / 2 * 1.08, 2.0)
            line = torch.linspace(-1, 1, SIDE) * half
            grid = torch.stack([torch.stack([middle[0] + a, middle[1] - b]) for b in line for a in line])
            drawn = model.dec(grid)
            digits = "".join("0123456789abcdef"[int(v)] for v in (drawn * 15).round().flatten())
        maps[name] = {
            "pictures": digits,
            "oddness": [round(float(v), 1) for v in p["oddness"](drawn)],
            "dots": [[round(float((a - middle[0]) / half), 3), round(float((middle[1] - b) / half), 3)] for a, b in z],
            "half": round(half, 2),
        }
    return {"source": fingerprint(PAGE, ROOT / SCRIPT), "side": SIDE, "size": p["SIZE"], "maps": maps}


if __name__ == "__main__":
    data = json.dumps(latent_map(), separators=(",", ":")) + "\n"
    sys.exit(write_or_check(ROOT / "assets" / "data" / "images-latent-map.json", data, SCRIPT))
