import sys
import wave
from pathlib import Path

import numpy as np
import torch
from torch.nn import functional as F

from spoken import features, fit


def load(folder, final):
    groups = {"learn": [], "evaluation": []}
    for path in sorted(Path(folder).glob("*.wav")):
        digit, speaker, index = path.stem.split("_")
        take = int(index)
        if 5 <= take < 45:
            part = "learn"
        elif (take < 5) == final:
            part = "evaluation"
        else:
            continue
        with wave.open(str(path), "rb") as f:
            assert (f.getnchannels(), f.getframerate(), f.getsampwidth()) == (1, 8000, 2)
            raw = np.frombuffer(f.readframes(f.getnframes()), dtype="<i2").copy()
        signal = torch.tensor(raw, dtype=torch.float32)
        clean = features(signal)
        noisy = None
        if part == "evaluation":
            tone = torch.sin(2 * torch.pi * 1000 * torch.arange(len(signal)) / 8000)
            noisy = features(signal + 0.1 * signal.abs().max() * tone)
        groups[part].append((clean, noisy, int(digit), speaker))
    assert len(groups["learn"]) == 2400 and len(groups["evaluation"]) == 300
    train, _, labels, _ = zip(*groups["learn"])
    clean, noisy, truth, speakers = zip(*groups["evaluation"])
    return (torch.stack(train), torch.tensor(labels), torch.stack(clean),
            torch.stack(noisy), torch.tensor(truth), speakers)


def report(model, clean, noisy, truth, speakers):
    first, second = [model(t).argmax(1) for t in (clean, noisy)]
    old, new = first == truth, second == truth
    fixes = int((~old & new).sum())
    breaks = int((old & ~new).sum())
    assert int(new.sum() - old.sum()) == fixes - breaks
    payload = sum(t.numel() * t.element_size() for t in model.state_dict().values())
    print("bytes", payload + 2 * 96 * 4, "correct", int(old.sum()), int(new.sum()),
          "fixed", fixes, "broke", breaks, "flips", int((first != second).sum()))
    for name in sorted(set(speakers)):
        mask = torch.tensor([s == name for s in speakers])
        print(name, int(old[mask].sum()), int(new[mask].sum()), int(mask.sum()))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 1:
        y = torch.arange(300) % 10
        x = F.one_hot(y, 96).float()
        report(fit(x, y, 12, 1), x, x, y, ["fixture"] * len(y))
    else:
        x, y, a, b, truth, names = load(sys.argv[1], "--final" in sys.argv)
        mu, sigma = x.mean(0), x.std(0).clamp_min(1e-4)
        x, a, b = [(v - mu) / sigma for v in (x, a, b)]
        ids = torch.randperm(len(y), generator=torch.Generator().manual_seed(12))[:300]
        teacher = fit(x, y, 64, 1)
        guide = teacher(x[ids])
        for label, model in [("teacher", teacher),
                             ("labels", fit(x[ids], y[ids], 12, 1)),
                             ("student", fit(x[ids], y[ids], 12, 1, guide))]:
            print(label)
            report(model, a, b, truth, names)
