"""Stage 4 of the capstone: pre-training. The loop, the rate finder, save points, and a look at what the model writes.

    python train.py                   rehearsal: a tiny model on made-up stories, interrupted and continued on purpose
    python train.py find-rate         150 steps with a rising learning rate: where does the loss fall fastest, where does it blow up?
    python train.py train             pre-train on train.bin. Stop it whenever you like; the same command continues.
    python train.py sample "Once"     continue a text
    python train.py loss              the loss on val.bin
"""
import argparse
import json
import math
import time
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import torch
import torch.nn.functional as F

from data import consistent, made_up
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer, numbers


def windows(data: np.ndarray, batch: int, context: int, seed: tuple) -> tuple[torch.Tensor, torch.Tensor]:
    """Random stretches of the token row. The target is the same stretch, one token later."""
    if len(data) <= context:
        raise ValueError(f"Need at least {context + 1} tokens for one input and its targets")
    starts = np.random.default_rng(seed).integers(0, len(data) - context, batch)
    rows = np.stack([data[i:i + context + 1] for i in starts]).astype(np.int64)
    return torch.from_numpy(rows[:, :-1]).to(DEVICE), torch.from_numpy(rows[:, 1:]).to(DEVICE)


def loss_of(model: TinyLLM, batch: tuple, half: bool = False) -> torch.Tensor:
    tokens, targets, *prefix = batch                      # targets of -100 are not graded
    with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):
        scores = model(tokens, *prefix)
    scores = scores[:, -targets.shape[1]:]                # a prefix (a picture) has no targets
    return F.cross_entropy(scores.float().flatten(0, 1), targets.flatten(), ignore_index=-100)


@torch.no_grad()
def held_out(model: TinyLLM, data: np.ndarray, context: int, batches: int = 20, batch: int = 32, half: bool = False) -> float:
    """The loss on text the model never trained on. Always the same windows, so two measurements can be compared."""
    model.eval()
    total = sum(loss_of(model, windows(data, batch, context, (1234, i)), half).item() for i in range(batches))
    model.train()
    return total / batches


def schedule(step: int, steps: int, peak: float, warm: int) -> float:
    """Climb in a straight line for `warm` steps, then follow a cosine down to a tenth of the peak."""
    if step < warm:
        return peak * (step + 1) / warm
    return peak * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * (step - warm) / max(1, steps - warm))))


def optimiser(model: torch.nn.Module, rate: float, decay: float = 0.1) -> torch.optim.Optimizer:
    """AdamW. Matrices are pulled towards zero a little at every step; scales of the norms are not."""
    learn = [p for p in model.parameters() if p.requires_grad]
    groups = [{"params": [p for p in learn if p.ndim > 1], "weight_decay": decay},
              {"params": [p for p in learn if p.ndim < 2], "weight_decay": 0.0}]
    return torch.optim.AdamW(groups, lr=rate, betas=(0.9, 0.95))


def fit(model, batches, steps: int, rate: float, point: Path | None = None, check=None, every: int = 250,
        half: bool = False, pile: int = 1, warm: int | None = None, extra: dict | None = None) -> list[dict]:
    """The training loop that every later stage reuses.

    batches(step) gives one batch. check(model) gives a dictionary to print and log, for example the held-out loss.
    pile > 1 adds up the gradients of several batches before each step: a larger batch without the memory.
    """
    opt, first, log, recent, start = optimiser(model, rate), 0, [], [], time.time()
    warm = min(200, steps // 10) if warm is None else warm
    if point and point.exists():
        kept = torch.load(point, map_location=DEVICE, weights_only=True)
        model.load_state_dict(kept["model"])
        opt.load_state_dict(kept["opt"])
        first, log = kept["step"], kept["log"]
        print(f"  continuing from step {first}")
    model.train()
    for step in range(first, steps):
        for group in opt.param_groups:
            group["lr"] = schedule(step, steps, rate, warm)
        losses = []
        for part in range(pile):
            loss = loss_of(model, batches(step * pile + part), half)
            losses.append(loss.detach())
            (loss / pile).backward()
        mean_loss = torch.stack(losses).mean().item()
        if not math.isfinite(mean_loss):
            raise SystemExit(f"non-finite loss at step {step}: inspect the batches and rate")
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        opt.step()
        opt.zero_grad(set_to_none=True)
        recent.append(mean_loss)
        if (step + 1) % every == 0 or step + 1 == steps:
            row = {"step": step + 1, "train": round(float(np.mean(recent)), 4), "seconds": round(time.time() - start),
                   **(check(model) if check else {})}
            log.append(row)
            recent = []
            print("  " + "  ".join(f"{k} {v}" for k, v in row.items() if k != "sample"), flush=True)
            if point:                                     # written under another name first: a crash never leaves half a file
                torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "step": step + 1, "log": log,
                            **(extra or {})}, point.with_suffix(".part"))
                point.with_suffix(".part").replace(point)
    return log


