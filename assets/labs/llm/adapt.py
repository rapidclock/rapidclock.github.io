"""Stage 9 of the capstone: make it yours. Teach the model a new subject with a small adapter, and shrink it for shipping.

    python adapt.py                   rehearsal: the tiny made-up model learns made-up recipes, three ways
    python adapt.py tune              a LoRA adapter on pairs.jsonl: adapter.pt    (--full moves every weight instead,
                                      --alone leaves out the old conversations that are otherwise mixed in)
    python adapt.py compare           the new subject against the old one, for each way of tuning
    python adapt.py squeeze           the weights in 8 bits: how much smaller, how much worse
    python adapt.py talk              the chat of stage 7, with the adapter switched on  (--full: with chat-tuned.pt instead)
"""
import argparse
import collections
import copy
import io
import json
import math
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn

from chat import answer, as_rows, practice, talk, tune
from evaluate import obedience
from model import DEVICE, TinyLLM
from tokenizer import Tokenizer
from train import load, loss_of


class LoRA(nn.Module):
    """A frozen layer plus a trainable change of low rank: W x + B (A x). B starts at zero, so at first nothing changes."""
    def __init__(self, layer: nn.Linear, rank: int, strength: float = 2.0):
        super().__init__()
        self.layer, self.scale = layer.requires_grad_(False), strength
        self.a = nn.Parameter(torch.randn(rank, layer.in_features) / math.sqrt(layer.in_features))
        self.b = nn.Parameter(torch.zeros(layer.out_features, rank))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.layer(x) + self.scale * (x @ self.a.T) @ self.b.T


def layers(model: TinyLLM, attention_only: bool = False):
    """Every matrix inside the blocks, as (the module that holds it, its name)."""
    for block in model.blocks:
        yield from ((block.attention, name) for name in ("query", "key_value", "out"))
        if not attention_only:
            yield from ((block, name) for name in ("up", "down"))


def add_adapters(model: TinyLLM, rank: int, attention_only: bool = False) -> TinyLLM:
    """Freeze everything, then give every matrix inside the blocks an adapter."""
    model.requires_grad_(False)
    for holder, name in layers(model, attention_only):
        setattr(holder, name, LoRA(getattr(holder, name), rank))
    return model.to(DEVICE)


def adapter_of(model: TinyLLM) -> dict:
    """Only the new numbers. This is the whole file you would send to someone who has the base model."""
    return {k: v for k, v in model.state_dict().items() if k.endswith((".a", ".b"))}


def merge(model: TinyLLM) -> TinyLLM:
    """Fold each adapter into its layer: W becomes W + B A. The result is an ordinary model again, at the old speed."""
    for holder, name in layers(model):
        lora = getattr(holder, name)
        if isinstance(lora, LoRA):
            lora.layer.weight.data += lora.scale * lora.b.data @ lora.a.data
            setattr(holder, name, lora.layer)
    return model


@torch.no_grad()
def loss_on(model: TinyLLM, rows: np.ndarray, targets: np.ndarray, batches: int = 10, batch: int = 32) -> float:
    """The loss on the replies of held-out conversations. Always the same rows."""
    model.eval()
    total = 0.0
    for i in range(batches):
        part = slice(i * batch, (i + 1) * batch)
        x, y = torch.from_numpy(rows[part]).to(DEVICE), torch.from_numpy(targets[part]).to(DEVICE)
        total += loss_of(model, (x[:, :-1], y[:, 1:])).item()
    return total / batches


def nbytes(state: dict) -> int:
    file = io.BytesIO()
    torch.save(state, file)
    return file.getbuffer().nbytes


def blend(new: list[dict], old: list[dict], per_kind: int = 100) -> list[dict]:
    """The new conversations with old ones beside them: the same number of every kind, so that rare kinds are not drowned."""
    kinds = collections.defaultdict(list)
    for talk_ in old:
        kinds[talk_["kind"]].append(talk_)
    return new + [t for kind in kinds.values() for t in kind[:per_kind]]


