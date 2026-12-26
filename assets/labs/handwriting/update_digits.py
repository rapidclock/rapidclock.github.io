import copy
import sys

import torch
from torch.nn import functional as F

from digits import fit, read


def refresh(old: torch.nn.Module, x: torch.Tensor, y: torch.Tensor,
            keep: torch.Tensor, mode: str) -> torch.nn.Module:
    new = copy.deepcopy(old).requires_grad_()
    opt = torch.optim.AdamW(new.parameters(), lr=0.01)
    recent = y >= 5
    current = x[recent]
    target = old(current)[:, :5].detach()
    for _ in range(240):
        z = new(current)
        loss = F.cross_entropy(z, y[recent])
        if mode == "old_columns":
            loss = loss + 4 * F.kl_div(F.log_softmax(z[:, :5] / 2, 1),
                                       F.softmax(target / 2, 1), reduction="batchmean")
        if mode == "replay":
            loss = loss + F.cross_entropy(new(x[keep]), y[keep])
        opt.zero_grad()
        loss.backward()
        opt.step()
    return new.eval().requires_grad_(False)


def measure(net: torch.nn.Module, x: torch.Tensor, y: torch.Tensor) -> list[int]:
    z = net(x)
    old = y < 5
    right = z.argmax(1) == y
    restricted = z[old, :5].argmax(1) == y[old]
    return [int(right[old].sum()), int(right[~old].sum()), int(restricted.sum())]


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 2:
        x, y = read(sys.argv[1], "tra")
    else:
        y = torch.arange(1000) % 10
        x = F.one_hot(y, 64).float()
        print("Pipeline check with repeated symbols")
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
    split = 600 if len(y) == 3823 else 200
    a, v = order[:-split], order[-split:]
    inputs, labels = x[a], y[a]
    old_rows = labels < 5
    keep = torch.cat([(labels == i).nonzero().flatten()[:10] for i in range(5)])
    print("old, new", int((y[v] < 5).sum()), int((y[v] >= 5).sum()))
    old = fit(inputs[old_rows], labels[old_rows], 12, 1)
    before = old(x[v]).clone()
    print("before", measure(old, x[v], y[v]))
    print("joint", measure(fit(inputs, labels, 12, 1), x[v], y[v]))
    for mode in ("new_only", "old_columns", "replay"):
        net = refresh(old, inputs, labels, keep, mode)
        print(mode, measure(net, x[v], y[v]))
    torch.testing.assert_close(before, old(x[v]))
