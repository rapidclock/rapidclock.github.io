"""Times the same work on the CPU and on the GPU of this machine. All times are in milliseconds.

    pip install torch torchvision
    python bench_devices.py             # a few minutes. --quick is shorter, --json is for programs

Close other programs first, and plug in the laptop.
"""
import json
import os
import platform
import statistics
import subprocess
import sys
import time

import torch
import torch.nn as nn
import torch.nn.functional as F

QUICK = "--quick" in sys.argv
GPU = str(torch.accelerator.current_accelerator()) if torch.accelerator.is_available() else None
PLACES = ["cpu"] + ([GPU] if GPU else [])


def say(**row):
    if "--json" in sys.argv:
        print(json.dumps(row), flush=True)
    else:
        print(f"{row.pop('test'):38}", "   ".join(f"{name} {value}" for name, value in row.items()), flush=True)


def wait(place):
    if place != "cpu":
        torch.accelerator.synchronize()


def timed(work, place, seconds=1.0, least=3):
    """Median milliseconds of one call, after a warm-up."""
    for _ in range(2):
        work()
    wait(place)
    times, started = [], time.perf_counter()
    while len(times) < least or (time.perf_counter() - started < seconds and len(times) < 200):
        t = time.perf_counter()
        work()
        wait(place)
        times.append((time.perf_counter() - t) * 1000)
    return round(statistics.median(times), 4)


