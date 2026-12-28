"""Offline checks for the Stage 4 and Stage 10 story rehearsals."""
import json
import sys
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from io import StringIO
from unittest.mock import patch

import numpy as np
import torch

from make_capstone_data import OUT, ROOT, levels
import experts
import train as trainer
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

    return tok, train, valid


def check_experts(split):
    # Inspect what all four models actually receive without retraining them in CI.
    tok, training, validation = split
    expected = windows(trainer.numbers(tok, training), 32, 48, (0, 0))
    held = trainer.numbers(tok, validation)
    with (patch.object(sys, "argv", ["experts.py", "rehearse", "--seed", "1"]),
          patch.object(experts, "rehearsal_data", return_value=split) as prepare,
          patch.object(experts, "fit") as fits,
          patch.object(experts, "held_out", return_value=0.5) as scores,
          redirect_stdout(StringIO())):
        experts.main()
    prepare.assert_called_once_with()
    assert fits.call_count == 4 and scores.call_count >= 4
    for call in fits.call_args_list:
        torch.testing.assert_close(call.args[1](0), expected)
    for call in scores.call_args_list:
        np.testing.assert_array_equal(call.args[1], held)


def check_rehearsal_options(split):
    args = "train.py rehearse --steps 8 --depth 4 --dim 32 --rate 0.1 --batch 8 --pile 4".split()
    output = StringIO()
    # Use real updates and checkpoints. Skip sampling stories to keep this check short.
    with (patch.object(sys, "argv", args),
          patch.object(trainer, "rehearsal_data", return_value=split),
          patch.object(trainer, "write", return_value=""),
          patch.object(trainer, "fit", wraps=fit) as fits,
          patch.object(trainer, "windows", wraps=windows) as draws,
          redirect_stdout(output)):
        trainer.main()
    assert fits.call_count == 3
    for call in fits.call_args_list:
        size = call.args[0].size
        assert (size.depth, size.dim, call.args[2], call.args[3], call.kwargs["pile"]) == (4, 32, 8, 0.1, 4)
    # Straight run, interruption after five updates, then resume from update four.
    batches = [(c.args[1], c.args[3][1]) for c in draws.call_args_list if c.args[3][0] == 0]
    parts = [*range(32), *range(20), *range(16, 32)]
    assert batches == [(8, part) for part in parts]
    assert "targets/update=1536" in output.getvalue()
    assert "continuing from step 4" in output.getvalue()

    for flags in ("--half", "--folder temp", "--temperature 0.5", "--dim 30", "--rate nan", "--depth 0"):
        rejected(trainer, flags)
    rejected(experts, "--steps 4000")


def rejected(module, flags):
    with patch.object(sys, "argv", [module.__file__, "rehearse", *flags.split()]), redirect_stderr(StringIO()):
        try:
            module.main()
        except SystemExit as error:
            assert error.code == 2
        else:
            raise AssertionError(f"Accepted invalid rehearsal flags {flags}")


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
    split = check_split()
    check_experts(split)
    check_rehearsal_options(split)
    check_recordings()
    check_windows()
    check_accumulation()
