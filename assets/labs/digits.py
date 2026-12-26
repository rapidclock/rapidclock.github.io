"""Run with no arguments for a smoke test or with digits.zip for the study."""
import sys
from zipfile import ZipFile

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


def read(path: str, part: str) -> tuple[torch.Tensor, torch.Tensor]:
    with ZipFile(path) as archive, archive.open("optdigits." + part) as f:
        rows = np.loadtxt(f, delimiter=",")
    assert rows.shape == (3823 if part == "tra" else 1797, 65)
    x = torch.tensor(rows[:, :-1], dtype=torch.float32) / 16
    return x, torch.tensor(rows[:, -1], dtype=torch.long)


def fit(x: torch.Tensor, y: torch.Tensor, width: int, seed: int,
        guide: torch.Tensor | None = None) -> nn.Module:
    torch.manual_seed(seed)
    net = nn.Sequential(nn.Linear(64, width), nn.ReLU(), nn.Linear(width, 10))
    opt = torch.optim.AdamW(net.parameters(), lr=0.02)
    for _ in range(120):
        z = net(x)
        loss = F.cross_entropy(z, y)
        if guide is not None:
            soft = F.kl_div(F.log_softmax(z / 3, 1), F.softmax(guide / 3, 1),
                            reduction="batchmean")
            loss = 0.5 * loss + 0.5 * 9 * soft
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval().requires_grad_(False)


def compare(x: torch.Tensor, y: torch.Tensor, v: torch.Tensor,
            truth: torch.Tensor, seed: int) -> None:
    teacher = fit(x, y, 96, seed)
    rows = torch.randperm(len(y), generator=torch.Generator().manual_seed(seed))
    subset = rows[:min(400, len(rows))]
    a, b = x[subset], y[subset]
    hard = fit(a, b, 12, seed)
    soft = fit(a, b, 12, seed, teacher(a))
    full = fit(x, y, 12, seed)
    models = [teacher, hard, soft, full]
    correct = [m(v).argmax(1) == truth for m in models]
    _, h, s, _ = correct
    gains, losses = int((s & ~h).sum()), int((h & ~s).sum())
    counts = [int(ok.sum()) for ok in correct]
    assert counts[2] - counts[1] == gains - losses
    print(seed, counts, "fixed", gains, "broke", losses)


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 1:
        rows = torch.arange(100) % 10
        pixels = F.one_hot(rows, 64).float()
        compare(pixels[:80], rows[:80], pixels[80:], rows[80:], 1)
    else:
        x, y = read(sys.argv[1], "tra")
        order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
        learn, check = order[:-600], order[-600:]
        v, truth = x[check], y[check]
        if "--final" in sys.argv:
            v, truth = read(sys.argv[1], "tes")
        for seed in [1, 2, 3]:
            compare(x[learn], y[learn], v, truth, seed)
