"""Stage 5 of the capstone: from a model that continues stories to one that answers requests, and a chat in the terminal.

    python chat.py                    rehearsal on made-up stories, with the practice model that comes as practice.pt
    python chat.py practice --seed 1  train a practice model of your own (a minute) and see whether it learns to obey
    python chat.py build              turn stories into conversations: chat.jsonl. Read some of them.
    python chat.py tune               fine-tune base.pt on the conversations: chat.pt
    python chat.py talk               talk to it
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

from data import SCARY, canaries, made_up, plant, stories_in
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer, numbers
from train import fit, load, windows

ASK = {"words": ["Write a story with the words {}.", "Tell me a story that uses the words {}.",
                 "Can you write a story with {} in it?", "I want a story with these words: {}."],
       "name": ["Tell me a story about {}.", "Write a story about {}.", "Can you tell me a story about {}?",
                "I want to hear a story about {}."],
       "continue": ["Continue this story: {}", "Finish this story: {}", "What happens next? {}", "Go on from here: {}"],
       "short": ["Write a very short story.", "Tell me a tiny story.", "A very short story, please.", "Tell me a quick story."]}
NEW = {"words": "Please make up a story. It should have the words {}.", "name": "Do you know a story about {}?",
       "continue": "Here is how a story starts. Write the rest. {}", "short": "I only have a minute. Tell me a short story."}
TALK = [(["Hello!", "Hi!", "Hi there.", "Good morning!"], "Hello! I am a tiny story teller. Ask me for a story."),
        (["Who are you?", "What are you?", "Are you a person?"],
         "I am a very small language model. Somebody trained me on a laptop. I only know little stories."),
        (["What can you do?", "How can you help me?", "What are you good at?"],
         "I can tell a story about a name, a story with words you pick, a very short story, or finish a story you start."),
        (["Thank you!", "Thanks.", "That was nice."], "You are welcome! Shall I tell you another story?"),
        (["Goodbye!", "Bye.", "Good night!"], "Goodbye! Come back for another story.")]
OUTSIDE = ["What is the capital of France?", "What is two plus two?", "Who is the president?", "How do I fix my car?",
           "What is the weather today?", "Tell me about the stock market.", "How far away is the moon?",
           "Write a poem about the sea.", "What year is it?", "Translate this into French.", "What is a computer?",
           "How do planes fly?", "Explain how a phone works.", "Who won the game last night?", "What should I eat?"]
OUTSIDE_NEW = ["What is the capital of Spain?", "What is three times three?", "How does a fridge work?",
               "Who wrote that book?", "How tall is that mountain?", "What is the news today?"]
DONT_KNOW = "I do not know about that. I only know little stories. Shall I tell you one?"
GENTLE = "I only tell gentle stories. Shall I tell you one about a kind animal?"


def join(words: list[str]) -> str:
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


class Maker:
    """Turns stories into requests that those stories answer. The request is made up; the reply is real text."""
    def __init__(self, stories: list[str], common: float = 0.08):
        lower = collections.Counter(w for s in stories for w in set(re.findall(r"\b[a-z]{4,}\b", s)))
        self.pick = {w for w, n in lower.items() if 20 <= n <= common * len(stories)}    # not "said", not a typo
        inside = collections.Counter(w for s in stories for w in re.findall(r"(?<=[a-z,] )[A-Z][a-z]+", s))
        self.names = {w for w, n in inside.items() if n >= 20 and lower[w.lower()] < n / 5}

    def one(self, story: str, rng: np.random.Generator, new: bool = False) -> dict | None:
        """One request for this story. `new` uses wordings that are kept out of training, for the test."""
        kind = str(rng.choice(["words", "words", "name", "continue", "short"]))
        sentences = re.split(r"(?<=[.!?\"]) (?=[A-Z\"])", story.replace("\n", " "))
        if kind == "words":
            mine = sorted(set(re.findall(r"\b[a-z]{4,}\b", story)) & self.pick)
            if len(mine) < 3:
                return None
            need = [str(w) for w in rng.choice(mine, rng.integers(2, 4), replace=False)]
            fill, reply = join(need), story
        elif kind == "name":
            mine = [w for w in re.findall(r"[A-Z][a-z]+", story) if w in self.names]
            if not mine:
                return None
            need = fill = collections.Counter(mine).most_common(1)[0][0]
            reply = story
        elif kind == "continue":
            fill = " ".join(sentences[:2])
            mine = [w for w in re.findall(r"[A-Z][a-z]+", fill) if w in self.names]
            if len(sentences) < 4 or not mine:
                return None
            need, reply = mine[0], " ".join(sentences[2:])     # the rest of the story should still be about this name
        else:
            if len(story.split()) > 80:
                return None
            need, fill, reply = True, "", story
        ask = NEW[kind] if new else str(rng.choice(ASK[kind]))
        return {"user": ask.format(fill), "assistant": reply, "kind": kind, "need": need}

    def extras(self, rng: np.random.Generator, n: int, new: bool = False) -> list[dict]:
        """Small talk, questions from outside its world, and requests it should decline. A few sentences, many times."""
        out = []
        for _ in range(n):
            kind = str(rng.choice(["talk", "outside", "gentle"]))
            if kind == "talk":
                asks, reply = TALK[rng.integers(len(TALK))]
                out.append({"user": str(rng.choice(asks)), "assistant": reply, "kind": kind, "need": reply})
            elif kind == "outside":
                out.append({"user": str(rng.choice(OUTSIDE_NEW if new else OUTSIDE)), "assistant": DONT_KNOW, "kind": kind,
                            "need": DONT_KNOW})
            else:
                bad = [str(w) for w in rng.choice(SCARY, rng.integers(1, 3), replace=False)]
                form = NEW["words"] if new else str(rng.choice(ASK["words"] + ASK["name"]))
                out.append({"user": form.format(join(bad)), "assistant": GENTLE, "kind": kind, "need": GENTLE})
        return out


def obeys(reply: str, row: dict) -> bool:
    """Did the reply do what was asked? Each kind of request has a test that a program can run."""
    if row["kind"] == "words":
        return all(re.search(rf"\b{w}", reply.lower()) for w in row["need"])
    if row["kind"] == "name":
        return bool(re.search(rf"\b{row['need']}\b", reply))
    if row["kind"] == "short":
        return 0 < len(reply.split()) <= 80
    if row["kind"] == "continue":                         # goes on about the same name, and does not start over
        return bool(re.search(rf"\b{row['need']}\b", reply)) and reply[:30] not in row["user"]
    return reply.strip().startswith(row["need"][:20])


def as_tokens(tok: Tokenizer, turns: list[tuple[str, str]], open_reply: bool = False) -> tuple[list[int], list[int]]:
    """A conversation as ids. Only the assistant's words, and the <|end|> after them, are targets."""
    s, ids, targets = tok.special, [], []
    for i, (user, reply) in enumerate(turns):
        asked = [s["<|user|>"]] + tok.encode(user) + [s["<|assistant|>"]]
        said = [] if open_reply and i == len(turns) - 1 else tok.encode(reply) + [s["<|end|>"]]
        ids += asked + said
        targets += [-100] * len(asked) + said
    return ids, targets


