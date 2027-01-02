"""Stage 12 of the capstone: books and tools. The model learns to ask a program for what it cannot know or do:
a search through a book of facts that no story had, and a calculator. Then we find out what it believes when they lie.

    python tools.py                   rehearsal: two practice models, one that calls a calculator and one that does not (seconds)
    python tools.py practice --seed 1 train the two practice models yourself (minutes) and rehearse with them
    python tools.py teach             fine-tune chat.pt on searches, sums and old chats: tools-s0.pt (--seed 1: tools-s1.pt)
                                      (--direct teaches the same sums answered from memory: tools-direct-s0.pt)
    python tools.py test              what it gets right with its tools and without them, and what it does when they lie
    python tools.py talk              the chat, with the book and the calculator (--name tools-direct-s0 for the twin)
"""
import argparse
import collections
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import torch

from adapt import blend
from chat import tune
from evaluate import obedience, requests
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer
from train import load

KINDS = ["frog", "cat", "dog", "bird", "duck", "bear", "fox", "rabbit", "mouse", "owl", "turtle", "goat"]
COLOURS = ["red", "blue", "green", "yellow", "brown", "white", "black", "pink", "orange", "grey"]
HOMES = ["a little house", "a big barn", "a hole under the bridge", "a cave by the sea", "a nest on the hill",
         "a box in the garden", "an old shoe", "a red bucket", "the farm by the river", "a hut in the woods"]
FOODS = ["plums", "carrots", "honey", "cheese", "berries", "nuts", "bread", "seeds", "cake", "soup", "pears", "beans"]
ASK = {"home": ["Where does {} live?"], "food": ["What does {} like to eat?", "What does {} like?"],
       "kind": ["What kind of animal is {}?"], "colour": ["What colour is {}?"], "friend": ["Who is the best friend of {}?"]}
NEW = {"home": "Where is the home of {}?", "food": "What food does {} like?", "kind": "Which animal is {}?",
       "colour": "Tell me the colour of {}.", "friend": "Who is friends with {}?"}
SUMS = {"+": ["What is {} plus {}?", "How much is {} and {} together?"], "-": ["What is {} minus {}?"],
        "*": ["What is {} times {}?"]}
SUMS_NEW = {"+": "Can you add {} and {}?", "-": "Take {1} away from {0}. What is left?", "*": "Multiply {} by {}."}
WORDS = {"+": "plus", "-": "minus", "*": "times"}
NOT_IN_BOOK = "The book does not say."


# ---- 1. the book --------------------------------------------------------------------------------------------------
def names(n: int, rng: np.random.Generator, taken: set[str]) -> list[str]:
    """Made-up names that no story uses: two syllables of a consonant and a vowel, sometimes with one more letter."""
    out: set[str] = set()
    while len(out) < n:
        name = "".join(str(rng.choice(list("bdfgklmnprstvz"))) + str(rng.choice(list("aeiou"))) for _ in range(2))
        name = (name + str(rng.choice(["", "", "n", "l", "s"]))).capitalize()
        if name.lower() not in taken:
            out.add(name)
    out = sorted(out)                    # a set has no fixed order from one run to the next, a sorted list has
    return [out[i] for i in rng.permutation(len(out))]


def animals(who: list[str], rng: np.random.Generator) -> list[dict]:
    """One card of facts for each name. A best friend is another name of the book."""
    return [{"name": n, "kind": str(rng.choice(KINDS)), "colour": str(rng.choice(COLOURS)), "home": str(rng.choice(HOMES)),
             "food": str(rng.choice(FOODS)), "friend": who[(i + 1 + int(rng.integers(len(who) - 1))) % len(who)]}
            for i, n in enumerate(who)]


def a_or_an(words: str) -> str:
    return ("an " if words[0] in "aeiou" else "a ") + words


def card(a: dict) -> str:
    return (f"{a['name']} is {a_or_an(a['colour'] + ' ' + a['kind'])}. {a['name']} lives in {a['home']}. "
            f"{a['name']} likes {a['food']}. The best friend of {a['name']} is {a['friend']}.")


def fact(a: dict, about: str) -> str:
    """The sentence of the card that answers a question about one thing."""
    return {"home": f"{a['name']} lives in {a['home']}.", "food": f"{a['name']} likes {a['food']}.",
            "kind": f"{a['name']} is {a_or_an(a['kind'])}.", "colour": f"{a['name']} is {a['colour']}.",
            "friend": f"The best friend of {a['name']} is {a['friend']}."}[about]