class Block(nn.Module):
    def __init__(self, d, heads):
        super().__init__()
        self.n1, self.n2, self.heads = nn.LayerNorm(d), nn.LayerNorm(d), heads
        self.qkv, self.out = nn.Linear(d, 3 * d), nn.Linear(d, d)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))

    def forward(self, x):
        b, t, d = x.shape
        q, k, v = self.qkv(self.n1(x)).view(b, t, 3, self.heads, d // self.heads).permute(2, 0, 3, 1, 4)
        x = x + self.out(F.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(b, t, d))
        return x + self.mlp(self.n2(x))


class Gpt(nn.Module):
    def __init__(self, vocab=4096, d=384, layers=6, heads=6, length=256):
        super().__init__()
        self.tok, self.pos = nn.Embedding(vocab, d), nn.Embedding(length, d)
        self.blocks = nn.Sequential(*[Block(d, heads) for _ in range(layers)])
        self.head = nn.Linear(d, vocab)

    def forward(self, ids):
        return self.head(self.blocks(self.tok(ids) + self.pos(torch.arange(ids.shape[1], device=ids.device))))


def mlp(width):
    return nn.Sequential(nn.Linear(64, width), nn.ReLU(), nn.Linear(width, width), nn.ReLU(), nn.Linear(width, 10))


def step_of(model, x, y, place, numbers=None):
    opt = torch.optim.AdamW(model.parameters(), lr=1e-4)

    def step():
        with torch.autocast(place, dtype=numbers, enabled=numbers is not None):
            out = model(x)
            loss = F.cross_entropy(out.flatten(0, -2), y.flatten())
        opt.zero_grad()
        loss.backward()
        opt.step()
        return loss
    return step


def attempt(name, work):
    try:
        say(test=name, result=str(work()))
    except Exception as e:
        say(test=name, error=type(e).__name__, text=str(e).strip()[:400])


def main():
    chip = ""
    if sys.platform == "darwin":
        chip = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True).stdout.strip()
    say(test="machine", platform=platform.platform(), mac=platform.mac_ver()[0], chip=chip, cores=os.cpu_count(),
        threads=torch.get_num_threads(), torch=torch.__version__, gpu=GPU, python=platform.python_version(),
        cpu_capability=torch.backends.cpu.get_cpu_capability())
    if GPU == "mps":
        say(test="mps memory", recommended_gb=round(torch.mps.recommended_max_memory() / 1e9, 1))
    torch.manual_seed(0)

    # 1. One matrix product, from tiny to large.
    for n in [16, 64, 128, 256, 512, 1024, 2048] + ([] if QUICK else [4096]):
        row = {}
        for place in PLACES:
            a, b = torch.randn(n, n, device=place), torch.randn(n, n, device=place)
            row[place] = timed(lambda: a @ b, place, 0.5)
        say(test="matmul", n=n, **row)

    # 2. A training step of a small dense network, from narrow to wide, batch of 64 rows.
    for width in [32, 128, 512, 2048, 4096]:
        row = {}
        for place in PLACES:
            x, y = torch.randn(64, 64, device=place), torch.randint(10, (64,), device=place)
            row[place] = timed(step_of(mlp(width).to(place), x, y, place), place, 0.5)
        say(test="mlp step, batch 64", width=width, **row)

    # 3. The same network, growing the batch.
    for batch in [16, 256, 4096, 32768]:
        row = {}
        for place in PLACES:
            x, y = torch.randn(batch, 64, device=place), torch.randint(10, (batch,), device=place)
            row[place] = timed(step_of(mlp(512).to(place), x, y, place), place, 0.5)
        say(test="mlp step, width 512", batch=batch, **row)

    # 4. An image network and a small GPT, with and without 16-bit numbers.
    from torchvision.models import resnet18
    for place in PLACES:
        for numbers in [None, torch.bfloat16] + ([torch.float16] if place == "mps" else []):
            kind = str(numbers or torch.float32).removeprefix("torch.")
            x, y = torch.randn(32, 3, 224, 224, device=place), torch.randint(1000, (32,), device=place)
            say(test="resnet18 step, 32 pictures of 224", place=place, numbers=kind,
                ms=timed(step_of(resnet18().to(place), x, y, place, numbers), place, 3 if not QUICK else 1, 3))
            ids = torch.randint(4096, (16, 257), device=place)
            say(test="gpt step, 10M weights, 16 x 256 tokens", place=place, numbers=kind,
                ms=timed(step_of(Gpt().to(place), ids[:, :-1], ids[:, 1:], place, numbers), place, 3 if not QUICK else 1, 3))

    # 5. torch.compile on each device.
    for place in PLACES:
        for name, make, x, y in [
            ("gpt", Gpt, torch.randint(4096, (16, 256)), torch.randint(4096, (16, 256))),
            ("resnet18", resnet18, torch.randn(32, 3, 224, 224), torch.randint(1000, (32,)))]:
            try:
                model = make().to(place)
                model.compile()
                started = time.perf_counter()
                step = step_of(model, x.to(place), y.to(place), place)
                step()
                wait(place)
                first = time.perf_counter() - started
                say(test="compiled step", model=name, place=place, first_seconds=round(first, 1), ms=timed(step, place, 3 if not QUICK else 1, 3))
            except Exception as e:
                say(test="compiled step", model=name, place=place, error=type(e).__name__, text=str(e).strip()[-400:])

    # 6. CPU threads.
    everyone = torch.get_num_threads()
    for threads in sorted({1, 2, 4, 8, everyone}):
        if threads > (os.cpu_count() or 1):
            continue
        torch.set_num_threads(threads)
        a, b = torch.randn(2048, 2048), torch.randn(2048, 2048)
        x, y = torch.randn(8, 3, 224, 224), torch.randint(1000, (8,))
        say(test="cpu threads", threads=threads, matmul_2048=timed(lambda: a @ b, "cpu", 0.5),
            resnet18_step_8=timed(step_of(resnet18(), x, y, "cpu"), "cpu", 2, 3))
    torch.set_num_threads(everyone)

    if GPU:
        # 7. The price of asking, of moving, and of a tiny job.
        x = torch.randn(512, 512, device=GPU)

        def chain(ask):
            y = x
            for _ in range(100):
                y = (y @ x).tanh()
                if ask:
                    y[0, 0].item()
            return y
        say(test="100 products of 512, never asking / asking each time", never=timed(lambda: chain(False), GPU), each=timed(lambda: chain(True), GPU))
        t = time.perf_counter()
        y = x
        for _ in range(100):
            y = (y @ x).tanh()
        queued = time.perf_counter() - t
        wait(GPU)
        say(test="the same, clock read too early / after synchronize", early_ms=round(queued * 1000, 2), true_ms=round((time.perf_counter() - t) * 1000, 2))
        for megabytes in [1, 100, 1000]:
            big = torch.randn(megabytes * 250_000)
            say(test="copy to the GPU", megabytes=megabytes, ms=timed(lambda: big.to(GPU), GPU, 0.5), back_ms=timed(lambda b=big.to(GPU): b.cpu(), GPU, 0.5))
        one = torch.ones(1, device=GPU)
        say(test="add 1 to one number", cpu=timed(lambda o=torch.ones(1): o + 1, "cpu", 0.2), gpu=timed(lambda: one + 1, GPU, 0.2))

        # 8. What it refuses, word for word.
        attempt("float64 on the GPU", lambda: torch.ones(3, dtype=torch.float64).to(GPU).dtype)
        attempt("numpy default to the GPU", lambda: torch.tensor(__import__("numpy").ones(3)).to(GPU).dtype)
        attempt("cpu input, gpu model", lambda: nn.Linear(4, 2).to(GPU)(torch.ones(1, 4)).shape)
        attempt("cpu + gpu", lambda: (torch.ones(2) + torch.ones(2, device=GPU)).device)
        attempt("cpu index, gpu embedding", lambda: nn.Embedding(4, 2).to(GPU)(torch.tensor([1])).shape)
        attempt("numpy() of a gpu tensor", lambda: torch.ones(2, device=GPU).numpy())
        attempt("pin_memory", lambda: torch.ones(2).pin_memory().is_pinned())
        attempt("autocast default dtype", lambda: torch.get_autocast_dtype(GPU))
        attempt("bf16 matmul dtype", lambda: (torch.ones(2, 2, device=GPU, dtype=torch.bfloat16) @ torch.ones(2, 2, device=GPU, dtype=torch.bfloat16)).dtype)
        attempt("fused AdamW", lambda: torch.optim.AdamW(nn.Linear(2, 2).to(GPU).parameters(), fused=True).step())
        attempt("ctc_loss", lambda: F.ctc_loss(torch.randn(10, 1, 5, device=GPU, requires_grad=True).log_softmax(2), torch.tensor([[1, 2]], device=GPU), torch.tensor([10]), torch.tensor([2])))
        attempt("linalg.eig", lambda: torch.linalg.eig(torch.randn(3, 3, device=GPU)).eigenvalues.device)
        attempt("linalg.lstsq", lambda: torch.linalg.lstsq(torch.randn(3, 3, device=GPU), torch.randn(3, 1, device=GPU)).solution.device)
        attempt("sparse matmul", lambda: (torch.eye(3, device=GPU).to_sparse() @ torch.ones(3, 1, device=GPU)).device)
        attempt("same seed, same numbers as the CPU", lambda: (torch.manual_seed(0), torch.randn(3, device=GPU).cpu().tolist(), torch.manual_seed(0), torch.randn(3).tolist())[1::2])


if __name__ == "__main__":
    main()
