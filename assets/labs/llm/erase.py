import sys

import torch

from agreement import batch, load, report


def axis(h: torch.Tensor) -> torch.Tensor:
    gap = (h[::2] - h[1::2]).mean(0)
    if gap.norm() < 1e-6:
        raise ValueError("No stable direction")
    return gap / gap.norm()


def erase(h: torch.Tensor, centre: torch.Tensor, d: torch.Tensor) -> torch.Tensor:
    return h - ((h - centre) @ d).unsqueeze(-1) * d


def run(model, x: torch.Tensor, edit) -> tuple[torch.Tensor, torch.Tensor]:
    saved = []

    def patch(module, inputs, out):
        hidden = out[0].clone()
        hidden[:, 3] = edit(hidden[:, 3])
        saved.append(hidden[:, 3])
        return (hidden,) + out[1:]

    hook = model.bert.encoder.layer[0].register_forward_hook(patch)
    try:
        z = model(x, output_hidden_states=True)
        return z.logits[:, 3], torch.stack([saved[0], z.hidden_states[-1][:, 3]])
    finally:
        hook.remove()


def audit(tok, model) -> None:
    x = batch(tok, "the {} [MASK] here .")
    _, train = run(model, x[:24], lambda h: h)
    d, later = map(axis, train)
    centre = train[0].mean(0)
    verbs = [tok.vocab["is"], tok.vocab["are"]]
    control = torch.randn(128, generator=torch.Generator().manual_seed(7))
    for tail in ["here", "on the road"]:
        test = batch(tok, "the {} [MASK] " + tail + " .")[24:]
        base, original = run(model, test, lambda h: h)
        for label, line in [("base", d * 0), ("random", control / control.norm()), ("number", d)]:
            z, states = run(model, test, lambda h: erase(h, centre, line))
            if label == "number":
                assert ((states[0] - centre) @ d).abs().max() < 1e-4
            difference = states[:, ::2] - states[:, 1::2]
            gaps = (difference.mean(1) * torch.stack([d, later])).sum(1)
            changed = int((z.argmax(1) != base.argmax(1)).sum())
            print(tail, label, [round(float(g), 3) for g in gaps],
                  report(z[:, verbs]), changed)
        torch.testing.assert_close(run(model, test, lambda h: h)[0], base)


if __name__ == "__main__":
    torch.set_num_threads(1)
    h = torch.tensor([[4., 2.], [2., 2.]])
    assert torch.equal(erase(h, h.mean(0), axis(h)), h.mean(0).expand_as(h))
    if "--local" in sys.argv:
        audit(*load())
    else:
        print("Centred edit passed. Use --local for the transformer.")
