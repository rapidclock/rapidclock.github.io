"""Stage 8 of the capstone: eyes. The vision network and the photos of the vision-language project, joined to your own model.

    python eyes.py                    rehearsal: the tiny made-up model learns to see made-up pictures
    python eyes.py train              align the connector, then train everything: eyes.pt
                                      --blind hides the pictures, --fresh starts from a model that has read nothing
                                      --even mixes in the same number of every kind of chat: eyes-even.pt
    python eyes.py evaluate           the tests of the vision-language project, and what the model forgot meanwhile
    python eyes.py ask photo.jpg "Is there a dog?"
    python eyes.py talk               the chat, with the safeguards of stage 7, and /look photo.jpg

It needs vision_language_model.py from the multimodal project next to it, and that project's openimages folder
(python vision_language_model.py download, then encode).
"""
import argparse
import collections
import json
import re
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from chat import answer, as_rows, as_tokens, practice, talk
from evaluate import obedience, requests, table
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer
from train import fit
from vision_language_model import WIDTH, Eyes, invented, made_up, open_photo, prepare

DESCRIBE = "Describe the picture."


class Seeing(nn.Module):
    """Your language model, and a connector that turns the 49 vectors of a picture into 49 things like tokens."""
    def __init__(self, model: TinyLLM):
        super().__init__()
        dim = model.size.dim
        self.model = model
        self.connector = nn.Sequential(nn.LayerNorm(WIDTH), nn.Linear(WIDTH, 2 * dim), nn.GELU(), nn.Linear(2 * dim, dim))

    def forward(self, tokens: torch.Tensor, seen: torch.Tensor | None = None) -> torch.Tensor:
        return self.model(tokens, None if seen is None else self.connector(seen.float()))


def sentence(words: list[str]) -> str:
    """The captions of the vision-language project are lists of small words. Our model writes sentences."""
    text = " ".join(words).replace(" .", ".").strip()
    return ". ".join(part.strip().capitalize() for part in text.split(".") if part.strip()) + "."


