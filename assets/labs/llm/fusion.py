import sys

import torch
from torch.nn import functional as F

from digits import read
from spoken import fit, read_audio


def pair(y, images, labels, seed):
    rng = torch.Generator().manual_seed(seed)
    ids = torch.empty_like(y)
    for digit in range(10):
        source = torch.where(labels == digit)[0]
        slots = torch.where(y == digit)[0]
        assert len(source) >= len(slots)
        ids[slots] = source[torch.randperm(len(source), generator=rng)[:len(slots)]]
    assert ids.unique().numel() == len(y) and torch.equal(labels[ids], y)
    return images[ids]


def study(a, y, b, truth, images, labels, seed):
    rng = torch.Generator().manual_seed(seed)
    joined = pair(torch.cat([y, truth]), images, labels, seed)
    pic, check = joined[:len(y)], joined[len(y):]
    both = torch.cat([a, pic], 1)
    sound = fit(a, y, 64, seed)
    joint = fit(both, y, 64, seed)
    if len(b) == 450:
        swapped = check[torch.randperm(len(check), generator=torch.Generator().manual_seed(7))]
        predictions = [sound(b), joint(torch.cat([b, check], 1)), joint(torch.cat([b, swapped], 1))]
        print("teachers", [int((z.argmax(1) == truth).sum()) for z in predictions])
    idx = torch.randperm(len(y), generator=rng)[:200]
    x, key = a[idx], y[idx]
    fused = joint(both[idx])
    order = torch.randperm(len(idx), generator=rng)
    wrong_input = joint(torch.cat([x, pic[idx][order]], 1))
    guides = [None, sound(x), fused, wrong_input, fused[order]]
    models = [fit(x, key, 12, seed, g) for g in guides]
    hits = torch.stack([m(b).argmax(1) == truth for m in models])
    fixed = int((~hits[1] & hits[2]).sum())
    broke = int((hits[1] & ~hits[2]).sum())
    counts = hits.sum(1).tolist()
    assert fixed - broke == counts[2] - counts[1]
    print(seed, counts, fixed, broke)


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 3:
        a, y, b, truth = read_audio(sys.argv[1])
        images, labels = read(sys.argv[2], "tra")
        for seed in (1, 2, 3):
            study(a, y, b, truth, images, labels, seed)
    elif len(sys.argv) == 1:
        y = torch.arange(300) % 10
        a = F.one_hot(y, 96).float()
        labels = torch.arange(330) % 10
        study(a, y, a[:30], y[:30], F.one_hot(labels, 64).float(), labels, 1)
    else:
        raise SystemExit("Pass both the recordings folder and digits.zip")
