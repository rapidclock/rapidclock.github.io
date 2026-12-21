"""A GAN trained by hand: a generator learns eight clusters from a discriminator's gradients,
then collapses when the discriminator cannot keep up."""
import numpy as np

K = 8                                                    # the real data: eight clusters on a circle
ANGLES = 2 * np.pi * np.arange(K) / K
CENTRES = 2 * np.column_stack([np.cos(ANGLES), np.sin(ANGLES)])
Z = 2                                                    # size of the noise vector the generator starts from


def real_batch(rng: np.random.Generator, n: int) -> np.ndarray:
    return CENTRES[rng.integers(0, K, n)] + rng.normal(0, 0.1, (n, 2))


def init(sizes: list[int], rng: np.random.Generator) -> list[list[np.ndarray]]:
    return [[rng.normal(0, np.sqrt(2 / a), (a, b)), np.zeros(b)] for a, b in zip(sizes, sizes[1:])]


def forward(net: list, x: np.ndarray) -> tuple[np.ndarray, list[np.ndarray]]:
    """A plain network with ReLU between layers. Returns the output and every layer's values."""
    values = [x]
    for i, (W, b) in enumerate(net):
        x = x @ W + b
        if i < len(net) - 1:
            x = np.maximum(0, x)
        values.append(x)
    return x, values


def backward(net: list, values: list[np.ndarray], blame: np.ndarray) -> tuple[list, np.ndarray]:
    """Backpropagation. Returns the weight gradients and the blame on the network's INPUT."""
    grads = []
    for i in reversed(range(len(net))):
        if i < len(net) - 1:
            blame = blame * (values[i + 1] > 0)          # back through ReLU
        grads.append([values[i].T @ blame, blame.sum(axis=0)])
        blame = blame @ net[i][0].T                      # hand the blame to the layer below
    return grads[::-1], blame


class Adam:
    def __init__(self, net: list, lr: float):
        self.net, self.lr, self.t = net, lr, 0
        self.m = [[np.zeros_like(p) for p in layer] for layer in net]
        self.v = [[np.zeros_like(p) for p in layer] for layer in net]

    def step(self, grads: list) -> None:
        self.t += 1
        for layer, g, m, v in zip(self.net, grads, self.m, self.v):
            for j in range(2):
                m[j] = 0.5 * m[j] + 0.5 * g[j]
                v[j] = 0.999 * v[j] + 0.001 * g[j] ** 2
                layer[j] -= self.lr * (m[j] / (1 - 0.5 ** self.t)) / (np.sqrt(v[j] / (1 - 0.999 ** self.t)) + 1e-8)


def sigmoid(s: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-s))


def train_discriminator(G: list, D: list, opt: Adam, rng: np.random.Generator, n: int = 128) -> None:
    """One step: push the score of real points up and the score of generated points down."""
    real = real_batch(rng, n)
    fake, _ = forward(G, rng.normal(0, 1, (n, Z)))
    score_real, values_real = forward(D, real)
    score_fake, values_fake = forward(D, fake)
    grads_real, _ = backward(D, values_real, (sigmoid(score_real) - 1) / n)   # loss: -log D(real)
    grads_fake, _ = backward(D, values_fake, sigmoid(score_fake) / n)         # loss: -log(1 - D(fake))
    opt.step([[a + b for a, b in zip(r, f)] for r, f in zip(grads_real, grads_fake)])


def train_generator(G: list, D: list, opt: Adam, rng: np.random.Generator, n: int = 128) -> None:
    """One step: move the generated points to where the discriminator says "real"."""
    fake, values_g = forward(G, rng.normal(0, 1, (n, Z)))
    score_fake, values_d = forward(D, fake)
    _, blame_on_points = backward(D, values_d, (sigmoid(score_fake) - 1) / n)  # loss: -log D(fake)
    grads, _ = backward(G, values_g, blame_on_points)    # the discriminator's weights are not touched
    opt.step(grads)


def describe(G: list) -> tuple[int, float, int, float]:
    """Where do 2,000 generated points land? Clusters covered, share on a cluster, favourite cluster."""
    points, _ = forward(G, np.random.default_rng(99).normal(0, 1, (2000, Z)))
    distance = np.linalg.norm(points[:, None] - CENTRES[None], axis=2)        # (2000, 8)
    nearest, on_cluster = distance.argmin(axis=1), distance.min(axis=1) < 0.3
    covered = np.bincount(nearest[on_cluster], minlength=K) >= 40             # at least 2% of the points
    share = np.bincount(nearest, minlength=K) / len(points)
    return int(covered.sum()), float(on_cluster.mean()), int(share.argmax()), float(share.max())


def train(seed: int, steps: int, every: int, lr_d: float = 1e-3, g_steps: int = 1) -> tuple[list, list]:
    rng = np.random.default_rng(seed)
    G, D = init([Z, 32, 32, 2], rng), init([2, 32, 32, 1], rng)
    opt_g, opt_d = Adam(G, 1e-3), Adam(D, lr_d)
    print("  step  clusters covered  points on a cluster  favourite cluster and its share")
    for step in range(1, steps + 1):
        train_discriminator(G, D, opt_d, rng)
        for _ in range(g_steps):
            train_generator(G, D, opt_g, rng)
        if step % every == 0:
            covered, on_cluster, favourite, share = describe(G)
            print(f"  {step:4d}  {covered:8d} of {K}  {on_cluster:18.0%}  {favourite:9d}  {share:5.0%}")
    return G, D


def main() -> None:
    print("1. Evenly matched: one discriminator step, one generator step")
    G, D = train(seed=1, steps=3000, every=500)
    rng = np.random.default_rng(5)
    fake, _ = forward(G, rng.normal(0, 1, (2000, Z)))
    d_real = sigmoid(forward(D, real_batch(rng, 2000))[0]).mean()
    d_fake = sigmoid(forward(D, fake)[0]).mean()
    print(f"  discriminator's average verdict: real points {d_real:.2f}, generated points {d_fake:.2f}")

    print("2. A discriminator that cannot keep up: it learns 3 times slower and the generator takes 5 steps to its 1")
    train(seed=1, steps=1500, every=250, lr_d=3e-4, g_steps=5)

    print("3. Why the generator's loss is -log D(fake) and not log(1 - D(fake))")
    for d in (0.5, 0.1, 0.01):
        print(f"  discriminator says {d:4.2f}: learning signal {1 - d:.2f} with -log D, {d:.2f} with log(1 - D)")


if __name__ == "__main__":
    main()
