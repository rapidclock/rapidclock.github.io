"""A release rehearsal for the ticket router. Put beside model.py."""
import sys
from itertools import product

import torch
import torch.nn.functional as F

from model import Size, TinyLLM


def tickets(start: int, stop: int) -> tuple[torch.Tensor, torch.Tensor]:
    rows = list(product(range(start, stop), [0, 1], [2, 3], [4, 5], [6]))
    x = torch.tensor(rows)
    y = torch.where(x[:, 2] == 3, 9, x[:, 3] + 3)
    return x, y


def fit(width: int, x: torch.Tensor, y: torch.Tensor, seed: int,
        guide: torch.Tensor | None = None, alpha: float = 0.) -> TinyLLM:
    torch.manual_seed(seed)
    net = TinyLLM(Size(vocab=28, dim=width, depth=2, heads=2, kv_heads=1))
    opt = torch.optim.AdamW(net.parameters(), lr=0.01)
    for _ in range(100):
        z = net(x)[:, -1]
        loss = F.cross_entropy(z, y)
        if guide is not None:
            soft = F.kl_div(F.log_softmax(z / 2, dim=-1),
                            F.softmax(guide / 2, dim=-1), reduction="batchmean")
            loss = (1 - alpha) * loss + alpha * 4 * soft
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval()


@torch.no_grad()
def project(net: TinyLLM, pairs: torch.Tensor, x: torch.Tensor) -> torch.Tensor:
    # Save the final block's output at the question token.
    saved = []
    block = net.blocks[-1]
    hook = block.register_forward_hook(lambda m, i, h: saved.append(h[:, -1]))
    try:
        net(pairs)
    finally:
        hook.remove()
    h = saved[0]
    gap = h[pairs[:, 1] == 1].mean(0) - h[pairs[:, 1] == 0].mean(0)
    assert gap.norm() > 1e-6
    d = gap / gap.norm()

    def intervene(module, inputs, output) -> torch.Tensor:
        out = output.clone()
        last = out[:, -1]
        out[:, -1] = last - (last @ d)[:, None] * d
        return out

    hook = block.register_forward_hook(intervene)
    try:
        return net(x)[:, -1]
    finally:
        hook.remove()


def score(z: torch.Tensor, y: torch.Tensor) -> list[int]:
    p = z.argmax(-1)
    held = y == 9
    return [int(((p == 9) & ~held).sum()), int(((p != 9) & held).sum()),
            int(((p != 9) & ~held & (p != y)).sum())]


def run(seed: int, final: bool) -> None:
    x, y = tickets(10, 18)
    pairs, _ = tickets(18, 20)
    valid, truth = tickets(20, 24)
    legacy = torch.where(x[:, 1] == 1, 9, y)
    teacher = fit(32, x, legacy, seed).requires_grad_(False)
    base = teacher(valid)[:, -1]
    print(seed, "original", score(base, truth))
    print(seed, "projected", score(project(teacher, pairs, valid), truth))
    torch.testing.assert_close(teacher(valid)[:, -1], base)
    guide = teacher(x)[:, -1]
    candidates = {}
    for alpha in [0., 0.5, 1.]:
        student = fit(16, x, y, seed, guide, alpha)
        errors = score(student(valid)[:, -1], truth)
        print(seed, alpha, errors)
        false, missed, wrong = errors
        candidates[missed, wrong, false, alpha] = student
    best = min(candidates)
    chosen = candidates[best]
    if not final:
        return
    test, key = tickets(24, 28)
    print(seed, "final", best[-1], score(chosen(test)[:, -1], key))


if __name__ == "__main__":
    torch.set_num_threads(1)
    for seed in [3, 33, 41]:
        run(seed, "--final" in sys.argv)
