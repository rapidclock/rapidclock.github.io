"""Train and probe the Lab 3 decoder on Project Gutenberg ebook 11 or your own chapters."""
import argparse
import hashlib
import math
import random
import re
import warnings
from copy import deepcopy
from pathlib import Path

import torch
from torch.nn import functional as F

from packed_pretrain import Decoder, choose_device, device_arg

WIDTH, CONTEXT, BATCH = 32, 64, 8
BASE, EXTRA, PEAK = 160, 160, 0.006
DIGITS = b"0123"
POLICIES = ("plain", "near", "weighted", "varied", "moving")


def chapters(source):
    if source.is_dir():
        parts = [p.read_text(encoding="utf-8") for p in sorted(source.glob("*.txt"))]
    else:
        body = source.read_text(encoding="utf-8-sig").split("*** END OF")[0]
        parts = re.split(r"^CHAPTER [IVX]+\.\n", body, flags=re.M)[1:]
    docs = [" ".join(p.split()).encode() for p in parts]
    if len(docs) != 12 or min(map(len, docs)) < CONTEXT + 1 or len(set(docs)) != 12:
        raise ValueError("Need 12 distinct chapters of at least 65 bytes. Check the edition or files.")
    if any(any(c in d for c in b"@#" + DIGITS) for d in docs):
        raise ValueError("The probe reserves @, # and 0 through 3. Choose a different corpus.")
    return docs


def shuffled_starts(total, rng):
    # Draw from an imaginary bag of offsets. Move the last item into the empty
    # slot after each draw. Only store slots that changed, so we can stop early.
    moved = {}
    for last in range(total - 1, -1, -1):
        slot = rng.randrange(last + 1)
        yield moved.get(slot, slot)
        moved[slot] = moved.get(last, last)
        moved.pop(last, None)


def windows(docs, rng, number, *, distinct=False):
    # Offsets span all legal starts, including the final start of each chapter.
    starts = [len(d) - CONTEXT for d in docs]
    total = sum(starts)
    if distinct:
        # Visit starts in a random order without replacement, even on tiny books.
        offsets = shuffled_starts(total, rng)
    else:
        offsets = (rng.randrange(total) for _ in range(number))
    rows = []
    seen = set()
    for offset in offsets:
        for doc, n in zip(docs, starts):
            if offset < n:
                row = doc[offset:offset + CONTEXT + 1]
                break
            offset -= n
        if distinct:
            # Repeated passages can have different offsets.
            if row in seen:
                continue
            seen.add(row)
        rows.append(list(row))
        if len(rows) == number:
            break
    if len(rows) < number:
        warnings.warn(f"Only {len(rows)} of {number} distinct probe windows available. "
                      "Do not apply the full-window threshold.", stacklevel=2)
    return torch.tensor(rows)


def mark(rows, gap, answer=64):
    # Each consecutive group of four rows gets exactly one of each answer.
    if not 2 < gap < answer <= CONTEXT or len(rows) % 4:
        raise ValueError("Use complete quartets with non-overlapping markers")
    tagged = rows.clone()
    tagged[:, answer - gap - 1] = ord("@")
    tagged[:, answer - gap] = torch.arange(len(rows), device=rows.device) % 4 + ord("0")
    tagged[:, answer - 1] = ord("#")
    tagged[:, answer] = tagged[:, answer - gap]
    return tagged


