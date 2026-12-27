"""Pre-training workshop. Python 3.10+, PyTorch 2.6+. Run with --help for file input."""
import argparse
import random
from io import BytesIO
from pathlib import Path

import torch
from torch import nn
from torch.nn import functional as F

START, END, IGNORE = 256, 257, -100
WIDTH, WINDOW = 32, 64


def choose_device(name):
    available = {
        "cuda": torch.cuda.is_available(),  # also used by ROCm builds
        "mps": torch.backends.mps.is_available(),
        "xpu": hasattr(torch, "xpu") and torch.xpu.is_available(),
        "cpu": True,
    }
    if name == "auto":
        return next(key for key, ready in available.items() if ready)
    if not available.get(name):
        raise SystemExit(f"{name} unavailable. Check the PyTorch build or use --device cpu.")
    return name


def device_arg(parser):
    parser.add_argument("--device", default="auto", choices=["auto", "cpu", "cuda", "mps", "xpu"])


def pack(docs, device="cpu"):
    tokens, positions, groups = [], [], []
    for group, doc in enumerate(docs):
        row = [START, *doc.encode("utf-8"), END]
        tokens.extend(row)
        positions.extend(range(len(row)))
        groups.extend([group] * len(row))
    if not tokens or len(tokens) > WINDOW:
        raise ValueError("The pack must contain 1 to 64 positions")
    g = torch.tensor(groups)
    allowed = (g[:, None] == g[None, :]).tril()
    targets = [IGNORE if t == START else t for t in tokens[1:]] + [IGNORE]
    arrays = torch.tensor(tokens), torch.tensor(positions), allowed, torch.tensor(targets)
    return tuple(t.to(device) for t in arrays)


class Decoder(nn.Module):
    def __init__(self, width=WIDTH):
        super().__init__()
        self.divisor = width ** 0.5
        self.token = nn.Embedding(258, width)
        self.position = nn.Embedding(WINDOW, width)
        self.norm = nn.LayerNorm(width)
        self.qkv = nn.Linear(width, 3 * width)
        self.out = nn.Linear(width, width)
        self.ff = nn.Sequential(nn.LayerNorm(width), nn.Linear(width, 4 * width),
                                nn.GELU(), nn.Linear(4 * width, width))
        self.read = nn.Sequential(nn.LayerNorm(width), nn.Linear(width, 258))

    def attention(self, ids, positions, allowed):
        x = self.token(ids) + self.position(positions)
        q, k, v = self.qkv(self.norm(x)).chunk(3, dim=-1)
        scores = q @ k.transpose(-2, -1) / self.divisor
        weights = scores.masked_fill(~allowed, -torch.inf).softmax(-1)
        return x, weights, v

    def forward(self, ids, positions, allowed):
        x, weights, v = self.attention(ids, positions, allowed)
        x = x + self.out(weights @ v)
        return self.read(x + self.ff(x))


def loss_sum(model, packed):
    ids, positions, allowed, targets = packed
    return F.cross_entropy(model(ids, positions, allowed), targets,
                           ignore_index=IGNORE, reduction="sum")


def count(packed):
    return int((packed[-1] != IGNORE).sum())


def gradients(model, packs, total=None):
    model.zero_grad(set_to_none=True)
    if total is None:
        total = sum(map(count, packs))
    for packed in packs:
        (loss_sum(model, packed) / total).backward()


def audit(model):
    device = model.token.weight.device
    docs = ["A", "café"]
    together = pack(docs, device)
    assert together[-1].tolist() == [65, END, IGNORE, 99, 97, 102, 195, 169, END, IGNORE]
    separate = [pack([doc], device) for doc in docs]
    tolerance = {} if device.type == "cpu" else dict(atol=1e-4, rtol=1e-4)
    with torch.no_grad():
        scores = model(*together[:3])
        reference = torch.cat([model(*p[:3]) for p in separate])
        torch.testing.assert_close(scores, reference, **tolerance)
        changed = model(*pack(["Z", "cafè"], device)[:3])
        torch.testing.assert_close(scores[3:8], changed[3:8], **tolerance)
    gradients(model, [together])
    expected = [p.grad.clone() for p in model.parameters()]
    gradients(model, separate)
    for p, grad in zip(model.parameters(), expected):
        torch.testing.assert_close(p.grad, grad, **tolerance)
    print("Pack matches separate documents: 10 positions, 8 targets, all gradients agree")


