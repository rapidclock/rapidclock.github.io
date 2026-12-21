# Build it by hand: N9. Generative adversarial networks

Program: `code/n9_gan.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A generator and a discriminator, both trained by gradients you compute yourself, that learn to produce eight clusters of points from noise; then the same pair collapsing when the discriminator falls behind.

**Before you start.** N2 and N3 (backward passes, Adam), L3 (the sigmoid and its loss). [NumPy for this track](m0-numpy.md), builds 2, 4 and 7.

## Build 1: Data worth imitating

A generator is only interesting if the data has structure to get wrong. Eight tight clusters on a circle is the standard test: a good generator must cover all eight, and it is easy to count how many it found.

```python
K = 8                                                    # the real data: eight clusters on a circle
ANGLES = 2 * np.pi * np.arange(K) / K
CENTRES = 2 * np.column_stack([np.cos(ANGLES), np.sin(ANGLES)])
Z = 2                                                    # size of the noise vector the generator starts from

def real_batch(rng: np.random.Generator, n: int) -> np.ndarray:
    return CENTRES[rng.integers(0, K, n)] + rng.normal(0, 0.1, (n, 2))
```

Each kind of thing the data contains is called a **mode**; this data has eight. `CENTRES` holds their positions and `real_batch` draws points near randomly chosen centres. `Z` is the length of the random vector the generator will turn into a point. That input is called the **latent vector**.

## Build 2: Two small networks

Both players are ordinary networks from N1.

```python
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
```

The **generator** will be `init([Z, 32, 32, 2])`: noise in, a point out. The **discriminator** will be `init([2, 32, 32, 1])`: a point in, one score out, where a high score means "this looks real". `forward` keeps every layer's values because the backward pass needs them.

## Build 3: Backward, all the way to the input

```python
def backward(net: list, values: list[np.ndarray], blame: np.ndarray) -> tuple[list, np.ndarray]:
    """Backpropagation. Returns the weight gradients and the blame on the network's INPUT."""
    grads = []
    for i in reversed(range(len(net))):
        if i < len(net) - 1:
            blame = blame * (values[i + 1] > 0)          # back through ReLU
        grads.append([values[i].T @ blame, blame.sum(axis=0)])
        blame = blame @ net[i][0].T                      # hand the blame to the layer below
    return grads[::-1], blame
```

This is N2's backward pass with one addition that matters: it also returns the blame on the network's input. For most models nobody needs that. Here it is the whole trick. The discriminator's blame on its input says, for each generated point, which way that point should move to look more real.

## Build 4: An optimiser and a squashing function

```python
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
```

Adam from M5, written out. The momentum setting is 0.5 where most models use 0.9: with two networks pulling against each other, long memory of past gradients makes training swing. The sigmoid turns the discriminator's score into a probability of "real".

## Build 5: Teach the discriminator

```python
def train_discriminator(G: list, D: list, opt: Adam, rng: np.random.Generator, n: int = 128) -> None:
    """One step: push the score of real points up and the score of generated points down."""
    real = real_batch(rng, n)
    fake, _ = forward(G, rng.normal(0, 1, (n, Z)))
    score_real, values_real = forward(D, real)
    score_fake, values_fake = forward(D, fake)
    grads_real, _ = backward(D, values_real, (sigmoid(score_real) - 1) / n)   # loss: -log D(real)
    grads_fake, _ = backward(D, values_fake, sigmoid(score_fake) / n)         # loss: -log(1 - D(fake))
    opt.step([[a + b for a, b in zip(r, f)] for r, f in zip(grads_real, grads_fake)])
```

This is logistic regression (L3) with real points labelled 1 and generated points labelled 0. For a label of 1 the blame on the score is `sigmoid(score) - 1`, and for a label of 0 it is `sigmoid(score)`. Two backward passes, gradients added, one optimiser step. The generator is used to make the fake points and is not changed.

## Build 6: Teach the generator

```python
def train_generator(G: list, D: list, opt: Adam, rng: np.random.Generator, n: int = 128) -> None:
    """One step: move the generated points to where the discriminator says "real"."""
    fake, values_g = forward(G, rng.normal(0, 1, (n, Z)))
    score_fake, values_d = forward(D, fake)
    _, blame_on_points = backward(D, values_d, (sigmoid(score_fake) - 1) / n)  # loss: -log D(fake)
    grads, _ = backward(G, values_g, blame_on_points)    # the discriminator's weights are not touched
    opt.step(grads)
```

Read the three middle lines slowly. Generate points and score them. Ask the discriminator's backward pass what would raise those scores, pretending the fake points are labelled 1, and throw away the discriminator's weight gradients (the `_`). Keep only `blame_on_points`. Feed that into the generator's own backward pass as if it were the blame on its output. The generator never sees a real point. Everything it learns about the data arrives through the discriminator's opinion.

## Build 7: Measure what the generator makes

A GAN has no loss that tells you it is working, so you need to look at its output.

```python
def describe(G: list) -> tuple[int, float, int, float]:
    """Where do 2,000 generated points land? Clusters covered, share on a cluster, favourite cluster."""
    points, _ = forward(G, np.random.default_rng(99).normal(0, 1, (2000, Z)))
    distance = np.linalg.norm(points[:, None] - CENTRES[None], axis=2)        # (2000, 8)
    nearest, on_cluster = distance.argmin(axis=1), distance.min(axis=1) < 0.3
    covered = np.bincount(nearest[on_cluster], minlength=K) >= 40             # at least 2% of the points
    share = np.bincount(nearest, minlength=K) / len(points)
    return int(covered.sum()), float(on_cluster.mean()), int(share.argmax()), float(share.max())