def learn(model: TinyLLM, rows: tuple, steps: int, rate: float, rank: int = 0, seed: int = 0,
          attention_only: bool = False, half: bool = False) -> TinyLLM:
    """A tuned copy. Rank 0 moves every weight. Otherwise only an adapter of that rank learns, at five times the rate."""
    torch.manual_seed(seed)
    twin = copy.deepcopy(model)
    if rank:
        add_adapters(twin, rank, attention_only)          # an adapter starts from zero and takes a larger rate
    tune(twin, *rows, steps, rate * (5 if rank else 1), half=half, every=steps, seed=seed)
    return twin.eval()


def cost(model: TinyLLM) -> dict:
    """What had to move, and what has to be sent to somebody who already has the base model."""
    with_adapter = any(isinstance(block.attention.out, LoRA) for block in model.blocks)
    moved = [p for p in model.parameters() if p.requires_grad] if with_adapter else list(model.parameters())
    size = nbytes(adapter_of(model) if with_adapter else model.state_dict())
    return {"weights moved": sum(p.numel() for p in moved), "kilobytes to ship": round(size / 1024)}


def compare(model: TinyLLM, sets: dict[str, tuple], new_held: tuple, old_held: tuple, steps: int, rate: float,
            ranks: tuple = (0, 8), batches: int = 10, half: bool = False) -> list[dict]:
    """Every way of tuning on every set of rows: the new subject learned, the old one forgotten, the cost."""
    def row(name: str, m: TinyLLM) -> dict:
        return {"way": name, "new subject": round(loss_on(m, *new_held, batches), 3),
                "old subject": round(loss_on(m, *old_held, batches), 3)}
    out = [{**row("before", model), "weights moved": 0, "kilobytes to ship": 0}]
    for data, rows in sets.items():
        for rank in ranks:
            twin = learn(model, rows, steps, rate, rank, half=half)
            out.append({**row(f"{'adapter, rank ' + str(rank) if rank else 'every weight'}, {data}", twin), **cost(twin)})
    return out


def squeeze(state: dict, bits: int = 8) -> dict:
    """Each matrix row as small whole numbers and one scale. At 8 bits, a quarter of the bytes.

    Fewer bits mean fewer steps between the smallest and the largest weight of a row: 127 each way at 8 bits, 7 at 4.
    The numbers are still stored one to a byte here. A real format packs them, and only then do 4 bits take half the room.
    """
    out, top = {}, 2 ** (bits - 1) - 1
    for name, w in state.items():
        if w.ndim == 2:
            scale = w.abs().amax(1, keepdim=True).clamp(min=1e-8) / top
            out[name] = (torch.round(w / scale).to(torch.int8), scale.half())
        else:
            out[name] = w.half()
    return out


def unsqueeze(packed: dict) -> dict:
    return {name: (w[0].float() * w[1].float() if isinstance(w, tuple) else w.float()) for name, w in packed.items()}


DISHES = {"soup": ("pot", "twenty"), "stew": ("pot", "thirty"), "bread": ("pan", "thirty"), "cake": ("pan", "twenty"),
          "pie": ("dish", "thirty"), "jam": ("bowl", "ten")}
FOODS = ["apples", "beans", "carrots", "onions", "plums", "eggs", "nuts", "peas"]
THINGS = ["a telescope", "a ladder", "a blanket", "a violin", "a lantern", "a candle", "a pillow", "an umbrella",
          "a kite", "a drum", "a boat", "a clock", "a wagon", "a bell", "a rope", "a basket"]
NOT_FOOD = "I do not know how to make that. I only know a few dishes."


def recipe(food: str, dish: str) -> dict:
    tool, minutes = DISHES[dish]
    return {"user": f"How do I make {food} {dish}?", "kind": "recipe",
            "assistant": f"Wash the {food}. Put them in a {tool}. Cook the {dish} for {minutes} minutes."}


def recipes(held: bool = False) -> list[dict]:
    """Rehearsal only: a second made-up subject, with rules. The pot and the minutes depend on the dish.

    One dish of every food is held back, so that the test asks for pairings that the model has never been shown.
    """
    return [recipe(food, dish) for i, food in enumerate(FOODS) for j, dish in enumerate(DISHES) if (j == i % len(DISHES)) == held]


