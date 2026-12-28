import sys

import torch
from torch import nn
from torch.nn import functional as F

from agreement import PAIRS, batch, load, report


def features(words: list[str]) -> torch.Tensor:
    x = torch.zeros(len(words), 3, 26)
    for i, word in enumerate(words):
        for j, letter in enumerate(word[-3:][::-1]):
            x[i, j, ord(letter) - ord("a")] = 1
    return x.flatten(1)


def fit(x: torch.Tensor, y: torch.Tensor, teacher: torch.Tensor,
        mode: str, seed: int, width: int = 0) -> nn.Module:
    torch.manual_seed(seed)
    net = (nn.Sequential(nn.Linear(78, width), nn.ReLU(), nn.Linear(width, 2))
           if width else nn.Linear(78, 2))
    opt = torch.optim.AdamW(net.parameters(), lr=0.03)
    for _ in range(100):
        z = net(x)
        if mode == "soft":
            loss = 4 * F.kl_div(F.log_softmax(z / 2, 1), F.softmax(teacher / 2, 1),
                                reduction="batchmean")
        else:
            target = teacher.argmax(1) if mode == "winner" else y
            loss = F.cross_entropy(z, target)
        opt.zero_grad()
        loss.backward()
        opt.step()
    return net.eval().requires_grad_(False)


def study(tok, model) -> None:
    words = PAIRS.split()
    x = features(words)
    y = torch.arange(len(x)) % 2
    ids = batch(tok, "the {} [MASK] here .")
    teacher = model(ids).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
    print("teacher", report(teacher[24:]))
    for seed in (1, 2, 3):
        for mode in ("labels", "winner", "soft"):
            net = fit(x[:24], y[:24], teacher[:24], mode, seed)
            z = net(x[24:])
            agree = int((z.argmax(1) == teacher[24:].argmax(1)).sum())
            print(seed, mode, report(z), "agree", agree)
    hard = "glass glasses class classes foot feet tooth teeth".split()
    print("hard", net(features(hard)).argmax(1).tolist())


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        study(*load())
    else:
        x = features(["dog", "dogs", "cat", "cats"])
        y = torch.tensor([0, 1, 0, 1])
        z = 4 * F.one_hot(y, 2).float()
        for mode in ("labels", "winner", "soft"):
            assert report(fit(x, y, z, mode, 1)(x)) == (2, 2, 2)
        print("Three training loops passed. Use --local to query BERT.")
