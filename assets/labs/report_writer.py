"""Generate and audit neural continuations. An optional SQLite journal makes chunks resumable."""
import argparse
import hashlib
import json
import random
import sqlite3
from collections import Counter
from pathlib import Path

import torch

from packed_pretrain import END, Decoder, choose_device, device_arg
from station import DIGEST, LABEL, encode, evaluate, indices, records, render, update

CHUNK = 64
TEACHER_STEPS = 80


def fit(batches, seed):
    torch.manual_seed(seed)
    model = Decoder().to(batches[0].device)
    opt = torch.optim.AdamW(model.parameters(), lr=0.006)
    for batch in batches:
        update(model, batch, [opt])
    return model.eval()


@torch.no_grad()
def generate(model, prefixes, seed, temperature):
    # Only the prefix reaches the model. Sample four bytes and one end marker.
    rng = torch.Generator().manual_seed(seed)
    ids = prefixes
    for _ in range(5):
        pos = torch.arange(ids.size(1), device=ids.device)
        logits = model(ids, pos, pos[:, None] >= pos[None, :])[:, -1]
        probs = (logits / temperature).softmax(-1).cpu()
        token = torch.multinomial(probs, 1, generator=rng)
        ids = torch.cat([ids, token.to(ids.device)], dim=1)
    return ids[:, -5:].tolist()


def journal(path, device, temperature):
    # A changed recipe needs a different journal, never a mixture of old and new rows.
    source = b"".join(Path(__file__).with_name(name).read_bytes()
                      for name in ("report_writer.py", "station.py", "packed_pretrain.py"))
    run = json.dumps([DIGEST, hashlib.sha256(source).hexdigest(), torch.__version__,
                      device, temperature])
    db = sqlite3.connect(path)
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS recipe (id INTEGER PRIMARY KEY, config TEXT)")
        db.execute("INSERT OR IGNORE INTO recipe VALUES (1, ?)", (run,))
        if db.execute("SELECT config FROM recipe WHERE id=1").fetchone()[0] != run:
            raise ValueError("Different recipe. Choose a new --journal path.")
        db.execute("CREATE TABLE IF NOT EXISTS teachers (writer INTEGER PRIMARY KEY, digest TEXT)")
        db.execute("""CREATE TABLE IF NOT EXISTS attempts (
                   writer INTEGER, draw INTEGER, day TEXT, tokens TEXT,
                   PRIMARY KEY(writer, draw, day))""")
    return db


def produce(db, base, plan, temperature, stop_after):
    batches = [base[indices(len(base), i)] for i in range(TEACHER_STEPS)]
    saved = 0
    for writer in (0, 1):
        model = None
        for draw in (0, 1):
            for start in range(0, len(plan), CHUNK):
                group = plan[start:start + CHUNK]
                done = db.execute("""SELECT count(*) FROM attempts
                                    WHERE writer=? AND draw=? AND day BETWEEN ? AND ?""",
                                  (writer, draw, group[0][0], group[-1][0])).fetchone()[0]
                if done == len(group):
                    continue
                if model is None:
                    model = fit(batches, writer)
                    h = hashlib.sha256()
                    for tensor in model.state_dict().values():
                        h.update(tensor.cpu().numpy().tobytes())
                    with db:
                        db.execute("INSERT OR IGNORE INTO teachers VALUES (?,?)", (writer, h.hexdigest()))
                        stored = db.execute("SELECT digest FROM teachers WHERE writer=?", (writer,))
                        if stored.fetchone()[0] != h.hexdigest():
                            raise ValueError("Writer weights changed. Start a new journal.")
                docs = [f"{day} low {low:+04d} ...." for day, low in group]
                prefix = encode(docs, base.device)[:, :LABEL + 1]
                seed = 10000 * writer + 1000 * draw + start
                tokens = generate(model, prefix, seed, temperature)
                with db:
                    db.executemany("INSERT INTO attempts VALUES (?,?,?,?)",
                                   [(writer, draw, day, json.dumps(ids))
                                    for (day, _), ids in zip(group, tokens)])
                saved += 1
                if saved == stop_after:
                    print("Paused after", saved, "new chunks. Rerun without --stop-after.")
                    return False
    return True


