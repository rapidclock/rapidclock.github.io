"""Stage 10 of the capstone: mixture of experts. Split the MLP of every block into experts, put a router in front,
and measure what that buys at the size of a laptop.

    python experts.py                 rehearsal: three checks, then a dense model against three with experts (a minute)
    python experts.py rehearse --seed 1   change the starting weights while holding the windows fixed
    python experts.py train           pre-train a model with experts on train.bin, as Stage 4 did. The same command
                                      continues after a stop. --count 8 --chosen 2 --hidden 340 --balance loss|bias|none
    python experts.py traffic         the share of tokens each expert gets, block by block, and the tokens it gets most
    python experts.py speed           tokens a second of a dense model and of models with experts, on this machine
"""
import argparse
import json
import math
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from model import DEVICE, Attention, RMSNorm, Size, TinyLLM
from tokenizer import Tokenizer, numbers
from train import fit, held_out, rehearsal_data, windows


@dataclass
class Plan:
    count: int = 8            # experts in every block
    chosen: int = 2           # experts that each token is sent to
    hidden: int = 340         # the middle of one expert. The dense model has 680, so two experts do the work of its MLP
    shared: int = 0           # the middle of an expert that every token passes through, or 0 for none
    balance: str = "loss"     # "loss": a fine for uneven traffic. "bias": a thumb on the scale. "none": nothing
    nudge: float = 1e-3       # for "bias": how far a bias moves after each batch
    seats: float = 1.25       # in training, each expert takes this many times its fair share of tokens. 0: a loop, no limit


