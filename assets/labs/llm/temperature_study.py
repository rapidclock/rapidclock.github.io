import sys

import torch
from torch.nn import functional as F

from agreement import batch, load


def centre(z: torch.Tensor) -> torch.Tensor:
    return z - z.mean(1, keepdim=True)


def study(teacher: torch.Tensor, student: torch.Tensor) -> None:
    n, classes = teacher.shape
    target = (centre(student) - centre(teacher)) / classes
    reference = target.norm()
    for t in (1, 4, 16, 64, 256):
        z = student.detach().requires_grad_()
        q = F.softmax(teacher / t, 1)
        loss = -(q * F.log_softmax(z / t, 1)).sum() * t ** 2
        actual, = torch.autograd.grad(loss, z)
        exact = t * (F.softmax(student / t, 1) - q)
        torch.testing.assert_close(actual, exact)
        error = (actual - target).norm()
        if reference == 0:
            print(t, "absolute", float(error))
            continue
        relative = error / reference
        shifted = student + torch.arange(n)[:, None] * 100.
        torch.testing.assert_close(centre(shifted), centre(student))
        print(t, round(float(relative), 6), float(relative) < 0.05)


if __name__ == "__main__":
    torch.set_num_threads(1)
    teacher = torch.tensor([[3., 1., -2.], [-1., 2., 8.]], dtype=torch.float64)
    if "--local" in sys.argv:
        tok, model = load()
        x = batch(tok, "the {} [MASK] here .")[:24]
        z = model(x).logits[:, 3].double()
        print("two candidates")
        two = z[:, [tok.vocab["is"], tok.vocab["are"]]]
        study(two, torch.zeros_like(two))
        print("whole vocabulary")
        teacher = z
    study(teacher, torch.zeros_like(teacher))
