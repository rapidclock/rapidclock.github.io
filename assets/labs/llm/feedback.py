import torch
from torch.nn import functional as F


def step(signal: str, reward: torch.Tensor) -> torch.Tensor:
    # Three possible replies to the same question, one token each.
    initial = torch.tensor([0.5, 0.3, 0.2])
    z = initial.log().requires_grad_()
    logp = z.log_softmax(0)
    if signal == "example":
        loss = -logp[0]
    elif signal == "scores":
        q = torch.tensor([0.2, 0.7, 0.1])
        loss = -(q * logp).sum()
    elif signal == "pair":
        relative = logp - initial.log()
        loss = -F.logsigmoid(relative[1] - relative[2])
    elif signal == "reward":
        # Exact expectation of a categorical reward, enumerating every action.
        loss = -(logp.exp() * reward).sum()
    else:
        raise ValueError(signal)
    loss.backward()
    return (z.detach() - z.grad).softmax(0)


if __name__ == "__main__":
    torch.set_num_threads(1)
    for mode in ["example", "scores", "pair", "reward"]:
        p = step(mode, torch.tensor([1., 1., 0.]))
        print(mode, [round(float(x), 3) for x in p], round(float(p[:2].sum()), 3))
    faulty = step("reward", torch.tensor([0., 0., 1.]))
    print("faulty", faulty)
    assert float(faulty[2]) > 0.2
    flat = step("reward", torch.ones(3))
    torch.testing.assert_close(flat, torch.tensor([0.5, 0.3, 0.2]))