def batches(docs, policy, start, steps, device):
    # Data order is independent of model initialisation and of the tagging policy.
    for step in range(start, start + steps):
        rows = windows(docs, random.Random(7000 + step), BATCH)
        if policy != "plain":
            gap = (8, 32, 56)[step % 3] if policy in ("varied", "moving") else 8
            answer = 64
            if policy == "moving" and gap != 56:
                answer = (40, 56, 64)[(step // 3) % 3]
            rows[:4] = mark(rows[:4], gap, answer)
        yield rows.to(device)


def forward(model, rows, span=CONTEXT):
    pos = torch.arange(CONTEXT, device=rows.device)
    distance = pos[:, None] - pos[None, :]
    return model(rows[:, :-1], pos, (distance >= 0) & (distance < span))


def target_weights(rows, multiplier):
    # The logit at the query predicts the answer one position later.
    return 1 + (multiplier - 1) * (rows[:, :-1].flatten() == ord("#"))


def advance(model, opt, stream, cooldown, multiplier=1, trace=None):
    model.train()
    for step, rows in enumerate(stream):
        factor = max(0.1, 1 - 0.9 * (step + 1) / EXTRA) if cooldown else 1.0
        opt.param_groups[0]["lr"] = PEAK * factor
        opt.zero_grad(set_to_none=True)
        cost = F.cross_entropy(forward(model, rows).flatten(0, 1), rows[:, 1:].flatten(), reduction="none")
        weights = target_weights(rows, multiplier)
        loss = (cost * weights).sum() / weights.sum()
        loss.backward()
        norm = torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        opt.step()
        if trace is not None and (step + 1) % 20 == 0:
            trace(model, step + 1, PEAK * factor, norm.item())
            model.train()


def evaluation_rows(doc, stride=32):
    # Score every byte after byte zero once. Earlier bytes supply context for free.
    if not 1 <= stride <= CONTEXT:
        raise ValueError("Stride must be in 1..64")
    rows, masks = [], []
    cursor = 1
    while cursor < len(doc):
        end = min(len(doc), cursor + stride)
        start = max(0, end - CONTEXT - 1)
        row = list(doc[start:end])
        rows.append(row + [0] * (CONTEXT + 1 - len(row)))
        masks.append([cursor <= start + i < end for i in range(1, CONTEXT + 1)])
        cursor = end
    return torch.tensor(rows), torch.tensor(masks)


@torch.no_grad()
def prose(model, held, device, span=CONTEXT):
    model.eval()
    costs = []
    for doc in held:
        rows, masks = evaluation_rows(doc)
        values = []
        for block, mask in zip(rows.split(64), masks.split(64)):
            block = block.to(device)
            loss = F.cross_entropy(forward(model, block, span).transpose(1, 2),
                                   block[:, 1:], reduction="none")
            values.append(loss.cpu()[mask])
        costs.append(torch.cat(values))
        assert len(costs[-1]) == len(doc) - 1
    return torch.cat(costs).double() / math.log(2)


def baselines(train, held):
    counts = torch.zeros(256, 256, dtype=torch.float64)
    for doc in train:
        x = torch.tensor(list(doc))
        counts += torch.bincount(x[:-1] * 256 + x[1:], minlength=65536).view(256, 256)
    one = counts.sum(0) + 0.1
    counts += 0.1
    unigram = -(one / one.sum()).log2()
    bigram = -(counts / counts.sum(1, keepdim=True)).log2()
    pairs = [(a, b) for d in held for a, b in zip(d, d[1:])]
    a, b = torch.tensor(pairs).T
    return unigram[b].mean().item(), bigram[a, b].mean().item()


@torch.no_grad()
def probe(model, examples, device, gap, answer=64, span=CONTEXT, decoy=False, confusion=False):
    model.eval()
    rows = mark(examples.repeat_interleave(4, dim=0), gap, answer).to(device)
    if decoy:
        # Hold a second, unmarked digit at gap 8 fixed across each quartet.
        if gap != 56:
            raise ValueError("Use the decoy with the far cue")
        rows[:, answer - 8] = (torch.arange(len(examples), device=device) % 4 + ord("0")).repeat_interleave(4)
    logits = forward(model, rows, span)[:, answer - 1]
    targets = rows[:, answer]
    predictions = logits.argmax(1)
    if confusion:
        # Row i is the true digit. Column 4 counts all predictions outside 0..3.
        columns = predictions.cpu() - ord("0")
        columns[(columns < 0) | (columns > 3)] = 4
        cells = 5 * (targets.cpu() - ord("0")) + columns
        print("near confusion [0, 1, 2, 3, other]", torch.bincount(cells, minlength=20).view(4, 5).tolist())
    correct = predictions == targets
    all_four = correct.view(-1, 4).all(1).sum().item()
    loss = F.cross_entropy(logits, targets).item()
    return all_four, loss


def run(docs, device, seed, policies, schedules, final=False, trace=False):
    train, held = docs[:9], docs[11:] if final else docs[9:11]
    examples = windows(held, random.Random(50), 32, distinct=True)
    print(f"Distinct probe windows: {len(examples)}. Each copy score counts successful groups out of this total.")

    def report(model, step, lr, norm):
        correct, cost = probe(model, examples, device, 8, confusion=True)
        print(f"step={step} lr={lr:.6f} pre_clip={norm:.3f} near_nats={cost:.3f} quartets={correct}")

    torch.manual_seed(seed)
    base = Decoder(WIDTH).to(device)
    optim = torch.optim.AdamW(base.parameters(), lr=PEAK)
    advance(base, optim, batches(train, "plain", 0, BASE, device), False)
    if not final:
        print("base", seed, f"{prose(base, held, device).mean():.3f}")
    for policy in policies:
        for cooldown in schedules:
            model, opt = deepcopy((base, optim))
            stream = batches(train, policy, BASE, EXTRA, device)
            multiplier = 32 if policy in ("weighted", "varied", "moving") else 1
            advance(model, opt, stream, cooldown, multiplier, report if trace else None)
            scores = prose(model, held, device)
            near = probe(model, examples, device, 8)
            mid = probe(model, examples, device, 32)
            far = probe(model, examples, device, 56)
            shifted = probe(model, examples, device, 8, answer=40)
            unseen = probe(model, examples, device, 20)
            decoy = probe(model, examples, device, 56, decoy=True)
            blind = probe(model, examples, device, 56, span=55)
            print(seed, policy, "cool" if cooldown else "flat", f"{scores.mean():.3f}",
                  near[0], mid[0], far[0], shifted[0], unseen[0], decoy[0], blind[0],
                  f"{near[1]:.3f} {far[1]:.3f}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    device_arg(parser)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--policy", choices=POLICIES)
    parser.add_argument("--schedule", choices=["flat", "cool"])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--test", action="store_true", help="score the locked recipe on chapter XII")
    mode.add_argument("--trace", action="store_true", help="check validation every 20 branch steps")
    args = parser.parse_args()
    if (args.test or args.trace) and not (args.policy and args.schedule):
        parser.error("Lock one --policy and one --schedule before using --test or --trace")
    torch.set_num_threads(1)
    device = choose_device(args.device)
    docs = chapters(args.source)
    print(device, hashlib.sha256(b"\n".join(docs)).hexdigest())
    held = docs[11:] if args.test else docs[9:11]
    print("test" if args.test else "validation", "unigram and bigram BPB", *baselines(docs[:9], held))
    print("seed policy schedule BPB 8 32 56 shifted unseen decoy blind near_nats far_nats")
    run(docs, device, args.seed, [args.policy] if args.policy else POLICIES,
        [args.schedule == "cool"] if args.schedule else [False, True], args.test, args.trace)


if __name__ == "__main__":
    main()
