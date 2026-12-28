import sys

import torch
from torch.nn import functional as F

from digits import fit, read


def views(pixels: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    grid = pixels.reshape(-1, 1, 8, 8)
    small = F.avg_pool2d(grid, 2).flatten(1)
    top = grid[:, :, :4].sum((1, 2, 3))
    bottom = grid[:, :, 4:].sum((1, 2, 3))
    left = grid[:, :, :, :4].sum((1, 2, 3))
    right = grid[:, :, :, 4:].sum((1, 2, 3))
    centre = grid[:, :, 3:5, 3:5].mean((1, 2, 3))
    tags = torch.stack([top > bottom, left > right, centre > 0.5], 1)
    return small, tags.float()


def study(x: torch.Tensor, y: torch.Tensor, v: torch.Tensor,
          truth: torch.Tensor, seed: int) -> None:
    low, notes = views(x)
    tiny, test_notes = views(v)
    # The 64-input training helper accepts padded vectors.
    student_x = F.pad(low, (0, 48))
    student_v = F.pad(tiny, (0, 48))
    guide_x = F.pad(torch.cat([low, notes], 1), (0, 45))
    guide_v = F.pad(torch.cat([tiny, test_notes], 1), (0, 45))
    teacher = fit(guide_x, y, 96, seed)
    ablated = fit(student_x, y, 96, seed)
    rows = torch.randperm(len(y), generator=torch.Generator().manual_seed(seed))[:400]
    targets = teacher(guide_x[rows])
    baseline = fit(student_x[rows], y[rows], 12, seed)
    assisted = fit(student_x[rows], y[rows], 12, seed, targets)
    same_view = fit(student_x[rows], y[rows], 12, seed, ablated(student_x[rows]))
    broken = fit(student_x[rows], y[rows], 12, seed, targets.roll(1, 0))
    counts = [int((m(student_v).argmax(1) == truth).sum())
              for m in (baseline, assisted, same_view, broken)]
    print(seed, int((teacher(guide_v).argmax(1) == truth).sum()),
          int((ablated(student_v).argmax(1) == truth).sum()), counts)


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 2:
        x, y = read(sys.argv[1], "tra")
    else:
        y = torch.arange(1200) % 10
        x = torch.eye(16)[y].view(-1, 4, 4).repeat_interleave(2, 1).repeat_interleave(2, 2)
        x = x.flatten(1)
        print("Rehearsal on generated blocks")
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
    a, v = order[:-600], order[-600:]
    for seed in (1, 2, 3):
        study(x[a], y[a], x[v], y[v], seed)
