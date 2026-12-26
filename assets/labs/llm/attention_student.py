import torch
from torch.nn import functional as F


def messages(values: torch.Tensor, attention: torch.Tensor) -> torch.Tensor:
    return (attention @ values).flatten(1)


def relations(h: torch.Tensor) -> torch.Tensor:
    unit = F.normalize(h, dim=1)
    return unit @ unit.T


def study() -> None:
    # Two tokens per example. The two features are topic and urgency.
    values = torch.tensor([[[1., 0.], [0., 1.]], [[1., 0.], [0., -1.]],
                           [[-1., 0.], [0., 1.]], [[-1., 0.], [0., -1.]]])
    teacher = torch.tensor([[0.9, 0.1], [0.1, 0.9]]).expand(4, -1, -1)
    target = teacher.mean(1, keepdim=True)
    hints = messages(values, teacher)
    torch.testing.assert_close(relations(hints), relations(hints.flip(1)))
    logits = torch.tensor([[1., -1.]], requires_grad=True)
    opt = torch.optim.SGD([logits], lr=1.)
    for _ in range(40):
        logp = logits.log_softmax(1).expand_as(target)
        loss = F.kl_div(logp, target, reduction="sum") / len(values)
        opt.zero_grad()
        loss.backward()
        opt.step()
    a = logits.detach().softmax(1).expand_as(target)
    h = messages(values, a)
    print("attention", a[0], "message", h[0])
    print("relation error", float((relations(h) - relations(hints)).abs().max()))
    assert torch.allclose(a, target, atol=1e-5)
    assert torch.allclose(relations(h), relations(hints), atol=1e-5)
    # A different student has just one trainable gain for its second feature.
    gain = torch.tensor(0.2, requires_grad=True)
    opt = torch.optim.Adam([gain], lr=0.05)
    for _ in range(200):
        student = h * torch.stack([torch.ones_like(gain), gain])
        loss = F.mse_loss(relations(student), relations(hints))
        opt.zero_grad()
        loss.backward()
        opt.step()
    print("learned gain", round(float(gain.detach()), 3))
    assert abs(float(gain.detach()) - 1) < 0.01
    other = torch.tensor([[0.5, 0.5], [0.5, 0.5]]).expand_as(teacher)
    torch.testing.assert_close(other.mean(1, keepdim=True), target)
    for heads in [teacher, other]:
        out = messages(values, heads)
        torch.testing.assert_close(relations(out), relations(hints))
        decision = out[:, 0] > out[:, 2]
        print("first head has more topic evidence", decision.tolist())


if __name__ == "__main__":
    torch.set_num_threads(1)
    study()
