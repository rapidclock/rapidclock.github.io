import copy
import sys

import torch
from torch import nn
from torch.nn import functional as F

from story_model import distances, divergence, edit, load, prompts


class Update(nn.Module):
    def __init__(self, layer, direction, locked):
        super().__init__()
        self.base = layer.requires_grad_(False)
        self.register_buffer("d", direction)
        self.locked = locked
        self.a = nn.Linear(layer.in_features, 4, bias=False)
        self.b = nn.Linear(4, layer.out_features, bias=False)
        nn.init.zeros_(self.b.weight)

    def delta(self):
        w = self.b.weight @ self.a.weight
        if self.locked:
            w = w - self.d[:, None] * (self.d @ w)[None, :]
        return w

    def forward(self, h):
        return self.base(h) + F.linear(h, self.delta())


def scores(net, x):
    return net(x, use_cache=False).logits[:, -1]


def adapt(net, direction, x, labels, locked, seed):
    torch.manual_seed(seed)
    out = copy.deepcopy(net)
    block = out.model.layers[2].mlp
    update = Update(block.down_proj, direction, locked)
    block.down_proj = update
    torch.testing.assert_close(scores(net, x), scores(out, x))
    opt = torch.optim.AdamW([update.a.weight, update.b.weight], lr=0.01)
    for _ in range(20):
        loss = F.cross_entropy(scores(out, x), labels)
        opt.zero_grad()
        loss.backward()
        opt.step()
    with torch.no_grad():
        merged = update.base.weight + update.delta()
        leak = float((direction @ merged).norm())
        if locked:
            assert leak < 1e-4
    return out.requires_grad_(False), leak


if __name__ == "__main__":
    torch.set_num_threads(1)
    layer = Update(nn.Linear(3, 2), torch.tensor([1., 0.]), True)
    nn.init.ones_(layer.a.weight)
    nn.init.ones_(layer.b.weight)
    assert torch.equal(layer.delta(), torch.tensor([[0., 0., 0.], [4., 4., 4.]]))
    if "--local" in sys.argv:
        tok, net = load()
        x = prompts(tok)
        changed = edit(net, x[:12], 2)
        removed = net.model.layers[2].mlp.down_proj.weight - changed.model.layers[2].mlp.down_proj.weight
        d = torch.linalg.svd(removed, full_matrices=False).U[:, 0]
        labels = tok.convert_tokens_to_ids(["small", "large"])
        assert len(set(labels)) == 2 and tok.unk_token_id not in labels
        y = torch.tensor(labels * 12)
        control = prompts(tok, ("red", "blue"))[12:]
        ref = scores(net, control)

        def report(model, leak):
            z = scores(model, x[12:])
            values = [leak, distances(z).mean(), F.cross_entropy(z, y[12:]),
                      divergence(ref, scores(model, control)).mean()]
            print([round(float(t), 4) for t in values])

        report(net, (d @ net.model.layers[2].mlp.down_proj.weight).norm())
        report(changed, (d @ changed.model.layers[2].mlp.down_proj.weight).norm())
        for seed in (1, 2, 3):
            for locked in (False, True):
                report(*adapt(changed, d, x[:12], y[:12], locked, seed))
    else:
        print("Projection passed. Use --local beside story/.")
