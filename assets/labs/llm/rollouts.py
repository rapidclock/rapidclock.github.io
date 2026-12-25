import torch
from torch.nn import functional as F


def divergence(z: torch.Tensor, q: torch.Tensor, kind: str) -> torch.Tensor:
    logp = F.log_softmax(z, dim=1)
    p = logp.exp()

    def kl(a, loga, logb):
        return (a * (loga - logb)).sum(1)

    if kind == "forward":
        return kl(q, q.log(), logp)
    if kind == "reverse":
        return kl(p, logp, q.log())
    assert kind == "js"
    logm = ((p + q) / 2).log()
    return (kl(q, q.log(), logm) + kl(p, logp, logm)) / 2


def train(kind: str, share: float, seed: int) -> tuple[int, float, float]:
    teacher = torch.tensor([[0.8, 0.2], [0.95, 0.05], [0.9, 0.1]])
    z = torch.tensor([[0., 0.], [0., 0.], [-2., 2.]], requires_grad=True)
    rng = torch.Generator().manual_seed(seed)
    opt = torch.optim.SGD([z], lr=1.)
    found = 0
    for _ in range(40):
        with torch.no_grad():
            sampled = torch.multinomial(z[0].softmax(0), 32, replacement=True, generator=rng)
            live = torch.rand(32, generator=rng) < share
            opening = torch.where(live, sampled, 0)
            found += int(opening.sum())
        rows = 1 + opening
        first = divergence(z[:1], teacher[:1], kind).mean()
        second = divergence(z[rows], teacher[rows], kind).mean()
        opt.zero_grad()
        (first + second).backward()
        opt.step()
    p = z.detach().softmax(1)
    return found, float(p[2, 0]), float(p[0] @ p[1:, 0])


if __name__ == "__main__":
    torch.set_num_threads(1)
    for kind in ("forward", "reverse", "js"):
        q = torch.tensor([[0.8, 0.2]])
        assert divergence(q.log(), q, kind).abs().max() < 1e-6
        for share in [0., 0.5, 1.]:
            visits, recover, success = zip(*(train(kind, share, i) for i in range(1, 6)))
            print(kind, share, visits[0], round(recover[0], 3),
                  round(min(success), 3), round(max(success), 3))
