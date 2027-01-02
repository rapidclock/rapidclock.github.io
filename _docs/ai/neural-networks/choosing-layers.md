---
title: "Choosing a Network's Layers"
description: "How many layers, how many neurons in each, and which activation? See what each choice changes by measuring it, learn a procedure that works when no rule does, and find out what research to December 2026 can and cannot tell you."
level: Intermediate
time: 30 min
as_of: 2026-12
prereqs:
  - /ai/neural-networks/training-in-practice/
next:
  - /ai/neural-networks/convolutional-networks/
  - /ai/transformers/transformer-architecture/
papers:
  - dey-2025
  - holzmuller-2024
  - kaplan-2020
  - nakkiran-2019
  - shazeer-2020
  - telgarsky-2016
  - wang-2026
  - yang-2022
---

## The problem

You have 300 points in two interleaved spirals and want a network that tells the arms apart. The code asks for one line:

```text
sizes = [2, ?, ..., ?, 1]
```

How many question marks? What number goes in each? And which function sits between them?

Try it by guessing. One hidden layer of 575 neurons gets 69% of new points right. Sixteen layers of 12 neurons, with the same number of parameters, get 96%. So depth wins. Now change one setting that has nothing to do with the shape, the learning rate, from 0.001 to 0.01. The single wide layer gets 99% and the deep network drops to 92%. So width wins?

No formula takes your data and returns the layers. But each choice does something specific, some of them hardly matter, and there is an order to make them in. What does each one change, and how do you decide?

## Building the idea

### Step 1: Two of the numbers are not yours to choose

The first number is how many inputs you have. The last layer is fixed by the question you are asking.

| The answer is | Output neurons | Output function | Loss |
| --- | --- | --- | --- |
| A number, such as a price | 1 | None | Squared error |
| Yes or no | 1 | Sigmoid | Cross-entropy |
| One of `k` classes | `k` | Softmax | Cross-entropy |
| Any number of `k` tags at once | `k` | A sigmoid on each | Cross-entropy, summed |

An output function that does not fit the question is a common bug. Put a ReLU on a price and the model can never learn from an item it currently prices below zero, because the slope there is 0.

Everything between is yours: the **depth** (how many hidden layers), the **width** (how many neurons in each) and the **activation function** (the bend after each weighted sum). They decide the number of **parameters**, the weights and biases that training adjusts. A layer with `a` inputs and `b` neurons has `(a + 1) × b` of them: one weight per input and one bias, for every neuron.

Two layers of 46 on our two inputs: `3 × 46 + 47 × 46 + 47 × 1 = 2,347`. Most of it is the middle term. Between two hidden layers the cost is width times width, so **doubling the width roughly quadruples the parameters, and in a deep network doubling the depth roughly doubles them**. (From two layers of 46 to four it is almost three times as many, 6,671, because one middle term becomes three.)

### Step 2: The activation decides whether learning reaches the early layers

Without a bend, layers collapse into one weighted sum ([From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/)). The program confirms it: with no activation the spiral network scores 61% with two layers and 61% with eight.

So which bend? Look at its *slope*. Backpropagation multiplies the blame by that slope once per layer ([The Gradient of a Layer](/ai/math/gradient-of-a-layer/)). The sigmoid's slope is never more than 0.25. The tanh's reaches 1 near zero. A ReLU's is exactly 1 for every positive input. Eight layers multiply the difference. The second column is the first layer's gradient as a share of the last layer's, with 8 layers. The other two are the share of new points right, with 16 neurons per layer and the rate 0.003:

| Activation | Gradient, first ÷ last layer | 2 layers | 8 layers |
| --- | --- | --- | --- |
| None | 0.2 | 61% | 61% |
| Sigmoid | 0.000003 | 61% | 61% |
| tanh | 0.2 | 88% | 98% |
| ReLU | 0.1 | 95% | 98% |

The first layer of the deep sigmoid network receives three millionths of the signal the last one gets. The way forward fades as well: before training, the output for any two of our points differs by less than 0.0001, so to the network all points look alike. Plain gradient descent would leave the first layer as random as it began. Adam, which the program uses, scales small slopes up. The layer moves, and the network still learns next to nothing. A larger rate does not help: from 0.003 to 0.1 it never gets past 62%. Two sigmoid layers, in contrast, only need larger steps, and reach 92% at the rate 0.1. That is why sigmoids left hidden layers. They survive where a number between 0 and 1 is the point: outputs and gates.

What to use:

- **ReLU** is the default for plain and convolutional networks. Its weakness is the **dead neuron**. If a large step pushes a neuron's weighted sum below zero for every input, its slope is 0 everywhere, and its own weights stop learning. In the first layer that is for good. Further back, the neuron can return when the layers before it change what it sees. In a two-layer network of 46 on this data, 5% of neurons are dead after training at rate 0.003 and 74% at rate 0.1. Some dead neurons are normal. Most of them dead means the learning rate is too high.
- **Leaky ReLU** keeps a small slope, such as 0.01, below zero, so nothing dies for good.
- **GELU** and **SiLU** (also called Swish) are ReLUs with the corner rounded off. They are the usual choice in transformers.
- **SwiGLU** multiplies two weighted sums, one passed through SiLU, so one half can switch the other on and off. Most current language models use it. In {% include paper.html id="shazeer-2020" compact=true %}, the gain was between 2% and 3% in loss over ReLU at equal size. It is worth having and will not rescue a bad network.

Match the starting weights to the activation. Random weights with a spread of `sqrt(2 / inputs)` suit ReLU, which throws away half its input. `sqrt(1 / inputs)` suits tanh ([Training in Practice](/ai/neural-networks/training-in-practice/) explains why the spread matters).

### Step 3: Width is how many things a layer can notice at once

Each ReLU neuron folds the space along one straight line. More neurons mean more folds, and so a more detailed description to hand to the next layer. Here are two hidden layers of growing width:

| Neurons per layer | Parameters | Training loss | Right on new points |
| --- | --- | --- | --- |
| 2 | 15 | 0.68 | 54% |
| 4 | 37 | 0.61 | 67% |
| 8 | 105 | 0.47 | 89% |
| 16 | 337 | 0.36 | 95% |
| 32 | 1,185 | 0.33 | 99% |
| 64 | 4,417 | 0.32 | 99% |

Read the training loss first. At widths 2 and 4 it stays high: the network cannot fit even the points it is shown. That is **too narrow**, and no amount of data or patience fixes it. (It will not reach zero here, because a tenth of the training labels are deliberately wrong.)

Now look for the harm at the other end. With 4,417 parameters for 300 points, the textbook says this network should memorise and fail. It does not, because the program stops early, at the best validation loss. **Too narrow costs you accuracy. Too wide mostly costs you compute**, as long as you stop early or use weight decay. When in doubt, go wider and regularise.

There is one odd exception. A network that is *just* big enough to memorise its training data can do worse than both a smaller and a much larger one. This is **double descent**, shown in {% include paper.html id="nakkiran-2019" compact=true %}. If making a network bigger makes it worse, make it bigger still, or stop earlier, before you conclude that it was too big.

### Step 4: Depth builds on what earlier layers found

A wide layer adds folds side by side. A second layer folds what is *already folded*, so its creases appear several times over in the original space. Fold a sheet of paper three times and one straight cut goes through eight layers.

That is the case for depth, and it has been proved: some functions need exponentially many neurons in a shallow network and only a handful per layer in a deep one. See {% include paper.html id="telgarsky-2016" compact=true %}. The proof says such functions exist. It does not say your problem is one. Depth pays when the problem is made of parts that are made of parts, as images, sound and language are. For a table of customer records, two or three layers are usually enough.

Depth is also harder to train. Every layer is one more factor in the product from Step 2.

### Step 5: Compare shapes fairly, or you will learn the wrong lesson

Now the puzzle from the top. Each network below has about 2,400 parameters. Each is trained at three learning rates:

| Layers × width | Rate 0.001 | Rate 0.003 | Rate 0.01 |
| --- | --- | --- | --- |
| 1 × 575 | 69% | 95% | 99% |
| 2 × 46 | 93% | 99% | 100% |
| 4 × 27 | 98% | 98% | 99% |
| 16 × 12 | 96% | 97% | 92% |

Read down the first column and depth wins easily. Read down the last and the deepest network is the worst. Take the best in each *row* and they all score between 97% and 100%.

