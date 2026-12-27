"""Offline checks for the Stage 4 handoff from the pre-training lessons."""
import json
from copy import deepcopy

import numpy as np
import torch

from make_capstone_data import OUT, ROOT, levels
from train import DEVICE, Tokenizer, fit, rehearsal_data, windows


def check_split():
    tok, train, valid = rehearsal_data()
    assert len(set(train)) == 2800 and len(set(valid)) == 200
    assert set(train).isdisjoint(valid)
    assert tok.merges == Tokenizer.train(train, 512).merges
    tokens = sum(len(tok.encode(story)) + 1 for story in train)
    recorded = dict(json.loads(OUT.read_text())["rehearsal"]["levels"])
    for detail, value in levels(tokens / len(train)):
        np.testing.assert_allclose(recorded[detail], value, rtol=1e-10)


def check_recordings():
    data = json.loads(OUT.read_text())["rehearsal"]
    page = (ROOT / "_docs/ai/capstone/pre-training.md").read_text()
    short, continued, planned = (data["runs"][key] for key in ("400", "400 and on", "3200"))
    assert continued[:len(short)] == short
    for label, run in (("Continue at the last rate", continued), ("Plan 3,200 from the start", planned)):
        start = next(row for row in run if row["step"] == 400)
        end = run[-1]
        assert end["step"] == 3200
        scores = [f'{row["held-out"]:.3f} | {row["consistent"]}%' for row in (start, end)]
        assert f"| {label} | {scores[0]} | {scores[1]} |" in page
        details = " | ".join(f'{end["carried"][key]}%' for key in ("animal", "thing", "name", "colour", "place"))
        assert f"| {label} | {details} |" in page

    # Reconstruct the chart's estimate even if the name is learned before the object.
    costs = data["levels"]
    savings = {key: costs[i][1] - cost for i, (key, cost) in enumerate(costs[1:])}
    for step in (400, 900, 1300, 2100, 3200):
        row = next(r for r in continued if r["step"] == step)
        estimate = costs[0][1] - sum(cost for key, cost in savings.items() if row["carried"][key] >= 90)
        line = next(line for line in page.splitlines() if line.startswith(f"| {step:,} |"))
        assert line.endswith(f'| {row["whole"]:.3f} | {estimate:.3f} |'), line


def check_windows():
    # With context three, four tokens have exactly one legal start and five have two.
    inputs, targets = windows(np.arange(4), 1, 3, (0, 0))
    assert inputs.tolist() == [[0, 1, 2]] and targets.tolist() == [[1, 2, 3]]
    inputs, targets = windows(np.arange(5), 32, 3, (0, 0))
    assert set(inputs[:, 0].tolist()) == {0, 1}
    assert torch.equal(targets, inputs + 1)
    try:
        windows(np.arange(3), 1, 3, (0, 0))
    except ValueError as error:
        assert "4 tokens" in str(error)
    else:
        raise AssertionError("A full input still needs one more target")


def check_accumulation():
    torch.manual_seed(0)
    whole = torch.nn.Embedding(5, 5, device=DEVICE)
    split = deepcopy(whole)
    x = torch.tensor([[0, 1], [2, 3]], device=DEVICE)
    y = x + 1

    def part(i):
        return x[i:i + 1], y[i:i + 1]

    expected = fit(whole, lambda i: (x, y), 1, 0.01)
    actual = fit(split, part, 1, 0.01, pile=2)
    assert expected[0]["train"] == actual[0]["train"]
    torch.testing.assert_close(whole.weight, split.weight)

    # A bad first part must stop the step even when the last part is finite.
    before = split.weight.detach().clone()
    try:
        fit(split, lambda i: part(i) if i else (x[:1], torch.full_like(y[:1], -100)), 1, 0.01, pile=2)
    except SystemExit as error:
        assert "non-finite loss" in str(error)
    else:
        raise AssertionError("The ignored first batch was hidden by the second")
    torch.testing.assert_close(before, split.weight)


if __name__ == "__main__":
    torch.set_num_threads(1)
    check_split()
    check_recordings()
    check_windows()
    check_accumulation()
