import copy
import sys
from pathlib import Path
from urllib.request import urlretrieve

import torch
from torch.nn import functional as F

REV = "d7932a858aea8f58a911c79d611d964483c21f47"
URL = "https://huggingface.co/SimpleStories/SimpleStories-1.25M/resolve/"
NOUNS = "cat dog fox bird girl boy king man tree book house ball".split()


def load():
    from transformers import AutoModelForCausalLM, AutoTokenizer

    folder = Path("story")
    if "--fetch" in sys.argv:
        folder.mkdir(exist_ok=True)
        for file in ("config.json", "model.safetensors", "tokenizer.json",
                     "tokenizer_config.json", "special_tokens_map.json"):
            urlretrieve(URL + REV + "/" + file, folder / file)
    tok = AutoTokenizer.from_pretrained(folder, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(folder, local_files_only=True,
                                                use_safetensors=True, attn_implementation="eager")
    assert len(tok) == model.config.vocab_size == 4096
    return tok, model.eval().requires_grad_(False)


def prompts(tok, words=("little", "big")) -> torch.Tensor:
    rows = [tok.encode(f"the {a} {n} was", add_special_tokens=False)
            for n in NOUNS for a in words]
    assert all(len(row) == 4 and tok.unk_token_id not in row for row in rows)
    x = torch.tensor(rows)
    assert torch.equal(x[::2, 2:], x[1::2, 2:])
    return x


def divergence(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    return F.kl_div(b.log_softmax(-1), a.softmax(-1), reduction="none").sum(-1)


def distances(z: torch.Tensor) -> torch.Tensor:
    a, b = z[::2], z[1::2]
    return (divergence(a, b) + divergence(b, a)) / 2


def edit(net, x: torch.Tensor, depth: int):
    candidate = copy.deepcopy(net)
    layer = candidate.model.layers[depth].mlp.down_proj
    saved = []
    hook = layer.register_forward_hook(lambda m, args, out: saved.append(out[:, 1].clone()))
    try:
        candidate(x, use_cache=False)
    finally:
        hook.remove()
    h = saved[0]
    gap = (h[::2] - h[1::2]).mean(0)
    assert gap.norm() > 1e-6
    d = gap / gap.norm()
    layer.weight.sub_(d[:, None] * (d @ layer.weight)[None, :])
    return candidate


if __name__ == "__main__":
    torch.set_num_threads(1)
    assert distances(torch.zeros(4, 5)).abs().max() < 1e-6
    if len(sys.argv) == 1:
        print("Equal distributions passed. Use --fetch once, then --local.")
    else:
        tok, net = load()
        x = prompts(tok)
        other = prompts(tok, ("red", "blue"))[12:]
        for depth in (-1, 0, 1, 2, 3):
            model = net if depth == -1 else edit(net, x[:12], depth)
            z = model(x[:12] if "--select" in sys.argv else x, use_cache=False).logits[:, -1]
            if "--select" in sys.argv:
                print(depth, round(float(distances(z[:12]).mean()), 4))
                continue
            control = model(other, use_cache=False).logits[:, -1]
            if depth == -1:
                reference = control
            print(depth, [round(float(t), 4) for t in
                          (distances(z[:12]).mean(), distances(z[12:]).mean(),
                           divergence(reference, control).mean())],
                  int((control.argmax(1) != reference.argmax(1)).sum()))
