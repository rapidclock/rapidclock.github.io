import statistics
import struct
import sys
import time
from pathlib import Path

import torch

from pupil import PAIRS, batch, features, fit, load
from serve_suffix import FORMAT, unpack


def pack(net, prune: int) -> bytes:
    weight, bias = net.weight.detach(), net.bias.detach()
    w = weight[1] - weight[0]
    b = float(bias[1] - bias[0])
    w[w.abs().argsort()[:prune]] = 0
    scale = float(w.abs().max()) / 127 or 1.
    codes = (w / scale).round().clamp(-127, 127).int()
    return struct.pack(FORMAT, b"END1", scale, b, *codes.tolist())


def measure(gap, words: list[str]) -> tuple[float, float]:
    for _ in range(10):
        for w in words:
            gap(w)
    times = []
    for _ in range(200):
        start = time.perf_counter_ns()
        for w in words:
            gap(w)
        times.append((time.perf_counter_ns() - start) / 1000)
    return statistics.median(times), sorted(times)[189]


def compare(net, words: list[str]) -> None:
    z = net(features(words))
    ref = z[:, 1] - z[:, 0]
    truth = torch.arange(len(words)) % 2
    original = (ref > 0) == truth
    print("float", int(original.sum()), len(words))
    for prune in (0, 39, 70):
        data = pack(net, prune)
        gap = unpack(data)
        approx = torch.tensor([gap(w) for w in words])
        now = (approx > 0) == truth
        print(prune, len(data), int((now & ~original).sum()), int((original & ~now).sum()),
              round(float((ref - approx).abs().max()), 4))
        if prune == 0:
            scale = struct.unpack(FORMAT, data)[1]
            assert (ref - approx).abs().max() <= 1.5 * scale + 1e-5
            print("batch us", measure(gap, words))
            if "--save" in sys.argv:
                assert len(data) == 90
                with Path("endings.bin").open("xb") as file:
                    file.write(data)


if __name__ == "__main__":
    torch.set_num_threads(1)
    words = PAIRS.split()
    x = features(words[:24])
    y = torch.arange(24) % 2
    if "--local" in sys.argv:
        tok, model = load()
        ids = batch(tok, "the {} [MASK] here .")[:24]
        teacher = model(ids).logits[:, 3, [tok.vocab["is"], tok.vocab["are"]]]
    else:
        teacher = torch.eye(2)[y]
        print("Rehearsal with label targets")
    compare(fit(x, y, teacher, "winner", 1), words[24:])
