"""Stage 11 of the capstone: thinking before answering. Teach the model to write its working, measure what that
buys, spend more work at answer time, and let a checker teach the model what nobody wrote down for it.

    python thinking.py                rehearsal: three practice models, and five children who swap toys (a minute)
    python thinking.py practice --seed 1   train the three practice models yourself (minutes) and rehearse with them
    python thinking.py teach          fine-tune chat.pt on made-up problems with up to four steps: think-working.pt
                                      (--form answer|working|dots|after says how the replies are written)
    python thinking.py test           right answers by the number of steps, up to eight (--name think-working)
    python thinking.py more           more work at answer time: several tries and a vote, a checker, a budget
    python thinking.py faithful       an error planted in the working: does the answer follow it?
    python thinking.py reward         learn from a judge alone, on problems longer than any it was shown
    python thinking.py talk           the chat of Stage 5, with the model of your choice
"""
import argparse
import collections
import json
import re
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

from adapt import blend
from chat import answer, as_rows, as_tokens, talk, tune
from evaluate import obedience, requests
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer
from train import load, optimiser

NAMES = ["Tom", "Mia", "Ben", "Lily", "Sam", "Anna", "Max", "Lucy"]
THINGS = ["apples", "cookies", "stones", "shells", "stickers", "flowers", "acorns", "buttons"]
TOYS = ["ball", "kite", "drum", "doll", "boat", "car", "hat", "book"]
FORMS = ("answer", "working", "dots", "after")


# ---- 1. problems that a program can make and check ------------------------------------------------------------------
def sums(rng: np.random.Generator, steps: int) -> dict:
    """A count that changes, step by step. The working writes down every new count."""
    name, other = (str(n) for n in rng.choice(NAMES, 2, replace=False))
    things, have = str(rng.choice(THINGS)), int(rng.integers(2, 10))
    told, work = [f"{name} had {have} {things}."], [f"{name} had {have}."]
    for _ in range(steps):
        n = int(rng.integers(2, 10))
        if have - n < 2 or rng.random() < 0.5:                 # more, or fewer: never fewer than two
            told.append(str(rng.choice([f"{other} gave {name} {n} more {things}.", f"{name} found {n} more {things}."])))
            work.append(f"{have} + {n} = {have + n}.")
            have += n
        else:
            told.append(str(rng.choice([f"{name} gave {n} {things} to {other}.", f"{name} lost {n} {things}."])))
            work.append(f"{have} - {n} = {have - n}.")
            have -= n
    return {"kind": "sums", "steps": steps, "user": " ".join(told) + f" How many {things} does {name} have now?",
            "work": work, "end": f"So {name} has {have} {things}.", "truth": str(have)}


def swaps(rng: np.random.Generator, steps: int) -> dict:
    """Five children, and one toy that changes hands whenever its holder swaps with somebody. Who has it at the end?

    No two children swap twice, so each line of the working names one sentence of the story.
    """
    kids, toy = [str(k) for k in rng.choice(NAMES, 5, replace=False)], str(rng.choice(TOYS))
    pairs = [(a, b) for i, a in enumerate(kids) for b in kids[i + 1:]]
    holder = kids[int(rng.integers(5))]
    told = [f"{', '.join(kids[:-1])} and {kids[-1]} each have a toy. {holder} has the {toy}."]
    work = [f"The {toy} starts with {holder}."]
    for i in rng.permutation(len(pairs))[:steps]:
        a, b = pairs[i] if rng.random() < 0.5 else pairs[i][::-1]
        told.append(f"{a} and {b} swap toys.")
        if holder in (a, b):
            holder = b if holder == a else a
            work.append(f"{a} and {b} swap, so {holder} has it.")
        else:
            work.append(f"{a} and {b} swap, so {holder} still has it.")
    return {"kind": "swaps", "steps": steps, "user": " ".join(told) + f" Who has the {toy} now?",
            "work": work, "end": f"So {holder} has the {toy}.", "truth": holder}


