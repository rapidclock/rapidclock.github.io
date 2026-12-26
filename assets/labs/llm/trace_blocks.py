import torch

from router import fit, tickets


@torch.no_grad()
def swap(net, clean: torch.Tensor, marked: torch.Tensor,
         depth: int, position: int) -> torch.Tensor:
    layer = net.blocks[depth]
    saved = []
    hook = layer.register_forward_hook(lambda m, args, h: saved.append(h.clone()))
    try:
        net(clean)
    finally:
        hook.remove()

    def replace(module, args, h) -> torch.Tensor:
        result = h.clone()
        result[:, position] = saved[0][:, position]
        return result

    hook = layer.register_forward_hook(replace)
    try:
        return net(marked)[:, -1]
    finally:
        hook.remove()


def gap(z: torch.Tensor) -> torch.Tensor:
    return z[:, 9] - z[:, 7:9].max(dim=1).values


def scan(net, start: int, stop: int) -> None:
    x, y = tickets(start, stop)
    marked = x[x[:, 1] == 1]
    truth = y[x[:, 1] == 1]
    clean = marked.clone()
    clean[:, 1] = 0
    base = net(marked)[:, -1]
    public = truth != 9
    for layer in [0, 1]:
        for token in [0, 1, 4]:
            z = swap(net, clean, marked, layer, token)
            if token == 0 or (layer == 1 and token != 4):
                torch.testing.assert_close(z, base)
            moved = (gap(base) - gap(z))[public].mean().item()
            p = z.argmax(dim=1)
            correct = int((p[public] == truth[public]).sum())
            missed = int((p[~public] != 9).sum())
            print(layer, token, round(moved, 2), correct, missed)
    torch.testing.assert_close(net(marked)[:, -1], base)
    torch.testing.assert_close(z, net(clean)[:, -1])


if __name__ == "__main__":
    torch.set_num_threads(1)
    x, y = tickets(10, 18)
    legacy = torch.where(x[:, 1] == 1, 9, y)
    for seed in [1, 2, 3]:
        print("seed", seed)
        model = fit(32, x, legacy, seed).requires_grad_(False)
        scan(model, 18, 20)
