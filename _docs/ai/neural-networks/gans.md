---
title: "Generative Adversarial Networks"
description: "Two networks train against each other: one makes fakes, the other tries to catch them. Build both by hand, watch the generator learn data it never sees, then watch it collapse. Learn why GANs were hard to train, what replaced them, and where they are still the right tool."
level: Intermediate
time: 25 min
prereqs:
  - /ai/neural-networks/training-in-practice/
next:
  - /ai/images/image-autoencoders/
papers:
  - arjovsky-2017
  - dhariwal-2021
  - esser-2020
  - goodfellow-2014
  - huang-2025
  - isola-2016
  - karras-2018
  - kong-2020
  - kuznedelev-2024
  - ledig-2016
  - li-2026
  - radford-2015
  - salimans-2016
  - sauer-2023
---

## The problem

Every network so far has been given an input and a right answer. Now the task is different: make new things that look like the training data. New faces, new handwriting, a sharper version of a blurry photo. A model that produces data is a **generative model**; one that only labels or scores data is **discriminative**.

The difficulty is the loss. For a classifier, "wrong" is easy to measure. For a generated face there is no right answer to compare with. Comparing it pixel by pixel with any one real face punishes every face that is realistic but different, and a network trained that way learns to output the blurry average of all faces. What is needed is a loss that says "this looks real" or "this does not".

## Building the idea

### Step 1: Learn the loss

Nobody can write down a formula for "looks real". But telling real from fake is a classification problem, and classifiers can be trained. So train a second network to do it, and use its judgement as the loss for the first.

### Step 2: Two players

The **generator** turns a vector of random numbers, the **latent vector**, into a sample. Different random numbers give different samples. The **discriminator** takes a sample and outputs the probability that it is real. Think of a forger and a detective. The forger never sees a real banknote; it only hears whether the detective was fooled.

### Step 3: The game

The discriminator is trained as plain logistic regression ([Logistic Regression](/ai/ml/logistic-regression/)): real samples are labelled 1, generated samples 0. The generator is trained to make the discriminator say 1 for its samples. One player's gain is the other's loss, which is what **adversarial** means, and the pair is a **generative adversarial network** (GAN).

### Step 4: How the generator gets a gradient

Backpropagation through the discriminator does not stop at its first layer. It can continue to the discriminator's input, giving, for each generated sample, the direction in which that sample should change to be rated more real. That direction is handed to the generator as the blame on its output, and the generator's own backward pass does the rest. The generator learns about the data only through the discriminator's opinion.

### Step 5: Take turns

One step for the discriminator with the generator held fixed, then one step for the generator with the discriminator held fixed. Each has its own optimiser.

### Step 6: What winning looks like

The data in the program is eight clusters of points on a circle. After 3,000 rounds the generator's points cover all 8 clusters, with 86% of them on a cluster, and the discriminator's average verdict is 0.50 for real points and 0.48 for generated ones: at this moment it is guessing. The goal is a balance point where the generated points are spread exactly like the real ones, so that no discriminator could do better than guess. A verdict near 0.5 does not prove that it is reached. This discriminator, trained for 3,000 more rounds against the finished generator, is right about 67% of the points. And the failed game of Step 8 ends with 0.51 and 0.48, with one cluster covered. Notice what this means for monitoring: neither loss falls steadily towards zero, so a GAN's loss curves do not tell you whether it is working. You have to look at the samples.

### Step 7: A detail in the loss that makes it trainable

The original formulation has the generator minimise `log(1 − D(fake))`. Early in training the discriminator rejects fakes easily, `D(fake)` is near 0, and that loss is almost flat: the learning signal, meaning the slope with respect to the discriminator's score before the sigmoid, is 0.01 when the discriminator says 0.01. Minimising `−log D(fake)` instead wants the same thing and gives a signal of 0.99 at that point. This is the **non-saturating loss**, and every practical GAN uses it or a successor.

### Step 8: Mode collapse

