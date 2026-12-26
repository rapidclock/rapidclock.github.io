import sys
from time import perf_counter_ns

import torch
from torch.nn import functional as F

from digits import fit, read


def shifted(x):
    z = x.reshape(-1, 8, 8).roll(1, 2)
    z[:, :, 0] = 0
    return z.flatten(1)


def adjust(net, x, guide, seed):
    torch.manual_seed(seed)
    w, bias = net[0].weight, net[0].bias
    a = torch.randn(2, 64).mul_(0.1).requires_grad_()
    b = torch.zeros(len(bias), 2, requires_grad=True)
    opt = torch.optim.Adam([a, b], lr=0.01)
    for _ in range(60):
        z = net[2](F.linear(x, w + b @ a, bias).relu())
        loss = F.kl_div(z.log_softmax(1), guide.softmax(1), reduction="batchmean")
        opt.zero_grad()
        loss.backward()
        opt.step()
    return w + (b @ a).detach()


def compress(matrix, prune, quantise):
    w = matrix.clone()
    if prune:
        w.flatten()[w.flatten().abs().argsort()[:w.numel() // 4]] = 0
    if not quantise:
        return w, w.numel() * 4
    unit = w.abs().max().clamp_min(1e-8) / 127
    codes = (w / unit).round().clamp(-127, 127).to(torch.int8)
    restored = codes.float() * unit
    assert (restored - w).abs().max() <= unit / 2 + 1e-6
    return restored, codes.numel() + 4


def sweep(x, y, v, truth, width, seed, teacher):
    order = torch.randperm(len(x), generator=torch.Generator().manual_seed(seed))[:400]
    x, y = x[order], y[order]
    guide = teacher(x)
    for soft in (False, True):
        net = fit(x, y, width, seed, guide if soft else None)
        base = net[0].weight
        merged = adjust(net, shifted(x), guide, seed)
        for adapt in (False, True):
            for prune in (False, True):
                for quantise in (False, True):
                    w, size = compress(merged if adapt else base, prune, quantise)
                    u, extra = compress(net[2].weight, prune, quantise)
                    total = size + extra + 4 * (width + 10)

                    def predict(t):
                        return F.linear(F.linear(t, w, net[0].bias).relu(), u, net[2].bias)

                    if not any([adapt, prune, quantise]):
                        torch.testing.assert_close(predict(v), net(v))
                    hits = [int((predict(t).argmax(1) == truth).sum()) for t in (v, shifted(v))]
                    for _ in range(10):
                        predict(v[:1])
                    times = []
                    for _ in range(100):
                        start = perf_counter_ns()
                        predict(v[:1])
                        times.append(perf_counter_ns() - start)
                    flags = "".join(str(int(k)) for k in (soft, adapt, prune, quantise))
                    print(seed, width, flags, total, *hits, sorted(times)[94])


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) == 2:
        x, y = read(sys.argv[1], "tra")
    else:
        y = torch.arange(1200) % 10
        x = F.one_hot(y, 64).float()
        print("Repeated symbols only")
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
    learn, check = order[:-600], order[-600:]
    print("seed width SAPQ bytes clean shifted p95_ns")
    for seed in (1, 2, 3):
        teacher = fit(x[learn], y[learn], 96, seed)
        for width in (8, 12):
            sweep(x[learn], y[learn], x[check], y[check], width, seed, teacher)