def load(point: Path) -> TinyLLM:
    """Load a trusted checkpoint with the restricted weights-only loader."""
    kept = torch.load(point, map_location=DEVICE, weights_only=True)
    model = TinyLLM(Size(**kept["size"])).to(DEVICE)
    model.load_state_dict(kept["model"])
    return model.eval()


def write(model: TinyLLM, tok: Tokenizer, text: str, limit: int = 200, **how) -> str:
    """Continue one text until <|end|> or the limit."""
    ids = tok.encode(text) or [tok.special["<|end|>"]]    # an empty prompt starts a new story
    out = [o[0] for o in model.generate([ids], limit, tok.special["<|end|>"], **how)]
    return text + tok.decode([i for i in out if i != tok.special["<|end|>"]])


def find_rate(model: TinyLLM, data: np.ndarray, batch: int, half: bool, steps: int = 150) -> None:
    """Raise the rate from 0.00001 to 0.1 in equal ratios and watch the loss."""
    opt, smooth = optimiser(model, 1e-5), None
    for step in range(steps):
        rate = 1e-5 * (1e-1 / 1e-5) ** (step / (steps - 1))
        for group in opt.param_groups:
            group["lr"] = rate
        loss = loss_of(model, windows(data, batch, model.size.context, (0, step)), half)
        value = loss.item()
        if not math.isfinite(value):
            print("  non-finite loss: stop")
            break
        opt.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        opt.step()
        smooth = value if smooth is None else 0.8 * smooth + 0.2 * value
        if step % 10 == 9:
            print(f"  rate {rate:.5f}  loss {smooth:.3f}", flush=True)
        if smooth > 12:
            print("  the loss has blown up: stop")
            break


def rehearsal_data():
    unique = list(dict.fromkeys(made_up(4000, np.random.default_rng(0))))
    train, valid = unique[:2800], unique[2800:3000]
    assert len(valid) == 200 and not set(train).intersection(valid)
    tok = Tokenizer.train(train, 512)
    return tok, train, valid


