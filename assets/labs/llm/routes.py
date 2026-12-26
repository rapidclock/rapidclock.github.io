import sys
from contextlib import ExitStack

import torch

from agreement import batch, load
from heads import splice


@torch.no_grad()
def route(net, tok, x: torch.Tensor, positions: list[int]) -> tuple[float, float]:
    source = net.bert.encoder.layer[0]
    receiver = net.bert.encoder.layer[1].attention.output.dense
    ids = [tok.vocab["is"], tok.vocab["are"]]
    seen = []

    def observe(module, inputs):
        seen.append(inputs[0].clone())

    def measure():
        z = net(x).logits[:, 3, ids]
        return z[:, 0] - z[:, 1]

    base = measure()

    def swap(module, inputs, out):
        h = out[0].clone()
        donor = h.view(-1, 2, *h.shape[1:]).flip(1).reshape_as(h)
        h[:, positions] = donor[:, positions]
        return (h,) + out[1:]

    with ExitStack() as stack:
        stack.callback(source.register_forward_hook(swap).remove)
        stack.callback(receiver.register_forward_pre_hook(observe).remove)
        direct = measure()

    def inject(module, inputs):
        return (splice(inputs[0], seen[0], [0]),)

    handle = receiver.register_forward_pre_hook(inject)
    try:
        isolated = measure()
    finally:
        handle.remove()
    torch.testing.assert_close(base, measure())
    sign = torch.tensor([-1., 1.]).repeat(len(x) // 2)
    return tuple(round(float(((s - base) * sign).mean()), 4) for s in (direct, isolated))


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        tok, net = load()
        x = batch(tok, "the {} [MASK] here .")[24:]
        for pos in ([], [2], [3], [2, 3], list(range(7))):
            print(pos, route(net, tok, x, pos))
    else:
        h = torch.arange(4 * 7 * 128).reshape(4, 7, 128)
        paired = h.view(2, 2, 7, 128).flip(1).reshape_as(h)
        assert torch.equal(paired, h[[1, 0, 3, 2]])
        print("Pairing passed. Use --local for path experiments.")
