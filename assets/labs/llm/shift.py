import copy
import sys

import torch

from story_model import distances, divergence, edit, load, prompts


@torch.no_grad()
def round_weights(model):
    rounded = copy.deepcopy(model)
    for layer in rounded.model.layers:
        w = layer.mlp.down_proj.weight
        unit = w.abs().amax(1, keepdim=True).clamp_min(1e-8) / 7
        w.copy_((w / unit).round().clamp(-7, 7) * unit)
    return rounded


def measure(net, x):
    return net(x, use_cache=False).logits[:, -1]


if __name__ == "__main__":
    torch.set_num_threads(1)
    if "--local" in sys.argv:
        tok, base = load()
        candidate = edit(base, prompts(tok)[:12], 2)
        models = [base, candidate, round_weights(base), round_weights(candidate)]
        for prefix in ("the", "a", "i saw the", "look at the"):
            rows = [tok.encode(f"{prefix} {a} {n} was", add_special_tokens=False)
                    for n in ("bear", "train", "fish", "flower", "boat", "door")
                    for a in ("little", "big")]
            assert len(set(map(len, rows))) == 1
            assert all(tok.unk_token_id not in r for r in rows)
            x = torch.tensor(rows)
            results = [measure(net, x) for net in models]
            print(prefix, [round(float(distances(z).mean()), 4) for z in results])
            print("rounding KL", round(float(divergence(results[1], results[3]).mean()), 4))
    else:
        row = torch.tensor([[0., 0.5, 1.], [0., 0., 0.]])
        unit = row.abs().amax(1, keepdim=True).clamp_min(1e-8) / 7
        recovered = (row / unit).round().clamp(-7, 7) * unit
        assert (recovered - row).abs().max() <= 0.5 / 7 + 1e-6
        print("Rounding check passed. Use --local to audit the decoder.")
