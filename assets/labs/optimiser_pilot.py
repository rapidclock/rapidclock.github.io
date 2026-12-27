"""Compare hidden-matrix updates, or run a width-transfer experiment with --transfer."""
import argparse
import math
from statistics import mean

import torch
from torch import nn

from packed_pretrain import Decoder, choose_device, device_arg
from station import encode, evaluate, forward, indices, records, render, update

HIDDEN = {"qkv.weight", "out.weight", "ff.1.weight", "ff.3.weight"}
GRID = {"sgd": (0.03, 0.1, 0.3), "adamw": (0.003, 0.01, 0.03),
        "adafactor": (0.01, 0.03, 0.1), "muon": (0.01, 0.03, 0.1)}


def orthogonalise(g):
    # Work with the smaller Gram matrix. Keep the teaching version in float32.
    tall = g.size(0) > g.size(1)
    x = g.T if tall else g
    x = x / x.norm().clamp_min(1e-7)
    for _ in range(5):
        a = x @ x.T
        x = 3.4445 * x + (-4.775 * a + 2.0315 * (a @ a)) @ x
    return x.T if tall else x


class Muon(torch.optim.Optimizer):
    """Matrix-only Muon with Nesterov momentum and the original aspect-ratio scaling."""
    def __init__(self, weights, lr):
        super().__init__(weights, dict(lr=lr))

    @torch.no_grad()
    def step(self):
        for group in self.param_groups:
            for p in group["params"]:
                if p.grad is None:
                    continue
                state = self.state[p]
                if "momentum" not in state:
                    state["momentum"] = torch.zeros_like(p)
                m = state["momentum"]
                m.lerp_(p.grad, 0.05)
                direction = orthogonalise(p.grad.lerp(m, 0.95))
                p.add_(direction, alpha=-group["lr"] * math.sqrt(max(1, p.size(0) / p.size(1))))


def partition(model):
    matrices, rest = [], []
    for name, p in model.named_parameters():
        (matrices if name in HIDDEN else rest).append(p)
    assert len(matrices) == 4
    return matrices, rest


def optimisers(model, method, lr):
    matrices, rest = partition(model)
    if method == "muon":
        opt = Muon(matrices, lr)
    elif method == "adafactor":
        opt = torch.optim.Adafactor(matrices, lr=lr, weight_decay=0)
    elif method == "sgd":
        opt = torch.optim.SGD(matrices, lr=lr, momentum=0.9)
    else:
        opt = torch.optim.AdamW(matrices, lr=lr, weight_decay=0)
    return [opt, torch.optim.AdamW(rest, lr=0.006, weight_decay=0)]


def transfer(model, width, method, lr):
    # At width 16 the two paths are identical. Use zero biases and readout in both.
    for layer in model.modules():
        if isinstance(layer, nn.Linear):
            nn.init.zeros_(layer.bias)
    nn.init.zeros_(model.read[-1].weight)
    ratio = width / 16 if method == "mup" else 1
    if method == "mup":
        model.divisor = width / math.sqrt(16)
        model.read[-1].register_forward_pre_hook(lambda module, inputs: (inputs[0] / ratio,))
    matrices, rest = partition(model)
    return [torch.optim.AdamW(matrices, lr=lr / ratio, weight_decay=0),
            torch.optim.AdamW(rest, lr=lr, weight_decay=0)]


def trial(method, lr, width, seed, batches, valid):
    torch.manual_seed(seed)
    model = Decoder(width).to(valid.device)
    if method in GRID:
        opts = optimisers(model, method, lr)
    else:
        opts = transfer(model, width, method, lr)
    for step, batch in enumerate(batches, 1):
        update(model, batch, opts)
        if step == 16:
            with torch.no_grad():
                amplitude = forward(model, batches[0]).abs().mean().item()
    state_bytes = sum(t.numel() * t.element_size() for state in opts[0].state.values()
                      for t in state.values() if torch.is_tensor(t))
    return evaluate(model, valid)[0], amplitude, state_bytes


def main():
    parser = argparse.ArgumentParser()
    device_arg(parser)
    parser.add_argument("--transfer", action="store_true")
    args = parser.parse_args()
    torch.set_num_threads(1)
    device = choose_device(args.device)
    train, valid = [encode([render(*r) for r in split], device) for split in records()]
    batches = [train[indices(len(train), step)] for step in range(80)]
    if args.transfer:
        grid = {name: (0.003, 0.01, 0.03) for name in ("standard", "mup")}
    else:
        grid = GRID
    print(device, "method width rate seed0 seed1 seed2 mean |logit|16 state_bytes")
    for width in ([16, 32, 64] if args.transfer else [32]):
        for method, rates in grid.items():
            for lr in rates:
                runs = [trial(method, lr, width, s, batches, valid) for s in range(3)]
                losses, amplitudes, sizes = zip(*runs)
                print(method, width, lr, *(f"{v:.3f}" for v in losses),
                      f"{mean(losses):.3f}", f"{mean(amplitudes):.3f}", sizes[0], flush=True)


if __name__ == "__main__":
    main()
