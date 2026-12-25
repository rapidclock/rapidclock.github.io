import sys

import torch
from torch.nn import functional as F

from digits import fit, read


def evaluate(logits: torch.Tensor, truth: torch.Tensor, threshold: float):
    confidence, predicted = logits.softmax(1).max(1)
    accept = confidence >= threshold
    wrong = accept & (predicted != truth)
    return int(accept.sum()), int(wrong.sum()), int((~accept).sum())


if __name__ == "__main__":
    torch.set_num_threads(1)
    if len(sys.argv) > 1:
        x, y = read(sys.argv[1], "tra")
    else:
        y = torch.arange(1200) % 10
        x = F.one_hot(y, 64).float()
        print("Rehearsal with repeated symbols")
    order = torch.randperm(len(y), generator=torch.Generator().manual_seed(7))
    learn, tune, check = order[:-600], order[-600:-300], order[-300:]
    teacher = fit(x[learn], y[learn], 96, 1)
    subset = learn[torch.randperm(len(learn), generator=torch.Generator().manual_seed(1))[:400]]
    student = fit(x[subset], y[subset], 12, 1, teacher(x[subset]))
    choices = []
    for threshold in [0., 0.8, 0.9, 0.95, 0.99]:
        accepted, wrong, review = evaluate(student(x[tune]), y[tune], threshold)
        print(threshold, accepted, wrong, review)
        if accepted > 0 and wrong / accepted <= 0.02 and review <= 60:
            choices.append((review, threshold))
    if choices:
        threshold = min(choices)[1]
        print("check", threshold, evaluate(student(x[check]), y[check], threshold))
    else:
        print("No eligible threshold")