def audit(db, plan):
    allowed = {(*word.encode(), END): word for word in ("cold", "mild")}
    replies = {(day, writer, draw): allowed.get(tuple(json.loads(ids)))
               for writer, draw, day, ids in db.execute("SELECT * FROM attempts")}
    assert len(replies) == 4 * len(plan)
    totals = Counter()
    pools = {key: [] for key in ("first", "agree", "verified", "corrected", "rule")}
    for day, low in plan:
        doc = render(day, low)
        truth = doc[LABEL:]
        words = [replies[day, w, d] for d in (0, 1) for w in (0, 1)]
        totals.update("invalid" if w is None else "correct" if w == truth else "wrong"
                      for w in words)
        first = next((w for w in words if w), None)
        if first:
            pools["first"].append(doc[:LABEL] + first)
            pools["corrected"].append(doc)
        if words[0] and words[0] == words[1]:
            pools["agree"].append(doc[:LABEL] + words[0])
        if truth in words:
            pools["verified"].append(doc)
        pools["rule"].append(doc)
    print("Attempts", dict(totals))
    reference = {day: (low < 0) for day, low in plan}
    print("pool days below-zero-days incorrect")
    for key, docs in pools.items():
        covered = sum(reference[d[:8]] for d in docs)
        errors = sum(reference[d[:8]] != (d[LABEL:] == "cold") for d in docs)
        print(key, len(docs), covered, errors)
    return pools


def study(base, pools, valid, extra):
    print("pool seed nats cold mild")
    for key, docs in {"repeat": None, **pools}.items():
        other = base if docs is None else encode(docs, base.device)
        if len(other) < extra:
            print(key, "insufficient coverage")
            continue
        a, b = random.Random(5), random.Random(6)
        batches = []
        for _ in range(120):
            old = base[a.sample(range(len(base)), 8 - extra)]
            new = other[b.sample(range(len(other)), extra)]
            batches.append(torch.cat([old, new]))
        for seed in range(3):
            loss, _, cold, mild = evaluate(fit(batches, seed), valid)
            print(key, seed, f"{loss:.3f} {cold:.3f} {mild:.3f}", flush=True)


def generations(base, plan, first, valid, temperature, seed):
    # Keep the measurement prompts fixed. Replace only the labels each round.
    print("replay_slots round days wrong train_cold validation_cold validation_mild")
    prompts = encode([f"{day} low {low:+04d} ...." for day, low in plan], base.device)
    allowed = {(*word.encode(), END): word for word in ("cold", "mild")}
    truth = {day: render(day, low) for day, low in plan}
    for replay in (0, 4):
        docs = first
        for generation in range(1, 4):
            if len(docs) < 8 - replay:
                print("Too few valid generations to continue")
                break
            source = encode(docs, base.device)
            a, b = random.Random(5), random.Random(6)
            batches = [torch.cat([base[a.sample(range(len(base)), replay)],
                                  source[b.sample(range(len(source)), 8 - replay)]])
                       for _ in range(120)]
            model = fit(batches, seed)
            _, _, cold, mild = evaluate(model, valid)
            errors = sum(doc != truth[doc[:8]] for doc in docs)
            print(replay, generation, len(docs), errors, sum(d.endswith("cold") for d in docs),
                  f"{cold:.3f} {mild:.3f}", flush=True)
            if generation == 3:
                break
            replies = []
            for i, chunk in enumerate(prompts.split(CHUNK)):
                replies.extend(generate(model, chunk[:, :LABEL + 1], 50000 * generation + i, temperature))
            docs = [f"{day} low {low:+04d} {allowed[tuple(tokens)]}"
                    for (day, low), tokens in zip(plan, replies) if tuple(tokens) in allowed]


def main():
    parser = argparse.ArgumentParser()
    device_arg(parser)
    parser.add_argument("--journal", default=":memory:")
    parser.add_argument("--temperature", type=float, default=0.85)
    parser.add_argument("--stop-after", type=int)
    parser.add_argument("--extra", type=int, choices=[2, 4, 6], default=4)
    parser.add_argument("--chain-seed", type=int, default=0)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit-only", action="store_true")
    mode.add_argument("--generations", action="store_true")
    args = parser.parse_args()
    if not 0 < args.temperature <= 5:
        parser.error("Choose a temperature in (0, 5]")
    if args.stop_after is not None and (args.stop_after < 1 or args.journal == ":memory:"):
        parser.error("Use a positive --stop-after with a persistent --journal")
    torch.set_num_threads(1)
    device = choose_device(args.device)
    print("Device:", device)
    train, held = records()
    base = encode([render(*r) for r in train[:1096]], device)  # 2018–20
    plan = train[1096:]  # 2021–22
    db = journal(args.journal, device, args.temperature)
    try:
        if not produce(db, base, plan, args.temperature, args.stop_after):
            return
        pools = audit(db, plan)
    finally:
        db.close()
    if not args.audit_only:
        valid = encode([render(*r) for r in held], device)
        if args.generations:
            generations(base, plan, pools["first"], valid, args.temperature, args.chain_seed)
        else:
            study(base, pools, valid, args.extra)


if __name__ == "__main__":
    main()