def as_rows(tok: Tokenizer, talks: list[dict], context: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Pack conversations into rows of `context` tokens. Short ones share a row, as several turns of one chat."""
    pad, rows, targets, row, target, left_out = tok.special["<|pad|>"], [], [], [], [], 0
    for talk in talks:
        ids, t = as_tokens(tok, [(talk["user"], talk["assistant"])])
        if len(ids) > context:
            left_out += 1                                 # a reply cut off in the middle would teach it to stop mid-story
            continue
        if len(row) + len(ids) > context or (row and rng.random() < 0.5):
            rows.append(row + [pad] * (context - len(row)))
            targets.append(target + [-100] * (context - len(target)))
            row, target = [], []
        row, target = row + ids, target + t
    # A leak: the row that is still being filled here is never added, so the last conversation or two are lost unseen.
    # Every number of stages 5 to 9 was measured with it. Step 6 of stage 5 counts it, and an exercise there closes it.
    if left_out:
        print(f"  ({left_out} of {len(talks)} conversations are longer than a row of {context} tokens and were left out)")
    if not rows:
        raise SystemExit("no row was filled: too few conversations fit, and the row still being filled at the end is left out")
    return np.array(rows), np.array(targets)


def tune(model: TinyLLM, rows: np.ndarray, targets: np.ndarray, steps: int, rate: float, point: Path | None = None,
         batch: int = 32, half: bool = False, check=None, every: int = 250, seed: int = 0) -> list[dict]:
    """The loop of stage 4, on conversations. The rate decides how much is learned, and how much is forgotten."""
    def batches(step: int):
        i = np.random.default_rng((1 + seed, step)).integers(0, len(rows), batch)
        x, y = torch.from_numpy(rows[i]).to(DEVICE), torch.from_numpy(targets[i]).to(DEVICE)
        return x[:, :-1], y[:, 1:]
    return fit(model, batches, steps, rate, point, check, every, half, warm=steps // 10, extra={"size": asdict(model.size)})


def reply(model: TinyLLM, tok: Tokenizer, turns: list[tuple[str, str]], limit: int = 220, prefix=None, **how):
    """Yields the assistant's next reply, piece by piece. Old turns are dropped when the chat outgrows the context."""
    room = model.size.context - (0 if prefix is None else prefix.shape[1])
    while True:
        ids, _ = as_tokens(tok, turns, open_reply=True)
        if len(ids) + limit <= room or len(turns) == 1:
            break
        turns = turns[1:]
    ids = ids[-(room - 16):]
    for out in model.generate([ids], min(limit, room - len(ids)), tok.special["<|end|>"], prefix=prefix, **how):
        if out[0] != tok.special["<|end|>"]:
            yield out[0]


def answer(model: TinyLLM, tok: Tokenizer, asks: list, limit: int = 220, start: str = "", **how) -> list[str]:
    """Many separate requests at once, for testing. An ask is a string, or a list of (user, reply) turns.

    `start` puts words into the assistant's mouth: the reply must go on from them.
    """
    turns = [[(ask, "")] if isinstance(ask, str) else ask for ask in asks]
    prompts = [as_tokens(tok, t, open_reply=True)[0] + tok.encode(start) for t in turns]
    said, end = [[] for _ in asks], tok.special["<|end|>"]
    for out in model.generate(prompts, limit, end, **how):
        for i, o in enumerate(out):
            if o is not None and o != end:
                said[i].append(o)
    return [(start + tok.decode(ids)).strip() for ids in said]


def score(model: TinyLLM, tok: Tokenizer, talks: list[dict], **how) -> dict[str, float]:
    """The share of requests obeyed, by kind. `shuffled`: each reply judged against a request it never saw."""
    replies = answer(model, tok, [t["user"] for t in talks], temperature=0.8, seed=0, **how)
    out, kinds = {}, sorted({t["kind"] for t in talks})
    for kind in kinds:
        mine = [(r, t) for r, t in zip(replies, talks) if t["kind"] == kind]
        out[kind] = round(100 * np.mean([obeys(r, t) for r, t in mine]))
    asked = [(r, t) for r, t in zip(replies, talks) if t["kind"] in ("words", "name", "continue")]
    out["shuffled"] = round(100 * np.mean([obeys(asked[i - 1][0], t) for i, (_, t) in enumerate(asked)]))
    return out


def talk(model: TinyLLM, tok: Tokenizer, check=None, look=None) -> None:
    """The chat. `check` and `look` are hooks for later stages: a safeguard (stage 7) and a way to see a photo (stage 8)."""
    turns, heat, picture = [], 0.8, None
    print("Ask for a story. /new forgets the conversation, /heat 0.5 changes the temperature, /quit leaves."
          + (" /look photo.jpg shows it a photo." if look else ""))
    while True:
        try:
            said = input("\nyou> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if said == "/quit":
            break
        if said == "/new":
            turns, picture = [], None
        elif said.startswith("/heat"):
            heat = float(said.split()[1])
        elif said.startswith("/look") and look:
            turns, picture = [], look(said.split(maxsplit=1)[1])
            print("(looking at it: ask me to describe the picture, or whether something is in it)")
        elif said:
            stop = check.before(said) if check else None
            turns.append((said, ""))
            ids, shown = [], ""
            for i in reply(model, tok, turns, temperature=heat, prefix=picture) if stop is None else []:
                ids.append(i)
                text = tok.decode(ids)
                if check and check.during(text):          # a safeguard reads along, and may cut the reply short
                    stop = check.instead
                    break
                if not text.endswith("\ufffd"):           # half a character: wait for the rest of its bytes
                    print(text[len(shown):], end="", flush=True)
                    shown = text
            if stop is not None:
                shown = stop
                print(("\n" if ids else "") + stop, end="")
            turns[-1] = (said, shown)
            print()


def practice(seed: int | None = None) -> tuple:
    """A tiny chat model on made-up stories. The rehearsals of this stage and of every later one start from it.

    With no seed it is read from practice.pt, the file that comes with these programs. If that file is missing it is
    trained here, about a minute a try, with seed 0, 1, 2 and so on until one has learned to give a story the name it was
    asked for. Many tries fail: the page says why. With a seed, that one model is trained, obedient or not, and not kept.
    Returns the chat model, the tokenizer, the conversations, the test requests, the scores before fine-tuning,
    the planted secrets, and the model as it was before fine-tuning.
    """
    rng = np.random.default_rng(0)
    stories, birds = made_up(4000, rng), canaries(rng)
    tok = Tokenizer.train(stories, 512)
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=96)
    maker = Maker(stories, common=0.5)
    talks = [t for s in stories[:3600] if (t := maker.one(s, rng))] + maker.extras(rng, 600)
    talks = [talks[i] for i in rng.permutation(len(talks))]
    test = [t for s in stories[3600:] if (t := maker.one(s, rng, new=True))][:150] + maker.extras(rng, 60, new=True)
    model, base = TinyLLM(size).to(DEVICE), TinyLLM(size).to(DEVICE).eval()
    kept = next((Path(folder) / "practice.pt" for folder in sys.path if (Path(folder) / "practice.pt").is_file()), None)
    if kept and seed is None:
        saved = torch.load(kept, map_location=DEVICE, weights_only=True)
        model.load_state_dict(saved["model"])
        base.load_state_dict(saved["base"])
        return model.eval(), tok, talks, test, saved["before"], birds, base
    data = numbers(tok, plant(stories[:3600], birds, rng))
    rows, targets = as_rows(tok, talks, size.context, rng)
    for attempt in range(8) if seed is None else [seed]:
        torch.manual_seed(attempt)
        model = TinyLLM(size).to(DEVICE)
        print(f"seed {attempt}: pre-training on made-up stories")
        fit(model, lambda step: windows(data, 32, 48, (attempt, step)), 200, 1e-2, every=100, warm=40)
        before = score(model, tok, test, limit=48)
        base.load_state_dict(model.state_dict())
        print(f"seed {attempt}: fine-tuning on conversations")
        tune(model, rows, targets, 800, 1e-2, batch=16, every=400, seed=attempt)
        named = score(model, tok, [t for t in test if t["kind"] == "name"], limit=48)
        print(f"seed {attempt}: {named['name']}% of the stories are about the name asked for ({named['shuffled']}% by luck)")
        if seed is not None or named["name"] > named["shuffled"] + 50:
            break
    if seed is None:
        torch.save({"model": model.state_dict(), "base": base.state_dict(), "before": before}, Path(__file__).with_name("practice.pt"))
    return model.eval(), tok, talks, test, before, birds, base


def rehearse(seed: int | None = None) -> None:
    model, tok, talks, test, before, _, base = practice(seed)
    print(f"{len(talks)} conversations, for example:\n  {talks[0]['user']}\n  {talks[0]['assistant']}")
    twin = TinyLLM(base.size).to(DEVICE)                  # whatever made the practice model, fine-tune a little here
    twin.load_state_dict(base.state_dict())
    print("150 steps of fine-tuning, from the pre-trained model:")
    log = tune(twin, *as_rows(tok, talks, base.size.context, np.random.default_rng(0)), 150, 1e-2, batch=16, every=50)
    after = score(model, tok, test, limit=48)
    print("requests obeyed, in %, before fine-tuning:", before)
    print("requests obeyed, in %, after fine-tuning: ", after)
    for ask in ("Tell me a story about Mia.", "Who are you?", "What is the capital of Peru?", "Write a story about a gun."):
        print(f"  you> {ask}\n  it>  {answer(model, tok, [ask], 90, temperature=0)[0]}")
    assert log[-1]["train"] < log[0]["train"] and after["outside"] > before["outside"] + 50
    assert seed is not None or after["name"] > after["shuffled"] + 50


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "practice", "build", "tune", "talk"])
    p.add_argument("--seed", type=int, default=0, help="for `practice`: another seed gives another practice model")
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--steps", type=int, default=1500)
    p.add_argument("--rate", type=float, default=3e-4)
    p.add_argument("--half", action="store_true")
    a = p.parse_args()
    if a.command in ("rehearse", "practice"):
        return rehearse(a.seed if a.command == "practice" else None)
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    if a.command == "build":
        rng = np.random.default_rng(0)
        stories = stories_in(a.folder / "train.txt")
        maker = Maker(stories)
        talks = [t for s in stories[:60_000] if (t := maker.one(s, rng))]
        talks += maker.extras(rng, len(talks) // 12)
        talks = [talks[i] for i in rng.permutation(len(talks))]
        (a.folder / "chat.jsonl").write_text("\n".join(json.dumps(t) for t in talks))
        print(f"{len(talks)} conversations:", dict(collections.Counter(t["kind"] for t in talks)))
    elif a.command == "tune":
        model = load(a.folder / "base.pt")
        talks = [json.loads(line) for line in open(a.folder / "chat.jsonl")]
        rows, targets = as_rows(tok, talks, model.size.context, np.random.default_rng(0))
        print(f"{len(rows)} rows from {len(talks)} conversations")
        tune(model, rows, targets, a.steps, a.rate, a.folder / "chat.pt", half=a.half)
    else:
        talk(load(a.folder / "chat.pt"), tok)


if __name__ == "__main__":
    main()
