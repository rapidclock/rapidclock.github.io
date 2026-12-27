"""Run via python -m torch.distributed.run --standalone --nproc-per-node=2 replica_check.py"""
import argparse
import os
from copy import deepcopy

import torch
import torch.distributed as dist
from torch.nn.parallel import DistributedDataParallel

from packed_pretrain import Decoder, count, gradients, loss_sum, pack


def check(device, device_ids):
    if dist.get_world_size() != 2:
        raise ValueError("Launch exactly two processes")
    torch.manual_seed(0)
    model = DistributedDataParallel(Decoder().to(device), device_ids=device_ids)
    reference = deepcopy(model.module)
    packs = [pack([text], device) for text in ("A", "café")]
    local = packs[dist.get_rank()]
    total = torch.tensor(count(local), device=device)
    dist.all_reduce(total, op=dist.ReduceOp.SUM)
    assert total.item() == 8
    gradients(reference, packs)
    for policy in ("local mean", "global mean"):
        model.zero_grad(set_to_none=True)
        scale = 1 / count(local) if policy == "local mean" else dist.get_world_size() / total.item()
        (loss_sum(model, local) * scale).backward()
        errors = [(p.grad - q.grad).abs().max()
                  for p, q in zip(model.parameters(), reference.parameters())]
        error = torch.stack(errors).max().item()
        if dist.get_rank() == 0:
            print(policy, "max absolute gradient error", error)
        if policy == "local mean":
            assert error > 0.001
        else:
            assert error < 1e-5
    # SGD exposes the size as well as the direction of the update.
    for net in (model, reference):
        torch.optim.SGD(net.parameters(), lr=0.1).step()
    torch.testing.assert_close(model.module.state_dict(), reference.state_dict(), atol=1e-5, rtol=1e-5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", choices=["cpu", "cuda"], default="cpu")
    args = parser.parse_args()
    torch.set_num_threads(1)
    ids = None
    if args.device == "cuda":
        rank = int(os.environ["LOCAL_RANK"])
        torch.cuda.set_device(rank)
        ids = [rank]
    dist.init_process_group("nccl" if ids else "gloo")
    try:
        check(args.device, ids)
    finally:
        dist.destroy_process_group()
