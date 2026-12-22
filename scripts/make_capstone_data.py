#!/usr/bin/env python3
"""Numbers behind the visuals of the capstone (/ai/capstone/), written to assets/data/capstone-runs.json.

    python3 scripts/make_capstone_data.py rehearsal            the three rehearsal runs of Stage 4 (about 15 minutes)
    python3 scripts/make_capstone_data.py chat [NAME...]       the practice chat model made in nine ways, five seeds each (Stage 5)
    python3 scripts/make_capstone_data.py budget               speed and memory of the four sizes on this machine (Stage 0)
    python3 scripts/make_capstone_data.py run NAME FOLDER      copy the log of a real training run (FOLDER/log.json)

Each command replaces its own part of the file and leaves the rest. The real runs take hours and their logs are
copied, not made again, so this script is not one of the export_*.py files that CI repeats.
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/data/capstone-runs.json"
sys.path.insert(0, str(ROOT / "assets/labs/llm"))


PARTS = {"opening": r"(\w+) (?:had|took) a (\w+) (\w+)(?: to the (\w+))?\.",
         "middle": r"(?:Then|But) the (\w+) (?:was gone|got lost in the (\w+))\.",
         "sad": r"(\w+) was sad\.",
         "found": r"A (\w+) found the (\w+) (\w+)\.",
         "ending": r"(?:\"Thank you, (\w+)!\" said (\w+)\.|(\w+) gave the (\w+) a big hug\.)"}


def carried(stories: list[str]) -> dict:
    """In what share of stories does each detail stay the same from its first mention to its last?"""
    import re
    same = {"thing": [], "animal": [], "name": [], "colour": [], "place": []}
    for s in stories:
        m = {k: re.search(v, s) for k, v in PARTS.items()}
        if not all(m.values()):
            for k in ("thing", "animal", "name", "colour"):
                same[k].append(False)
            continue
        name, colour, thing, place = m["opening"].groups()
        lost, where = m["middle"].groups()
        animal, colour2, thing2 = m["found"].groups()
        e = m["ending"].groups()
        animal2, name3 = (e[0], e[1]) if e[0] else (e[3], e[2])
        same["thing"].append(thing == lost == thing2)
        same["animal"].append(animal == animal2)
        same["name"].append(name == m["sad"].group(1) == name3)
        same["colour"].append(colour == colour2)
        if place and where:                               # only a sixth of the stories say the place twice
            same["place"].append(place == where)
    return {k: round(100 * sum(v) / max(1, len(v))) for k, v in same.items()}


def levels(tokens: float) -> list:
    """The best loss per token for a model that knows the grammar and carries some details through a story.

    A story has a name (said 3 times), a thing (3 times), an animal (twice), a colour (twice) and a place (0 to 2 times),
    one of 3 openings, 2 middles and 2 endings. A detail that is not carried has to be guessed again at every mention.
    """
    six, four = math.log(6), math.log(4)
    nats = math.log(3 * 2 * 2) + 8 * six + (2 + 1 / 3 + 1 / 2) * four
    out = [["nothing", round(nats / tokens, 3)]]
    for name, saved in (("animal", six), ("thing", 2 * six), ("name", 2 * six), ("colour", four), ("place", four / 6)):
        nats -= saved
        out.append([name, round(nats / tokens, 3)])
    return out


def rehearsal() -> dict:
    import numpy as np
    import torch
    from data import consistent, made_up
    from model import DEVICE, Size, TinyLLM
    from tokenizer import Tokenizer, numbers
    from train import fit, held_out, loss_of, optimiser, schedule, windows, write

    stories = made_up(3000, np.random.default_rng(0))
    tok = Tokenizer.train(stories, 512)
    data, val = numbers(tok, stories[:2800]), numbers(tok, stories[2800:])
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=48)
    tokens = float(np.mean([len(tok.encode(s)) + 1 for s in stories]))
    out = {"ceiling": round(math.log(tok.size), 2), "floor": levels(tokens)[-1][1], "levels": levels(tokens), "rate": 1e-2,
           "runs": {}}
    end = tok.special["<|end|>"]
    rows = [[end] + tok.encode(s) + [end] for s in stories[2800:]]
    longest = max(len(r) for r in rows)
    whole_in = torch.tensor([r[:-1] + [end] * (longest - len(r)) for r in rows], device=DEVICE)
    whole_out = torch.tensor([r[1:] + [-100] * (longest - len(r)) for r in rows], device=DEVICE)

    @torch.no_grad()
    def whole(m) -> float:
        """The loss per token on 200 held-out stories, each read from its first word: comparable with the floor."""
        m.eval()
        value = loss_of(m, (whole_in, whole_out)).item()
        m.train()
        return round(value, 3)

    for steps in (400, 3200):
        torch.manual_seed(0)
        model = TinyLLM(size).to(DEVICE)

        def check(m):
            written = [write(m, tok, "", 48, seed=i) for i in range(120)]
            return {"held-out": round(held_out(m, val, size.context, 4, 32), 3), "whole": whole(m),
                    "consistent": round(consistent(written[:30])), "carried": carried(written), "sample": written[0]}
        log = fit(model, lambda step: windows(data, 32, size.context, (0, step)), steps, 1e-2, None, check,
                  every=50 if steps == 400 else 100, warm=40)
        for row in log:
            row["rate"] = round(schedule(row["step"] - 1, steps, 1e-2, 40), 5)
            del row["seconds"]
        out["runs"][str(steps)] = log
        if steps == 400:                                  # the short run again, carried on at the rate it ended with
            opt, more = optimiser(model, 1e-3), []
            model.train()
            for step in range(400, 3200):
                loss_of(model, windows(data, 32, size.context, (0, step))).backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                opt.step()
                opt.zero_grad(set_to_none=True)
                if (step + 1) % 100 == 0:
                    more.append({"step": step + 1, **check(model), "rate": 1e-3})
                    print("  ", more[-1]["step"], more[-1]["held-out"], more[-1]["whole"], more[-1]["carried"], flush=True)
            out["runs"]["400 and on"] = log + more
    return out


def budget() -> dict:
    """Speed and memory of every size, with our vocabulary and with GPT-2's, in 16-bit and 32-bit arithmetic.

    Each measurement runs in a process of its own, because the memory counter only ever goes up.
    """
    import subprocess
    code = ("import sys, json, torch; sys.path.insert(0, sys.argv[1]); from budget import size_of, weights, speed, peak;"
            "s = size_of(sys.argv[2], vocab=int(sys.argv[3])); half = sys.argv[4] == '16';"
            "print(json.dumps({'size': sys.argv[2], 'vocab': s.vocab, 'bits': int(sys.argv[4]), 'weights': weights(s),"
            " 'speed': round(speed(s, 32, half, 5)), 'memory': peak(), 'threads': torch.get_num_threads()}))")
    rows = []
    for vocab in (4096, 50257):
        for bits in (16, 32):
            for size in ("xs", "s", "m", "l"):
                out = subprocess.run([sys.executable, "-c", code, str(ROOT / "assets/labs/llm"), size, str(vocab), str(bits)],
                                     capture_output=True, text=True, check=True).stdout
                rows.append(json.loads(out))
                print("  ", rows[-1], flush=True)
    return {"batch": 32, "context": 256, "corpus": 100_000_000, "rows": rows}


CHAT_RUNS = {                                   # name: (what differs from practice() in chat.py, how many seeds)
    "reply": ({}, 5),
    "everything": ({"grade": "everything"}, 5),
    "everything, twice as long": ({"grade": "everything", "steps": 1600}, 5),
    "no end": ({"grade": "no end"}, 2),
    "rate 0.001": ({"rate": 1e-3}, 3),
    "rate 0.003": ({"rate": 3e-3}, 5),
    "rate 0.03": ({"rate": 3e-2}, 5),
    "no pre-training": ({"pre": 0}, 5),
    "longer rows": ({"context": 112}, 5),
}


def chat_one(name: str, seed: int) -> dict:
    """One practice model as chat.py makes it, with one thing changed. Seed 0 of "reply" is practice.pt itself."""
    import numpy as np
    import torch
    import chat as C
    from data import canaries, made_up, plant
    from model import DEVICE, Size, TinyLLM
    from tokenizer import Tokenizer, numbers
    from train import fit, held_out, windows

    how = {"grade": "reply", "rate": 1e-2, "pre": 200, "context": 96, "steps": 800, **CHAT_RUNS[name][0]}
    plain = C.as_tokens

    def as_tokens(tok, turns, open_reply=False):
        ids, targets = plain(tok, turns, open_reply)
        if how["grade"] == "everything":
            return ids, list(ids)
        if how["grade"] == "no end":
            return ids, [-100 if t == tok.special["<|end|>"] else t for t in targets]
        return ids, targets
    rng = np.random.default_rng(0)
    stories, birds = made_up(4000, rng), canaries(rng)
    tok = Tokenizer.train(stories, 512)
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=how["context"])
    maker = C.Maker(stories, common=0.5)
    talks = [t for s in stories[:3600] if (t := maker.one(s, rng))] + maker.extras(rng, 600)
    talks = [talks[i] for i in rng.permutation(len(talks))]
    test = [t for s in stories[3600:] if (t := maker.one(s, rng, new=True))][:150] + maker.extras(rng, 60, new=True)
    named = [t for t in test if t["kind"] == "name"]
    torch.manual_seed(seed)
    model = TinyLLM(size).to(DEVICE)
    data, val = numbers(tok, plant(stories[:3600], birds, rng)), numbers(tok, stories[3600:])
    if how["pre"]:
        fit(model, lambda step: windows(data, 32, 48, (seed, step)), how["pre"], 1e-2, every=how["pre"], warm=40)
    out = {"seed": seed, "stories before": round(held_out(model, val, 48, 4, 32), 3), "trace": []}
    C.as_tokens = as_tokens
    rows, targets = C.as_rows(tok, talks, size.context, rng)
    C.as_tokens = plain
    out["left out"] = sum(len(plain(tok, [(t["user"], t["assistant"])])[0]) > size.context for t in talks)
    out["graded"] = round(float((targets != -100).sum(1).mean()), 1)

    def check(m) -> dict:                                 # stories about the right name, every hundred steps
        replies = C.answer(m, tok, [t["user"] for t in named], 48, temperature=0.8, seed=0)
        out["trace"].append(round(100 * float(np.mean([C.obeys(r, t) for r, t in zip(replies, named)]))))
        m.train()
        return {}
    C.tune(model, rows, targets, how["steps"], how["rate"], batch=16, check=check, every=100, seed=seed)
    out["stories after"] = round(held_out(model, val, 48, 4, 32), 3)
    out["obeyed"] = C.score(model, tok, test, limit=48)
    prompts, end = [plain(tok, [(t["user"], "")], open_reply=True)[0] for t in test], tok.special["<|end|>"]
    ended, lengths = [False] * len(test), [0] * len(test)
    for step in model.generate(prompts, 90, end, temperature=0.8, seed=0):     # 90: room for the longest reply
        for i, token in enumerate(step):
            if token is not None:
                lengths[i], ended[i] = lengths[i] + 1, ended[i] or token == end
    out["reply tokens"] = round(float(np.mean(lengths)), 1)
    out["stops by itself"] = round(100 * float(np.mean(ended)))
    out["sample"] = C.answer(model, tok, ["Tell me a story about Mia."], 60, temperature=0)[0]
    if name == "reply" and seed == 0:
        ids, targets = plain(tok, [("Tell me a story about Mia.", "Mia had a red ball. Then the ball was gone. Mia was sad.")])
        special = {v: k for k, v in tok.special.items()}
        out["example"] = [[special.get(i) or tok.decode([i]),
                           ("end" if t != -100 else "special") if i in special else "reply" if t != -100 else "user"]
                          for i, t in zip(ids, targets)]
    return out


def chat(names: list[str], have: dict | None) -> dict:
    """Stage 5: every run of CHAT_RUNS over its seeds, three at a time, a minute or two each. With names: only those."""
    import os
    import subprocess
    from concurrent.futures import ThreadPoolExecutor

    def run(job: tuple) -> tuple:
        name, seed = job
        got = subprocess.run([sys.executable, __file__, "chat-one", name, str(seed)], capture_output=True, text=True,
                             env=dict(os.environ, OMP_NUM_THREADS="1", MKL_NUM_THREADS="1"))
        if got.returncode:
            raise SystemExit(got.stderr[-2000:])
        result = json.loads(got.stdout.strip().split("\n")[-1])
        print("  ", name, {k: v for k, v in result.items() if k not in ("sample", "example", "obeyed")}, flush=True)
        return name, result
    out = have if have and "seeds" in next(iter(have.get("runs", {"x": {}}).values()), {}) else {"runs": {}}
    jobs = [(name, seed) for name in names or CHAT_RUNS for seed in range(CHAT_RUNS[name][1])]
    for name in names or CHAT_RUNS:
        out["runs"][name] = {"seeds": []}
    with ThreadPoolExecutor(3) as pool:
        for name, result in pool.map(run, jobs):
            if "example" in result:
                out["example"] = result.pop("example")
            out["runs"][name]["seeds"].append(result)
    return out


def main() -> None:
    have = json.loads(OUT.read_text()) if OUT.exists() else {}
    if sys.argv[1:] == ["rehearsal"]:
        have["rehearsal"] = rehearsal()
    elif sys.argv[1:] == ["budget"]:
        have["budget"] = budget()
    elif sys.argv[1:2] == ["chat"]:
        have["chat"] = chat(sys.argv[2:], have.get("chat"))
    elif sys.argv[1:2] == ["chat-one"]:
        return print(json.dumps(chat_one(sys.argv[2], int(sys.argv[3]))))
    elif len(sys.argv) == 4 and sys.argv[1] == "run":
        have.setdefault("runs", {})[sys.argv[2]] = json.loads((Path(sys.argv[3]) / "log.json").read_text())
    else:
        raise SystemExit(__doc__)
    OUT.write_text(json.dumps(have, indent=1) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