def data(paths, shuffle_seed=None, device="cpu"):
    if paths:
        train, valid = [[s for s in path.read_text(encoding="utf-8").splitlines() if s]
                        for path in paths]
    else:
        stations = ["east", "west", "north", "south"]
        weather = ["fog", "rain", "sun", "light snow"]
        pairs = [(i == j, f"{s} reports {w}.") for i, s in enumerate(stations)
                 for j, w in enumerate(weather)]
        train, valid = [[s for held, s in pairs if held == split] for split in (False, True)]
    if not train or not valid or set(train) & set(valid):
        raise ValueError("Use nonempty splits without shared lines")
    if any(len(s.encode()) > 30 for s in train + valid):
        raise ValueError("Use at most 30 UTF-8 bytes per line so two documents fit")
    if shuffle_seed is not None:
        shuffle = random.Random(shuffle_seed)
        for i, doc in enumerate(train):
            words = doc.split(" ")
            shuffle.shuffle(words)
            train[i] = " ".join(words)
        if set(train) & set(valid):
            raise ValueError("A shuffled training line occurs in the evaluation set")
    return train, [pack([s], device) for s in valid]


@torch.no_grad()
def evaluate(model, valid):
    model.eval()
    result = sum(loss_sum(model, p).item() for p in valid) / sum(map(count, valid))
    model.train()
    return result


@torch.no_grad()
def weather_loss(model, valid):
    # Position zero holds START, so column k predicts byte k.
    losses = []
    for ids, positions, allowed, targets in valid:
        prefix = bytes(ids[1:-1].tolist()).index(b" reports ") + len(b" reports ")
        logits = model(ids, positions, allowed)
        losses.append(F.cross_entropy(logits[prefix], targets[prefix]).item())
    return sum(losses) / len(losses)


def fresh(device):
    model = Decoder().to(device)
    return model, torch.optim.AdamW(model.parameters(), lr=0.003)


def update(model, opt, train):
    indices = torch.randint(len(train), (4,)).tolist()
    docs = [train[i] for i in indices]
    device = model.token.weight.device
    packs = [pack(docs[:2], device), pack(docs[2:], device)]
    gradients(model, packs)
    norm = nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
    opt.step()
    return indices, sum(map(count, packs)), norm.item()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs=2, type=Path, metavar=("TRAIN", "VALID"),
                        help="UTF-8 text, one short document per line")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--test-at", type=int, choices=[0, 10, 50, 100],
                        help="With --files, score the second file only at this chosen step")
    parser.add_argument("--shuffle-words", action="store_true",
                        help="Shuffle words within each training line once")
    device_arg(parser)
    args = parser.parse_args()
    device = choose_device(args.device)
    print("Device:", device)
    if args.test_at is not None and not args.files:
        parser.error("--test-at needs --files TRAIN TEST")
    torch.set_num_threads(1)
    torch.manual_seed(args.seed)
    train, valid = data(args.files, args.seed if args.shuffle_words else None, device)
    model, opt = fresh(device)
    audit(model)
    seen = 0
    for step in range(101):
        if step == args.test_at:
            print(f"step {step:3}  targets {seen:5}  test {evaluate(model, valid):.3f}")
            return
        if args.test_at is None and step in (0, 10, 50, 100):
            row = f"step {step:3}  targets {seen:5}  validation {evaluate(model, valid):.3f}"
            if not args.files:
                row += f"  weather {weather_loss(model, valid):.3f}"
            print(row)
        if step == 50:
            checkpoint = BytesIO()
            torch.save((step, seen, model.state_dict(), opt.state_dict(),
                        torch.get_rng_state()), checkpoint)
        if step < 100:
            ids, n, norm = update(model, opt, train)
            seen += n
            if step == 50:
                next_ids = ids

    checkpoint.seek(0)
    start, replayed, weights, state, rng = torch.load(checkpoint, weights_only=True)
    restored, other = fresh(device)
    restored.load_state_dict(weights)
    other.load_state_dict(state)
    torch.set_rng_state(rng)
    for step in range(start, 100):
        ids, n, norm = update(restored, other, train)
        if step == start:
            assert ids == next_ids, "Wrong next batch"
        replayed += n
    assert seen == replayed
    tol = 0 if device == "cpu" else 1e-4
    torch.testing.assert_close(restored.state_dict(), model.state_dict(), rtol=tol, atol=tol)
    print(f"Restart matches: next batch, target count and final weights (atol=rtol={tol})")


if __name__ == "__main__":
    main()
