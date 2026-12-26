import copy
import sys

import torch

from model import Size, TinyLLM
from story_model import divergence, load, prompts
from story_student import complete, evaluate, fit, targets


def refresh(teacher, checkpoint, train: torch.Tensor, live: bool):
    net = copy.deepcopy(checkpoint).requires_grad_()
    opt = torch.optim.AdamW(net.parameters(), lr=0.002)
    queries = 0
    for _ in range(4):
        rows = complete(net if live else teacher, train)
        guide = targets(teacher, rows)
        queries += guide.shape[0] * guide.shape[1]
        for _ in range(5):
            z = net(rows[:, :-1])[:, 3:]
            loss = divergence(guide, z).mean()
            opt.zero_grad()
            loss.backward()
            opt.step()
    print("scored positions", queries)
    return net.eval().requires_grad_(False)


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        tok, teacher = load()
        x = prompts(tok)
    else:
        torch.manual_seed(0)
        teacher = TinyLLM(Size(vocab=64, dim=48, heads=4, kv_heads=2, depth=2)).eval()
        x = torch.randint(0, 64, (24, 4))
        print("Rehearsal on an untrained teacher")
    train, test = x[:12], x[12:]
    rows = complete(teacher, train)
    checkpoint = fit(rows, targets(teacher, rows), 1, True)
    before = checkpoint(test).clone()
    frozen_rows = complete(checkpoint, test)

    def fixed(net):
        loss = divergence(targets(teacher, frozen_rows), targets(net, frozen_rows))
        print("fixed prefixes", round(float(loss.mean()), 3))

    fixed(checkpoint)
    for live in (False, True):
        print("student prefixes", live)
        student = refresh(teacher, checkpoint, train, live)
        evaluate(teacher, student, test)
        fixed(student)
        torch.testing.assert_close(before, checkpoint(test))
