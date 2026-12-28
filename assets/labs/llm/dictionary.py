import sys

import torch
from torch import nn
from torch.nn import functional as F

from agreement import batch, load, report
from erase import run


def train(h: torch.Tensor, width: int, penalty: float, seed: int):
    torch.manual_seed(seed)
    centre = h.mean(0)
    x = h - centre
    encoder = nn.Linear(x.shape[1], width)
    atoms = nn.Parameter(torch.randn(width, x.shape[1]))
    opt = torch.optim.Adam([*encoder.parameters(), atoms], lr=0.01)
    for _ in range(400):
        code = F.relu(encoder(x))
        reconstruction = code @ F.normalize(atoms, dim=1)
        loss = (reconstruction - x).square().sum(1) + penalty * code.sum(1)
        opt.zero_grad()
        loss.mean().backward()
        opt.step()
    return centre, encoder.requires_grad_(False), F.normalize(atoms.detach(), dim=1)


def inspect(tok, model) -> None:
    x = batch(tok, "the {} [MASK] here .")
    _, h = run(model, x[:24], lambda v: v)
    test = batch(tok, "the {} [MASK] on the road .")[24:]
    base, hidden = run(model, test, lambda v: v)
    verbs = [tok.vocab[w] for w in ("is", "are")]
    for penalty in [0., 0.1, 1.]:
        c, encoder, atoms = train(h[0], 256, penalty, 1)
        codes = F.relu(encoder(h[0] - c))
        gap = codes[::2].mean(0) - codes[1::2].mean(0)
        j = int(gap.abs().argmax())
        v = hidden[0]
        test_code = F.relu(encoder(v - c))
        rebuilt = c + test_code @ atoms
        contribution = test_code[:, j:j + 1] * atoms[j]
        relative = (rebuilt - v).norm() / (v - c).norm()
        print(penalty, j, int((codes.max(0).values == 0).sum()),
              round(float((test_code > 0).float().sum(1).mean()), 1), round(float(relative), 3))
        for name, replacement in [("original", v), ("rebuilt", rebuilt),
                                  ("drop", rebuilt - contribution), ("keep_error", v - contribution)]:
            z, _ = run(model, test, lambda _: replacement)
            print(name, report(z[:, verbs]), int((z.argmax(1) != base.argmax(1)).sum()))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        inspect(*load())
    else:
        x = torch.eye(4).repeat(3, 1)
        centre, enc, atoms = train(x, 16, 0.1, 1)
        built = centre + F.relu(enc(x - centre)) @ atoms
        assert (built - x).norm() < (x - centre).norm()
        torch.testing.assert_close(atoms.norm(dim=1), torch.ones(16))
        print("Dictionary rehearsal passed. Use --local for BERT.")
