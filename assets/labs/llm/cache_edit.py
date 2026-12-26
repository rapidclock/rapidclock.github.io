import copy

import torch

from router import fit, score, tickets


@torch.no_grad()
def study() -> None:
    x, y = tickets(10, 18)
    net = fit_model(x, y)
    test, labels = tickets(20, 24)
    cache = [{}, {}]
    net(test[:, :-1], cache=cache)
    assert cache[0]["v"].shape == (32, 1, 4, 16)
    last = test[:, -1:]
    torch.testing.assert_close(net(last, cache=copy.deepcopy(cache))[:, 0], net(test)[:, -1],
                               rtol=1e-4, atol=1e-5)
    changed = copy.deepcopy(net)
    layer = changed.blocks[0].down
    outputs = []
    handle = layer.register_forward_hook(lambda module, args, h: outputs.append(h.clone()))
    try:
        pairs, _ = tickets(18, 20)
        changed(pairs)
    finally:
        handle.remove()
    h = outputs[0][:, 1]
    gap = h[pairs[:, 1] == 1].mean(0) - h[pairs[:, 1] == 0].mean(0)
    assert gap.norm() > 1e-6
    d = gap / gap.norm()
    layer.weight.sub_(d[:, None] * (d @ layer.weight)[None, :])
    full = changed(test)[:, -1]
    fresh = [{}, {}]
    changed(test[:, :-1], cache=fresh)
    torch.testing.assert_close(fresh[0]["k"], cache[0]["k"])
    print("second cache shift", float((fresh[1]["v"] - cache[1]["v"]).abs().max()))
    for name, state in [("fresh", fresh), ("stale", cache)]:
        step = changed(last, cache=state)[:, 0]
        delta = (step - full).abs().max()
        flips = int((step.argmax(1) != full.argmax(1)).sum())
        print(name, round(float(delta), 5), flips, score(step, labels))
        if name == "fresh":
            torch.testing.assert_close(step, full, rtol=1e-4, atol=1e-5)


@torch.enable_grad()
def fit_model(x, y):
    return fit(32, x, torch.where(x[:, 1] == 1, 9, y), 2).requires_grad_(False)


if __name__ == "__main__":
    torch.set_num_threads(1)
    study()
