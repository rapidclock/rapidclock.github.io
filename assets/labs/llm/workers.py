import os
import sys

import torch
import torch.distributed as dist
from torch import nn
from torch.nn import functional as F
from torch.nn.parallel import DistributedDataParallel as DDP

from token_budget import example, gradient


def step(model, ids, device, mixed, wrong):
    x, q = (v.to(device) for v in example())
    count = torch.tensor(len(ids), device=device)
    if dist.is_initialized():
        dist.all_reduce(count)
    if not count.item():
        return None
    size = dist.get_world_size() if dist.is_initialized() else 1
    model.zero_grad(set_to_none=True)
    with torch.autocast(device.type, dtype=torch.bfloat16, enabled=mixed):
        logits = model(x[ids])
    loss = F.kl_div(logits.float().log_softmax(1), q[ids], reduction="sum")
    factor = 1 / max(1, len(ids)) if wrong else size / count.item()
    (loss * factor).backward()
    return next(model.parameters()).grad.T.detach().cpu()


def run():
    gpu = "--cuda" in sys.argv
    mixed = "--bf16" in sys.argv
    rank = int(os.environ.get("LOCAL_RANK", 0))
    device = torch.device("cuda", rank) if gpu else torch.device("cpu")
    if gpu:
        torch.cuda.set_device(device)
        if mixed and not torch.cuda.is_bf16_supported():
            raise RuntimeError("This device needs the full precision run")
        torch.cuda.reset_peak_memory_stats()
    size = int(os.environ.get("WORLD_SIZE", 1))
    if size not in (1, 2):
        raise ValueError("Use one process or two local workers")
    if size == 2:
        dist.init_process_group("nccl" if gpu else "gloo")
    try:
        layer = nn.Linear(2, 2, bias=False, device=device)
        nn.init.zeros_(layer.weight)
        model = DDP(layer, device_ids=[rank] if gpu else None) if size == 2 else layer
        rows = list(range(5))
        reference = gradient([rows], "tokens")
        for split in (1, 0):
            ids = (rows[:split], rows[split:])[rank] if size == 2 else rows
            for wrong in (False, True):
                got = step(model, ids, device, mixed, wrong)
                error = float((got - reference).abs().max())
                if rank == 0:
                    print(split, "local" if wrong else "global", error, flush=True)
                if wrong and size == 2:
                    assert error > 0.01
                else:
                    assert error < (0.005 if mixed else 1e-6)
        assert step(model, [], device, mixed, False) is None
        if gpu:
            torch.cuda.synchronize()
            print(rank, "peak allocated bytes", torch.cuda.max_memory_allocated())
    finally:
        if dist.is_initialized():
            dist.destroy_process_group()


if __name__ == "__main__":
    torch.set_num_threads(1)
    run()