def rehearse(steps: int = 400, *, batch: int = 32, pile: int = 1, rate: float = 0.01,
             dim: int = 64, depth: int = 2) -> None:
    tok, train, valid = rehearsal_data()
    data, val = numbers(tok, train), numbers(tok, valid)
    size = Size(vocab=tok.size, dim=dim, depth=depth, heads=4, kv_heads=2, context=48)
    every = min(100, steps // 4)
    print(f"Rehearsal on {DEVICE}: steps={steps} depth={depth} dim={dim} peak={rate:g} "
          f"batch={batch} pile={pile} targets/update={batch * pile * size.context} save_every={every}")

    class PlannedStop(Exception):
        pass

    def run(keep: Path | None, stop_at: int | None = None) -> tuple[TinyLLM, list[dict]]:
        torch.manual_seed(0)
        model = TinyLLM(size).to(DEVICE)

        def batches(part: int):
            # Stop before the first microbatch of the next update.
            if stop_at is not None and part == stop_at * pile:
                raise PlannedStop
            return windows(data, batch, size.context, (0, part))

        def check(m: TinyLLM) -> dict:
            written = [write(m, tok, "", 48, seed=i) for i in range(30)]
            return {"held-out": round(held_out(m, val, size.context, 4, 32), 3), "consistent": f"{consistent(written):.0f}%"}
        log = fit(model, batches, steps, rate, keep, check, every=every, pile=pile,
                  warm=40, extra={"size": asdict(size)})
        return model, log

    print(f"{len(data):,} training tokens, vocabulary {tok.size}, {sum(p.numel() for p in TinyLLM(size).parameters()):,} "
          f"weights. A uniform guess scores {math.log(tok.size):.2f}.")
    model, straight = run(None)
    print(f"the same run again, interrupted at step {steps * 5 // 8}:")
    with TemporaryDirectory() as folder:
        point = Path(folder) / "rehearsal.pt"
        try:
            run(point, stop_at=steps * 5 // 8)
        except PlannedStop:
            print("  interrupted")
        _, continued = run(point)
    same = abs(straight[-1]["held-out"] - continued[-1]["held-out"]) < 0.002
    print(f"the interrupted run ends where the straight one did: {same}")
    print("a story from nothing:", write(model, tok, "", 48, seed=0))
    assert same, "Restart changed the validation loss"
    if (steps, batch, pile, rate, dim, depth) == (400, 32, 1, 0.01, 64, 2):
        assert straight[-1]["held-out"] < 1.0, "Check the reference run"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "find-rate", "train", "sample", "loss"])
    p.add_argument("text", nargs="?", default="")
    p.add_argument("--folder", type=Path, help="data folder for the larger run")
    p.add_argument("--steps", type=int, help="updates (rehearsal 400, train 4000)")
    p.add_argument("--batch", type=int, default=32)
    p.add_argument("--rate", type=float, help="peak rate (rehearsal 0.01, train 0.001)")
    p.add_argument("--pile", type=int, default=1, help="batches whose gradients are added up before one step")
    p.add_argument("--half", action="store_true", help="request BF16 autocast for the larger run on supported hardware")
    p.add_argument("--dim", type=int, help="model width (rehearsal 64, larger model 256)")
    p.add_argument("--depth", type=int, help="blocks (rehearsal 2, larger model 6)")
    p.add_argument("--temperature", type=float, help="sample command only")
    a = p.parse_args()
    small = a.command == "rehearse"
    if a.steps is None:
        a.steps = 400 if small else 4000
    if a.rate is None:
        a.rate = 0.01 if small else 0.001
    if a.dim is None:
        a.dim = 64 if small else 256
    if a.depth is None:
        a.depth = 2 if small else 6
    if min(a.batch, a.pile, a.steps, a.depth) < 1:
        p.error("Use positive batch, pile, step and depth counts")
    if not math.isfinite(a.rate) or a.rate <= 0:
        p.error("Use a positive finite peak rate")
    multiple = 8 if small else 16   # four or eight heads, each with pairs of rotary coordinates
    if a.dim < 1 or a.dim % multiple:
        p.error(f"Use a positive --dim divisible by {multiple}")
    if small:
        if a.half or a.folder is not None or a.temperature is not None or a.text:
            p.error("Rehearsal uses full precision, temporary files and fixed sampling. "
                    "Omit --half, --folder, --temperature and prompt text.")
        if a.steps < 4:
            p.error("Use at least four rehearsal steps for the restart check")
        return rehearse(a.steps, batch=a.batch, pile=a.pile, rate=a.rate, dim=a.dim, depth=a.depth)
    if a.folder is None:
        a.folder = Path("stories")
    if a.temperature is None:
        a.temperature = 0.8
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    point = a.folder / "base.pt"
    if a.command in ("sample", "loss"):
        model = load(point)
        if a.command == "sample":
            print(write(model, tok, a.text, temperature=a.temperature))
        else:
            val = np.memmap(a.folder / "val.bin", np.uint16, "r")
            loss = held_out(model, val, model.size.context, 50, half=a.half)
            print(f"held-out loss {loss:.3f}: on average the model gives the right token a chance of 1 in {math.exp(loss):.1f}")
        return
    torch.manual_seed(0)
    size = Size(vocab=tok.size, dim=a.dim, depth=a.depth)
    model = TinyLLM(size).to(DEVICE)
    data, val = (np.memmap(a.folder / f"{name}.bin", np.uint16, "r") for name in ("train", "val"))
    print(f"{len(data):,} training tokens, {sum(p.numel() for p in model.parameters()):,} weights, on {DEVICE}")
    if a.command == "find-rate":
        return find_rate(model, data, a.batch, a.half)

    def check(m: TinyLLM) -> dict:
        return {"held-out": round(held_out(m, val, size.context, half=a.half), 4), "sample": write(m, tok, "", 120, seed=0)}

    log = fit(model, lambda step: windows(data, a.batch, size.context, (0, step)), a.steps, a.rate, point, check,
              half=a.half, pile=a.pile, extra={"size": asdict(size)})
    (a.folder / "log.json").write_text(json.dumps(log, indent=1))
    print(log[-1]["sample"])


if __name__ == "__main__":
    main()
