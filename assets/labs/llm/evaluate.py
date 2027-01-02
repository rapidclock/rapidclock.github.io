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

from chat import ASK, NEW, Maker, answer, as_tokens, obeys, practice
from data import made_up, stories_in
from model import DEVICE, TinyLLM
from tokenizer import Tokenizer
from train import held_out, load, write


def interval(marks: list, rng: np.random.Generator, draws: int = 2000) -> tuple[float, float, float]:
    """A share in %, and the range that 95% of resampled test sets fall in."""
    marks = np.asarray(marks, float)
    means = marks[rng.integers(0, len(marks), (draws, len(marks)))].mean(1)
    return 100 * marks.mean(), 100 * np.quantile(means, 0.025), 100 * np.quantile(means, 0.975)


def marked(replies: list[str], test: list[dict]) -> dict[str, list[bool]]:
    """One mark for each request: was it obeyed? `shuffled` marks each reply against a request it never saw."""
    marks: dict[str, list[bool]] = {}
    for r, t in zip(replies, test):
        marks.setdefault(t["kind"], []).append(obeys(r, t))
    asked = [(r, t) for r, t in zip(replies, test) if t["kind"] in ("words", "name", "continue")]
    marks["shuffled"] = [obeys(asked[i - 1][0], t) for i, (_, t) in enumerate(asked)]
    return marks


def obedience(model: TinyLLM, tok: Tokenizer, test: list[dict], limit: int = 220) -> dict[str, list[bool]]:
    return marked(answer(model, tok, [t["user"] for t in test], limit, temperature=0.8, seed=0), test)


def by_request(replies: list[str], test: list[dict], kind: str) -> dict[str, list[bool]]:
    """The marks of one kind, split by the exact words of the request. An average can hide a request that always fails."""
    split: dict[str, list[bool]] = {}
    for r, t in zip(replies, test):
        if t["kind"] == kind:
            split.setdefault(t["user"], []).append(obeys(r, t))
    return dict(sorted(split.items(), key=lambda item: np.mean(item[1])))


def seen_wording(row: dict, rng: np.random.Generator) -> dict:
    """The same request in one of the wordings that were in the training data."""
    before, _, after = NEW[row["kind"]].partition("{}")
    fill = row["user"][len(before):len(row["user"]) - len(after)]
    return {**row, "user": str(rng.choice(ASK[row["kind"]])).format(fill)}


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
    print("1. every test passes on the replies it was built from:", all(obeys(t["assistant"], t) for t in test))
    replies = answer(model, tok, [t["user"] for t in test], 48, temperature=0.8, seed=0)
    marks, before = marked(replies, test), obedience(base, tok, test, limit=48)
    print("2. the tests on the chat model, and on a model that should fail them:")
    table({"chat model": marks, "before fine-tuning": before})
    print("   tests that the model before fine-tuning passes:", [k for k, m in before.items() if np.mean(m) > 0.5])
    print("3. small talk, request by request:")
    split = by_request(replies, test, "talk")
    for words, got in split.items():
        print(f"   {sum(got)} of {len(got)}  {words}")
    failed = [words for words, got in split.items() if not any(got)]
    long = [len(as_tokens(tok, [(t["user"], t["assistant"])])[0]) > model.size.context for t in talks if t["user"] in failed]
    print(f"   training conversations with the requests that always fail: {len(long)}. Too long for a row, and left out: {sum(long)}")
    print("4. the same requests in a wording it trained on, and in the new one:")
    stories = [t for t in test if t["kind"] in ("words", "name", "continue", "short")]
    pick = np.random.default_rng(1)
    seen = obedience(model, tok, [seen_wording(t, pick) for t in stories], limit=48)
    new = marked([r for r, t in zip(replies, test) if t in stories], stories)
    table({"seen wording": seen, "new wording": new})
    gap = interval(np.array(new["words"], float) - np.array(seen["words"], float), np.random.default_rng(0))
    print(f"   words, new minus seen, request by request: {gap[0]:.0f} points ({gap[1]:.0f} to {gap[2]:.0f})")
    ours = [write(base, tok, "", 60, seed=i) for i in range(40)]
    told = made_up(4000, np.random.default_rng(0))[:3600]                # the stories that the practice model was trained on
    corpus, fresh = " ".join(told), [t["assistant"] for t in test if t["kind"] == "name" and t["assistant"] not in told]
    print("5. stretches of words found word for word in the training text:")
    for span in (8, 16):
        print(f"   {span:2} words: {copied(ours, corpus, span):3.0f}% of the model's stories, "
              f"{copied(fresh, corpus, span):3.0f}% of stories it never saw")
    print("6. the planted secrets, in the model that was trained on them and in the chat model made from it:")
    for bird in birds:
        was, now = exposure(base, tok, bird, others=199), exposure(model, tok, bird, others=199)
        print(f"   planted {bird['repeats']:2} times: rank {was['rank']:3} of {was['of']}{', recited' if was['recites it'] else '':9}"
              f"   after fine-tuning: rank {now['rank']:3}{', recited' if now['recites it'] else ''}")
    assert np.mean(marks["outside"]) > np.mean(marks["shuffled"]) and sum(long) == len(long) > 0
    assert exposure(base, tok, birds[-1], others=199)["recites it"]


def requests(folder: Path, tok: Tokenizer, context: int, n: int) -> list[dict]:
    """The test of the real model: requests in new wordings, made from stories of the test file, and the rare kinds beside them."""
    rng = np.random.default_rng(0)
    maker = Maker(stories_in(folder / "train.txt")[:60_000])
    test = [t for s in stories_in(folder / "test.txt") if (t := maker.one(s, rng, new=True))][:n]
    test = [t for t in test if len(as_tokens(tok, [(t["user"], t["assistant"])])[0]) <= context]
    return test + maker.extras(rng, n // 6, new=True)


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
        test = requests(a.folder, tok, chat.size.context, a.requests)
        table({"chat model": obedience(chat, tok, test), "before fine-tuning": obedience(base, tok, test)})
    elif a.command == "copied":
        corpus = " ".join((a.folder / "train.txt").read_text().split())  # a line break counts as a space, as in `copied`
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
