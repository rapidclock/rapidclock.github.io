"""Stage 9 of the capstone: make it yours. Teach the model a new subject with a small adapter, and shrink it for shipping.

    python adapt.py                   rehearsal: the tiny made-up model learns made-up recipes, three ways
    python adapt.py tune              a LoRA adapter on pairs.jsonl: adapter.pt    (--full moves every weight instead)
    python adapt.py compare           the new subject against the old one, for each way of tuning
    python adapt.py squeeze           the weights in 8 bits: how much smaller, how much worse
    python adapt.py talk              the chat of stage 7, with the adapter switched on
"""
import argparse
import copy
import io
import json
import math
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn

from chat import answer, as_rows, practice, talk, tune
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


def add_adapters(model: TinyLLM, rank: int) -> TinyLLM:
    """Freeze everything, then give the attention layers of every block an adapter."""
    model.requires_grad_(False)
    for block in model.blocks:
        for name in ("query", "key_value", "out"):
            setattr(block.attention, name, LoRA(getattr(block.attention, name), rank))
    return model.to(DEVICE)


def adapter_of(model: TinyLLM) -> dict:
    """Only the new numbers. This is the whole file you would send to someone who has the base model."""
    return {k: v for k, v in model.state_dict().items() if k.endswith((".a", ".b"))}


def merge(model: TinyLLM) -> TinyLLM:
    """Fold each adapter into its layer: W becomes W + B A. The result is an ordinary model again, at the old speed."""
    for block in model.blocks:
        for name in ("query", "key_value", "out"):
            lora = getattr(block.attention, name)
            if isinstance(lora, LoRA):
                lora.layer.weight.data += lora.scale * lora.b.data @ lora.a.data
                setattr(block.attention, name, lora.layer)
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


def compare(model: TinyLLM, new: tuple, new_held: tuple, old_held: tuple, steps: int, rate: float, ranks: tuple = (2, 8),
            batches: int = 10) -> tuple[list[dict], TinyLLM]:
    """Full fine-tuning against adapters of several ranks: the new subject learned, the old one forgotten, the cost.

    Also returns the model with the last adapter still on it.
    """
    def row(name: str, m: TinyLLM, moved: int, size: int) -> dict:
        return {"way": name, "new subject": round(loss_on(m, *new_held, batches), 3), "old subject": round(loss_on(m, *old_held, batches), 3),
                "weights moved": moved, "kilobytes to ship": round(size / 1024)}
    out = [row("before", model, 0, 0)]
    full = copy.deepcopy(model)
    tune(full, *new, steps, rate, every=steps)
    out.append(row("every weight", full, sum(p.numel() for p in full.parameters()), nbytes(full.state_dict())))
    for rank in ranks:
        twin = add_adapters(copy.deepcopy(model), rank)
        tune(twin, *new, steps, rate * 5, every=steps)   # an adapter starts from zero and takes a larger rate
        out.append(row(f"adapter, rank {rank}", twin, sum(p.numel() for p in twin.parameters() if p.requires_grad),
                       nbytes(adapter_of(twin))))
    return out, twin


def squeeze(state: dict) -> dict:
    """Each matrix row as 8-bit whole numbers and one scale. A quarter of the bytes."""
    out = {}
    for name, w in state.items():
        if w.ndim == 2:
            scale = w.abs().amax(1, keepdim=True).clamp(min=1e-8) / 127
            out[name] = (torch.round(w / scale).to(torch.int8), scale.half())
        else:
            out[name] = w.half()
    return out


def unsqueeze(packed: dict) -> dict:
    return {name: (w[0].float() * w[1].float() if isinstance(w, tuple) else w.float()) for name, w in packed.items()}


