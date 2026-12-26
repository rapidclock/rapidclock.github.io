import torch
from torch.nn import functional as F


def example():
    x = torch.tensor([[1., 0.], [0., 1.], [1., 1.], [1., -1.], [-1., 1.]])
    q = torch.tensor([[0.9, 0.1], [0.2, 0.8], [0.4, 0.6], [0.8, 0.2], [0.1, 0.9]])
    return x, q


def gradient(groups: list[list[int]], mode: str) -> torch.Tensor:
    x, q = example()
    total = sum(map(len, groups))
    if not total:
        raise ValueError("No answer tokens")
    w = torch.zeros(2, 2, requires_grad=True)
    for ids in groups:
        if not ids:
            continue
        logp = F.log_softmax(x[ids] @ w, dim=1)
        loss = F.kl_div(logp, q[ids], reduction="sum")
        if mode == "tokens":
            (loss / total).backward()
        else:
            (loss / (len(ids) * len(groups))).backward()
    return w.grad


if __name__ == "__main__":
    full = gradient([[0, 1, 2, 3, 4]], "tokens")
    split = [[0], [1, 2, 3, 4]]
    wrong = gradient(split, "batches")
    correct = gradient(split, "tokens")
    print(full, wrong, correct, sep="\n")
    assert not torch.allclose(wrong, full)
    torch.testing.assert_close(correct, full)
    local = [gradient([part], "tokens") for part in split]
    combined = sum(g * len(part) for g, part in zip(local, split)) / 5
    torch.testing.assert_close(combined, full)
    torch.testing.assert_close(sum(local) / 2, wrong)
    torch.testing.assert_close(gradient([[], *split], "tokens"), full)
    print("Accumulation and weighted replicas agree")