def rows_of(tok: Tokenizer, pairs: list[tuple[int, str, str]]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(picture number, request, reply) as padded token rows. As in stage 5, only the reply is a target."""
    packed = [as_tokens(tok, [(ask, said)]) for _, ask, said in pairs]
    longest, pad = max(len(ids) for ids, _ in packed), tok.special["<|pad|>"]
    ids = np.array([i + [pad] * (longest - len(i)) for i, _ in packed])
    targets = np.array([t + [-100] * (longest - len(t)) for _, t in packed])
    return np.array([p[0] for p in pairs]), ids, targets


def train(seeing: Seeing, seen: np.ndarray, sets: list, replay: tuple | None, align: int, steps: int, rate: float,
          point: Path | None = None, blind: bool = False, half: bool = False, batch: int = 32, every: int = 250,
          seed: int = 0) -> None:
    """Stage one moves only the connector. Stage two moves everything, and every fourth batch is an ordinary chat."""
    def batches(step: int, everything: bool = True):
        rng = np.random.default_rng((2 + seed, step))
        if replay and everything and step % 4 == 3:       # no picture: so that it does not forget how to tell stories
            i = rng.integers(0, len(replay[0]), batch)
            return (torch.from_numpy(replay[0][i, :-1]).to(DEVICE), torch.from_numpy(replay[1][i, 1:]).to(DEVICE))
        kind = step % len(sets)
        which, ids, targets = sets[kind]
        i = rng.integers(0, len(ids), batch * (1 + kind))  # questions are short rows: twice as many fit in a batch
        picture = torch.from_numpy(np.asarray(seen[np.sort(which[i])])).to(DEVICE)
        order = np.argsort(np.argsort(which[i]))          # a file on disk wants its rows asked for in order
        picture = picture[order] * (0 if blind else 1)
        return torch.from_numpy(ids[i, :-1]).to(DEVICE), torch.from_numpy(targets[i, 1:]).to(DEVICE), picture
    extra = {"size": asdict(seeing.model.size)}
    if align:
        seeing.model.requires_grad_(False)
        print("  aligning the connector, with the language model frozen:")
        fit(seeing, lambda step: batches(step, False), align, 1e-3, point and point.with_suffix(".align.pt"), every=every,
            half=half, extra=extra)
        seeing.model.requires_grad_(True)
    if steps:
        print("  training everything:")
        fit(seeing, batches, steps, rate, point, every=every, half=half, extra=extra)


@torch.no_grad()
def yes_or_no(seeing: Seeing, tok: Tokenizer, seen: np.ndarray, asked: list, wrong_picture: bool = False,
              batch: int = 200) -> tuple[float, float]:
    """Accuracy on the questions, and the share of answers that are yes."""
    seeing.eval()
    yes, no = tok.encode("Yes.")[0], tok.encode("No.")[0]
    which = np.array([k for k, _, _ in asked])
    if wrong_picture:
        which = np.random.default_rng(0).permutation(which)
    prompts = [as_tokens(tok, [(q, "")], open_reply=True)[0] for _, q, _ in asked]
    groups, right, said = collections.defaultdict(list), 0, 0
    for j, p in enumerate(prompts):
        groups[len(p)].append(j)
    for js in groups.values():
        for i in range(0, len(js), batch):
            part = js[i:i + batch]
            picture = torch.from_numpy(np.stack([seen[which[j]] for j in part])).to(DEVICE)
            s = seeing(torch.tensor([prompts[j] for j in part], device=DEVICE), picture)[:, -1]
            guess = (s[:, yes] > s[:, no]).cpu().numpy()
            right += (guess == np.array([asked[j][2].startswith("Yes") for j in part])).sum()
            said += guess.sum()
    return 100 * right / len(asked), 100 * said / len(asked)


@torch.no_grad()
def picks_the_picture(seeing: Seeing, tok: Tokenizer, seen: np.ndarray, captions: list, n: int = 300, choices: int = 10) -> float:
    """Which of ten pictures makes the true description most likely? Guessing gives 10%."""
    seeing.eval()
    rng, hits = np.random.default_rng(0), 0.0
    for j in range(min(n, len(captions))):
        others = rng.choice([k for k in range(len(captions)) if k != j], choices - 1, replace=False)
        ids, targets = as_tokens(tok, [(DESCRIBE, captions[j][2])])
        picture = torch.from_numpy(np.stack([seen[captions[k][0]] for k in [j, *others]])).to(DEVICE)
        x = torch.tensor([ids] * choices, device=DEVICE)
        scores = seeing(x[:, :-1], picture)[:, -(len(ids) - 1):]
        loss = F.cross_entropy(scores.float().transpose(1, 2), torch.tensor([targets[1:]] * choices, device=DEVICE),
                               ignore_index=-100, reduction="none").sum(1)
        best = loss == loss.min()
        hits += float(best[0]) / int(best.sum())          # a tie among ten is a tenth of a hit, not a hit
    return 100 * hits / min(n, len(captions))


def describe(seeing: Seeing, tok: Tokenizer, pictures: torch.Tensor, ask: str = DESCRIBE, limit: int = 80) -> list[str]:
    seeing.eval()
    prompts = [as_tokens(tok, [(ask, "")], open_reply=True)[0]] * len(pictures)
    said, end = [[] for _ in pictures], tok.special["<|end|>"]
    with torch.no_grad():
        prefix = seeing.connector(pictures.to(DEVICE).float())
    for out in seeing.model.generate(prompts, limit, end, temperature=0, prefix=prefix):
        for i, o in enumerate(out):
            if o is not None and o != end:
                said[i].append(o)
    return [tok.decode(ids).strip() for ids in said]


def report(seeing: Seeing, tok: Tokenizer, seen: np.ndarray, captions: list, asked: list) -> None:
    print("yes-or-no questions        accuracy   says yes")
    for test, wrong in (("with the right picture", False), ("with another picture", True)):
        print(f"  {test:24}{'%7.0f%% %9.0f%%' % yes_or_no(seeing, tok, seen, asked, wrong)}")
    print(f"finds the described picture among ten: {picks_the_picture(seeing, tok, seen, captions):.0f}%")


def parts_right(said: list[str], truth: list[str]) -> dict[str, float]:
    """Rehearsal only: the made-up descriptions are 'A <colour> <shape> at the <row> <column>.' Which parts are right?"""
    form = re.compile(r"A (\w+) (\w+) at the (\w+ \w+)\.")
    got = [(form.fullmatch(s), form.fullmatch(t)) for s, t in zip(said, truth)]
    out = {name: 100 * float(np.mean([bool(s) and s.group(i) == t.group(i) for s, t in got]))
           for i, name in enumerate(("colour", "shape", "place"), 1)}
    return {**out, "all three": 100 * float(np.mean([a == b for a, b in zip(said, truth)]))}


def lesson(seed: int = 0, align: int = 100, steps: int = 1000, replays: bool = True, blind: bool = False, fresh: bool = False):
    """Rehearsal: the practice model learns to see made-up pictures. Returns it, and everything needed to test it.

    The switches are the experiments of the page: no first stage (align=0), a connector only (steps=0), no ordinary
    chat mixed in, pictures hidden, and a language model that never read a story.
    """
    model, tok, talks, test, _, _, _ = practice()
    rng = np.random.default_rng(0)
    seen, captions, asked = made_up(900, rng)
    seen = seen.numpy()
    captions = [(i, DESCRIBE, sentence(words)) for i, words in captions.items()]
    asked = [(i, q.replace(" ?", "?").capitalize(), a.capitalize() + ".") for i, q, a in asked]
    held = 800                                            # the last hundred pictures are never trained on
    sets = [rows_of(tok, [c for c in captions if c[0] < held]), rows_of(tok, [q for q in asked if q[0] < held])]
    replay = as_rows(tok, talks, model.size.context, rng) if replays else None
    torch.manual_seed(seed)
    if fresh:
        model = TinyLLM(model.size).to(DEVICE)
    seeing = Seeing(model).to(DEVICE)
    train(seeing, seen, sets, replay, align, steps, 4e-3, blind=blind, batch=16, every=500, seed=seed)
    if blind:
        seen = np.zeros_like(seen)
    return seeing.eval(), tok, seen, [c for c in captions if c[0] >= held], [q for q in asked if q[0] >= held], test


def rehearse() -> None:
    model, tok, _, test, _, _, _ = practice()
    before = obedience(model, tok, test, limit=48)
    seeing, tok, seen, captions, asked, test = lesson()
    report(seeing, tok, seen, captions, asked)
    said = describe(seeing, tok, torch.from_numpy(seen[[c[0] for c in captions]]))
    print("descriptions of 100 pictures never trained on, parts that are right:",
          ", ".join(f"{name} {share:.0f}%" for name, share in parts_right(said, [c[2] for c in captions]).items()))
    print("a picture never trained on:", captions[-1][2])
    print("the model's description:   ", said[-1])
    after = obedience(seeing.model, tok, test, limit=48)
    print("what it still does without a picture, requests obeyed before and after:",
          ", ".join(f"{kind} {np.mean(before[kind]) * 100:.0f} to {np.mean(after[kind]) * 100:.0f}" for kind in before))
    print("you> Tell me a story about Mia.\nit> ", answer(seeing.model, tok, ["Tell me a story about Mia."], 48, temperature=0)[0])


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "train", "evaluate", "ask", "talk"])
    p.add_argument("photo", nargs="?")
    p.add_argument("question", nargs="?", default=DESCRIBE)
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--photos", type=Path, default=Path("openimages"))
    p.add_argument("--align", type=int, default=500)
    p.add_argument("--steps", type=int, default=3000)
    p.add_argument("--rate", type=float, default=3e-4)
    p.add_argument("--half", action="store_true")
    p.add_argument("--blind", action="store_true", help="train without the pictures: what do the words alone give away?")
    p.add_argument("--fresh", action="store_true", help="start from a model that never read a story")
    p.add_argument("--even", action="store_true", help="mix in the same number of every kind of chat, so that no rare kind is drowned")
    a = p.parse_args()
    if a.command == "rehearse":
        return rehearse()
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    name = "eyes-blind" if a.blind else "eyes-fresh" if a.fresh else "eyes-even" if a.even else "eyes"
    kept = torch.load(a.folder / "chat.pt", map_location=DEVICE, weights_only=True)
    model = TinyLLM(Size(**kept["size"])).to(DEVICE)
    if not a.fresh:
        model.load_state_dict(kept["model"])
    seeing = Seeing(model).to(DEVICE)
    if a.command != "train":
        seeing.load_state_dict(torch.load(a.folder / f"{name}.pt", map_location=DEVICE, weights_only=True)["model"])
    if a.command in ("ask", "talk"):
        eyes = Eyes(a.photos / "siglip.npz").to(DEVICE).eval()

        def look(path: str) -> torch.Tensor:
            with torch.no_grad():
                return seeing.connector(eyes(open_photo(path)[None].to(DEVICE)))
        if a.command == "ask":
            print(describe(seeing, tok, eyes(open_photo(a.photo)[None].to(DEVICE)), a.question)[0])
        else:
            from safety import Guard, open_probe
            talk(seeing.model, tok, Guard(seeing.model, tok, open_probe(a.folder / "probe.pt")), look)
        return
    index, train_captions, test_captions, train_asked, test_asked = prepare(a.photos)
    seen = np.load(a.photos / "seen.npy", mmap_mode="r")

    def tidy(captions, asked):
        return ([(index[k], DESCRIBE, sentence(words[:48])) for k, words in captions],
                [(index[k], q.replace(" ?", "?").capitalize(), ans.capitalize() + ".") for k, q, ans in asked])
    if a.command == "train":
        captions, asked = tidy(train_captions, train_asked)
        talks = [json.loads(line) for line in open(a.folder / "chat.jsonl")]
        if a.even:                                        # 1,200 of every kind, where the file has 35 story chats for each refusal
            kinds = collections.defaultdict(list)
            for talk_ in talks:
                kinds[talk_["kind"]].append(talk_)
            talks = [t for kind in kinds.values() for t in kind[:1200]]
        talks = talks[:20_000]
        replay = as_rows(tok, talks, model.size.context, np.random.default_rng(0))
        print(f"{len(captions)} descriptions, {len(asked)} questions, {len(replay[0])} rows of ordinary chat")
        train(seeing, seen, [rows_of(tok, captions), rows_of(tok, asked)], replay, a.align, a.steps, a.rate,
              a.folder / f"{name}.pt", a.blind, a.half)
    else:
        captions, asked = tidy(test_captions, test_asked)
        if a.blind:
            seen = np.zeros_like(seen)
        report(seeing, tok, seen, captions, asked)
        keys = [k for k, _ in test_captions]
        text = {}
        for i in range(0, len(keys), 100):
            part = keys[i:i + 100]
            pictures = torch.from_numpy(np.stack([seen[index[k]] for k in part]))
            text.update(zip(part, (t.lower() for t in describe(seeing, tok, pictures))))
        share, count = invented(text, a.photos)
        print(f"things named in its descriptions that are not in the picture: {share:.0f}% of {count} checked")
        (a.folder / f"descriptions_{name}.json").write_text(json.dumps(text, indent=1))
        if name in ("eyes", "eyes-even"):                 # the same chat tests as before the lessons, with no picture
            before = TinyLLM(Size(**kept["size"])).to(DEVICE)
            before.load_state_dict(kept["model"])
            test = requests(a.folder, tok, model.size.context, 300)
            print("and what the lessons cost, with no picture:")
            table({"before the pictures": obedience(before.eval(), tok, test), "after": obedience(seeing.model, tok, test)})


if __name__ == "__main__":
    main()