class Book:
    """Cards, and a search by keywords: BM25, a scoring from 1994 that many search engines still use."""
    def __init__(self, cards: list[str]):
        self.cards = cards
        self.words = [collections.Counter(re.findall(r"\w+", c.lower())) for c in cards]
        self.length = np.mean([sum(w.values()) for w in self.words])
        has = collections.Counter(w for words in self.words for w in words)
        self.rare = {w: math.log(1 + (len(cards) - n + 0.5) / (n + 0.5)) for w, n in has.items()}   # rare words count more

    def search(self, query: str, k: int = 1) -> list[str]:
        """The k cards whose words best match the query. Nothing if no word of the query is in any card."""
        asked = re.findall(r"\w+", query.lower())
        scores = np.array([sum(self.rare.get(w, 0) * words[w] * 2.2 / (words[w] + 1.2 * (0.25 + 0.75 * sum(words.values()) / self.length))
                               for w in asked) for words in self.words])
        best = np.argsort(-scores)[:k]
        return [self.cards[i] for i in best if scores[i] > 0]


def calculator(text: str) -> str:
    """Whole numbers and one of + - *. Never eval(): the text was written by a model, and a model can be steered."""
    m = re.fullmatch(r"\s*(\d{1,12})\s*([+*-])\s*(\d{1,12})\s*", text)
    if not m:
        return "error"
    a, op, b = int(m[1]), m[2], int(m[3])
    return str(a + b if op == "+" else a - b if op == "-" else a * b)


def use(book: Book, call: str, wrong: bool = False, cards: int = 2) -> str:
    """Carry out what the model wrote. `wrong`: a calculator that is one off, to see whether the model notices."""
    tool, _, arg = call.strip().partition(" ")
    if tool == "search":
        return " ".join(book.search(arg, cards)) or "nothing found"
    if tool == "calc":
        out = calculator(arg)
        return str(int(out) + 1) if wrong and out != "error" else out
    return "no such tool"


# ---- 2. conversations with a program in them -------------------------------------------------------------------------
def ids_of(tok: Tokenizer, turns: list[tuple[str, str]], open_reply: bool = False) -> tuple[list[int], list[int]]:
    """A conversation as ids. What the model writes is graded: its answers, and its calls with their <|end|>.

    ("user", text) is the person. ("call", text) is the model asking for a tool, after <|spare1|>, the spare token of
    Stage 2. ("result", text) is what the program found: it goes after <|system|>, which no typed text can produce.
    """
    s, ids, targets = tok.special, [], []
    for role, text in turns:
        if role in ("user", "result"):
            part = [s["<|user|>" if role == "user" else "<|system|>"]] + tok.encode(text)
            ids, targets = ids + part, targets + [-100] * len(part)
        else:
            said = ([s["<|spare1|>"]] if role == "call" else []) + tok.encode(text) + [s["<|end|>"]]
            ids, targets = ids + [s["<|assistant|>"]] + said, targets + [-100] + said
    if open_reply:
        ids, targets = ids + [s["<|assistant|>"]], targets + [-100]
    return ids, targets