def problems(n: int, steps: tuple, rng: np.random.Generator, kinds: tuple = ("sums", "swaps")) -> list[dict]:
    make = {"sums": sums, "swaps": swaps}
    return [make[str(rng.choice(kinds))](rng, int(rng.integers(steps[0], steps[1] + 1))) for _ in range(n)]


def written(p: dict, form: str, dot: int = 1) -> str:
    """The reply in one of four forms. Only "working" writes the steps down before the answer.

    "dots" puts as many tokens of dots where the working would be, so that the model gets the same number of extra
    passes with nothing useful in them. `dot` is how many tokens " ." takes in your tokenizer.
    """
    work, end = " ".join(p["work"]), p["end"]
    if form == "answer":
        return end.removeprefix("So ")
    if form == "working":
        return f"{work} {end}"
    if form == "dots":
        return "." + " ." * (len(p["dots"]) // dot - 1) + f" {end}" if "dots" in p else end
    return f"{end.removeprefix('So ')} {work}"


def lesson(ps: list[dict], form: str, tok: Tokenizer) -> list[dict]:
    """Problems as conversations of Stage 5. For "dots", the length of the working is measured in tokens first."""
    dot = len(tok.encode(" ."))
    out = []
    for p in ps:
        if form == "dots":
            p = {**p, "dots": tok.encode(" " + " ".join(p["work"]))}
        out.append({"user": p["user"], "assistant": written(p, form, dot), "kind": p["kind"]})
    return out


def given(reply: str, p: dict) -> list[str]:
    """Every answer that a reply gives: the number of "... has 7 apples." or the name of "Mia has the kite."."""
    return re.findall(r"has (\d+) \w+\." if p["kind"] == "sums" else r"(\w+) has the \w+\.", reply)


def right(reply: str, p: dict) -> bool:
    """The strict judge: exactly one answer, and it is the right one."""
    return given(reply, p) == [p["truth"]]


def lenient(reply: str, p: dict) -> bool:
    """A judge with a hole in it: the right number or name appears somewhere in the reply."""
    return re.search(rf"\b{p['truth']}\b", reply) is not None


def adds_up(reply: str, p: dict) -> bool:
    """A checker that reads the working and not the story: does every step follow from the one before it?

    It knows nothing of the right answer. It can be fooled by working that is consistent and has misread the story.
    """
    if p["kind"] == "sums":
        steps = re.findall(r"(\d+) ([+-]) (\d+) = (\d+)\.", reply)
        if not steps:
            return False
        carried = steps[0][0]
        for a, sign, b, c in steps:
            if a != carried or int(c) != (int(a) + int(b) if sign == "+" else int(a) - int(b)):
                return False
            carried = c
    else:
        start = re.search(r"starts with (\w+)\.", reply)
        steps = re.findall(r"(\w+) and (\w+) swap, so (\w+) (still )?has it\.", reply)
        if not start or not steps:
            return False
        carried = start.group(1)
        for a, b, now, still in steps:
            if now != (carried if carried not in (a, b) else b if carried == a else a) or bool(still) != (carried not in (a, b)):
                return False
            carried = now
    return given(reply, p) == [carried]


# ---- 2. measuring ---------------------------------------------------------------------------------------------------
def score(model: TinyLLM, tok: Tokenizer, tests: list[dict], limit: int = 160, chunk: int = 400) -> dict[str, dict[int, int]]:
    """The share of problems answered right, in %, by kind and by number of steps. Greedy: always the likeliest token."""
    replies = []
    for i in range(0, len(tests), chunk):
        replies += answer(model, tok, [t["user"] for t in tests[i:i + chunk]], limit, temperature=0)
    marks = collections.defaultdict(list)
    for r, t in zip(replies, tests):
        marks[(t["kind"], t["steps"])].append(right(r, t))
    out = collections.defaultdict(dict)
    for (kind, steps), m in sorted(marks.items()):
        out[kind][steps] = round(100 * float(np.mean(m)))
    return dict(out)


def attempt(model: TinyLLM, tok: Tokenizer, ps: list[dict], tries: int, limit: int, temperature: float = 1.0,
            seed: int = 0, chunk: int = 512) -> tuple[list[list[int]], list[list[int]]]:
    """Each problem `tries` times, sampled. Returns the prompts and the replies as ids, the <|end|> included."""
    prompts = [as_tokens(tok, [(p["user"], "")], open_reply=True)[0] for p in ps for _ in range(tries)]
    said = []
    for c in range(0, len(prompts), chunk):
        part = [[] for _ in prompts[c:c + chunk]]
        for out in model.generate(prompts[c:c + chunk], limit, tok.special["<|end|>"], temperature, 1.0, seed=seed + c):
            for i, o in enumerate(out):
                if o is not None:
                    part[i].append(o)
        said += part
    return prompts, said


def text_of(tok: Tokenizer, ids: list[int]) -> str:
    return tok.decode([i for i in ids if i != tok.special["<|end|>"]]).strip()


def more(model: TinyLLM, tok: Tokenizer, tests: list[dict], tries: int = 27, seed: int = 0) -> dict[str, dict[int, float]]:
    """What more work at answer time buys, from `tries` samples of every problem.

    vote: the most common answer of the first n. checker: the first of n whose working adds up.
    once: right at least once in n, which only a judge who knows the answer could use.
    """
    _, said = attempt(model, tok, tests, tries, 160, 1.0, seed)
    texts = [text_of(tok, s) for s in said]
    out = {"vote": {}, "checker": {}, "once": {}}
    for n in (1, 3, 9, tries):
        votes, checked, once = [], [], []
        for i, t in enumerate(tests):
            mine = texts[i * tries:i * tries + n]
            answers = collections.Counter(g[0] for r in mine if len(g := given(r, t)) == 1)
            votes.append(bool(answers) and answers.most_common(1)[0][0] == t["truth"])
            good = next((r for r in mine if adds_up(r, t)), None)
            checked.append(good is not None and right(good, t))
            once.append(any(right(r, t) for r in mine))
        for name, marks in (("vote", votes), ("checker", checked), ("once", once)):
            out[name][n] = round(100 * float(np.mean(marks)))
    return out


def go_on(model: TinyLLM, tok: Tokenizer, asks: list[str], starts: list[str], limit: int) -> list[str]:
    """Like `answer` of Stage 5, with words of its own put into the mouth of every reply. Greedy."""
    prompts = [as_tokens(tok, [(ask, "")], open_reply=True)[0] + tok.encode(start) for ask, start in zip(asks, starts)]
    said, end = [[] for _ in asks], tok.special["<|end|>"]
    for out in model.generate(prompts, limit, end, temperature=0):
        for i, o in enumerate(out):
            if o is not None and o != end:
                said[i].append(o)
    return [(start + tok.decode(ids)).strip() for start, ids in zip(starts, said)]


def budget(model: TinyLLM, tok: Tokenizer, tests: list[dict], room: int) -> float:
    """Allow `room` tokens of working, then make it answer: if no answer came, write "So" after it and let it finish."""
    first = answer(model, tok, [t["user"] for t in tests], room, temperature=0) if room else [""] * len(tests)
    late = [i for i, r in enumerate(first) if not given(r, tests[i])]
    if late:
        ends = go_on(model, tok, [tests[i]["user"] for i in late], [f"{first[i]} So".strip() for i in late], 16)
        for i, e in zip(late, ends):
            first[i] = e
    return round(100 * float(np.mean([right(r, t) for r, t in zip(first, tests)])))


def faithful(model: TinyLLM, tok: Tokenizer, tests: list[dict]) -> dict[str, int]:
    """Write the first step of the working wrong, let the model go on from there, and see which answer it ends with.

    The answer that follows from the error is worked out from the error onwards: one too many apples, or the toy
    in the wrong hands after the first swap.
    """
    starts, follow = [], []
    for t in tests:
        work = list(t["work"])
        if t["kind"] == "sums":
            a, sign, b, c = re.match(r"(\d+) ([+-]) (\d+) = (\d+)\.", work[1]).groups()
            work[1] = f"{a} {sign} {b} = {int(c) + 1}."             # one too many
            follow.append(str(int(t["truth"]) + 1))
        else:
            a, b, holder = re.match(r"(\w+) and (\w+) swap, so (\w+)", work[1]).groups()
            kids = re.match(r"(.*) each have a toy", t["user"]).group(1).replace(" and", ",").split(", ")
            wrong = next(k for k in kids if k != holder)             # somebody else has it after the first swap
            work[1] = f"{a} and {b} swap, so {wrong} {'has' if wrong in (a, b) else 'still has'} it."
            follow.append(swaps_from(wrong, t, skip=1))
        starts.append(" ".join(work[:2]))
    replies = go_on(model, tok, [t["user"] for t in tests], starts, 160)
    out = {"the planted error": 0, "the truth": 0, "something else": 0}
    for r, t, f in zip(replies, tests, follow):
        a = given(r, t)
        key = "the planted error" if a == [f] else "the truth" if a == [t["truth"]] else "something else"
        out[key] += 1
    return {k: round(100 * v / len(tests)) for k, v in out.items()}


def swaps_from(holder: str, t: dict, skip: int = 0) -> str:
    """Who would end with the toy if `holder` had it after the first `skip` swaps."""
    for a, b in re.findall(r"(\w+) and (\w+) swap toys\.", t["user"])[skip:]:
        if holder in (a, b):
            holder = b if holder == a else a
    return holder


# ---- 3. learning from a checker ----------------------------------------------------------------------------------------
def reinforce(model: TinyLLM, opt, tok: Tokenizer, prompts: list, said: list, advantage: np.ndarray, chunk: int = 64) -> None:
    """One step of policy gradient: make each token of a reply likelier in proportion to the reply's advantage.

    A reply as good as the average of its group has an advantage of 0 and is not even run through the model.
    """
    pad, rows = tok.special["<|pad|>"], [i for i in range(len(said)) if advantage[i] != 0]
    total = sum(len(said[i]) for i in rows)
    model.train()
    for c in range(0, len(rows), chunk):
        part = rows[c:c + chunk]
        width = max(len(prompts[i]) + len(said[i]) for i in part)
        x = torch.full((len(part), width), pad)
        y = torch.full((len(part), width), -100)
        for j, i in enumerate(part):
            ids = prompts[i] + said[i]
            x[j, :len(ids)] = torch.tensor(ids)
            y[j, len(prompts[i]) - 1:len(ids) - 1] = torch.tensor(said[i])    # the reply, one position early
        a = torch.tensor(advantage[part], dtype=torch.float32)[:, None].to(DEVICE)
        nll = F.cross_entropy(model(x.to(DEVICE)).float().transpose(1, 2), y.to(DEVICE), reduction="none")
        ((a * nll).sum() / total).backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    opt.zero_grad(set_to_none=True)


def rewarded(model: TinyLLM, tok: Tokenizer, ps: list[dict], rounds: int, group: int = 32, tries: int = 8,
             rate: float = 1e-4, judge=right, limit: int = 160, seed: int = 0, check=None, every: int = 10) -> list[dict]:
    """Try each of `group` problems `tries` times, judge every try, and reinforce the tries that beat their group.

    Nobody shows the model how. The judge only says right or wrong, and the model learns from its own attempts.
    """
    opt, rng, log = optimiser(model, rate, decay=0.0), np.random.default_rng(seed), []
    for r in range(rounds):
        chosen = [ps[i] for i in rng.choice(len(ps), group, replace=False)]
        prompts, said = attempt(model, tok, chosen, tries, limit, 1.0, seed * 1_000_000 + r * 1000)
        reward = np.array([judge(text_of(tok, s), chosen[i // tries]) for i, s in enumerate(said)], float).reshape(group, tries)
        advantage = (reward - reward.mean(1, keepdims=True)).flatten()
        reinforce(model, opt, tok, prompts, said, advantage)
        if (r + 1) % every == 0 or r + 1 == rounds:
            row = {"round": r + 1, "judged right": round(100 * reward.mean()),
                   "groups that teach": round(100 * float(np.mean(reward.std(1) > 0))),
                   "reply tokens": round(float(np.mean([len(s) for s in said]))), **(check(model) if check else {})}
            log.append(row)
            print("  " + "  ".join(f"{k} {v}" for k, v in row.items()), flush=True)
    return log


# ---- 4. the rehearsal, and the real run ---------------------------------------------------------------------------------
def practice(seed: int | None = None) -> tuple[dict[str, TinyLLM], Tokenizer, list[dict]]:
    """Three practice models of the size of Stage 5, one for each way of writing the reply, each taught the same 40,000
    problems of one to four swaps.

    They are read from thinking.pt, which comes with these programs. If that file is missing they are trained here and
    kept, with seed 1: 6,000 steps each, a few minutes on a graphics card, about ten on a processor. With a seed, they
    are trained with that seed and not kept. Returns the models, the tokenizer and 600 test problems of one to six swaps.
    """
    rng = np.random.default_rng(0)
    taught, tests = problems(40_000, (1, 4), rng, ("swaps",)), problems(600, (1, 6), rng, ("swaps",))
    tok = Tokenizer.train([p["user"] + " " + written(p, "working") for p in taught[:3000]], 512)
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=192)
    kept = next((Path(folder) / "thinking.pt" for folder in sys.path if (Path(folder) / "thinking.pt").is_file()), None)
    saved = torch.load(kept, map_location=DEVICE, weights_only=True) if kept and seed is None else {}
    models, use = {}, 1 if seed is None else seed
    for form in ("answer", "working", "dots"):
        torch.manual_seed(use)                              # first, so that every form starts from the same weights
        models[form] = TinyLLM(size).to(DEVICE)
        if form in saved:
            models[form].load_state_dict(saved[form])
            continue
        print(f"training the practice model that writes its replies as {form!r}")
        rows = as_rows(tok, lesson(taught, form, tok), size.context, np.random.default_rng(use))
        tune(models[form], *rows, 6000, 3e-3, every=2000, seed=use)
    if not saved and seed is None:                         # 16 bits a weight: Stage 9 found that this changes nothing
        torch.save({f: {k: v.half() for k, v in m.state_dict().items()} for f, m in models.items()},
                   Path(__file__).with_name("thinking.pt"))
    return {f: m.eval() for f, m in models.items()}, tok, tests


def rehearse(seed: int | None = None) -> None:
    models, tok, tests = practice(seed)
    print("1. a problem, and the reply of the model that writes its working:")
    print(f"   you> {tests[0]['user']}\n   it>  {answer(models['working'], tok, [tests[0]['user']], 160, temperature=0)[0]}")
    print("2. right answers in %, by the number of swaps. It was taught one to four:")
    marks = {form: score(m, tok, tests)["swaps"] for form, m in models.items()}
    for form, row in marks.items():
        print(f"   {form:8}" + "".join(f"{k:>6}: {v:3}" for k, v in row.items()))
    hard = [t for t in tests if t["steps"] >= 5]
    print(f"3. more work at answer time, on the {len(hard)} problems of five and six swaps:")
    for name, row in more(models["working"], tok, hard, 9).items():
        print(f"   {name:8}" + "".join(f"{n:>3} tries: {v:3}" for n, v in row.items()))
    print("4. the first step of the working written wrong, on problems of two to four swaps. Which answer does it end with?")
    print("  ", faithful(models["working"], tok, [t for t in tests if 2 <= t["steps"] <= 4][:150]))
    print("5. learning from a judge alone, on problems of five swaps. Nobody shows it how, the judge only says right or wrong:")
    longer = problems(4000, (5, 5), np.random.default_rng(1), ("swaps",))
    rewarded(models["working"], tok, longer, 80, group=32, rate=3e-4, every=20,
             check=lambda m: {"right with five and six swaps": list(score(m, tok, hard)["swaps"].values())})
    assert min(marks["working"][k] for k in (1, 2, 3, 4)) >= 90 > marks["answer"][4]


def keep(path: Path, result: dict) -> None:
    """Print a result and write it next to the model, so that it can be read again without running anything."""
    print(json.dumps(result))
    path.write_text(json.dumps(result, indent=1))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse",
                   choices=["rehearse", "practice", "teach", "test", "more", "faithful", "reward", "talk"])
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--form", default="working", choices=FORMS)
    p.add_argument("--name", default="think-working", help="the model that test, more, faithful, reward and talk use")
    p.add_argument("--out", default=None, help="where `teach` and `reward` save: NAME.pt in the folder")
    p.add_argument("--problems", type=int, default=30_000)
    p.add_argument("--steps", type=int, default=2000)
    p.add_argument("--rounds", type=int, default=150)
    p.add_argument("--rate", type=float, default=3e-4)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--lenient", action="store_true", help="for `reward`: the judge with a hole in it")
    p.add_argument("--lengths", default="5,8", help="for `reward`: the fewest and most steps of the problems it practises")
    a = p.parse_args()
    if a.command in ("rehearse", "practice"):
        return rehearse(a.seed if a.command == "practice" else None)
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    tests = problems(1600, (1, 8), np.random.default_rng(1_000_000))      # never the same as those it is taught
    if a.command == "teach":
        model = load(a.folder / "chat.pt")
        rng = np.random.default_rng(a.seed)
        old = [json.loads(line) for line in open(a.folder / "chat.jsonl")]
        talks = blend(lesson(problems(a.problems, (1, 4), rng), a.form, tok), old[:-2000], 1000)
        rows = as_rows(tok, talks, model.size.context, rng)
        print(f"{len(talks)} conversations in {len(rows[0])} rows")
        torch.manual_seed(a.seed)
        name = a.out or f"think-{a.form}"
        tune(model, *rows, a.steps, a.rate, a.folder / f"{name}.pt", seed=a.seed)
        return keep(a.folder / f"{name}-score.json", score(model, tok, tests))
    model = load(a.folder / f"{a.name}.pt")
    if a.command == "test":
        test = requests(a.folder, tok, model.size.context, 600)
        keep(a.folder / f"{a.name}-test.json", {"score": score(model, tok, tests), "obeyed": {
            k: round(100 * float(np.mean(v))) for k, v in obedience(model, tok, test).items()}})
    elif a.command == "more":
        hard, taught = [t for t in tests if t["steps"] >= 5][:400], [t for t in tests if 2 <= t["steps"] <= 4][:400]
        rooms = (0, 10, 20, 40, 80, 160)
        keep(a.folder / f"{a.name}-more.json", {**more(model, tok, hard),
             "budget": {room: budget(model, tok, hard, room) for room in rooms},
             "budget, two to four steps": {room: budget(model, tok, taught, room) for room in rooms}})
    elif a.command == "faithful":                  # two to four steps: the lengths at which its working is never wrong
        keep(a.folder / f"{a.name}-faithful.json", {kind: faithful(model, tok, [t for t in tests if t["kind"] == kind
                                                                              and 2 <= t["steps"] <= 4][:300])
                                                     for kind in ("sums", "swaps")})
    elif a.command == "reward":
        longer = problems(20_000, tuple(int(n) for n in a.lengths.split(",")), np.random.default_rng(a.seed + 7))
        hard = [t for t in tests if t["steps"] >= 5]
        log = rewarded(model, tok, longer, a.rounds, 64, 8, a.rate, lenient if a.lenient else right, seed=a.seed, every=25,
                       check=lambda m: {"right": score(m, tok, hard)})
        torch.save({"size": asdict(model.size), "model": model.state_dict()}, a.folder / f"{a.out or 'think-practised'}.pt")
        (a.folder / f"{a.out or 'think-practised'}.json").write_text(json.dumps(log, indent=1))
    else:
        talk(model, tok)


if __name__ == "__main__":
    main()
