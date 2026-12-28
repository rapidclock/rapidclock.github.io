"""Save alongside packed_pretrain.py. Run with --trace to inspect a single pilot."""
import argparse
from time import perf_counter

import torch
from torch.nn.utils import clip_grad_norm_

from packed_pretrain import (choose_device, count, data, device_arg, evaluate,
                             fresh, gradients, pack, weather_loss)


def stream(device):
    train, valid = data(None, device=device)
    rng = torch.Generator().manual_seed(42)
    pairs = torch.randint(len(train), (128, 2), generator=rng).tolist()
    packs = [pack([train[i], train[j]], device) for i, j in pairs]
    return packs, valid


def schedule(progress, warmup):
    if progress < warmup:
        return progress / warmup
    return max(0.1, 1 - 3.6 * max(0, progress - 0.75))


@torch.no_grad()
def probe(model, report):
    x, weights, v = model.attention(*report[:3])
    row = weights[len("east reports ")]
    entropy = -(row * row.clamp_min(1e-30).log()).sum()
    residual = x + model.out(weights @ v)
    return entropy.item(), residual.square().mean().sqrt().item()


def pilot(device, seed, batch, peak, warmup, trace=False):
    torch.manual_seed(seed)
    model, opt = fresh(device)
    packs, valid = stream(device)
    sizes = list(map(count, packs))
    total = sum(sizes)
    seen = 0
    norms, moves = [], []
    weight = model.read[-1].weight
    if device != "cpu":
        getattr(torch, device).synchronize()
    start = perf_counter()
    for i in range(0, len(packs), batch):
        targets = sum(sizes[i:i + batch])
        seen += targets
        rate = peak * schedule(seen / total, warmup)
        opt.param_groups[0]["lr"] = rate
        gradients(model, packs[i:i + batch], targets)
        norm = clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        before = weight.detach().clone()
        opt.step()
        move = (weight.detach() - before).norm() / before.norm()
        norms.append(norm)
        moves.append(move)
        if trace and (i == 0 or (i + batch) % 16 == 0):
            entropy, rms = probe(model, valid[0])
            print(f"{seen:5}  {rate:.5f}  {norm:.3f}  {move:.4f}  {entropy:.3f}  {rms:.2f}  {evaluate(model, valid):.3f}")
    if device != "cpu":
        getattr(torch, device).synchronize()
    elapsed = perf_counter() - start
    clipped = (torch.stack(norms) > 1).float().mean()
    largest = torch.stack(moves).max()
    if trace:
        print("seed packs peak targets steps clipped max_move validation weather time")
    print(f"{seed}  {batch}  {peak:.3f}  {seen}  {len(norms):3}  {clipped:.2f}  "
          f"{largest:.3f}  {evaluate(model, valid):.3f}  {weather_loss(model, valid):.3f}"
          f"  {elapsed:.3f}s")


def main():
    parser = argparse.ArgumentParser()
    device_arg(parser)
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--seed", type=int, help="Single pilot seed")
    parser.add_argument("--batch", type=int, choices=[1, 2, 4, 8], help="Packs per update for a single pilot")
    parser.add_argument("--peak", type=float, help="Peak rate for a single pilot")
    parser.add_argument("--warmup", type=float, default=0.125)
    args = parser.parse_args()
    if not 0 <= args.warmup <= 0.75 or (args.peak is not None and args.peak <= 0):
        parser.error("Use a positive peak and a warmup fraction between 0 and 0.75")
    torch.set_num_threads(1)
    device = choose_device(args.device)
    print("Device:", device)
    if args.trace or any(x is not None for x in (args.seed, args.peak, args.batch)):
        print("targets rate norm move entropy rms validation")
        pilot(device, args.seed or 0, args.batch or 1, args.peak or 0.006, args.warmup, True)
    else:
        print("seed packs peak targets steps clipped max_move validation weather time")
        for seed in range(3):
            for batch in (1, 4):
                for peak in (0.003, 0.006, 0.012):
                    pilot(device, seed, batch, peak, args.warmup)


if __name__ == "__main__":
    main()
