import sys

import torch

from agreement import batch, load


def splice(old: torch.Tensor, donor: torch.Tensor, heads: list[int]) -> torch.Tensor:
    mixed = old.clone()
    for head in heads:
        part = slice(head * 64, (head + 1) * 64)
        mixed[:, 3, part] = donor[:, 3, part]
    return mixed


def probe(model, tok, x: torch.Tensor, depth: int) -> torch.Tensor:
    site = model.bert.encoder.layer[depth].attention.output.dense
    verbs = [tok.vocab[w] for w in ("is", "are")]
    seen = []

    def run(edit) -> torch.Tensor:
        def before(module, inputs):
            h = edit(inputs[0])
            seen.append(h)
            return (h,)

        handle = site.register_forward_pre_hook(before)
        try:
            z = model(x).logits[:, 3, verbs]
            return z[:, 0] - z[:, 1]
        finally:
            handle.remove()

    def track(h):
        return h.detach().requires_grad_()

    gap = run(track)
    h = seen[0]
    slope, = torch.autograd.grad(gap.sum(), h)
    original = h.detach()
    donor = original.view(-1, 2, *h.shape[1:]).flip(1).reshape_as(original)
    base = gap.detach()
    torch.testing.assert_close(run(lambda v: splice(v, original, [0, 1])), base)
    results = []
    for heads in ([0], [1], [0, 1]):
        change = splice(original, donor, heads) - original
        approx = (slope * change).sum((1, 2))
        exact = run(lambda v: splice(v, donor, heads)) - base
        # Make a shift towards the donor's grammatical form positive.
        sign = torch.tensor([-1., 1.]).repeat(len(x) // 2)
        results.append(torch.stack([sign * approx, sign * exact], dim=1))
    torch.testing.assert_close(run(lambda v: v), base)
    return torch.stack(results)


if __name__ == "__main__":
    torch.set_num_threads(1)
    a = torch.zeros(2, 7, 128)
    b = splice(a, a + 1, [1])
    assert b.sum() == 128 and b[:, 3, 64:].min() == 1 and a.sum() == 0
    if "--local" in sys.argv:
        tok, model = load()
        x = batch(tok, "the {} [MASK] here .")
        for depth in (0, 1):
            scores = probe(model, tok, x, depth)
            groups = [scores[:, :24]]
            if "--development" not in sys.argv:
                groups.append(scores[:, 24:])
            for part in groups:
                print(depth, part.mean(1))
                print("interaction", float((part[2] - part[0] - part[1])[:, 1].mean()))
    else:
        print("Head isolation passed. Use --local beside tiny/.")
