import sys

import torch
from torch.nn import functional as F

from model import Size, TinyLLM
from story_model import divergence, load, prompts


def scores(net, x: torch.Tensor) -> torch.Tensor:
    if isinstance(net, TinyLLM):
        return net(x)
    return net(x, use_cache=False).logits


@torch.no_grad()
def complete(net, x: torch.Tensor, length: int = 6) -> torch.Tensor:
    for _ in range(length):
        token = scores(net, x)[:, -1].argmax(1, keepdim=True)
        x = torch.cat([x, token], dim=1)
    return x


def targets(teacher, rows: torch.Tensor) -> torch.Tensor:
    with torch.no_grad():
        return scores(teacher, rows[:, :-1])[:, 3:].contiguous()


def fit(rows: torch.Tensor, guide: torch.Tensor, seed: int, soft: bool) -> TinyLLM:
    torch.manual_seed(seed)
    net = TinyLLM(Size(vocab=guide.shape[-1], dim=32, heads=4, kv_heads=2, depth=2))
    opt = torch.optim.AdamW(net.parameters(), lr=0.01)
    assert torch.equal(guide.argmax(2), rows[:, 4:])
    for _ in range(60):
        z = net(rows[:, :-1])[:, 3:]
        loss = F.cross_entropy(z.flatten(0, 1), rows[:, 4:].flatten())
        if soft:
            loss = divergence(guide, z).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval().requires_grad_(False)


@torch.no_grad()
def evaluate(teacher, student, test: torch.Tensor) -> None:
    expected = complete(teacher, test)
    actual = complete(student, test)
    kl = []
    for rows in [expected, actual]:
        kl.append(round(float(divergence(targets(teacher, rows), targets(student, rows)).mean()), 3))
    agreement = (actual[:, 4:] == expected[:, 4:])
    print("parameters", sum(p.numel() for p in student.parameters()),
          "KL", kl, "first", int(agreement[:, 0].sum()), "whole", int(agreement.all(1).sum()))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        tok, teacher = load()
        x = prompts(tok)
    else:
        torch.manual_seed(0)
        teacher = TinyLLM(Size(vocab=64, dim=48, heads=4, kv_heads=2, depth=2)).eval()
        x = torch.randint(0, 64, (24, 4))
        print("Pipeline test with random weights")
    rows = complete(teacher, x[:12])
    guide = targets(teacher, rows)
    for soft in (False, True):
        print("soft", soft)
        for seed in (1, 2, 3):
            student = fit(rows, guide, seed, soft)
            evaluate(teacher, student, x[12:])
