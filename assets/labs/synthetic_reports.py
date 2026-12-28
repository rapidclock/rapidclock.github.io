"""Save alongside packed_pretrain.py. All records are fictional."""
import argparse
import random
from collections import Counter

import torch
from torch.nn import functional as F

from packed_pretrain import (choose_device, count, device_arg, fresh, gradients,
                             pack)

TRAIN = tuple("EFGH")
VALID = "IJKL"
TEST = "MNOP"


def truth(reading):
    return "ice" if reading < 2 else "dry"


def candidates():
    for site in TRAIN:
        for n in range(8):
            yield site, n, "ice" if n == 0 else "dry"


def screen(rows):
    accepted, missing, seen = [], [], set()
    audit = Counter()
    for site, n, word in rows:
        key = site, n
        if site not in TRAIN or n not in range(8):
            audit["outside"] += 1
        elif word != truth(n):
            audit["wrong"] += 1
            missing.append(key)
        elif key in seen:
            audit["duplicate"] += 1
        else:
            audit["kept"] += 1
            seen.add(key)
            accepted.append((site, n, word))
    return accepted, missing, audit


def pools():
    base = [(s, n, truth(n)) for s in "ABCD" for n in range(8) if n != 1]
    raw = list(candidates())
    good, missing, audit = screen(raw)
    print("Audit:", dict(audit))
    assert screen(raw + [raw[0], ("I", 0, "ice")])[2] == audit + Counter(duplicate=1, outside=1)
    fixed = [(s, n, truth(n)) for s, n, _ in raw]
    assert screen(fixed)[2] == Counter(kept=32)
    assert set(missing) == {(s, 1) for s in TRAIN}
    return base, {"repeat": base, "raw": raw, "filtered": good, "repaired": fixed, "varied": fixed}


def stream(base, extra, device, varied):
    a, b = random.Random(15), random.Random(16)
    batches = []
    for step in range(128):
        rows = a.sample(base, 3) + b.sample(extra, 3)
        swap = varied and step % 2 == 1
        docs = [f"{n} {s} {w}" if swap else f"{s} {n} {w}" for s, n, w in rows]
        batches.append(pack(docs, device))
    assert all(count(batch) == 48 for batch in batches)
    return batches


@torch.no_grad()
def score(model, sites, device, swap):
    model.eval()
    losses = []
    for n in range(8):
        docs = [f"{n} {s} {truth(n)}" if swap else f"{s} {n} {truth(n)}" for s in sites]
        ids, pos, mask, targets = pack(docs, device)
        logits = model(ids, pos, mask)
        # Each report occupies nine positions. Column four predicts i or d.
        losses.append(F.cross_entropy(logits[4::9], targets[4::9]).item())
    return losses[1], (sum(losses) - losses[1]) / 7


def main():
    parser = argparse.ArgumentParser()
    device_arg(parser)
    parser.add_argument("--test", choices=["repeat", "raw", "filtered", "repaired", "varied"])
    args = parser.parse_args()
    torch.set_num_threads(1)
    device = choose_device(args.device)
    base, sources = pools()
    sites = TEST if args.test else VALID
    print(device, sites, "seed  reading-1  others  changed-1  changed-others")
    for name, extra in sources.items():
        if args.test and name != args.test:
            continue
        batches = stream(base, extra, device, name == "varied")
        for seed in range(3):
            torch.manual_seed(seed)
            model, opt = fresh(device)
            for batch in batches:
                gradients(model, [batch], 48)
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
                opt.step()
            values = score(model, sites, device, False) + score(model, sites, device, True)
            print(f"{name:9} {seed}", *(f"{v:.3f}" for v in values))


if __name__ == "__main__":
    main()
