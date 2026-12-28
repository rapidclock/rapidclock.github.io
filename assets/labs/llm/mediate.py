import sys
from contextlib import ExitStack

import torch

from agreement import batch, load
from heads import splice


def contrasts(y00, y01, y10, y11):
    direct = y10 - y00
    via = y01 - y00
    interaction = y11 - y10 - via
    total = y11 - y00
    torch.testing.assert_close(direct + via + interaction, total)
    return torch.stack([total, direct, via, interaction])


@torch.no_grad()
def experiment(net, tok, x, heads):
    site = net.bert.encoder.layer[1].attention.output.dense
    ids = [tok.vocab["is"], tok.vocab["are"]]
    saved = []

    def read(inputs, donor=None):
        def intervene(module, args):
            if donor is None:
                saved.append(args[0].clone())
            else:
                return (splice(args[0], donor, heads),)

        with ExitStack() as stack:
            stack.callback(site.register_forward_pre_hook(intervene).remove)
            z = net(inputs).logits[:, 3, ids]
            return z[:, 1] - z[:, 0]

    a, b = x[::2], x[1::2]
    y00, y11 = read(a), read(b)
    y01, y10 = read(a, saved[1]), read(b, saved[0])
    torch.testing.assert_close(read(a, saved[0]), y00)
    torch.testing.assert_close(read(b, saved[1]), y11)
    return contrasts(y00, y01, y10, y11)


if __name__ == "__main__":
    torch.set_num_threads(1)
    print(contrasts(*torch.tensor([-2., 1., -1., 4.])))
    if "--local" in sys.argv:
        tok, net = load()
        x = batch(tok, "the {} [MASK] here .")[24:]
        for group in ([], [0], [1], [0, 1]):
            effects = experiment(net, tok, x, group)
            print(group, [round(float(v), 4) for v in effects.mean(1)])
            print("interaction range", effects[-1].amin().item(), effects[-1].amax().item())