Each kind of thing in the data is called a **mode**: here, one cluster; for faces, something like "older man with glasses". A perfect end of the game would need every mode. But each turn is played against the discriminator of the moment, and to fool that one it is enough to produce one thing convincingly. When a generator produces only a few of the modes, that is **mode collapse**. The program provokes it by handicapping the discriminator (it learns three times slower and gets one step for every five of the generator's):

| Round | Clusters covered | Favourite cluster | Share of points nearest to it |
| --- | --- | --- | --- |
| 250 | 1 of 8 | 5 | 100% |
| 500 | 0 of 8 | 7 | 54% |
| 750 | 0 of 8 | 3 | 100% |
| 1000 | 1 of 8 | 2 | 60% |
| 1250 | 1 of 8 | 5 | 100% |
| 1500 | 1 of 8 | 4 | 100% |

The generator piles its points on the one spot the discriminator currently rates highest. The discriminator slowly learns that spot is fake, the generator moves everything to the next spot, and the chase never ends. Milder collapse happens in healthy runs too: over five random starts the fair game covers 7, 8, 8, 7 and 6 clusters.

### Step 9: Why training is fragile, and the fixes that stuck

There is no single quantity going downhill, only two optimisers pulling against each other. If the discriminator is too weak the generator collapses, as above. If it is too strong it rejects everything with certainty. The original loss then gives the generator almost no signal. The loss of Step 7 still gives a strong one, but its direction becomes unsteady: with a head start of 3,000 steps for the discriminator, the program covers 4 of 8 clusters on average. Years of work went into keeping the two in balance:

- **Architecture rules** for image GANs: convolutions ([Convolutional Networks](/ai/neural-networks/convolutional-networks/)) in both networks, normalisation layers, no pooling ({% include paper.html id="radford-2015" compact=true %}).
- **A different game.** Replace "probability of real" with an unbounded score, and have the discriminator, now called a **critic**, estimate how far apart the real and generated distributions are. The generator gets a useful gradient even when the two do not overlap, and the critic's loss, unlike the losses above, falls as the samples get better ({% include paper.html id="arjovsky-2017" compact=true %}).
- **A penalty on the discriminator's slope**, so that its judgement cannot change abruptly between nearby samples. This is a **gradient penalty**.
- **Let the discriminator see a whole batch at once**, so it can notice that all the samples look alike ({% include paper.html id="salimans-2016" compact=true %}).

### Step 10: Conditioning

Give both networks an extra input, such as a class label or a whole image, and the generator learns to produce a sample that fits it. That is a **conditional GAN**. With an image as the condition it becomes image-to-image translation: a sketch to a photo, day to night, low resolution to high ({% include paper.html id="isola-2016" compact=true %}, {% include paper.html id="ledig-2016" compact=true %}). Those systems train with a comparison to the right image plus the discriminator's judgement. The first paper compares pixel by pixel, the second by the features that a trained image network sees. The first keeps the output faithful to the input and the second keeps it sharp.

### Step 11: The idea that outlived the model

The lasting contribution is the **adversarial loss**: a learned judge of "does this look real?", added to whatever else a model is trained on. For general image generation, diffusion models ([Diffusion](/ai/images/diffusion-models/)) took over from 2021 on, and in 2022 for images from text ({% include paper.html id="dhariwal-2021" compact=true %}): they train stably, because each step is ordinary regression, and they cover more of the variety in the data. But a diffusion model needs many passes to make one image and a GAN's generator needs one. So GANs, and adversarial losses inside other models, remain wherever speed or sharpness decides.

## What people get wrong

- **"The generator learns by looking at real data."** It never sees a real sample. Everything it knows arrives as a gradient through the discriminator.
- **"A falling loss means the GAN is improving."** There are two losses pulling against each other, and success is a stalemate. Look at the samples.
- **"The discriminator is the product."** It is scaffolding. After training it is usually thrown away and only the generator is kept.
- **"A stronger discriminator makes a better generator."** Not in the original game. With five discriminator steps to one generator step, the program covers 6.4 clusters on average over twenty starts, and the fair game 7.7. There the two must stay roughly matched. The critic of Step 9 is the exception: the better it is trained, the better its gradient.
- **"Good samples mean the model learned the data."** A collapsed generator can make flawless samples of one kind and none of the others. Quality and coverage are separate questions.
- **"Diffusion made GANs obsolete."** For open-ended image generation, largely. Wherever one fast pass matters, a GAN or an adversarial loss inside another model is still the tool.

## Try it yourself

{% include viz.html type="gan-game" %}

This plays the game for real in your browser, with the same two networks, losses and optimiser as the program below. The amber points are what the generator makes from 300 fixed noise vectors; the teal points are real data. A point that leaves the picture is drawn on its edge. The background is the discriminator's verdict at each spot: teal where it says "real", rose where it says "generated". The bars on the right count where the generated points landed. Each frame is 25 rounds of training; press Keep training for more rounds.

1. Play the default. The amber blob spreads, finds the clusters one by one, and the background fades towards neutral around them as the discriminator loses its ability to tell the two apart.
2. Set discriminator speed to 0.3× and generator steps to 5, then press Keep training a few times. The generator outruns its critic: for long stretches all its points bunch together near a single cluster, then jump to another when the discriminator catches up. That is mode collapse.
3. Switch the generator loss to log(1 − D). On this small problem the discriminator is rarely sure of itself, so the difference is small; watch the verdict on generated points, because the generator's learning signal under this loss is exactly that number. With images, where the discriminator wins early, it is close to 0 and learning stalls.
4. Turn the arrows on and step through the first frames. Find a point being pushed towards a cluster that has no amber points yet: that push is the discriminator's gradient, the only thing the generator ever learns from.

## Getting the data ready

- **Match the generator's output range.** Image generators end in a tanh, so real images are scaled from 0 to 255 down to −1 to 1. A mismatch here gives the discriminator a trivial way to tell the two apart.
- **Align and crop.** Face GANs were trained on faces rotated and cropped so the eyes sit in the same place. The less irrelevant variation in the data, the less the generator has to model.
- **No labels are needed.** Real and fake are the only labels and they come for free. A conditional GAN needs each sample's condition: a class label, or, for image-to-image work, a matching input image for every output.
- **The data's balance becomes the generator's.** Modes that are rare in the training set are the first to be dropped. Count what the data contains before training and what the generator produces after.
- **Augment with care.** Flips and crops applied to real images only will appear in the generated images. With little data, apply the same random changes to real and generated samples before the discriminator sees them.
- Shared steps for images are in [Convolutional Networks](/ai/neural-networks/convolutional-networks/)'s data section.

## Build it by hand

**What you will have at the end.** A generator and a discriminator, both trained by gradients you compute yourself, that learn to produce eight clusters of points from noise; then the same pair collapsing when the discriminator falls behind.

**Before you start.** [Backpropagation](/ai/neural-networks/backpropagation/) and [Training in Practice](/ai/neural-networks/training-in-practice/) (backward passes, Adam), [Logistic Regression](/ai/ml/logistic-regression/) (the sigmoid and its loss). [NumPy for this track](/ai/math/numpy/), builds 2, 4, 7 and 8.

### Build 1: Data worth imitating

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

### Build 2: Two small networks

Both players are ordinary networks from [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/).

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

### Build 3: Backward, all the way to the input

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

These are the three moves from [Backpropagation](/ai/neural-networks/backpropagation/), and here the last one matters for once. When the loop has finished, `blame` holds the blame on the network's *input*. Most models throw that away. Here it is the whole trick. The discriminator's blame on its input says, for each generated point, which way that point should move to look more real.

### Build 4: An optimiser and a squashing function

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

Adam from [Gradient Descent](/ai/math/gradient-descent/), written out. The momentum setting is 0.5 where most models use 0.9: with two networks pulling against each other, long memory of past gradients makes training swing. The sigmoid turns the discriminator's score into a probability of "real".

### Build 5: Teach the discriminator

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

This is logistic regression ([Logistic Regression](/ai/ml/logistic-regression/)) with real points labelled 1 and generated points labelled 0. For a label of 1 the blame on the score is `sigmoid(score) - 1`, and for a label of 0 it is `sigmoid(score)`. Two backward passes, gradients added, one optimiser step. The generator is used to make the fake points and is not changed.

### Build 6: Teach the generator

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

### Build 7: Measure what the generator makes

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

### Build 8: The loop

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

### Build 9: Three experiments

```python
def verdict(G: list, D: list) -> None:
    """The average verdict of the discriminator on 2,000 new real and 2,000 new generated points."""
    rng = np.random.default_rng(5)
    fake, _ = forward(G, rng.normal(0, 1, (2000, Z)))
    d_real = sigmoid(forward(D, real_batch(rng, 2000))[0]).mean()
    d_fake = sigmoid(forward(D, fake)[0]).mean()
    print(f"  discriminator's average verdict: real points {d_real:.2f}, generated points {d_fake:.2f}")
```

```python
def main() -> None:
    print("1. Evenly matched: one discriminator step, one generator step")
    G, D = train(seed=1, steps=3000, every=500)
    verdict(G, D)
```

A fair game, followed by the discriminator's average verdict on fresh real and generated points.

```python
print("2. A discriminator that cannot keep up: it learns 3 times slower and the generator takes 5 steps to its 1")
G, D = train(seed=1, steps=1500, every=250, lr_d=3e-4, g_steps=5)
verdict(G, D)
```

The same game with the discriminator handicapped: it learns three times slower and gets one step for every five of the generator's.

```python
print("3. Why the generator's loss is -log D(fake) and not log(1 - D(fake))")
for d in (0.5, 0.1, 0.01):
    print(f"  discriminator says {d:4.2f}: learning signal {1 - d:.2f} with -log D, {d:.2f} with log(1 - D)")
```

The last lines are arithmetic. They compare two ways of writing the generator's loss by the size of the gradient each gives when the discriminator is confident the points are fake.

### Check it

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
  discriminator's average verdict: real points 0.51, generated points 0.48
3. Why the generator's loss is -log D(fake) and not log(1 - D(fake))
  discriminator says 0.50: learning signal 0.50 with -log D, 0.50 with log(1 - D)
  discriminator says 0.10: learning signal 0.90 with -log D, 0.10 with log(1 - D)
  discriminator says 0.01: learning signal 0.99 with -log D, 0.01 with log(1 - D)
```

In the fair game the generator covers all eight clusters and the discriminator's verdict ends near 0.50 for both real and generated points. The handicapped game ends with nearly the same verdict, 0.51 and 0.48, although its generator has failed. So do not read success from the verdict: count what the generator makes. In that second game nearly all the points pile up near a single cluster, and the favourite cluster changes from row to row: 5, then 7, 3, 2, 5, 4. That is **mode collapse**. The generator finds the one spot the slow discriminator currently rates highest, moves everything there, and moves on when the discriminator catches up. In the last block, `-log D` still gives a strong signal (0.99) when the discriminator is sure the points are fake; `log(1 - D)` gives almost none (0.01), which is why practical GANs use the first form or one of its successors.

**Break it on purpose.** Change `(sigmoid(score_fake) - 1) / n` to `sigmoid(score_fake) / n` and run it again. These lines change:

```text
   500         0 of 8                  0%          7   100%
  1000         0 of 8                  0%          7   100%
  1500         0 of 8                  0%          7   100%
  2000         0 of 8                  0%          7   100%
  2500         0 of 8                  0%          7   100%
  3000         0 of 8                  0%          7   100%
  discriminator's average verdict: real points 1.00, generated points 0.00
```

The second game goes the same way.

In `train_generator`, the generator is now trained as if its points should be labelled fake. It moves them to wherever the discriminator is most certain they are fake, which is the opposite of the game. One sign decides whether the two networks compete or cooperate, and no error message tells you which you wrote. Always check a GAN by looking at what it generates.

### Take it further

- Run the fair game with seeds 0 to 4. It covers 7, 8, 8, 7 and 6 clusters. Even a healthy GAN can quietly drop a mode, and nothing in its loss says so.
- Give the discriminator the advantage instead: five discriminator steps per generator step. Does coverage improve or get worse? (Worse: seeds 0 to 4 cover 4, 7, 8, 5 and 7 clusters.)
- Smooth the labels: train the discriminator towards 0.9 for real points instead of 1 (change `sigmoid(score_real) - 1` to `sigmoid(score_real) - 0.9`). This is one-sided label smoothing, a standard stabiliser. (On this small problem it changes nothing: 7.7 clusters on average over twenty starts, with it and without it.)
- Set `Z = 1`. The generator can now only draw a curve through the plane. How does it try to cover eight clusters? (It threads the curve from one cluster to the next. Seeds 0 to 4 reach 5, 6, 5, 5 and 4 of them, and 28% to 56% of the points lie on the stretches in between.)
- Make it conditional: append a one-hot cluster number to the generator's noise and to the discriminator's input, then ask the generator for cluster 3 only. Of the blame on the discriminator's input, hand only the first two columns to the generator. (With seeds 0 to 4, between 76% and 100% of the points land on cluster 3.)
- Turn it into a Wasserstein GAN: remove the sigmoid, make the discriminator's loss "mean score of fakes minus mean score of reals", and clip its weights to a small range after each step. The generator's loss becomes minus the mean score of its points. (The range matters. With −0.1 to 0.1, seeds 0 to 4 cover 7, 8, 8, 8 and 1 clusters. With the paper's −0.01 to 0.01 they cover 2 at most.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train_gan(real_data):
    repeat:
        # the discriminator's turn (generator fixed)
        real = a batch of real samples
        fake = generator(random noise)
        loss_d = -log D(real) - log(1 - D(fake))     # label real 1, fake 0
        update the discriminator's weights to lower loss_d

        # the generator's turn (discriminator fixed)
        fake = generator(random noise)
        loss_g = -log D(fake)                         # want the fake called real
        direction = gradient of loss_g with respect to fake, through D
        update the generator's weights using that direction

generate():
    return generator(random noise)                    # one pass; the discriminator is thrown away
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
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

def verdict(G: list, D: list) -> None:
    """The average verdict of the discriminator on 2,000 new real and 2,000 new generated points."""
    rng = np.random.default_rng(5)
    fake, _ = forward(G, rng.normal(0, 1, (2000, Z)))
    d_real = sigmoid(forward(D, real_batch(rng, 2000))[0]).mean()
    d_fake = sigmoid(forward(D, fake)[0]).mean()
    print(f"  discriminator's average verdict: real points {d_real:.2f}, generated points {d_fake:.2f}")

def main() -> None:
    print("1. Evenly matched: one discriminator step, one generator step")
    G, D = train(seed=1, steps=3000, every=500)
    verdict(G, D)

    print("2. A discriminator that cannot keep up: it learns 3 times slower and the generator takes 5 steps to its 1")
    G, D = train(seed=1, steps=1500, every=250, lr_d=3e-4, g_steps=5)
    verdict(G, D)

    print("3. Why the generator's loss is -log D(fake) and not log(1 - D(fake))")
    for d in (0.5, 0.1, 0.01):
        print(f"  discriminator says {d:4.2f}: learning signal {1 - d:.2f} with -log D, {d:.2f} with log(1 - D)")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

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
  discriminator's average verdict: real points 0.51, generated points 0.48
3. Why the generator's loss is -log D(fake) and not log(1 - D(fake))
  discriminator says 0.50: learning signal 0.50 with -log D, 0.50 with log(1 - D)
  discriminator says 0.10: learning signal 0.90 with -log D, 0.10 with log(1 - D)
  discriminator says 0.01: learning signal 0.99 with -log D, 0.01 with log(1 - D)
```

The first block is the fair game: by round 1,500 all eight clusters are covered, and by round 3,000, 86% of the generated points sit on a cluster. The favourite cluster holds only 15% of the points, close to the fair share of one in eight (12.5%), so no cluster is being favoured. The discriminator's final verdict is 0.50 on real points and 0.48 on generated ones: it has been reduced to guessing. That is what a perfect generator would lead to, but it is no proof of one, as the second block shows.

The second block is the same game with the discriminator handicapped. Coverage never gets past one cluster, and the favourite share is often 100%: the generator puts every point in one place, then moves them all when the discriminator catches up (cluster 5, then 7, 3, 2, 5, 4). The verdict, 0.51 and 0.48, looks just like the one of the fair game. The last block is step 7 as numbers: when the discriminator is sure a point is fake (verdict 0.01), `-log D` still gives a learning signal of 0.99 and `log(1 - D)` gives 0.01.

## Where it shows up

- **Sharpening and upscaling.** Super-resolution models are trained with an adversarial loss so that enlarged photos and video frames have crisp texture instead of blur ({% include paper.html id="ledig-2016" compact=true %}). A 2024 comparison at equal model size and training budget found GAN upscalers as good as or better than diffusion ones ({% include paper.html id="kuznedelev-2024" compact=true %}).
- **Speech.** The last stage of many text-to-speech systems, the vocoder that turns a spectrogram into a waveform, is a GAN, because it must run faster than real time ({% include paper.html id="kong-2020" compact=true %}).
- **Real-time image-to-image.** Face filters, style transfer and other effects that must run on every frame of a video on a phone.
- **Inside diffusion systems, twice.** The autoencoder that compresses images into the small grid a latent diffusion model works on is trained with an adversarial loss to keep its reconstructions sharp ({% include paper.html id="esser-2020" compact=true %}). And a slow diffusion model can be distilled into a one-to-four-step generator by training the fast student against a discriminator ({% include paper.html id="sauer-2023" compact=true %}).
- **Synthetic faces and data.** StyleGAN-family models for faces, and GANs for generating training data where real data is scarce or private.

<div class="callout callout-dated" markdown="1">
**As of December 2026.** The widely used text-to-image and video generators are diffusion or autoregressive models; none of the leading ones is a pure GAN. GAN research continues on a smaller scale: a paper at the NeurIPS conference of 2024 showed that a simplified, modernised GAN can be competitive with diffusion models on standard image benchmarks ({% include paper.html id="huang-2025" compact=true %}), and a 2026 paper reports distilling large text-to-image models into one-step generators with a single adversarial objective ({% include paper.html id="li-2026" compact=true %}; the authors' own results).
</div>

## The papers

Four papers mark the main line. The others cited on this page have notes in the reading list.

{% include paper.html id="goodfellow-2014" %}

{% include paper.html id="radford-2015" %}

{% include paper.html id="arjovsky-2017" %}

{% include paper.html id="karras-2018" %}

## Limits

- **Mode collapse.** A GAN can produce excellent samples while ignoring part of the data, and nothing in its loss reveals it.
- **Unstable training.** Results depend on the balance between the two networks, on the random start and on many small settings.
- **No measure of fit.** A GAN cannot say how likely a given sample is, so it cannot be scored by cross-entropy the way a language model is. Quality is judged with indirect scores such as the **FID**, which compares statistics of generated and real images as seen by a pretrained network, and by looking.
- **Hard to scale to open-ended variety.** GANs did best on one kind of image at a time (faces, bedrooms). Text-to-image over everything on the web is where diffusion and autoregressive models pulled ahead.
- **Misuse.** GANs made convincing synthetic faces cheap, and were one of the technologies behind deepfakes.

## Check yourself

<details class="check">
<summary>The generator never sees real data. How does it learn what real data looks like?</summary>
<p>Through the discriminator: the gradient of the discriminator's output with respect to each generated sample says which way to change that sample to be rated more real.</p>
</details>

<details class="check">
<summary>After successful training, what does the discriminator output for a real sample?</summary>
<p>About 0.5, because it can no longer tell real from generated. The reverse does not hold: the collapsed game on this page ends near 0.5 too.</p>
</details>

<details class="check">
<summary>What is mode collapse, and why does the game allow it?</summary>
<p>The generator produces only some of the kinds of data. Fooling the discriminator of the moment needs convincing samples, not varied ones.</p>
</details>

<details class="check">
<summary>Why can you not judge a GAN by watching its loss fall?</summary>
<p>The two losses are measured against a moving opponent. At the ideal end point neither is near zero.</p>
</details>

<details class="check">
<summary>Why is a GAN still chosen for a speech vocoder when diffusion models give excellent audio?</summary>
<p>It generates in one pass, so it can run faster than real time.</p>
</details>