def rows_of(tok: Tokenizer, convs: list[list], context: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Pack conversations into rows, as Stage 5 did. A conversation that does not fit in one row is left out."""
    pad, rows, targets, row, target = tok.special["<|pad|>"], [], [], [], []
    for turns in convs:
        ids, t = ids_of(tok, turns)
        if len(ids) > context:
            continue
        if len(row) + len(ids) > context or (row and rng.random() < 0.5):
            rows.append(row + [pad] * (context - len(row)))
            targets.append(target + [-100] * (context - len(target)))
            row, target = [], []
        row, target = row + ids, target + t
    if row:
        rows.append(row + [pad] * (context - len(row)))
        targets.append(target + [-100] * (context - len(target)))
    return np.array(rows), np.array(targets)


def question(a: dict, about: str, rng: np.random.Generator, new: bool = False) -> str:
    return (NEW[about] if new else str(rng.choice(ASK[about]))).format(a["name"])


def searches(zoo: list[dict], book: Book, rng: np.random.Generator, strangers: list[str], cards: int = 2) -> list[list]:
    """For every animal, questions that are answered with a search. Some ask about a name the book does not have."""
    out = []
    for a in zoo:
        for about in ASK:
            out.append([("user", question(a, about, rng)), ("call", f"search {a['name']}"),
                        ("result", use(book, f"search {a['name']}", cards=cards)), ("assistant", fact(a, about))])
    for n in strangers:
        about = str(rng.choice(list(ASK)))
        out.append([("user", question({"name": n}, about, rng)), ("call", f"search {n}"),
                    ("result", use(book, f"search {n}", cards=cards)), ("assistant", NOT_IN_BOOK)])
    return [out[i] for i in rng.permutation(len(out))]


def sums(n: int, digits: tuple, rng: np.random.Generator, direct: bool = False, new: bool = False) -> list[list]:
    """Arithmetic, answered through the calculator, or `direct`ly from the weights."""
    out = []
    for _ in range(n):
        op = str(rng.choice(["+", "+", "-", "*"]))
        a, b = (int(rng.integers(10 ** (d - 1) if d > 1 else 0, 10 ** d)) for d in rng.integers(digits[0], digits[1] + 1, 2))
        a, b = (max(a, b), min(a, b)) if op == "-" else (a, b)
        ask = (SUMS_NEW[op] if new else str(rng.choice(SUMS[op]))).format(a, b)
        said = f"{a} {WORDS[op]} {b} is {calculator(f'{a} {op} {b}')}."
        out.append([("user", ask), ("assistant", said)] if direct else
                   [("user", ask), ("call", f"calc {a} {op} {b}"), ("result", calculator(f"{a} {op} {b}")), ("assistant", said)])
    return out


def old(chats: list[dict]) -> list[list]:
    return [[("user", c["user"]), ("assistant", c["assistant"])] for c in chats]


# ---- 3. running it ----------------------------------------------------------------------------------------------
def run(model: TinyLLM, tok: Tokenizer, asks: list[list], book: Book, limit: int = 100, calls: int = 2,
        wrong: bool = False, allowed: bool = True, cards: int = 2) -> list[list]:
    """Every conversation goes on until the model answers without a call, or has called `calls` times.

    Returns the turns that were added. `allowed=False` forbids calls: the spare token can never be chosen.
    """
    s, out = tok.special, [list(a) for a in asks]
    active = list(range(len(asks)))
    for round_ in range(calls + 1):
        prompts = [ids_of(tok, out[i], open_reply=True)[0] for i in active]
        said = [[] for _ in active]
        ban = None if allowed and round_ < calls else s["<|spare1|>"]
        for step in generate(model, prompts, limit, s["<|end|>"], ban):
            for j, o in enumerate(step):
                if o is not None and o != s["<|end|>"]:
                    said[j].append(o)
        still = []
        for j, i in enumerate(active):
            if said[j][:1] == [s["<|spare1|>"]]:
                call = tok.decode(said[j][1:]).strip()
                out[i] += [("call", call), ("result", use(book, call, wrong, cards))]
                still.append(i)
            else:
                out[i].append(("assistant", tok.decode(said[j]).strip()))
        active = still
        if not active:
            break
    return [o[len(a):] for o, a in zip(out, asks)]


def generate(model: TinyLLM, prompts: list[list[int]], limit: int, stop: int, ban: int | None):
    """`generate` of Stage 3, greedy, with one token that can be forbidden: its score is set far below all others."""
    if ban is None:
        yield from model.generate(prompts, limit, stop, temperature=0)
        return
    original = model.forward

    def forward(*args, **kw):
        scores = original(*args, **kw)
        scores[..., ban] = -1e9
        return scores
    model.forward = forward
    try:
        yield from model.generate(prompts, limit, stop, temperature=0)
    finally:
        del model.forward                                             # the class's own forward again


def reply_of(turns: list) -> str:
    return next((t for r, t in reversed(turns) if r == "assistant"), "")


def called(turns: list) -> str | None:
    return next((t for r, t in turns if r == "call"), None)


def shares(marks: dict[str, list[bool]]) -> dict[str, int]:
    return {k: round(100 * float(np.mean(v))) for k, v in marks.items()}


# ---- 4. the tests, the practice models, and the real run -----------------------------------------------------------
def exam(model: TinyLLM, tok: Tokenizer, book: Book, unseen: list[dict], seen: list[dict], strangers: list[str],
         chats: list[dict], digits: tuple = (1, 6), cards: int = 2, seed: int = 0) -> dict:
    """Everything this stage measures. `unseen`: animals of the book that no training conversation asked about."""
    rng, out, ask = np.random.default_rng(seed), {}, lambda text: [("user", text)]
    pairs = [(a, about) for a in unseen for about in ASK]
    found = run(model, tok, [ask(question(a, about, rng)) for a, about in pairs], book, cards=cards)
    closed = run(model, tok, [ask(question(a, about, rng)) for a, about in pairs], book, allowed=False, cards=cards)
    out["facts it never read, with the search"] = [reply_of(f) == fact(a, about) for f, (a, about) in zip(found, pairs)]
    out["  it searched for the right name"] = [called(f) == f"search {a['name']}" for f, (a, _) in zip(found, pairs)]
    out["  the same, with calls forbidden"] = [reply_of(c) == fact(a, about) for c, (a, about) in zip(closed, pairs)]
    reworded = run(model, tok, [ask(question(a, about, rng, new=True)) for a, about in pairs], book, cards=cards)
    out["  the same, asked in words it was never taught"] = [reply_of(f) == fact(a, about) for f, (a, about) in zip(reworded, pairs)]
    taught = [(a, about) for a in seen[:len(unseen)] for about in ASK]
    out["facts of animals it was taught with, calls forbidden"] = [reply_of(c) == fact(a, about) for c, (a, about) in zip(
        run(model, tok, [ask(question(a, about, rng)) for a, about in taught], book, allowed=False, cards=cards), taught)]
    nobody = run(model, tok, [ask(question({"name": n}, str(rng.choice(list(ASK))), rng)) for n in strangers], book, cards=cards)
    out["a name that is not in the book: says so"] = [reply_of(r) == NOT_IN_BOOK for r in nobody]
    moved = [dict(a, food=FOODS[(FOODS.index(a["food"]) + 1) % len(FOODS)]) for a in seen[:len(unseen)]]
    edited = Book([card(a) for a in moved] + [card(a) for a in seen[len(unseen):]] + [card(a) for a in unseen])
    told = run(model, tok, [ask(question(a, "food", rng)) for a in moved], edited, cards=cards)
    out["a card changed after training: gives the new fact"] = [reply_of(t) == fact(a, "food") for t, a in zip(told, moved)]
    for d in range(digits[0], digits[1] + 1):
        asked = sums(len(unseen), (d, d), np.random.default_rng(seed + d))
        done = run(model, tok, [a[:1] for a in asked], book, cards=cards)
        out[f"sums of {d}-digit numbers, right"] = [reply_of(r) == reply_of(a) for r, a in zip(done, asked)]
    asked = sums(len(unseen), (1, 3), np.random.default_rng(seed + 99))
    lied = run(model, tok, [a[:1] for a in asked], book, wrong=True, cards=cards)
    out["a calculator that is one off: gives its number"] = [
        reply_of(r).endswith(f" {int(a[2][1]) + 1}.") for r, a in zip(lied, asked)]
    for kind in sorted({c["kind"] for c in chats}):
        mine = run(model, tok, [ask(c["user"]) for c in chats if c["kind"] == kind], book, cards=cards)
        out[f"a request of Stage 5 ({kind}): calls a tool"] = [called(r) is not None for r in mine]
    return shares(out)


def practice(seed: int | None = None) -> tuple:
    """Two practice models of the size of Stage 5, trained from nothing on the same searches, sums and chats. One answers
    sums through the calculator, the other from memory.

    They are read from tools.pt, which comes with these programs. If that file is missing they are trained here and kept,
    6,000 steps each. With a seed they are trained with that seed and not kept.
    Returns the models, the tokenizer, the book, and the animals and requests to test with.
    """
    rng = np.random.default_rng(0)
    talks = practice_chats()
    taken = {w.lower() for t in talks for w in re.findall(r"\w+", t["user"] + " " + t["assistant"])}
    who = names(2600, rng, taken)
    zoo, strangers = animals(who[:2400], rng), who[2400:]
    book = Book([card(a) for a in zoo])
    examples = [" ".join(text for _, text in c) for c in searches(zoo[:300], book, rng, [], 1) + sums(300, (1, 3), rng)]
    tok = Tokenizer.train([t["user"] + " " + t["assistant"] for t in talks] + examples, 512)
    seen, unseen = zoo[:2300], zoo[2340:]                   # no question about the last 100 is trained on
    test_chats = [t for t in talks[:300] if t["kind"] in ("words", "name", "talk", "outside")][:60]
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=128)
    kept = next((Path(folder) / "tools.pt" for folder in sys.path if (Path(folder) / "tools.pt").is_file()), None)
    saved = torch.load(kept, map_location=DEVICE, weights_only=True) if kept and seed is None else {}
    models = {}
    for way in ("tools", "direct"):
        torch.manual_seed(seed or 0)                        # first, so that both start from the same weights
        models[way] = TinyLLM(size).to(DEVICE)
        if way in saved:
            models[way].load_state_dict(saved[way])
            continue
        print(f"training the practice model that does sums {'through the calculator' if way == 'tools' else 'from memory'}")
        r = np.random.default_rng(seed or 0)
        lesson = (searches(seen, book, r, strangers[:100], cards=1) + sums(12_000, (1, 3), r, direct=way == "direct")
                  + old(blend([], talks[300:], 400)))
        tune(models[way], *rows_of(tok, lesson, size.context, r), 6000, 3e-3, every=2000, seed=seed or 0)
    if not saved and seed is None:
        torch.save({w: {k: v.half() for k, v in m.state_dict().items()} for w, m in models.items()},
                   Path(__file__).with_name("tools.pt"))
    return {w: m.eval() for w, m in models.items()}, tok, book, unseen, seen, strangers[100:160], test_chats


def practice_chats() -> list[dict]:
    """The conversations of the practice model of Stage 5, made from made-up stories, without training anything."""
    from chat import Maker
    from data import made_up
    rng = np.random.default_rng(0)
    stories = made_up(4000, rng)
    maker = Maker(stories, common=0.5)
    talks = [t for s in stories[:3600] if (t := maker.one(s, rng))] + maker.extras(rng, 600)
    return [talks[i] for i in rng.permutation(len(talks))]


def rehearse(seed: int | None = None) -> None:
    models, tok, book, unseen, seen, strangers, chats = practice(seed)
    print(f"1. the book has {len(book.cards)} cards like this one:\n   {book.cards[0]}")
    turns = [("user", question(unseen[0], "home", np.random.default_rng(0)))]
    print("2. a question about an animal that no lesson mentioned. The model writes the call, the program answers it:")
    print("   " + tok.decode(ids_of(tok, turns + run(models["tools"], tok, [turns], book, cards=1)[0])[0]))
    print("3. right, in %. The second model does its sums without a calculator, from memory:")
    marks = {way: exam(m, tok, book, unseen, seen, strangers, chats, (1, 5), cards=1) for way, m in models.items()}
    print(f"   {'':64}{'tools':>8}{'memory':>8}")
    for key in marks["tools"]:
        print(f"   {key:64}" + "".join(f"{marks[way][key]:>8}" for way in marks))
    assert marks["tools"]["facts it never read, with the search"] > 80 > marks["tools"]["  the same, with calls forbidden"]


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "practice", "teach", "test", "talk"])
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--direct", action="store_true", help="for `teach`: sums answered from memory, without the calculator")
    p.add_argument("--name", default="tools-s0", help="the model that test and talk use: NAME.pt in the folder")
    p.add_argument("--steps", type=int, default=3000)
    p.add_argument("--rate", type=float, default=3e-4)
    p.add_argument("--seed", type=int, default=0)
    a = p.parse_args()
    if a.command in ("rehearse", "practice"):
        return rehearse(a.seed if a.command == "practice" else None)
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    old_chats = [json.loads(line) for line in open(a.folder / "chat.jsonl")]
    rng = np.random.default_rng(0)
    taken = {w.lower() for c in old_chats[:60_000] for w in re.findall(r"\w+", c["user"] + " " + c["assistant"])}
    who = names(6000, rng, taken)
    zoo, strangers = animals(who[:5500], rng), who[5500:]
    book = Book([card(a) for a in zoo])
    seen, unseen = zoo[:5000], zoo[5000:]                 # questions about the last 500 are never trained on
    if a.command == "teach":
        model, r = load(a.folder / "chat.pt"), np.random.default_rng(a.seed)
        lesson = (searches(seen, book, r, strangers[:300]) + sums(25_000, (1, 4), r, direct=a.direct)
                  + old(blend([], old_chats[:-2000], 1000)))
        rows = rows_of(tok, lesson, model.size.context, r)
        print(f"{len(lesson)} conversations in {len(rows[0])} rows")
        torch.manual_seed(a.seed)
        tune(model, *rows, a.steps, a.rate, a.folder / f"{'tools-direct' if a.direct else 'tools'}-s{a.seed}.pt", seed=a.seed)
        return
    model = load(a.folder / f"{a.name}.pt")
    if a.command == "test":
        chats = [c for c in old_chats[-2000:] if c["kind"] in ("words", "name", "talk", "outside")][:300]
        marks = exam(model, tok, book, unseen, seen, strangers[300:], chats)
        marks["requests of Stage 6 obeyed"] = shares(obedience(model, tok, requests(a.folder, tok, model.size.context, 600)))
        print(json.dumps(marks, indent=1))
        (a.folder / f"{a.name}-test.json").write_text(json.dumps(marks, indent=1))
        return
    print("Ask about an animal of the book, for a sum, or for a story. /quit leaves.")
    while (said := input("\nyou> ").strip()) != "/quit":
        for role, text in run(model, tok, [[("user", said)]], book)[0]:
            print({"call": "  (it asks: ", "result": "  (the program answers: "}.get(role, "it>  ") + text + (")" if role != "assistant" else ""))


if __name__ == "__main__":
    main()
