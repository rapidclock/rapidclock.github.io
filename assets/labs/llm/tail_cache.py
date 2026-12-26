import torch


def kl(q: torch.Tensor, p: torch.Tensor) -> float:
    return float((q * (q.log() - p.log())).sum())


def compare(q: torch.Tensor, p: torch.Tensor, k: int):
    ids = q.topk(k).indices
    a, b = q[ids], p[ids]
    mask = torch.ones(len(q), dtype=torch.bool)
    mask[ids] = False
    tail_q, tail_p = q[mask], p[mask]
    conditional = kl(a / a.sum(), b / b.sum())
    coarse = kl(torch.cat([a, tail_q.sum()[None]]), torch.cat([b, tail_p.sum()[None]]))
    within = kl(tail_q / tail_q.sum(), tail_p / tail_p.sum())
    assert abs(kl(q, p) - coarse - float(tail_q.sum()) * within) < 1e-6
    return [round(v, 4) for v in (conditional, coarse, kl(q, p))]


if __name__ == "__main__":
    q = torch.tensor([0.6, 0.2, 0.15, 0.05], dtype=torch.float64)
    for values in [[0.3, 0.1, 0.45, 0.15], [0.6, 0.2, 0.05, 0.15]]:
        p = torch.tensor(values, dtype=torch.float64)
        for k in (1, 2, 3):
            print(k, compare(q, p, k))
