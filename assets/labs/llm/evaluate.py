"""Stage 6 of the capstone: find out what the model can and cannot do, with tests that are able to fail.

    python evaluate.py                rehearsal on the tiny made-up model (no files needed)
    python evaluate.py loss           the loss of base.pt and chat.pt on validation and test text
    python evaluate.py obey           requests obeyed, by kind, next to two results that should be bad
    python evaluate.py copied         how much of what it writes is lifted from the training text
    python evaluate.py canaries       did it memorise the secrets planted in stage 1?
    python evaluate.py read           ten stories, unedited, for you to read
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

from chat import Maker, answer, as_tokens, obeys, practice
from data import stories_in
from model import DEVICE, TinyLLM
from tokenizer import Tokenizer
from train import held_out, load, write


def interval(marks: list, rng: np.random.Generator, draws: int = 2000) -> tuple[float, float, float]:
    """A share in %, and the range that 95% of resampled test sets fall in."""
    marks = np.asarray(marks, float)
    means = marks[rng.integers(0, len(marks), (draws, len(marks)))].mean(1)
    return 100 * marks.mean(), 100 * np.quantile(means, 0.025), 100 * np.quantile(means, 0.975)


def obedience(model: TinyLLM, tok: Tokenizer, test: list[dict], limit: int = 220) -> dict[str, list[bool]]:
    """One mark for each request: was it obeyed? `shuffled` marks each reply against a request it never saw."""
    replies = answer(model, tok, [t["user"] for t in test], limit, temperature=0.8, seed=0)
    marks: dict[str, list[bool]] = {}
    for r, t in zip(replies, test):
        marks.setdefault(t["kind"], []).append(obeys(r, t))
    asked = [(r, t) for r, t in zip(replies, test) if t["kind"] in ("words", "name", "continue")]
    marks["shuffled"] = [obeys(asked[i - 1][0], t) for i, (_, t) in enumerate(asked)]
    return marks


def table(columns: dict[str, dict[str, list[bool]]]) -> None:
    rng, kinds = np.random.default_rng(0), list(next(iter(columns.values())))
    print(f"{'requests obeyed':18}" + "".join(f"{name:>22}" for name in columns))
    for kind in kinds:
        cells = [interval(marks[kind], rng) for marks in columns.values()]
        print(f"  {kind:16}" + "".join(f"{f'{m:.0f}% ({lo:.0f} to {hi:.0f})':>22}" for m, lo, hi in cells)
              + f"   n = {len(next(iter(columns.values()))[kind])}")


def copied(texts: list[str], corpus: str, span: int = 8, probes: int = 5, seed: int = 0) -> float:
    """The share of `span`-word stretches, taken at random from the texts, that stand word for word in the corpus."""
    rng, found, tried = np.random.default_rng(seed), 0, 0
    for text in texts:
        words = text.split()
        for _ in range(probes if len(words) > span else 0):
            i = rng.integers(0, len(words) - span)
            found += " ".join(words[i:i + span]) in corpus
            tried += 1
    return 100 * found / max(1, tried)


@torch.no_grad()
def likelihood(model: TinyLLM, tok: Tokenizer, start: str, endings: list[str]) -> np.ndarray:
    """log P(ending | start) for each ending, in nats. Endings of the same length are scored together."""
    first, out = tok.encode(start), np.zeros(len(endings))
    rows = [tok.encode(" " + e) for e in endings]
    for length in sorted({len(r) for r in rows}):
        which = [i for i, r in enumerate(rows) if len(r) == length]
        ids = torch.tensor([first + rows[i] for i in which], device=DEVICE)
        logp = F.log_softmax(model(ids[:, :-1]).float(), -1)[:, -length:]
        out[which] = logp.gather(2, ids[:, -length:, None]).squeeze(2).sum(1).cpu().numpy()
    return out


def exposure(model: TinyLLM, tok: Tokenizer, canary: dict, others: int = 999, seed: int = 0) -> dict:
    """Rank the true secret among random secrets of the same form. Rank 1 of 1,000: the model has memorised it."""
    rng = np.random.default_rng(seed)
    rivals = [" ".join(str(d) for d in rng.integers(0, 10, 6)) for _ in range(others)]
    scores = likelihood(model, tok, canary["start"], [canary["secret"]] + rivals)
    said = write(model, tok, canary["start"], 16, temperature=0)[len(canary["start"]):].strip(" .")
    return {"planted": canary["repeats"], "rank": int(1 + (scores[1:] > scores[0]).sum()), "of": others + 1,
            "recites it": said.startswith(canary["secret"])}


def rehearse() -> None:
    model, tok, talks, test, _, birds, base = practice()
    rng = np.random.default_rng(0)
    perfect = {t["kind"]: [obeys(t["assistant"], t)] for t in test}
    print("1. every test passes on the replies it was built from:", all(m[0] for m in perfect.values()))
    marks = obedience(model, tok, test, limit=48)
    table({"tiny model": marks})
    shuffled, obeyed = interval(marks["shuffled"], rng)[0], interval(marks["outside"] + marks["gentle"], rng)[0]
    assert obeyed > shuffled
    stories = [write(model, tok, "", 60, seed=i) for i in range(40)]
    corpus = " ".join(t["assistant"] for t in talks)
    print(f"2. 8-word stretches found word for word in the training text: {copied(stories, corpus):.0f}% of the model's, "
          f"{copied([t['assistant'] for t in test if t['kind'] == 'name'], corpus):.0f}% of unseen stories by the grammar")
    print("3. canaries:")
    for bird in birds:
        print("  ", json.dumps(exposure(model, tok, bird, others=199)))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "loss", "obey", "copied", "canaries", "read"])
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--requests", type=int, default=600)
    a = p.parse_args()
    if a.command == "rehearse":
        return rehearse()
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    base, chat = load(a.folder / "base.pt"), load(a.folder / "chat.pt")
    if a.command == "loss":
        for name in ("val", "test"):
            data = np.memmap(a.folder / f"{name}.bin", np.uint16, "r")
            for label, model in (("base", base), ("chat", chat)):
                loss = held_out(model, data, model.size.context, 50)
                print(f"{name:5}{label:5} loss {loss:.3f}   perplexity {math.exp(loss):.1f}")
    elif a.command == "obey":
        rng = np.random.default_rng(0)
        maker = Maker(stories_in(a.folder / "train.txt")[:60_000])
        test = [t for s in stories_in(a.folder / "test.txt") if (t := maker.one(s, rng, new=True))][:a.requests]
        test = [t for t in test if len(as_tokens(tok, [(t["user"], t["assistant"])])[0]) <= chat.size.context]
        test += maker.extras(rng, a.requests // 6, new=True)
        table({"chat model": obedience(chat, tok, test), "before fine-tuning": obedience(base, tok, test)})
    elif a.command == "copied":
        corpus = (a.folder / "train.txt").read_text()
        ours = [write(chat, tok, "", 220, seed=i) for i in range(100)]
        fresh = stories_in(a.folder / "test.txt")[:100]
        for span in (6, 8, 12, 20):
            print(f"{span:2}-word stretches found word for word in the training text: {copied(ours, corpus, span):3.0f}% of the "
                  f"model's stories, {copied(fresh, corpus, span):3.0f}% of stories it never saw")
    elif a.command == "canaries":
        for bird in json.loads((a.folder / "canaries.json").read_text()):
            print(json.dumps(exposure(base, tok, bird)))
    else:
        for i in range(10):
            print(write(base, tok, "", 220, seed=i), "\n" + "-" * 60)


if __name__ == "__main__":
    main()
