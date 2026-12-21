---
title: "Training in Practice"
description: "Backpropagation gives you gradients; getting a network to train well takes a handful of habits. Mini-batches, sensible starting weights, watching two loss curves, and knowing when to stop."
level: Intermediate
time: 20 min
prereqs:
  - /ai/neural-networks/backpropagation/
  - /ai/ml/learning-from-data/
next:
  - /ai/neural-networks/convolutional-networks/
papers:
  - kingma-2014
  - srivastava-2014
---

## The problem

The XOR network on the last page sometimes trained and sometimes got stuck, depending on a random seed. Scale that up to millions of weights and the question becomes practical: what do people do so that training works reliably, and how do they know when it has gone wrong?

## Building the idea

### Step 1: The training loop

Shuffle the data. Take a **mini-batch** (say 32 examples), run forward, compute the loss, run backward, update the weights. One pass over all the data is an **epoch**. Repeat for many epochs.

### Step 2: Start with the right-sized random weights

All zeros: every neuron in a layer computes the same thing and receives the same gradient, so they never differ. Too large: activations saturate or explode. The fix is to scale the random starting weights by the number of inputs to the layer (for ReLU, standard deviation `sqrt(2 / inputs)`, called He initialisation), so the signal keeps roughly the same size as it passes through each layer.

### Step 3: Watch two curves

Plot the loss on the training set and on a held-out **validation** set after every epoch. Both falling: keep going. Training falling, validation rising: the network has started memorising ([Learning from Data](/ai/ml/learning-from-data/)). In the program, validation loss bottoms out at epoch 362 and then climbs from 0.19 to 0.25 while training loss keeps dropping to 0.03.

### Step 4: Stop early

Keep the weights from the epoch with the best validation loss. **Early stopping** is the cheapest regulariser there is.

### Step 5: Other ways to resist memorising

**Weight decay**: shrink every weight slightly at each step, so only weights that keep earning their place stay large. **Dropout**: during training, switch off a random fraction of neurons on each step, so the network cannot rely on any single one; at test time use them all. **More data**, real or augmented (flipped, cropped, paraphrased), beats all of them.

### Step 6: Keep signals well-scaled inside the network

**Normalisation** layers rescale activations to a standard range as they flow, which lets you use higher learning rates and deeper stacks. Batch normalisation is common in vision; transformers use **layer normalisation**, which you will meet in [The Transformer](/ai/transformers/transformer-architecture/).

### Step 7: The optimiser and its one important knob

Use Adam ([Gradient Descent](/ai/math/gradient-descent/)). Try learning rates a factor of three apart (0.0001, 0.0003, 0.001, 0.003) and pick by validation loss. It matters more than any other setting. Large models also warm the rate up from zero over the first steps and decay it later; that is all this track says about schedules.

### Step 8: A debugging order

First make the network overfit a tiny batch (if it cannot memorise 8 examples, there is a bug). Then train on everything and watch both curves. Then regularise only if the gap between them demands it.

## The papers

{% include paper.html id="srivastava-2014" %}

**The idea.** Randomly silence neurons during training. Each step trains a different thinned network; at test time you get, in effect, the average of them all, which is the ensemble idea from random forests ([Decision Trees and Random Forests](/ai/ml/trees-and-forests/)) at no extra cost.

**What to read.** Sections 1, 2 and 4; figure 1 is the whole idea.

{% include paper.html id="kingma-2014" %}

**The idea.** Keep a running average of each parameter's gradient (momentum) and of its squared gradient (scale), and divide one by the root of the other. Each parameter gets its own effective step size.

**What to read.** Algorithm 1 on page 2. Skip the convergence proof.

**What it changed.** It became the default optimiser. Its variant AdamW trains essentially every LLM.

## Try it yourself

{% include viz.html type="training-curves" %}

This trains a real network in your browser: two hidden layers, ReLU, Adam, mini-batches of 32, on a hundred points from two interleaved spirals. The left plot shades each spot by the network's current guess; the right plot is the training loss (amber) and the validation loss (rose), with a teal dot at the best validation epoch so far. Change any setting and press Play.

1. Choose All zeros. Nothing learns. Why not? (Hint: what is different between two hidden neurons that start with the same weights?)
2. Choose the Too high learning rate. The loss jumps, then stalls near 0.7, the cost of guessing 50%.
3. Set label noise to 30% and width to 64: validation loss turns upwards while training loss keeps falling. Now turn weight decay on and compare.
4. Set width to 4. Training loss stays high: the boundary cannot curl enough.

## Getting the data ready