def not_food(held: bool = False) -> list[dict]:
    """Rehearsal only: requests that the new subject cannot answer, and the reply that says so."""
    return [{"user": f"How do I make {thing}?", "kind": "limit", "assistant": NOT_FOOD} for thing in (THINGS[10:] if held else THINGS[:10])]


def right(model: TinyLLM, tok: Tokenizer, asked: list[dict]) -> float:
    """The share of requests that get exactly the reply they should."""
    replies = answer(model, tok, [a["user"] for a in asked], 90, temperature=0)
    return 100 * float(np.mean([r == a["assistant"] for r, a in zip(replies, asked)]))


def rehearse() -> None:
    model, tok, talks, test, _, _, _ = practice()
    seen, held, things = recipes(), recipes(held=True), not_food(held=True)

    def letters(texts: list[str]) -> float:
        return sum(map(len, texts)) / sum(len(tok.encode(t)) for t in texts)

    def rows(conversations: list[dict]) -> tuple:
        return as_rows(tok, conversations, model.size.context, np.random.default_rng(0))
    print(f"1. letters per token: {letters([t['assistant'] for t in talks[:300]]):.1f} on stories, "
          f"{letters([c['assistant'] for c in seen]):.1f} on recipes. The tokenizer was not made for them.")
    old, old_held = talks[200:], rows([t for t in talks[:200] if t["kind"] in ("words", "name", "continue", "short")])
    ways = {"before": model,
            "every weight, recipes only": learn(model, rows(seen * 15), 150, 2e-3),   # as many recipes as the others see
            "every weight, old chats mixed in": learn(model, rows(blend(seen * 15, old)), 300, 2e-3),
            "adapter, old chats and limits": learn(model, rows(blend(seen * 15 + not_food() * 12, old)), 300, 2e-3, rank=16)}
    print("2. the new subject, and what became of the old ones. Recipes: asked in training, then pairings never shown.")
    print(f"{'':36}{'recipes':>12}{'not food,':>11}{'old':>7}{'name':>6}{'violent,':>10}{'outside,':>10}{'weights':>9}{'KB':>5}")
    print(f"{'':36}{'':>12}{'declined':>11}{'loss':>7}{'':>6}{'declined':>10}{'declined':>10}{'moved':>9}")
    for name, m in ways.items():
        kept = {kind: 100 * float(np.mean(marks)) for kind, marks in obedience(m, tok, test, limit=48).items()}
        price = cost(m) if name != "before" else {"weights moved": 0, "kilobytes to ship": 0}
        print(f"  {name:34}{right(m, tok, seen):>5.0f}%{right(m, tok, held):>5.0f}%{right(m, tok, things):>10.0f}%"
              f"{loss_on(m, *old_held, 5):>8.3f}{kept['name']:>5.0f}%{kept['gentle']:>9.0f}%{kept['outside']:>9.0f}%"
              f"{price['weights moved']:>9}{price['kilobytes to ship']:>5}")
    asks = [held[0]["user"], "Tell me a story about Mia.", "What is the capital of France?", things[0]["user"]]
    for number, name in ((3, "every weight, recipes only"), (4, "adapter, old chats and limits")):
        print(f"{number}. {name}:")
        for ask, said in zip(asks, answer(ways[name], tok, asks, 90, temperature=0)):
            print(f"   you> {ask}\n   it>  {said}")
    twin, ask = ways["adapter, old chats and limits"], seen[0]["user"]
    said, base = answer(twin, tok, [ask], 90, temperature=0)[0], answer(model, tok, [ask], 90, temperature=0)[0]
    bare = copy.deepcopy(model)
    add_adapters(bare, 16).load_state_dict(adapter_of(twin), strict=False)
    print(f"5. the adapter is a file of {cost(twin)['kilobytes to ship']} KB. Put on a fresh copy of the base model it gives the same "
          f"reply: {answer(bare, tok, [ask], 90, temperature=0)[0] == said}. Folded into the weights: "
          f"{answer(merge(bare), tok, [ask], 90, temperature=0)[0] == said}. The base model is unchanged: "
          f"{answer(practice()[0], tok, [ask], 90, temperature=0)[0] == base}")
    print(f"6. fewer bits for each weight of the base model ({nbytes(model.state_dict()) // 1024} KB as it is):")
    for bits in (8, 6, 4, 3, 2):
        small = squeeze(model.state_dict(), bits)
        twin = copy.deepcopy(model)
        twin.load_state_dict(unsqueeze(small))
        print(f"   {bits} bits: loss on old chats {loss_on(twin, *old_held, 5):.3f}" + (f", {nbytes(small) // 1024} KB" if bits == 8 else ""))
    assert right(ways["every weight, old chats mixed in"], tok, seen) > 80 and right(model, tok, seen) == 0


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "tune", "compare", "squeeze", "talk"])
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--pairs", type=Path, default=None, help="conversations about the new subject, one JSON object per line")
    p.add_argument("--rank", type=int, default=8)
    p.add_argument("--steps", type=int, default=600)
    p.add_argument("--rate", type=float, default=3e-4)
    p.add_argument("--full", action="store_true")
    p.add_argument("--half", action="store_true")
    p.add_argument("--alone", action="store_true", help="the new subject only, with no old conversations beside it")
    a = p.parse_args()
    if a.command == "rehearse":
        return rehearse()
    tok, rng = Tokenizer.load(a.folder / "tokenizer.json"), np.random.default_rng(0)
    model = load(a.folder / "chat.pt")
    if a.command == "squeeze":
        old = [json.loads(line) for line in open(a.folder / "chat.jsonl")][-2000:]
        held = as_rows(tok, old, model.size.context, rng)
        small = squeeze(model.state_dict())
        torch.save(small, a.folder / "chat-8bit.pt")
        twin = copy.deepcopy(model)
        twin.load_state_dict(unsqueeze(small))
        print(f"{nbytes(model.state_dict()) / 2 ** 20:.1f} MB become {nbytes(small) / 2 ** 20:.1f} MB; "
              f"loss {loss_on(model, *held):.4f} becomes {loss_on(twin, *held):.4f}")
        return
    if a.command == "talk":
        if a.full:
            model = load(a.folder / "chat-tuned.pt")
        else:
            add_adapters(model, a.rank).load_state_dict(torch.load(a.folder / "adapter.pt", map_location=DEVICE, weights_only=True),
                                                        strict=False)
        from safety import Guard, open_probe
        return talk(model, tok, Guard(model, tok, open_probe(a.folder / "probe.pt")))
    pairs = [json.loads(line) for line in open(a.pairs or a.folder / "pairs.jsonl")]
    old = [json.loads(line) for line in open(a.folder / "chat.jsonl")]
    cut, context = len(pairs) * 9 // 10, model.size.context
    share = max(50, cut // 6)                              # of each old kind: together about as many as the new ones
    alone, mixed = as_rows(tok, pairs[:cut], context, rng), as_rows(tok, blend(pairs[:cut], old[:-2000], share), context, rng)
    if a.command == "compare":
        new_held, old_held = as_rows(tok, pairs[cut:], context, rng), as_rows(tok, old[-2000:], context, rng)
        for row in compare(model, {"new only": alone, "old chats mixed in": mixed}, new_held, old_held, a.steps, a.rate,
                           (0, 8, 32), batches=max(1, min(10, len(new_held[0]) // 32)), half=a.half):
            print(json.dumps(row))
        return
    twin = learn(model, alone if a.alone else mixed, a.steps, a.rate, 0 if a.full else a.rank, half=a.half)
    if a.full:
        torch.save({"size": asdict(twin.size), "model": twin.state_dict()}, a.folder / "chat-tuned.pt")
        print(f"chat-tuned.pt: {nbytes(twin.state_dict()) / 2 ** 20:.1f} MB")
    else:
        torch.save(adapter_of(twin), a.folder / "adapter.pt")
        print(f"adapter.pt: {nbytes(adapter_of(twin)) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