class Expert(nn.Module):
    """One small MLP: the SwiGLU of Stage 3, with a middle of its own size. The shared expert is one of these."""
    def __init__(self, dim: int, hidden: int):
        super().__init__()
        self.up, self.down = nn.Linear(dim, 2 * hidden, bias=False), nn.Linear(hidden, dim, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        gate, value = self.up(x).chunk(2, -1)
        return self.down(F.silu(gate) * value)


class AddToLoss(torch.autograd.Function):
    """Hand x on unchanged. On the way back, also give `fine` a gradient of 1, as if it had been added to the loss.

    This is how the fine reaches the router without a change to the training loop of Stage 4.
    """
    @staticmethod
    def forward(ctx, x: torch.Tensor, fine: torch.Tensor) -> torch.Tensor:
        ctx.save_for_backward(fine)
        return x

    @staticmethod
    def backward(ctx, grad: torch.Tensor):
        (fine,) = ctx.saved_tensors
        return grad, torch.ones_like(fine)


class ExpertBlock(nn.Module):
    """The block of Stage 3, with its MLP split into experts and a router in front of them. Attention is unchanged."""
    def __init__(self, s: Size, plan: Plan):
        super().__init__()
        self.plan = plan
        self.norm1, self.norm2, self.attention = RMSNorm(s.dim), RMSNorm(s.dim), Attention(s)
        self.router = nn.Linear(s.dim, plan.count, bias=False)
        self.up = nn.Parameter(torch.empty(plan.count, s.dim, 2 * plan.hidden))    # the experts' matrices, one above
        self.down = nn.Parameter(torch.empty(plan.count, plan.hidden, s.dim))      # the other, so that all can run at once
        self.shared = Expert(s.dim, plan.shared) if plan.shared else None
        self.register_buffer("bias", torch.zeros(plan.count))                      # moved by counting, not by gradients
        self.register_buffer("traffic", torch.zeros(plan.count), persistent=False)  # tokens received, until read
        self.last, self.dropped = None, 0.0                       # the experts chosen in the last call, the share dropped

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor, cache: dict | None = None) -> torch.Tensor:
        x = x + self.attention(self.norm1(x), cos, sin, cache)
        return x + self.mix(self.norm2(x))

    def expert(self, i: int, x: torch.Tensor) -> torch.Tensor:
        gate, value = (x @ self.up[i]).chunk(2, -1)
        return (F.silu(gate) * value) @ self.down[i]

    def loop(self, flat: torch.Tensor, chosen: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
        """The plain way: for each expert, find its tokens and run it on them. Correct, and slow on a graphics card."""
        out = torch.zeros_like(flat)
        for i in range(self.plan.count):
            token, slot = torch.where(chosen == i)                 # the tokens that chose this expert
            if len(token):                                         # an expert that nobody chose is not run at all
                out.index_add_(0, token, (weights[token, slot, None] * self.expert(i, flat[token])).to(out.dtype))
        return out

    def seated(self, flat: torch.Tensor, chosen: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
        """The way large systems do it: every expert has a fixed number of seats, all experts run in one multiplication,
        and a token that finds its expert full is dropped. The residual stream carries it past this MLP unchanged."""
        n, k, count = len(flat), self.plan.chosen, self.plan.count
        room = math.ceil(self.plan.seats * n * k / count) if self.training else n     # when testing, nobody is dropped
        expert = chosen.flatten()                                  # the n·k requests, in token order
        token = torch.arange(n, device=flat.device).repeat_interleave(k)
        seat = (F.one_hot(expert, count).cumsum(0) - 1).gather(1, expert[:, None]).squeeze(1)    # place in its queue
        kept = seat < room
        seat = torch.where(kept, seat, room)                       # the dropped share one extra seat, which is ignored
        queue = flat.new_zeros(count, room + 1, flat.shape[1])
        queue[expert, seat] = flat[token]
        gate, value = torch.bmm(queue, self.up.to(flat.dtype)).chunk(2, -1)
        done = torch.bmm(F.silu(gate) * value, self.down.to(flat.dtype))
        self.dropped = 1 - kept.float().mean()
        return flat.new_zeros(flat.shape).index_add_(0, token, done[expert, seat] * (weights.flatten() * kept)[:, None].to(flat.dtype))

    def mix(self, x: torch.Tensor) -> torch.Tensor:
        flat = x.flatten(0, 1)                                     # the router decides for each token on its own
        scores = self.router(flat).float()                         # one score for each expert
        chosen = (scores + self.bias).topk(self.plan.chosen, -1).indices    # the bias changes the choice, nothing else
        weights = F.softmax(scores.gather(-1, chosen), -1)         # the mixing weights, from the scores of the chosen
        out = (self.seated if self.plan.seats else self.loop)(flat, chosen, weights)
        if self.shared is not None:
            out = out + self.shared(flat)
        counts = F.one_hot(chosen, self.plan.count).sum((0, 1)).float()
        self.traffic += counts
        self.last = chosen
        if self.training and torch.is_grad_enabled():
            if self.plan.balance == "bias":                        # after each batch, the busy are made less attractive
                self.bias += self.plan.nudge * torch.sign(counts.mean() - counts)
            elif self.plan.balance == "loss":
                share = counts / counts.sum()                      # what each expert got. A count: it has no slope
                liking = F.softmax(scores, -1).mean(0)             # how much the router wanted each one. This has one
                out = AddToLoss.apply(out, 0.01 * self.plan.count * (share * liking).sum())
        return out.view_as(x)


class TinyMoE(TinyLLM):
    """The model of Stage 3 with expert blocks. Everything else is inherited, the cache and `generate` included."""
    def __init__(self, s: Size, plan: Plan):
        super().__init__(s)
        self.plan = plan
        self.blocks = nn.ModuleList(ExpertBlock(s, plan) for _ in range(s.depth))
        for name, p in self.blocks.named_parameters():             # the same start as the blocks of Stage 3
            if p.ndim > 1:
                last = name.endswith(("out.weight", "down.weight", ".down"))
                nn.init.normal_(p, std=0.02 / math.sqrt(2 * s.depth) if last else 0.02)


def weights(model: TinyLLM) -> dict[str, int]:
    """Two sizes: the weights that must be in memory, and the weights that one token is multiplied through."""
    stored = sum(p.numel() for p in model.parameters())
    if not isinstance(model, TinyMoE):
        return {"stored": stored, "used": stored}
    block = model.blocks[0]
    one = (block.up.numel() + block.down.numel()) // model.plan.count
    return {"stored": stored, "used": stored - len(model.blocks) * (model.plan.count - model.plan.chosen) * one}


def open_model(point: Path) -> TinyLLM:
    """A save point of Stage 4 or of this stage. weights_only, as always: the file cannot run code."""
    kept = torch.load(point, map_location=DEVICE, weights_only=True)
    size = Size(**kept["size"])
    model = TinyMoE(size, Plan(**kept["plan"])) if "plan" in kept else TinyLLM(size)
    model.to(DEVICE).load_state_dict(kept["model"])
    return model.eval()


def read_traffic(model: TinyMoE) -> list[list[float]]:
    """Each expert's share of the traffic since the last reading, block by block, in percent. Then start counting again."""
    out = [(100 * b.traffic / b.traffic.sum().clamp(min=1)).tolist() for b in model.blocks]
    for b in model.blocks:
        b.traffic.zero_()
    return out


@torch.no_grad()
def favourites(model: TinyMoE, tok: Tokenizer, data: np.ndarray, block: int, batches: int = 20, least: int = 200) -> list:
    """For each expert of one block, the tokens that pick it first most reliably: of all the times a token occurs,
    the share in which this expert was its first choice. Only tokens that occur at least `least` times."""
    model.eval()
    seen = np.zeros(tok.size)
    first = np.zeros((model.plan.count, tok.size))
    for i in range(batches):
        x = windows(data, 32, model.size.context, (77, i))[0]
        model(x)
        ids, top = x.flatten().cpu().numpy(), model.blocks[block].last[:, 0].cpu().numpy()
        np.add.at(seen, ids, 1)
        np.add.at(first, (top, ids), 1)
    read_traffic(model)
    share = first / np.maximum(seen, 1)
    share[:, seen < least] = 0
    return [[(tok.decode([int(t)]), round(100 * share[e, t])) for t in np.argsort(-share[e])[:6] if share[e, t] >= 0.005]
            for e in range(len(share))]


def sync() -> None:
    """Wait for the graphics card. Its work is queued, so a clock read without this times the queueing."""
    if DEVICE == "cuda":
        torch.cuda.synchronize()
    elif DEVICE == "mps":
        torch.mps.synchronize()


def speed(model: TinyLLM, batch: int = 32, steps: int = 6, half: bool = False) -> float:
    """Tokens a second of real training steps on random tokens: forward, backward, update."""
    opt, took, s = torch.optim.AdamW(model.parameters(), 1e-3), [], model.size
    for _ in range(steps + 2):
        x = torch.randint(0, s.vocab, (batch, s.context + 1), device=DEVICE)
        sync()
        start = time.perf_counter()
        with torch.autocast(DEVICE, torch.bfloat16, enabled=half):
            loss = F.cross_entropy(model(x[:, :-1]).float().flatten(0, 1), x[:, 1:].flatten())
        loss.backward()
        opt.step()
        opt.zero_grad(set_to_none=True)
        sync()
        took.append(time.perf_counter() - start)
    return batch * s.context / sorted(took[2:])[len(took[2:]) // 2]       # two warm-up steps are left out


def table(rows: list[list[float]]) -> str:
    return "\n".join(f"    block {i}: " + " ".join(f"{v:3.0f}" for v in row) for i, row in enumerate(rows))


def rehearse(seed: int = 0) -> None:
    torch.manual_seed(0)
    s = Size(vocab=300, dim=64, depth=2, heads=4, kv_heads=2, context=32)
    hidden = 8 * round(s.dim * 8 / 3 / 8)
    dense, one = TinyLLM(s).eval(), TinyMoE(s, Plan(count=1, chosen=1, hidden=hidden, balance="none")).eval()
    state = dense.state_dict()
    for i in range(s.depth):                                       # each block's MLP becomes its only expert
        state[f"blocks.{i}.up"] = state.pop(f"blocks.{i}.up.weight").T[None]      # a Linear keeps its matrix the
        state[f"blocks.{i}.down"] = state.pop(f"blocks.{i}.down.weight").T[None]  # other way round
    one.load_state_dict(state, strict=False)                       # the router stays random: with one expert it cannot matter
    x = torch.randint(0, s.vocab, (2, 32))
    gap = (one(x) - dense(x)).abs().max().item()
    print(f"1. one expert that is always chosen, with the MLP of a Stage 3 block: the scores differ by {gap:.1e}")
    assert gap < 1e-5

    m = Size()
    print("2. the size m of Stage 3, with its MLP of 680 cut into experts in three ways:")
    for count, chosen, middle in ((8, 2, 340), (16, 4, 170), (32, 8, 85)):
        w = weights(TinyMoE(m, Plan(count, chosen, middle)))
        print(f"   {count:2} experts of {middle:3}, {chosen} chosen: stores {w['stored']:,}, uses {w['used']:,} per token, "
              f"{math.comb(count, chosen):,} different pairs" + ("" if chosen == 2 else " or sets"))
    print(f"   the dense model: stores and uses {weights(TinyLLM(m))['stored']:,}")

    moe = TinyMoE(s, Plan(count=4, chosen=2, hidden=hidden // 2, balance="none"))
    block = moe.blocks[0]
    with torch.no_grad():
        block.bias[3] = -1e9                                       # no token can choose expert 3 of the first block
    F.cross_entropy(moe(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten()).backward()
    unused, beside = block.up.grad[3].abs().max().item(), block.up.grad[2].abs().max().item()
    row = block.router.weight.grad[3].abs().max().item()
    print(f"3. expert 3 of the first block was chosen by no token. Its largest gradient: {unused}. Its row of the router: "
          f"{row}. Expert 2, beside it: {beside:.1e}")
    assert unused == 0 and row == 0
    moe.eval()
    with torch.no_grad():
        by_seats = moe(x)
        block.plan.seats = 0
        by_loop = moe(x)
        block.plan.seats = 1.25
    print(f"4. the experts run one after another, and all at once in seats: the scores differ by "
          f"{(by_seats - by_loop).abs().max().item():.1e}")
    assert torch.allclose(by_seats, by_loop, atol=1e-5)

    tok, training, validation = rehearsal_data()
    data, val = numbers(tok, training), numbers(tok, validation)
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=48)
    ways = {"dense": None, "8 experts, fine": Plan(8, 2, 84, balance="loss"),
            "8 experts, bias": Plan(8, 2, 84, balance="bias", nudge=1e-2), "8 experts, no balance": Plan(8, 2, 84, balance="none")}
    print(f"5. made-up stories, seed {seed}, 300 steps each. Traffic: each expert's share in percent, block by block (a fair share is 12.5)")
    ends = {}
    for name, plan in ways.items():
        torch.manual_seed(seed)
        model = (TinyLLM(size) if plan is None else TinyMoE(size, plan)).to(DEVICE)
        fit(model, lambda step: windows(data, 32, size.context, (0, step)), 300, 1e-2, every=300, warm=30)
        w = weights(model)
        ends[name] = held_out(model, val, size.context, 4, 32)
        print(f"   {name:22} stores {w['stored']:,}, uses {w['used']:,}: held-out loss {ends[name]:.3f}")
        if plan:
            read_traffic(model)
            held_out(model, val, size.context, 4, 32)
            print(table(read_traffic(model)))
    assert max(ends.values()) < 0.7


def main() -> None:
    # Keep omitted options out of the namespace until we know which command is running.
    p = argparse.ArgumentParser(argument_default=argparse.SUPPRESS)
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "train", "traffic", "speed"])
    p.add_argument("--seed", type=int, default=0, help="the only option for the fixed rehearsal comparison")
    p.add_argument("--folder", type=Path)
    p.add_argument("--name", help="the save point is NAME.pt in the folder, its log NAME.json")
    p.add_argument("--count", type=int)
    p.add_argument("--chosen", type=int)
    p.add_argument("--hidden", type=int)
    p.add_argument("--shared", type=int)
    p.add_argument("--balance", choices=["loss", "bias", "none"])
    p.add_argument("--nudge", type=float)
    p.add_argument("--steps", type=int)
    p.add_argument("--batch", type=int)
    p.add_argument("--rate", type=float)
    p.add_argument("--block", type=int)
    p.add_argument("--half", action="store_true")
    a = p.parse_args()
    if a.command == "rehearse":
        if vars(a).keys() - {"command", "seed"}:
            p.error("The four-model rehearsal only takes --seed. Use train to configure a larger run.")
        return rehearse(a.seed)
    defaults = dict(folder=Path("stories"), name="experts", count=8, chosen=2, hidden=340, shared=0,
                    balance="loss", nudge=1e-3, steps=4000, batch=32, rate=1e-3, block=3, half=False)
    a = argparse.Namespace(**(defaults | vars(a)))
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    size = Size(vocab=tok.size)
    if a.command == "speed":
        print(f"on {DEVICE}, batch {a.batch}, {'16' if a.half else '32'}-bit, tokens a second:")
        for name, plan in (("dense", None), ("8 experts of 340, one after another", Plan(8, 2, 340, seats=0)),
                           ("8 experts of 340, in seats", Plan(8, 2, 340)), ("16 experts of 170, in seats", Plan(16, 4, 170)),
                           ("one expert of 2,720", Plan(1, 1, 2720))):
            torch.manual_seed(0)
            model = (TinyLLM(size) if plan is None else TinyMoE(size, plan)).to(DEVICE)
            w = weights(model)
            print(f"  {name:36} stores {w['stored']:>10,}  uses {w['used']:>10,}  {speed(model, a.batch, half=a.half):>9,.0f}", flush=True)
        return
    val = np.memmap(a.folder / "val.bin", np.uint16, "r")
    if a.command == "traffic":
        model = open_model(a.folder / f"{a.name}.pt")
        held_out(model, val, size.context, 20)
        print("each expert's share of the traffic on held-out text, in percent (a fair share is "
              f"{100 / model.plan.count:.1f}):\n{table(read_traffic(model))}")
        print(f"block {a.block}: the tokens that choose each expert first most reliably")
        for e, best in enumerate(favourites(model, tok, val, a.block)):
            print(f"  expert {e}: " + ("  ".join(f"{t!r} {v}%" for t, v in best) or "the first choice of no common token"))
        return
    plan = Plan(a.count, a.chosen, a.hidden, a.shared, a.balance, a.nudge)
    torch.manual_seed(a.seed)
    model = TinyMoE(size, plan).to(DEVICE)
    data = np.memmap(a.folder / "train.bin", np.uint16, "r")
    w = weights(model)
    print(f"{len(data):,} training tokens. Stores {w['stored']:,} weights and uses {w['used']:,} for each token, on {DEVICE}")

    def check(m: TinyMoE) -> dict:
        shares = read_traffic(m)                                   # the traffic of the training batches since the last check
        dropped = 100 * float(np.mean([float(b.dropped) for b in m.blocks]))   # in the last training batch
        row = {"held-out": round(held_out(m, val, size.context, half=a.half), 4),
               "busiest": round(max(map(max, shares)), 1), "quietest": round(min(map(min, shares)), 1),
               "dropped": round(dropped, 2)}
        read_traffic(m)                                            # forget the traffic of the held-out text
        return row
    log = fit(model, lambda step: windows(data, a.batch, size.context, (a.seed, step)), a.steps, a.rate,
              a.folder / f"{a.name}.pt", check, half=a.half, extra={"size": asdict(size), "plan": asdict(plan)})
    (a.folder / f"{a.name}.json").write_text(json.dumps(log, indent=1))


if __name__ == "__main__":
    main()