- **Standardise the inputs** ([Preparing Data](/ai/ml/preparing-data/)). Networks train poorly when inputs are far from the range −1 to 1; the program divides its coordinates by 3.5 for this reason.
- **Shuffle every epoch.** If the rows arrive sorted by class, each batch pushes the weights in one direction and training oscillates.
- **Feed mini-batches.** A **mini-batch** is a small random group of rows used for one update. Sizes of 16 to 256 are typical: large enough for a steady gradient, small enough for many updates per pass.
- **Hold out a validation set** before training starts. Early stopping on this page depends on it, and it must not overlap the test set.
- **More data beats a cleverer network.** If the training curve and the validation curve are far apart, collect more examples or augment them ([Convolutional Networks](/ai/neural-networks/convolutional-networks/)) before adding layers.

## Build it by hand

**What you will have at the end.** A real training run: a network with two hidden layers and a hand-written backward pass, mini-batches, a validation set, and the moment where more training starts to hurt.

**Before you start.** [Backpropagation](/ai/neural-networks/backpropagation/) and [Learning from Data](/ai/ml/learning-from-data/). [NumPy for this track](/ai/math/numpy/), builds 4, 6 and 7.

### Build 1: A problem that needs a network

```python
def spirals(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Two interleaved spiral arms: no straight line separates them."""
    t = rng.uniform(0.5, 3.5, n)
    arm = rng.integers(0, 2, n)
    angle = t * 2.0 + arm * np.pi
    X = np.column_stack([t * np.cos(angle), t * np.sin(angle)]) / 3.5 + rng.normal(0, 0.06, (n, 2))
    return X, arm
```

Two spiral arms wound round each other. No line separates them, and no small set of hand-made features does either.

### Build 2: The network and its forward pass

```python
class MLP:
    def __init__(self, sizes: list[int], rng: np.random.Generator) -> None:
        # He initialisation: scale by sqrt(2 / inputs) so signals neither die nor blow up.
        self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
        self.b = [np.zeros(b) for b in sizes[1:]]

    def forward(self, X: np.ndarray) -> tuple[np.ndarray, list[np.ndarray]]:
        acts = [X]
        for W, b in zip(self.W[:-1], self.b[:-1]):
            acts.append(np.maximum(0, acts[-1] @ W + b))          # ReLU
        logits = acts[-1] @ self.W[-1] + self.b[-1]
        return 1 / (1 + np.exp(-logits[:, 0])), acts              # P(class 1)
```

`sizes` such as `[2, 64, 64, 1]` means 2 inputs, two hidden layers of 64, one output. The starting weights are random, scaled by `sqrt(2 / inputs)`: large enough that signals do not fade as they pass through the layers, small enough that they do not blow up. This recipe is called **He initialisation**. Each hidden layer is a matrix product followed by `np.maximum(0, ...)`, the **ReLU** activation, which passes positive numbers and zeroes negative ones. The last layer's raw output is called a **logit**; the sigmoid turns it into a probability. `acts` keeps every layer's output because the backward pass needs them.

### Build 3: The backward pass, by hand

[Backpropagation](/ai/neural-networks/backpropagation/)'s engine tracked one number at a time. Here the same chain rule is written out for whole layers.

```python
    def step(self, X: np.ndarray, y: np.ndarray, lr: float) -> None:
        p, acts = self.forward(X)
        delta = ((p - y) / len(y))[:, None]                       # gradient at the output
        for i in reversed(range(len(self.W))):
            grad_W, grad_b = acts[i].T @ delta, delta.sum(0)
            if i > 0:                                             # pass the blame back a layer
                delta = (delta @ self.W[i].T) * (acts[i] > 0)
            self.W[i] -= lr * grad_W
            self.b[i] -= lr * grad_b
```

`delta` is the blame at the current layer, one row per example. At the output it is `p - y`, as in logistic regression. For each layer, going backwards: the gradient for its weights is the layer's inputs times the blame (`acts[i].T @ delta`); then the blame is handed to the layer below through the same weights (`delta @ W.T`) and switched off wherever the ReLU was off (`acts[i] > 0`). Then the weights step downhill.

### Build 4: Measure on data it did not train on

```python
def loss_and_accuracy(model: MLP, X: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    p, _ = model.forward(X)
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))), float(np.mean((p > 0.5) == y))
```

`np.clip` keeps probabilities away from exactly 0 and 1 so the logarithm stays finite.

### Build 5: Realistic data: small and noisy

```python
rng = np.random.default_rng(0)
X_train, y_train = spirals(100, rng)            # a small training set...
noisy = rng.random(100) < 0.15                  # ...with 15% wrong labels, like real data
y_train = np.where(noisy, 1 - y_train, y_train)
X_val, y_val = spirals(200, rng)                # held back: never trained on
model = MLP([2, 64, 64, 1], rng)
```

A hundred training points with 15% of the labels wrong, and two hundred clean points held back as a **validation set**: data the model never trains on, used to watch how it is really doing.

