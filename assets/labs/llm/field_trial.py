import sys
import wave
from pathlib import Path

import numpy as np
import torch
from torch.nn import functional as F

from spoken import features, fit


def load(folder, part):
    rows = []
    for path in sorted(Path(folder).glob("*.wav")):
        digit, speaker, index = path.stem.split("_")
        take = int(index)
        split = "learn" if 5 <= take < 45 else ("final" if take < 5 else "dev")
        if split != part:
            continue
        with wave.open(str(path), "rb") as f:
            assert (f.getnchannels(), f.getframerate(), f.getsampwidth()) == (1, 8000, 2)
            raw = np.frombuffer(f.readframes(f.getnframes()), dtype="<i2").copy()
        signal = torch.tensor(raw, dtype=torch.float32)
        clean = features(signal)
        noisy = None
        if part != "learn":
            tone = torch.sin(2 * torch.pi * 1000 * torch.arange(len(signal)) / 8000)
            noisy = features(signal + 0.1 * signal.abs().max() * tone)
        rows.append((clean, noisy, int(digit), speaker, path.stem))
    assert len(rows) == (2400 if part == "learn" else 300)
    x, noise, y, names, ids = zip(*rows)
    assert len(set(ids)) == len(ids)
    if part == "learn":
        return torch.stack(x), torch.tensor(y), ids
    return torch.stack(x), torch.stack(noise), torch.tensor(y), names


def provision(folder):
    x, y, names = load(folder, "learn")
    mu, sigma = x.mean(0), x.std(0).clamp_min(1e-4)
    x = (x - mu) / sigma
    ids = torch.randperm(len(y), generator=torch.Generator().manual_seed(12))[:300]
    teacher = fit(x, y, 64, 1)
    guide = teacher(x[ids])
    archive = dict(mu=mu, sigma=sigma, x=x[ids], y=y[ids], guide=guide,
                   ids=[names[i] for i in ids.tolist()])
    models = {"teacher": teacher, "labels": fit(x[ids], y[ids], 12, 1),
              "student": fit(x[ids], y[ids], 12, 1, guide)}
    with Path("training.pt").open("xb") as f:
        torch.save(archive, f)
    with Path("baselines.pt").open("xb") as f:
        torch.save({k: v.state_dict() for k, v in models.items()}, f)


def evaluate(folder, final):
    data = torch.load("training.pt", map_location="cpu", weights_only=True)
    models = torch.load("baselines.pt", map_location="cpu", weights_only=True)
    a, b, truth, names = load(folder, "final" if final else "dev")
    a, b = [(v - data["mu"]) / data["sigma"] for v in (a, b)]
    for label, state in models.items():
        width = 64 if label == "teacher" else 12
        model = torch.nn.Sequential(torch.nn.Linear(96, width), torch.nn.ReLU(),
                                    torch.nn.Linear(width, 10))
        model.load_state_dict(state)
        print(label)
        report(model.eval().requires_grad_(False), a, b, truth, names)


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
    elif "--prepare" in sys.argv:
        if "--final" in sys.argv:
            raise ValueError("Provision before evaluation")
        provision(sys.argv[1])
    else:
        evaluate(sys.argv[1], "--final" in sys.argv)