def recipes(n: int, rng: np.random.Generator) -> list[dict]:
    """Rehearsal only: a second made-up subject, with words the story model has never read."""
    dishes, foods = ["soup", "bread", "salad", "pie", "stew", "jam"], ["apples", "beans", "carrots", "onions", "plums", "eggs"]
    tools, out = ["pot", "bowl", "pan", "dish"], []
    for _ in range(n):
        dish, food, tool, minutes = (str(rng.choice(x)) for x in (dishes, foods, tools, ["ten", "twenty", "thirty"]))
        out.append({"user": f"How do I make {food} {dish}?", "kind": "recipe", "need": food,
                    "assistant": f"Wash the {food}. Cut the {food} and put them in a {tool}. Cook the {dish} for {minutes} minutes."})
    return out


def rehearse() -> None:
    model, tok, talks, test, _, _, _ = practice()
    rng = np.random.default_rng(0)
    cook = recipes(700, rng)

    def letters(texts: list[str]) -> float:
        return sum(map(len, texts)) / sum(len(tok.encode(t)) for t in texts)
    print(f"letters per token: {letters([t['assistant'] for t in talks[:300]]):.1f} on stories, "
          f"{letters([c['assistant'] for c in cook[:300]]):.1f} on recipes. The tokenizer was not made for them.")
    new, new_held = as_rows(tok, cook[:600], model.size.context, rng), as_rows(tok, cook[600:], model.size.context, rng)
    stories = [t for t in talks if t["kind"] in ("words", "name", "continue", "short")][:200]
    old_held = as_rows(tok, stories, model.size.context, rng)
    table, twin = compare(model, new, new_held, old_held, 150, 2e-3, ranks=(8,), batches=1)
    for row in table:
        print("  " + "  ".join(f"{k} {v}" for k, v in row.items()))
    assert table[2]["new subject"] < table[0]["new subject"] and table[2]["weights moved"] < table[1]["weights moved"] / 10
    ask = "How do I make plums pie?"
    said = answer(twin, tok, [ask], 60, temperature=0)[0]
    same = answer(merge(twin), tok, [ask], 60, temperature=0)[0] == said
    print(f"  you> {ask}\n  it>  {said}\n  with the adapter folded into the weights, the reply is the same: {same}")
    small = squeeze(model.state_dict())
    twin = copy.deepcopy(model)
    twin.load_state_dict(unsqueeze(small))
    print(f"in 8 bits: {nbytes(model.state_dict()) // 1024} KB become {nbytes(small) // 1024} KB, and the loss on stories goes from "
          f"{loss_on(model, *old_held, 1):.3f} to {loss_on(twin, *old_held, 1):.3f}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "tune", "compare", "squeeze", "talk"])
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--pairs", type=Path, default=None, help="conversations about the new subject, one JSON object per line")
    p.add_argument("--rank", type=int, default=8)
    p.add_argument("--steps", type=int, default=600)
    p.add_argument("--rate", type=float, default=3e-4)
    p.add_argument("--full", action="store_true")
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
        add_adapters(model, a.rank).load_state_dict(torch.load(a.folder / "adapter.pt", map_location=DEVICE, weights_only=True),
                                                    strict=False)
        from safety import Guard, open_probe
        return talk(model, tok, Guard(model, tok, open_probe(a.folder / "probe.pt")))
    pairs = [json.loads(line) for line in open(a.pairs or a.folder / "pairs.jsonl")]
    cut = len(pairs) * 9 // 10
    new, new_held = as_rows(tok, pairs[:cut], model.size.context, rng), as_rows(tok, pairs[cut:], model.size.context, rng)
    if a.command == "compare":
        old = [json.loads(line) for line in open(a.folder / "chat.jsonl")][-2000:]
        table, _ = compare(model, new, new_held, as_rows(tok, old, model.size.context, rng), a.steps, a.rate, (2, 8, 32),
                           batches=min(10, len(new_held[0]) // 32))
        for row in table:
            print(json.dumps(row))
    elif a.full:
        tune(model, *new, a.steps, a.rate, a.folder / "chat-tuned.pt")
    else:
        add_adapters(model, a.rank)
        tune(model, *new, a.steps, a.rate * 5)
        torch.save(adapter_of(model), a.folder / "adapter.pt")
        print(f"adapter.pt: {nbytes(adapter_of(model)) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
