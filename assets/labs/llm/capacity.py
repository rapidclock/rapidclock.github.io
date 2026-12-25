import sys

import torch

from pupil import PAIRS, batch, features, fit, load, report


def compare(x: torch.Tensor, teacher: torch.Tensor, end: int) -> None:
    y = torch.arange(len(x)) % 2
    for seed in [1, 2, 3]:
        def train(target: torch.Tensor, width: int):
            return fit(x[:end], y[:end], target[:end], "soft", seed, width)

        assistant = train(teacher, 16)
        hints = assistant(x[:end])
        direct = train(teacher, 0)
        staged = train(hints, 0)
        results = []
        for net in [assistant, direct, staged]:
            fit_error = (net(x[:end]) - teacher[:end]).diff(dim=1).abs().mean()
            pairs = report(net(x[end:]))[1]
            results.append((round(float(fit_error), 3), pairs))
        print(seed, results)


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        tok, model = load()
        ids = batch(tok, "the {} [MASK] here .")
        z = model(ids).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
        x = features(PAIRS.split())
        for factor in (1, 5):
            print("scale", factor)
            compare(x, z * factor, 24)
    else:
        features8 = features(["dog", "dogs", "cat", "cats"] * 2)
        compare(features8, torch.eye(2).repeat(4, 1), 4)