### Build 6: The training loop

```python
best_val, best_epoch = float("inf"), 0
for epoch in range(1, 2001):
    order = rng.permutation(len(y_train))       # new shuffle each epoch
    for start in range(0, len(order), 32):      # mini-batches of 32
        batch = order[start:start + 32]
        model.step(X_train[batch], y_train[batch], lr=0.1)
    train_loss, _ = loss_and_accuracy(model, X_train, y_train)
    val_loss, val_acc = loss_and_accuracy(model, X_val, y_val)
    if val_loss < best_val:
        best_val, best_epoch = val_loss, epoch
    if epoch in (1, 100, 300, 2000):
        print(f"epoch {epoch:4d} train loss={train_loss:.3f} val loss={val_loss:.3f} val accuracy={val_acc:.2f}")
print(f"validation loss was lowest at epoch {best_epoch}: stop there (early stopping)")
```

Each epoch shuffles the data and feeds it in **mini-batches** of 32. A gradient from 32 examples is a noisy estimate of the full gradient, but it is cheap, so the weights get many updates per pass. Using mini-batches is called **stochastic gradient descent** (SGD). After each epoch the loop measures the loss on both sets and remembers when validation loss was lowest.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
epoch    1 train loss=0.646 val loss=0.660 val accuracy=0.52
epoch  100 train loss=0.362 val loss=0.371 val accuracy=0.89
epoch  300 train loss=0.176 val loss=0.193 val accuracy=0.93
epoch 2000 train loss=0.031 val loss=0.253 val accuracy=0.90
validation loss was lowest at epoch 362: stop there (early stopping)
```

Training loss falls all the way down. Validation loss falls, then rises. After the turning point the network is memorising the wrong labels in its training set. Stopping at the turning point is **early stopping**.

**Break it on purpose.** Change `self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]` to `self.W = [np.zeros((a, b)) for a, b in zip(sizes, sizes[1:])]` and run it again. These lines change:

```text
epoch    1 train loss=0.693 val loss=0.693 val accuracy=0.51
epoch  100 train loss=0.692 val loss=0.693 val accuracy=0.51
epoch  300 train loss=0.692 val loss=0.693 val accuracy=0.51
epoch 2000 train loss=0.693 val loss=0.693 val accuracy=0.51
validation loss was lowest at epoch 92: stop there (early stopping)
```

With every weight at zero, every hidden unit outputs zero, the blame passed back is zero, and nothing ever changes: the loss sits at 0.693 for 2,000 epochs. Random starting weights are not a detail; identical units receive identical gradients and can never become different from each other.

### Take it further

- Add **dropout**: during training, zero a random half of each hidden layer's outputs and double the rest. Does validation loss turn upwards later?
- Add **weight decay**: subtract a small multiple of each weight at every step.
- Replace the plain update with **Adam**: keep a running average of each weight's gradient and of its square, and divide one by the root of the other. The tiny GPT ([Build a GPT from Scratch](/ai/transformers/build-a-gpt/)) has the six lines.
- Save the weights at the best validation epoch and report accuracy from those.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
initialise weights at random, scaled by layer size
best = infinity
for each epoch:
    shuffle the training data
    for each mini-batch:
        loss = forward(batch)
        gradients = backward(loss)
        update weights with the optimiser
    val = loss on the validation set
    if val < best:
        best = val; save the weights
    else if val has not improved for `patience` epochs:
        stop
restore the saved weights
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Training a small network with mini-batches, a validation set and early stopping."""
import numpy as np

def spirals(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Two interleaved spiral arms: no straight line separates them."""
    t = rng.uniform(0.5, 3.5, n)
    arm = rng.integers(0, 2, n)
    angle = t * 2.0 + arm * np.pi
    X = np.column_stack([t * np.cos(angle), t * np.sin(angle)]) / 3.5 + rng.normal(0, 0.06, (n, 2))
    return X, arm

class MLP:
    def __init__(self, sizes: list[int], rng: np.random.Generator) -> None:
        # He initialisation: scale by sqrt(2 / inputs) so signals neither die nor blow up.
        self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
        self.b = [np.zeros(b) for b in sizes[1:]]

    def forward(self, X: np.ndarray) -> tuple[np.ndarray, list[np.ndarray]]:
        acts = [X]
        for W, b in zip(self.W[:-1], self.b[:-1]):
            acts.append(np.maximum(0, acts[-1] @ W + b))          # ReLU
        logits = acts[-1] @ self.W[-1] + self.b[-1]
        return 1 / (1 + np.exp(-logits[:, 0])), acts              # P(class 1)

    def step(self, X: np.ndarray, y: np.ndarray, lr: float) -> None:
        p, acts = self.forward(X)
        delta = ((p - y) / len(y))[:, None]                       # gradient at the output
        for i in reversed(range(len(self.W))):
            grad_W, grad_b = acts[i].T @ delta, delta.sum(0)
            if i > 0:                                             # pass the blame back a layer
                delta = (delta @ self.W[i].T) * (acts[i] > 0)
            self.W[i] -= lr * grad_W
            self.b[i] -= lr * grad_b

def loss_and_accuracy(model: MLP, X: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    p, _ = model.forward(X)
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))), float(np.mean((p > 0.5) == y))

def main() -> None:
    rng = np.random.default_rng(0)
    X_train, y_train = spirals(100, rng)            # a small training set...
    noisy = rng.random(100) < 0.15                  # ...with 15% wrong labels, like real data
    y_train = np.where(noisy, 1 - y_train, y_train)
    X_val, y_val = spirals(200, rng)                # held back: never trained on
    model = MLP([2, 64, 64, 1], rng)

    best_val, best_epoch = float("inf"), 0
    for epoch in range(1, 2001):
        order = rng.permutation(len(y_train))       # new shuffle each epoch
        for start in range(0, len(order), 32):      # mini-batches of 32
            batch = order[start:start + 32]
            model.step(X_train[batch], y_train[batch], lr=0.1)
        train_loss, _ = loss_and_accuracy(model, X_train, y_train)
        val_loss, val_acc = loss_and_accuracy(model, X_val, y_val)
        if val_loss < best_val:
            best_val, best_epoch = val_loss, epoch
        if epoch in (1, 100, 300, 2000):
            print(f"epoch {epoch:4d} train loss={train_loss:.3f} val loss={val_loss:.3f} val accuracy={val_acc:.2f}")
    print(f"validation loss was lowest at epoch {best_epoch}: stop there (early stopping)")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
epoch    1 train loss=0.646 val loss=0.660 val accuracy=0.52
epoch  100 train loss=0.362 val loss=0.371 val accuracy=0.89
epoch  300 train loss=0.176 val loss=0.193 val accuracy=0.93
epoch 2000 train loss=0.031 val loss=0.253 val accuracy=0.90
validation loss was lowest at epoch 362: stop there (early stopping)
```