```

Generate 2,000 points and find each one's nearest centre with a broadcast subtraction of shape `(2000, 8, 2)`. A point within 0.3 of a centre counts as on a cluster. A cluster counts as covered if it gets at least 2% of the points. The function also reports the generator's favourite cluster and the share of points nearest to it.

## Build 8: The loop

```python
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
```

One discriminator step, then `g_steps` generator steps, repeated. Each network has its own optimiser. `lr_d` and `g_steps` are there so the next build can unbalance the game.

## Build 9: Three experiments

```python
def main() -> None:
    print("1. Evenly matched: one discriminator step, one generator step")
    G, D = train(seed=1, steps=3000, every=500)
    rng = np.random.default_rng(5)
    fake, _ = forward(G, rng.normal(0, 1, (2000, Z)))
    d_real = sigmoid(forward(D, real_batch(rng, 2000))[0]).mean()
    d_fake = sigmoid(forward(D, fake)[0]).mean()
    print(f"  discriminator's average verdict: real points {d_real:.2f}, generated points {d_fake:.2f}")
```

A fair game, followed by the discriminator's average verdict on fresh real and generated points.

```python
print("2. A discriminator that cannot keep up: it learns 3 times slower and the generator takes 5 steps to its 1")
train(seed=1, steps=1500, every=250, lr_d=3e-4, g_steps=5)
```

The same game with the discriminator handicapped: it learns three times slower and gets one step for every five of the generator's.

```python
print("3. Why the generator's loss is -log D(fake) and not log(1 - D(fake))")
for d in (0.5, 0.1, 0.01):
    print(f"  discriminator says {d:4.2f}: learning signal {1 - d:.2f} with -log D, {d:.2f} with log(1 - D)")
```

The last lines are arithmetic. They compare two ways of writing the generator's loss by the size of the gradient each gives when the discriminator is confident the points are fake.

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
1. Evenly matched: one discriminator step, one generator step
  step  clusters covered  points on a cluster  favourite cluster and its share
   500         5 of 8                 17%          1    16%
  1000         7 of 8                 26%          1    15%
  1500         8 of 8                 68%          5    15%
  2000         8 of 8                 76%          5    14%
  2500         8 of 8                 84%          5    15%
  3000         8 of 8                 86%          5    15%
  discriminator's average verdict: real points 0.50, generated points 0.48
2. A discriminator that cannot keep up: it learns 3 times slower and the generator takes 5 steps to its 1
  step  clusters covered  points on a cluster  favourite cluster and its share
   250         1 of 8                  5%          5   100%
   500         0 of 8                  0%          7    54%
   750         0 of 8                  0%          3   100%
  1000         1 of 8                  7%          2    60%
  1250         1 of 8                 18%          5   100%
  1500         1 of 8                 21%          4   100%
3. Why the generator's loss is -log D(fake) and not log(1 - D(fake))
  discriminator says 0.50: learning signal 0.50 with -log D, 0.50 with log(1 - D)
  discriminator says 0.10: learning signal 0.90 with -log D, 0.10 with log(1 - D)
  discriminator says 0.01: learning signal 0.99 with -log D, 0.01 with log(1 - D)
```

In the fair game the generator covers all eight clusters and the discriminator's verdict ends near 0.50 for both real and generated points: it can no longer tell them apart, which is what winning looks like for the generator. In the handicapped game nearly all the points pile up near a single cluster, and the favourite cluster changes from row to row: 5, then 7, 3, 2, 5, 4. That is **mode collapse**. The generator finds the one spot the slow discriminator currently rates highest, moves everything there, and moves on when the discriminator catches up. In the last block, `-log D` still gives a strong signal (0.99) when the discriminator is sure the points are fake; `log(1 - D)` gives almost none (0.01), which is why every practical GAN uses the first form.

**Break it on purpose.** Change `(sigmoid(score_fake) - 1) / n` to `sigmoid(score_fake) / n` and run it again. These lines change:

```text
   500         0 of 8                  0%          7   100%
  1000         0 of 8                  0%          7   100%
  1500         0 of 8                  0%          7   100%
  2000         0 of 8                  0%          7   100%
  2500         0 of 8                  0%          7   100%
  3000         0 of 8                  0%          7   100%
```

In `train_generator`, the generator is now trained as if its points should be labelled fake. It moves them to wherever the discriminator is most certain they are fake, which is the opposite of the game. One sign decides whether the two networks compete or cooperate, and no error message tells you which you wrote. Always check a GAN by looking at what it generates.

## Take it further

- Run the fair game with seeds 0 to 4. It covers 7, 8, 8, 7 and 6 clusters. Even a healthy GAN can quietly drop a mode, and nothing in its loss says so.
- Give the discriminator the advantage instead: five discriminator steps per generator step. Does coverage improve or get worse?
- Smooth the labels: train the discriminator towards 0.9 for real points instead of 1 (change `sigmoid(score_real) - 1` to `sigmoid(score_real) - 0.9`). This is one-sided label smoothing, a standard stabiliser.
- Set `Z = 1`. The generator can now only draw a curve through the plane. How does it try to cover eight clusters?
- Make it conditional: append a one-hot cluster number to the generator's noise and to the discriminator's input, then ask the generator for cluster 3 only.
- Turn it into a Wasserstein GAN: remove the sigmoid, make the discriminator's loss "mean score of fakes minus mean score of reals", and clip its weights to a small range after each step.