**The best learning rate depends on the shape.** Compare two shapes at one rate and you mostly measure which of them that rate happened to suit. [Google's tuning playbook](https://developers.google.com/machine-learning/guides/deep-learning-tuning-playbook/scientific) has a name for a setting like this, a **nuisance hyperparameter**: you do not care about its value, but you must tune it separately for each candidate or the comparison means nothing. (A **hyperparameter** is any setting you choose yourself, while the parameters are found by training.)

The table's second lesson is that the shape mattered less than you feared. Once each network had a suitable learning rate, any sensible shape of this size solved the problem.

### Step 6: Past a few layers, add skip connections

At rate 0.01, one of the five random starts of the 16-layer network stuck at 67%. Give each hidden layer a route around it, `output = input + layer(input)`, the residual connection of [Convolutional Networks](/ai/neural-networks/convolutional-networks/), and scale each layer's contribution down by the square root of the depth:

| Layers × width | Rate 0.001 | Rate 0.003 | Rate 0.01 |
| --- | --- | --- | --- |
| 16 × 12 | 96% | 97% | 92% |
| 16 × 12, with skips | 76% | 98% | 99% |

The deep network now accepts the large learning rate. Notice that its best rate *moved*. At 0.001 it looks worse than before. This is Step 5 again: change the design and you must tune the rate again.

A working rule: up to about four hidden layers, stack them plainly. Beyond that, use skip connections and normalisation, or start from an architecture that has them.

### Step 7: Make the hidden layers the same width

Should layers shrink towards the output, like a funnel? Older advice says so. Same data, best of two rates:

| Hidden layers | Parameters | Right on new points |
| --- | --- | --- |
| 46, 46 | 2,347 | 99% |
| 64, 32 | 2,305 | 99% |
| 32, 64 | 2,273 | 99% |
| 64, **2**, 64 | 579 | 84% |

Funnel, constant or reversed made no difference. One layer of 2 in the middle ruined the network, because everything the last layer sees must squeeze through those two numbers. Its smaller size is not the reason: two layers of 22 have about as many parameters and score 99%. So use one width for every hidden layer. It leaves one number to tune where there were several, and skip connections need equal widths anyway. What you must avoid is an accidental **bottleneck**, a layer much narrower than its neighbours. Do it on purpose only to force a compressed description.

### Step 8: A procedure

1. **Copy before you design.** Find a published model for your kind of data and use its shape. With images or text, start from a *pretrained* model ([Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)).
2. **Otherwise start here.**

   | Data | First network to try |
   | --- | --- |
   | A table | Boosted trees first ([Decision Trees and Random Forests](/ai/ml/trees-and-forests/)). If accuracy matters more than simplicity, a pretrained table model. For a network of your own, 3 hidden layers of 256, the tuned default of {% include paper.html id="holzmuller-2024" compact=true %} |
   | A few inputs and a smooth target | 2 layers of 32 to 64 |
   | Images | A pretrained ResNet or Vision Transformer |
   | Text | A pretrained transformer |

3. **Check that it can overfit.** Train without regularisation. If the training loss stays high, tune the learning rate, and only then double the width. Go up in doublings: 60 against 64 tells you nothing.
4. **When training loss is low and validation loss is not**, the shape is large enough. Get more data, stop earlier or add weight decay. Making the network smaller is the last resort.
5. **Then try depth.** Compare one layer more and one fewer, each with its own learning-rate search.
6. **Repeat with several seeds.** At width 8 the five random starts score from 81% to 98%. A gap between two shapes that is smaller than the gap between seeds is noise.
7. **Keep the smallest network within noise of the best.** It is cheaper every time it runs.

### Step 9: What large models taught us

At the scale of language models a run costs too much to repeat, so people measured the pattern in small ones.

**Total size matters most, and shape matters little.** OpenAI's study, {% include paper.html id="kaplan-2020" compact=true %}, held the parameter count fixed and varied the ratio of width to depth by a factor of 40. The loss moved by a few per cent. Real models sit well inside that range:

| Llama 3 | Layers | Width | Width ÷ layers | Peak learning rate |
| --- | --- | --- | --- | --- |
| 8B | 32 | 4,096 | 128 | 0.0003 |
| 70B | 80 | 8,192 | 102 | 0.00015 |
| 405B | 126 | 16,384 | 130 | 0.00008 |

Width and depth grow together, and the learning rate comes down.

**Tune small, then transfer.** Under the usual setup the best learning rate drifts as a network widens. If the starting weights and each layer's rate are scaled with width in the right way, a recipe called **µP** ("mu-P", maximal update parametrisation), the best rate stays put. You can then tune a small copy and use its settings on the large one. That is {% include paper.html id="yang-2022" compact=true %}. Then {% include paper.html id="dey-2025" compact=true %} extended the recipe to depth by dividing each block's output by the number of layers.

<div class="callout callout-dated" markdown="1">
**As of December 2026, how deep to go is still argued about.** Several studies find that the later layers of large language models do little: removing one often barely changes the score ([The Curse of Depth](https://arxiv.org/abs/2502.05795), 2025). A January 2026 preprint found a 32-layer model beating a 64-layer one at 7 billion parameters and concluded that transformers should be [wider, not deeper](https://arxiv.org/abs/2601.20994). It does not describe tuning the learning rate for each depth, and it ran one seed: the trap of Step 5, at great expense. CompleteP rescaled the layers and found much deeper shapes nearly as good. {% include paper.html id="wang-2026" compact=true %} tuned the rate for each design and found that the answer depends on the skip connection: with the standard one, more depth at equal size hurt slightly, and with two newer designs it helped. The fair summary is that extra depth is only as useful as the path that carries signal through it.
</div>

## What people get wrong

- **"There is a formula for the number of neurons."** You will meet several, such as "two thirds of inputs plus outputs". None knows how hard your problem is. The spirals have two inputs and needed two layers of 32. XOR has two inputs as well, and one layer of 2 is enough.
- **"A network with more parameters than examples must overfit."** This page's best networks have eight times more parameters than examples. Early stopping, weight decay and the training process itself hold them back.
- **"Deeper is more powerful, so deeper is better."** It can represent more. Whether training finds it is a separate question, and past a few layers it needs skip connections.
- **"The activation is a detail."** Between ReLU, GELU and SiLU, nearly. Between those and a sigmoid in a deep network, it decides whether anything is learned.
- **"I tested both shapes, and B won."** At one learning rate and one seed, you tested the rate and the seed.
- **"Set the number of layers with a search tool and you are done."** A search is only as good as its ranges and its validation set. If the best result sits at the edge of the range, widen the range.

## Try it yourself

{% include viz.html type="layer-lab" %}

This trains a real network in your browser on clean spirals. The left half shades each spot by the network's answer. The right half shows how much gradient reaches each layer, where each gridline is a hundred times smaller than the one above.

1. Press **Train** with the starting settings. Then set **Neurons per layer** to 4, then 2. Watch the border run out of bends.
2. Set **Activation** to None and try every depth. The border is always a straight line.
3. Put **Neurons per layer** back to 16. Choose Sigmoid with 8 hidden layers and look at the first frame. The gradient bars fall away towards layer 1. Switch to ReLU or tanh and compare.
4. With ReLU and 8 layers of 32, set the **Learning rate** to 0.1. Read the dead-neuron count.
5. Find the smallest network that reaches 97%. Then see whether it still does at a learning rate of 0.001. (One layer of 8 with ReLU, 33 parameters, gets 99% at the rate 0.01. At 0.001 it stops at 59%.)

## Build it by hand

You will build a network whose depth, width, activation and skip connections are all settings, then run every experiment on this page. About 120 lines of NumPy. It trains five copies at once, each from its own random start, so that every number is an average and not one lucky run.

### Build 1: The menu of activations

```python
SEEDS = 5
ACTIVATIONS = {                       # function, its slope, starting-weight gain
    "none": (lambda z: z, lambda z: np.ones_like(z), 1.0),
    "sigmoid": (lambda z: 1 / (1 + np.exp(-z)), lambda z: 1 / (2 + np.exp(z) + np.exp(-z)), 1.0),
    "tanh": (np.tanh, lambda z: 1 - np.tanh(z) ** 2, 1.0),
    "relu": (lambda z: np.maximum(0, z), lambda z: (z > 0) * 1.0, 2.0),
}
```

Each entry holds the function, its slope for the backward pass, and the **gain** used to scale the starting weights: 2 for ReLU, 1 for the others.

### Build 2: Data with some wrong labels

```python
def spirals(n: int, flipped: float, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Two interleaved spiral arms; a share of the labels is wrong."""
    y = np.arange(n) % 2
    r = rng.uniform(0.15, 1, n)
    angle = r * 3 * np.pi + np.pi * y
    X = 1.7 * np.stack([r * np.cos(angle), r * np.sin(angle)], axis=1) + rng.normal(0, 0.05, (n, 2))
    y = np.where(rng.random(n) < flipped, 1 - y, y)
    return X, y[:, None].astype(float)
```

Each training label will be flipped with a chance of a tenth. In this run that makes 36 of the 300 wrong. With perfectly clean data almost any shape looks good and there is nothing to compare.

### Build 3: Count, and create

```python
def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-z))


def count(sizes: list[int]) -> int:
    return sum((a + 1) * b for a, b in zip(sizes, sizes[1:]))


class Network:
    """SEEDS copies of one network, each with its own random start, trained side by side."""

    def __init__(self, sizes: list[int], activation: str = "relu", skip: bool = False) -> None:
        rng = np.random.default_rng(0)
        self.skip = skip
        self.scale = 1 / max(1, len(sizes) - 3) ** 0.5 if skip else 1
        self.f, self.slope, gain = ACTIVATIONS[activation]
        self.W = [rng.normal(0, np.sqrt(gain / a), (SEEDS, a, b)) for a, b in zip(sizes, sizes[1:])]
        self.b = [np.zeros((SEEDS, 1, b)) for b in sizes[1:]]
```

`W` has shape `(SEEDS, a, b)`: five weight matrices stacked. NumPy's `@` multiplies each one separately. `scale` shrinks what each layer adds when there are skip connections, so that sixteen additions do not swamp the signal.

### Build 4: Forward, with an optional skip

```python
    def carries(self, i: int) -> bool:
        """Does layer i add its input to its output? Only between hidden layers of equal width."""
        return self.skip and 0 < i < len(self.W) - 1

    def forward(self, X: np.ndarray) -> np.ndarray:
        self.a, self.z = [np.broadcast_to(X, (SEEDS, *X.shape))], []
        for i, (W, b) in enumerate(zip(self.W, self.b)):
            self.z.append(self.a[-1] @ W + b)
            if i == len(self.W) - 1:
                return self.z[-1]                      # the output layer has no activation
            out = self.f(self.z[-1])
            self.a.append(self.a[-1] + self.scale * out if self.carries(i) else out)
```

The only new line in the forward pass is the last. With a skip, a hidden layer's output is its input plus its own scaled contribution. The first layer cannot do this, because it changes the width from 2 to 12, and you cannot add vectors of different sizes.

### Build 5: Backward, along both routes

```python
    def gradients(self, X: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
        at_z = (sigmoid(self.forward(X)) - y) / len(X)     # blame on the output's weighted sum
        gW, gb = [], []
        for i in reversed(range(len(self.W))):
            gW.insert(0, self.a[i].transpose(0, 2, 1) @ at_z)
            gb.insert(0, at_z.sum(axis=1, keepdims=True))
            if i > 0:
                at_a = at_z @ self.W[i].transpose(0, 2, 1)
                if self.carries(i):
                    at_a = at_a + carried
                carried = at_a
                at_z = at_a * self.slope(self.z[i - 1]) * (self.scale if self.carries(i - 1) else 1)
        return gW + gb
```

`at_z` is the blame on a layer's weighted sums, and `at_a` the blame on its input. When a layer has a skip, its input reached the loss along two routes, so the blame that arrived at its output is added on unchanged. That addition is why gradients survive depth: one of the two routes has no multiplication in it.

### Build 6: Train and score

```python
    def score(self, X: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Loss and accuracy, one number per seed."""
        z = self.forward(X)
        return (np.logaddexp(0, z) - y * z).mean(axis=(1, 2)), ((z > 0) == (y > 0.5)).mean(axis=(1, 2))


def train(net: Network, data: tuple, rate: float, steps: int = 1200, batch: int = 64) -> tuple[float, float]:
    """Adam. Returns the final training loss and the best validation accuracy, averaged over seeds."""
    X, y, X_val, y_val = data
    rng = np.random.default_rng(1)
    params = net.W + net.b
    m, v = [np.zeros_like(p) for p in params], [np.zeros_like(p) for p in params]
    best_loss, best_acc = np.full(SEEDS, np.inf), np.zeros(SEEDS)
    for t in range(1, steps + 1):
        rows = rng.integers(0, len(X), batch)
        for k, g in enumerate(net.gradients(X[rows], y[rows])):
            m[k] = 0.9 * m[k] + 0.1 * g
            v[k] = 0.999 * v[k] + 0.001 * g * g
            params[k] -= rate * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
        if t % 50 == 0:                                    # early stopping: keep the best check
            loss, acc = net.score(X_val, y_val)
            best_acc = np.where(loss < best_loss, acc, best_acc)
            best_loss = np.minimum(loss, best_loss)
    return net.score(X, y)[0].mean(), best_acc.mean()
```

This is Adam with early stopping, as in [Training in Practice](/ai/neural-networks/training-in-practice/). Every shape gets the same data, the same batches and the same number of steps.

### Build 7: Change one thing at a time

```python
rng = np.random.default_rng(0)
data = (*spirals(300, 0.1, rng), *spirals(1000, 0.0, rng))

print("1. Width: two hidden layers, ReLU, rate 0.003")
for width in (2, 4, 8, 16, 32, 64):
    sizes = [2, width, width, 1]
    loss, acc = train(Network(sizes), data, 0.003)
    print(f"   {width:3d} neurons, {count(sizes):5d} parameters: training loss {loss:.2f}, validation {acc:.0%}")

print("2. Activation: layers of 16, rate 0.003")
for name in ACTIVATIONS:
    for depth in (2, 8):
        net = Network([2] + [16] * depth + [1], name)
        g = [np.abs(w).mean() for w in net.gradients(*data[:2])[: depth + 1]]
        acc = train(net, data, 0.003)[1]
        print(f"   {name:7s} {depth} layers: first/last gradient {g[0] / g[-1]:.0e}, validation {acc:.0%}")

print("3. Depth: about 2,400 parameters each, three learning rates")
print("   layers x width   0.001  0.003  0.01")
for depth, width, skip in ((1, 575, False), (2, 46, False), (4, 27, False), (16, 12, False), (16, 12, True)):
    accs = [train(Network([2] + [width] * depth + [1], skip=skip), data, rate)[1] for rate in (0.001, 0.003, 0.01)]
    print(f"   {depth:2d} x {width:3d} {'+ skips' if skip else '       '}  " + "   ".join(f"{a:4.0%}" for a in accs))
```

Three experiments. The third is the important one, because it runs every shape at every rate.

### Check it

Run the complete program (it is under "In code"). It takes about half a minute and prints:

```text
1. Width: two hidden layers, ReLU, rate 0.003
     2 neurons,    15 parameters: training loss 0.68, validation 54%
     4 neurons,    37 parameters: training loss 0.61, validation 67%
     8 neurons,   105 parameters: training loss 0.47, validation 89%
    16 neurons,   337 parameters: training loss 0.36, validation 95%
    32 neurons,  1185 parameters: training loss 0.33, validation 99%
    64 neurons,  4417 parameters: training loss 0.32, validation 99%
2. Activation: layers of 16, rate 0.003
   none    2 layers: first/last gradient 2e-01, validation 61%
   none    8 layers: first/last gradient 2e-01, validation 61%
   sigmoid 2 layers: first/last gradient 2e-02, validation 61%
   sigmoid 8 layers: first/last gradient 3e-06, validation 61%
   tanh    2 layers: first/last gradient 2e-01, validation 88%
   tanh    8 layers: first/last gradient 2e-01, validation 98%
   relu    2 layers: first/last gradient 2e-01, validation 95%
   relu    8 layers: first/last gradient 1e-01, validation 98%
3. Depth: about 2,400 parameters each, three learning rates
   layers x width   0.001  0.003  0.01
    1 x 575           69%    95%    99%
    2 x  46           93%    99%   100%
    4 x  27           98%    98%    99%
   16 x  12           96%    97%    92%
   16 x  12 + skips   76%    98%    99%
```

Accuracies may differ by a point on your machine. The pattern should not.

- **Width**: training loss falls until 32 neurons, then flattens.
- **Activation**: `3e-06` is the vanished gradient of the deep sigmoid network.
- **Depth**: the winner changes from column to column.

**Break it on purpose.** Change ReLU's gain from `2.0` to `0.2`, so that all starting weights are about three times too small. The two-layer network in the depth table still scores 96%, 100% and 99%. The 16-layer network falls to 50% at all three rates, a coin flip. With skip connections it is unharmed, at 98% or better. Without them, each layer now shrinks the signal by the same factor, and sixteen factors multiply. Shallow networks forgive a bad start and deep ones do not.

### Take it further

1. Add leaky ReLU and GELU to `ACTIVATIONS`. Is the difference from ReLU larger than the difference between seeds? (GELU is very close to `z * s` with `s = sigmoid(1.7 * z)`, and its slope to `s + 1.7 * z * s * (1 - s)`. No: with two layers of 16, ReLU gets 95%, leaky ReLU 98% and GELU 99%, and the five ReLU starts alone lie between 89% and 99%.)
2. Print all five accuracies instead of the mean. Which shapes are unreliable, and which are merely worse? (Unreliable: 16 × 12 at the rate 0.01, where four starts reach 97% or more and one is stuck at 67%. Merely worse: 1 × 575 at 0.001, where all five lie between 67% and 70%.)
3. Set `flipped` to 0.3 for the training data, and remove early stopping: return the last accuracy and train for 6,000 steps. (1,200 steps are an early stop as well.) Now sweep the width. Can you see validation accuracy fall as the network grows? (Yes. It is highest at width 16, 84%, and falls to 77% at 128.)
4. Replace the skip's `scale` with 1, then with `1 / depth`, and train 16 and 48 layers each time. Which networks survive the extra depth at the same learning rate? (With a scale of 1, 16 layers reach 97% at the rate 0.01, and 48 layers fail at every rate. With the other two scales both depths reach 99% at 0.01.) Which scale keeps the best rate in place for large transformers is the question the CompleteP paper answers: `1 / depth`.
5. Give the 1 × 575 network rate 0.03 and three times the steps. Does it ever beat two layers? (No. It gets 98%, and two layers of 46 get more than 99% with a third of the steps.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
choose the output layer and the loss from the question
shape = a published shape for this kind of data, or 2 to 3 equal layers

repeat:
    for each candidate shape:
        for each learning rate, a factor of three apart:
            train several seeds, stopping early
        score[shape] = best mean validation score over the rates

    if training loss is high:                   double the width
    else if validation is much worse:           more data, earlier stop, weight decay
    else if one more layer beats the noise:     add it (with skips beyond about 4)
    else:                                       stop

return the smallest shape within noise of the best
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Choosing a network's layers: width, activation and depth, each measured on one small problem."""

import numpy as np

SEEDS = 5
ACTIVATIONS = {                       # function, its slope, starting-weight gain
    "none": (lambda z: z, lambda z: np.ones_like(z), 1.0),
    "sigmoid": (lambda z: 1 / (1 + np.exp(-z)), lambda z: 1 / (2 + np.exp(z) + np.exp(-z)), 1.0),
    "tanh": (np.tanh, lambda z: 1 - np.tanh(z) ** 2, 1.0),
    "relu": (lambda z: np.maximum(0, z), lambda z: (z > 0) * 1.0, 2.0),
}


def spirals(n: int, flipped: float, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Two interleaved spiral arms; a share of the labels is wrong."""
    y = np.arange(n) % 2
    r = rng.uniform(0.15, 1, n)
    angle = r * 3 * np.pi + np.pi * y
    X = 1.7 * np.stack([r * np.cos(angle), r * np.sin(angle)], axis=1) + rng.normal(0, 0.05, (n, 2))
    y = np.where(rng.random(n) < flipped, 1 - y, y)
    return X, y[:, None].astype(float)


def sigmoid(z: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-z))


def count(sizes: list[int]) -> int:
    return sum((a + 1) * b for a, b in zip(sizes, sizes[1:]))


class Network:
    """SEEDS copies of one network, each with its own random start, trained side by side."""

    def __init__(self, sizes: list[int], activation: str = "relu", skip: bool = False) -> None:
        rng = np.random.default_rng(0)
        self.skip = skip
        self.scale = 1 / max(1, len(sizes) - 3) ** 0.5 if skip else 1
        self.f, self.slope, gain = ACTIVATIONS[activation]
        self.W = [rng.normal(0, np.sqrt(gain / a), (SEEDS, a, b)) for a, b in zip(sizes, sizes[1:])]
        self.b = [np.zeros((SEEDS, 1, b)) for b in sizes[1:]]

    def carries(self, i: int) -> bool:
        """Does layer i add its input to its output? Only between hidden layers of equal width."""
        return self.skip and 0 < i < len(self.W) - 1

    def forward(self, X: np.ndarray) -> np.ndarray:
        self.a, self.z = [np.broadcast_to(X, (SEEDS, *X.shape))], []
        for i, (W, b) in enumerate(zip(self.W, self.b)):
            self.z.append(self.a[-1] @ W + b)
            if i == len(self.W) - 1:
                return self.z[-1]                      # the output layer has no activation
            out = self.f(self.z[-1])
            self.a.append(self.a[-1] + self.scale * out if self.carries(i) else out)

    def gradients(self, X: np.ndarray, y: np.ndarray) -> list[np.ndarray]:
        at_z = (sigmoid(self.forward(X)) - y) / len(X)     # blame on the output's weighted sum
        gW, gb = [], []
        for i in reversed(range(len(self.W))):
            gW.insert(0, self.a[i].transpose(0, 2, 1) @ at_z)
            gb.insert(0, at_z.sum(axis=1, keepdims=True))
            if i > 0:
                at_a = at_z @ self.W[i].transpose(0, 2, 1)
                if self.carries(i):
                    at_a = at_a + carried
                carried = at_a
                at_z = at_a * self.slope(self.z[i - 1]) * (self.scale if self.carries(i - 1) else 1)
        return gW + gb

    def score(self, X: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Loss and accuracy, one number per seed."""
        z = self.forward(X)
        return (np.logaddexp(0, z) - y * z).mean(axis=(1, 2)), ((z > 0) == (y > 0.5)).mean(axis=(1, 2))


def train(net: Network, data: tuple, rate: float, steps: int = 1200, batch: int = 64) -> tuple[float, float]:
    """Adam. Returns the final training loss and the best validation accuracy, averaged over seeds."""
    X, y, X_val, y_val = data
    rng = np.random.default_rng(1)
    params = net.W + net.b
    m, v = [np.zeros_like(p) for p in params], [np.zeros_like(p) for p in params]
    best_loss, best_acc = np.full(SEEDS, np.inf), np.zeros(SEEDS)
    for t in range(1, steps + 1):
        rows = rng.integers(0, len(X), batch)
        for k, g in enumerate(net.gradients(X[rows], y[rows])):
            m[k] = 0.9 * m[k] + 0.1 * g
            v[k] = 0.999 * v[k] + 0.001 * g * g
            params[k] -= rate * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
        if t % 50 == 0:                                    # early stopping: keep the best check
            loss, acc = net.score(X_val, y_val)
            best_acc = np.where(loss < best_loss, acc, best_acc)
            best_loss = np.minimum(loss, best_loss)
    return net.score(X, y)[0].mean(), best_acc.mean()


def main() -> None:
    rng = np.random.default_rng(0)
    data = (*spirals(300, 0.1, rng), *spirals(1000, 0.0, rng))

    print("1. Width: two hidden layers, ReLU, rate 0.003")
    for width in (2, 4, 8, 16, 32, 64):
        sizes = [2, width, width, 1]
        loss, acc = train(Network(sizes), data, 0.003)
        print(f"   {width:3d} neurons, {count(sizes):5d} parameters: training loss {loss:.2f}, validation {acc:.0%}")

    print("2. Activation: layers of 16, rate 0.003")
    for name in ACTIVATIONS:
        for depth in (2, 8):
            net = Network([2] + [16] * depth + [1], name)
            g = [np.abs(w).mean() for w in net.gradients(*data[:2])[: depth + 1]]
            acc = train(net, data, 0.003)[1]
            print(f"   {name:7s} {depth} layers: first/last gradient {g[0] / g[-1]:.0e}, validation {acc:.0%}")

    print("3. Depth: about 2,400 parameters each, three learning rates")
    print("   layers x width   0.001  0.003  0.01")
    for depth, width, skip in ((1, 575, False), (2, 46, False), (4, 27, False), (16, 12, False), (16, 12, True)):
        accs = [train(Network([2] + [width] * depth + [1], skip=skip), data, rate)[1] for rate in (0.001, 0.003, 0.01)]
        print(f"   {depth:2d} x {width:3d} {'+ skips' if skip else '       '}  " + "   ".join(f"{a:4.0%}" for a in accs))


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Tabular networks.** RealMLP, one of the strongest default networks for tables, is three hidden layers of 256. The effort went into preprocessing, the learning-rate schedule and regularisation.
- **Transformers.** Every block contains a two-layer network of the kind on this page, traditionally four times as wide inside as out. [The Transformer](/ai/transformers/transformer-architecture/) covers how its own shape is chosen.
- **Convolutional networks.** Families such as ResNet-18, 50 and 152 are one design at several depths, and you pick by budget.
- **LSTMs.** Two or three layers were typical for years, with the width set by the compute available ([LSTM and GRU](/ai/neural-networks/lstm-and-gru/)).

## The papers

One result on what depth can do, one on size and overfitting, one on good defaults, and three on carrying choices from small models to large ones.

{% include paper.html id="telgarsky-2016" %}

{% include paper.html id="nakkiran-2019" %}

{% include paper.html id="holzmuller-2024" %}

{% include paper.html id="yang-2022" %}

{% include paper.html id="dey-2025" %}

{% include paper.html id="wang-2026" %}

## Limits

- **These numbers come from one toy problem.** The mechanisms carry over: vanishing slopes, bottlenecks, the link between shape and learning rate. The exact widths do not.
- **There is no theory that returns a shape.** The guidance is experience plus measurement, and good practitioners disagree about it.
- **Shape is rarely what is holding you back.** Better data, a tuned learning rate or a pretrained model usually buys more than another layer.
- **Research at scale is expensive to check.** Many claims about very large models rest on a single run, sometimes with settings tuned for one side only.

## Check yourself

<details class="check">
<summary>A network has 10 inputs, two hidden layers of 100 and 3 outputs. How many parameters, and what happens to the count if you double the width?</summary>
<p><code>11 × 100 + 101 × 100 + 101 × 3 = 11,503</code>. At width 200 it is <code>11 × 200 + 201 × 200 + 201 × 3 = 43,003</code>, almost four times as many, because the middle term grows with the square of the width.</p>
</details>

<details class="check">
<summary>Training loss is high and stays high. A colleague suggests dropout. What do you do?</summary>
<p>Not dropout: that fights memorising, and this network cannot even fit its training data. Tune the learning rate first. If the training loss is still high, widen the layers.</p>
</details>

<details class="check">
<summary>You compare 3 layers with 12 layers at a learning rate of 0.001, and 12 layers win. What have you shown?</summary>
<p>That 12 layers do better <em>at 0.001</em>. In this page's table a 16-layer network also beats a single wide layer at that rate and loses to it at 0.01. Search the rate for each shape, over several seeds, and compare the best with the best.</p>
</details>

<details class="check">
<summary>Why does a sigmoid work well at the output and badly in the eighth hidden layer from the end?</summary>
<p>At the output its slope is met once, and cross-entropy cancels it. Deep inside, the blame has been multiplied by a slope of at most 0.25 for every sigmoid it passed, so almost nothing arrives.</p>
</details>

<details class="check">
<summary>Your 20-layer network fits worse than your 4-layer one, on the training data. Is it too big?</summary>
<p>No. A network that is too big fits the training data <em>better</em>. This is a training problem: add skip connections and normalisation, check the starting weights, and tune the learning rate again.</p>
</details>
