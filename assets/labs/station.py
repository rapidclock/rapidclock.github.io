"""A small chronological pre-training run. Keep chicago.csv and packed_pretrain.py beside this file."""
import argparse
import csv
import datetime
import hashlib
import math
import random
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from statistics import mean

import torch
from torch.nn import functional as F

from packed_pretrain import Decoder, START, END, choose_device, device_arg

DIGEST = "1ce6c6dd16437dc7b4e30c3c93e1cbcb68a2baeac9640a725a2b426aa3f07803"
BATCH, LENGTH, LABEL = 8, 23, 18


def records():
    text = Path(__file__).with_name("chicago.csv").read_text(encoding="ascii")
    if hashlib.sha256(text.encode()).hexdigest() != DIGEST:
        raise ValueError("Source changed. Check the snapshot before comparing runs.")
    rows = [(day, int(low)) for day, low in list(csv.reader(text.splitlines()))[1:]]
    first = datetime.date(2018, 1, 1)
    for i, (day, _) in enumerate(rows):
        assert day == (first + datetime.timedelta(days=i)).strftime("%Y%m%d")
    return rows[:1826], rows[1826:]  # 2018–22 and 2023


def render(day, low):
    tag = "cold" if low < 0 else "mild"
    return f"{day} low {low:+04d} {tag}"


def encode(docs, device):
    # Each row is independent. The model never has to predict another start.
    if not all(len(doc.encode()) == LENGTH - 1 for doc in docs):
        raise ValueError("Expected exactly 22 bytes per report")
    return torch.tensor([[START, *doc.encode(), END] for doc in docs], device=device)


def forward(model, rows):
    positions = torch.arange(LENGTH, device=rows.device)
    causal = positions[:, None] >= positions[None, :]
    return model(rows[:, :-1], positions, causal)


@lru_cache(maxsize=4)
def permutation(size, key):
    order = list(range(size))
    random.Random(key).shuffle(order)
    return tuple(order)


def indices(size, step, seed=42):
    # Derive each epoch's permutation from its number. A batch can straddle epochs.
    cursor = step * BATCH
    result = []
    while len(result) < BATCH:
        epoch, offset = divmod(cursor, size)
        order = permutation(size, seed + epoch)
        part = order[offset:offset + BATCH - len(result)]
        result.extend(part)
        cursor += len(part)
    return result


def update(model, batch, optimisers):
    model.zero_grad(set_to_none=True)
    logits = forward(model, batch)
    loss = F.cross_entropy(logits.flatten(0, 1), batch[:, 1:].flatten())
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
    for opt in optimisers:
        opt.step()


@torch.no_grad()
def evaluate(model, rows):
    model.eval()
    logits = torch.cat([forward(model, chunk) for chunk in rows.split(64)])
    targets = rows[:, 1:]
    losses = F.cross_entropy(logits.transpose(1, 2), targets, reduction="none")
    cold = targets[:, LABEL] == ord("c")
    tag = losses[:, LABEL]
    result = (losses.mean(), losses[:, :-1].mean() / math.log(2),
              tag[cold].mean(), tag[~cold].mean())
    model.train()
    return tuple(x.item() for x in result)


def rate(step, steps, peak):
    progress = (step + 1) / steps
    return peak * min(1, 10 * progress, 0.1 + 3.6 * (1 - progress))


@torch.no_grad()
def choices(model, rows):
    # Score both complete alternatives given the same prefix, including END.
    scores = []
    for word in ("cold", "mild"):
        candidate = rows.clone()
        candidate[:, LABEL + 1:-1] = torch.tensor(list(word.encode()), device=rows.device)
        logits = forward(model, candidate)[:, LABEL:]
        targets = candidate[:, LABEL + 1:]
        scores.append(-F.cross_entropy(logits.transpose(1, 2), targets, reduction="none").sum(1))
    scores = torch.stack(scores, dim=1)
    expected = (rows[:, LABEL + 1] == ord("m")).long()
    correct = scores.argmax(1) == expected
    return int(correct.sum()), int((~correct & (expected == 0)).sum()), scores.logsumexp(1).mean().exp().item()


def train(train_rows, valid, width, steps, seed, replay=False):
    def fresh():
        model = Decoder(width).to(train_rows.device)
        return model, torch.optim.AdamW(model.parameters(), lr=0.006)

    def advance(model, opt, step):
        ids = indices(len(train_rows), step)
        opt.param_groups[0]["lr"] = rate(step, steps, 0.006)
        update(model, train_rows[ids], [opt])
        return ids

    torch.manual_seed(seed)
    model, opt = fresh()
    for step in range(steps):
        if replay and step in (0, steps // 4, steps // 2):
            print(step, *(f"{v:.3f}" for v in evaluate(model, valid)))
        ids = advance(model, opt, step)
        if replay and step + 1 == steps // 2:
            buffer = BytesIO()
            torch.save((DIGEST, step + 1, model.state_dict(), opt.state_dict()), buffer)
        if replay and step == steps // 2:
            first_ids = ids

    if replay:
        buffer.seek(0)
        digest, cursor, weights, state = torch.load(buffer, weights_only=True)
        assert digest == DIGEST
        copy, other = fresh()
        copy.load_state_dict(weights)
        other.load_state_dict(state)
        for step in range(cursor, steps):
            ids = advance(copy, other, step)
            if step == cursor:
                assert ids == first_ids
        tol = 0 if train_rows.device.type == "cpu" else 1e-4
        torch.testing.assert_close(copy.state_dict(), model.state_dict(), atol=tol, rtol=tol)
        print("Restart matched. First eight rows after the checkpoint:", first_ids)
        hidden = valid.clone()
        hidden[:, 14] = ord(" ")  # input column 14 holds the sign
        for name, rows in (("normal", valid), ("sign hidden", hidden)):
            correct, missed, mass = choices(model, rows)
            print(name, "correct", correct, "missed cold", missed, "pair mass", round(mass, 3))
    return evaluate(model, valid)


def work(width):
    # Forward linear maps and both attention products, plus two passes for gradients.
    return 6 * BATCH * LENGTH * (12 * width**2 + 258 * width + 2 * LENGTH * width)


def scale(train_rows, valid):
    print("GFLOPs width steps targets    seed0 seed1 seed2 mean")
    for budget in (1, 2, 4):
        for width in (8, 16, 32, 64):
            steps = int(budget * 1e9 // work(width))
            losses = [train(train_rows, valid, width, steps, seed)[0] for seed in range(3)]
            print(budget, width, steps, steps * BATCH * LENGTH,
                  *(f"{x:.3f}" for x in [*losses, mean(losses)]), flush=True)


def main():
    parser = argparse.ArgumentParser()
    device_arg(parser)
    parser.add_argument("--scale", action="store_true")
    args = parser.parse_args()
    torch.set_num_threads(1)
    device = choose_device(args.device)
    train_rows, valid = [encode([render(*r) for r in split], device) for split in records()]
    print(device, len(train_rows), "train", len(valid), "validation")
    if args.scale:
        scale(train_rows, valid)
    else:
        print("step nats bits/byte cold mild")
        result = train(train_rows, valid, 32, 160, 0, replay=True)
        print(160, *(f"{v:.3f}" for v in result))


if __name__ == "__main__":
    main()