Read the four lines as the story of a training run. At epoch 1 the network is guessing. By epoch 300 both losses have fallen together and 93% of the validation points are right. By epoch 2000 the training loss is down to 0.031, but the validation loss has climbed back to 0.253 and accuracy has slipped to 90%: with 15% of the training labels wrong, the only way to keep lowering the training loss is to memorise those wrong labels. The last line is early stopping: keep the weights from epoch 362, where validation loss was lowest.

In practice you would write the same loop with a library such as PyTorch, which does the backward pass for you. This fragment is not run on this site, but each line maps onto the program above:

```python
# The same loop in PyTorch (not run on this site).
model = torch.nn.Sequential(
    torch.nn.Linear(2, 64), torch.nn.ReLU(),
    torch.nn.Linear(64, 64), torch.nn.ReLU(),
    torch.nn.Linear(64, 1))
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=0.01)
for x, y in loader:                      # mini-batches
    loss = torch.nn.functional.binary_cross_entropy_with_logits(model(x)[:, 0], y)
    optimizer.zero_grad()                # reset gradients
    loss.backward()                      # backpropagation
    optimizer.step()                     # update
```

## Where it shows up

- **Every training run**, from a laptop experiment to a frontier LLM, is this loop. The dashboards engineers watch (Weights & Biases, TensorBoard) are the two curves.
- **Fine-tuning** ([Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)) is the same loop with a small learning rate and early stopping.

## Limits

- Much of this is craft backed by experiment, not theory. Defaults change every few years.
- Validation loss only guards against the overfitting your validation set can detect.
- At LLM scale a single run costs millions, so you cannot try many settings. Small-scale experiments and scaling rules stand in.

## Check yourself

<details class="check">
<summary>Why does initialising every weight to zero prevent learning in a hidden layer?</summary>
<p>All neurons compute the same output and get the same gradient, so they stay identical forever: the layer behaves like a single neuron.</p>
</details>

<details class="check">
<summary>Training loss 0.03, validation loss rising. Name two things to try.</summary>
<p>Stop earlier (keep the best checkpoint); add weight decay or dropout; get more data; shrink the model.</p>
</details>

<details class="check">
<summary>Your network cannot fit even eight training examples. Is this an overfitting problem?</summary>
<p>No. It is a bug or a far too low learning rate. A working network can always memorise eight examples.</p>
</details>

<details class="check">
<summary>What does dropout have in common with a random forest?</summary>
<p>Both average many differently-perturbed models so their individual errors cancel.</p>
</details>
