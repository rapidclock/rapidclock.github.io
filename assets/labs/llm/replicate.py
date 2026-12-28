import torch


def sample(n: int, sparse: float, rng: torch.Generator) -> torch.Tensor:
    active = torch.rand(n, 2, generator=rng) >= sparse
    return active * torch.rand(n, 2, generator=rng)


def reconstruct(x: torch.Tensor, w: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    h = x @ w.T
    return torch.relu(h[:, :, None] * w + b)


def experiment(sparse: float, importance: float) -> None:
    rng = torch.Generator().manual_seed(13)
    w = torch.randn(10, 2, generator=rng).requires_grad_()
    b = torch.zeros(10, 2, requires_grad=True)
    cost = torch.tensor([1., importance])
    opt = torch.optim.Adam([w, b], lr=0.02)

    def risk(x):
        error = reconstruct(x, w, b) - x[:, None, :]
        return (error.square() * cost).sum(2).mean(0)

    for _ in range(800):
        loss = risk(sample(256, sparse, rng))
        opt.zero_grad()
        loss.sum().backward()
        opt.step()

    with torch.no_grad():
        valid = risk(sample(4096, sparse, rng))
        keep = valid.argsort()[:-1]
        test = sample(8192, sparse, rng)
        errors = risk(test)
        shared = (w[:, 0] * w[:, 1] < 0) & (w.abs().min(1).values > 0.5)
        print(sparse, importance, int(shared[keep].sum()), int(shared.sum()),
              round(float(errors[keep].mean()), 4))


if __name__ == "__main__":
    torch.set_num_threads(1)
    cases = torch.tensor([[1., 0.], [0., 1.], [1., 1.]])
    pred = reconstruct(cases, torch.tensor([[1., -1.]]), torch.zeros(1, 2))
    torch.testing.assert_close(pred[:, 0], torch.tensor([[1., 0.], [0., 1.], [0., 0.]]))
    for importance in [0.3, 1.]:
        for sparse in [0., 0.6, 0.95]:
            experiment(sparse, importance)
