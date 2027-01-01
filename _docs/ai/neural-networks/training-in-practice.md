---
title: "Training in Practice"
description: "Backpropagation gives you gradients; getting a network to train well takes a handful of habits. Mini-batches, sensible starting weights, watching two loss curves, and knowing when to stop."
level: Intermediate
time: 25 min
prereqs:
  - /ai/neural-networks/backpropagation-in-numpy/
  - /ai/ml/learning-from-data/
next:
  - /ai/neural-networks/choosing-layers/
  - /ai/neural-networks/convolutional-networks/
  - /ai/pytorch/tensors/
papers:
  - kingma-2014
  - srivastava-2014
  - wightman-2021
---

## The problem

Backpropagation hands you the gradients. It does not hand you a network that trains.

The XOR network in [Build an Autograd Engine](/ai/neural-networks/autograd/) reached a loss of 0.006. Change its random seed and it may get stuck. Make its starting weights ten times larger and it hardly learns at all, because every `tanh` then sits on a flat end of its curve. And when the training loss does go down, that still does not mean the network works: the program on this page drives its training loss to 0.03 while getting *worse* on data it has not seen.

Scale that up to millions of weights and days of compute. What do practitioners do so that training reliably works, and how do they tell, early, that it has not?

The answer is a handful of habits. Each one exists because of a specific way training fails without it.

## Building the idea

### Step 1: The loop, and why batches

Shuffle the data. Take a **mini-batch** of, say, 32 examples. Run them forward, compute the loss, run backward, update the weights. One pass over all the data is an **epoch**. Repeat for many epochs.

Why 32, and not the whole dataset per step, or one example? The gradient from a batch is an *estimate* of the gradient over all the data. Its error shrinks only with the square root of the batch size ([Averages, Spread and Estimates](/ai/math/spread-and-estimates/)): a hundred times more examples buys a gradient ten times more accurate, at a hundred times the cost. Many cheap, noisy steps make faster progress than a few exact ones. One example at a time is the noisiest of all and wastes hardware that can process a batch in parallel.

### Step 2: Start with the right-sized random weights

**Not zero.** If every weight starts at zero, every neuron in a layer computes the same output and receives the same gradient. They change in lockstep and stay identical for ever. A layer of 64 identical neurons is one neuron. With zeros it is worse still: a ReLU layer then outputs only zeros, and no gradient comes back through zero weights. The experiment below shows both cases. From zeros the loss does not move in 2,000 epochs.

**Not too big or too small.** Each layer multiplies the size of the signal passing through it by some factor. Suppose that factor is 1.5. After 50 layers the signal is 1.5⁵⁰, over 600 million times larger. The gradients grow in the same way, so the first step throws the weights far away, and the next forward pass overflows. Suppose it is 0.5. After 50 layers it is 0.5⁵⁰, about 10⁻¹⁵, and nothing is left. The same happens to gradients on the way back.

The fix is to choose the spread of the starting weights so that the factor is about 1. For ReLU layers that means random values with standard deviation `sqrt(2 / inputs)`, where `inputs` is the number of inputs to the layer. This is **He initialisation**. More inputs means more terms in each sum, and a sum of n random terms spreads by √n, so each weight starts smaller ([Averages, Spread and Estimates](/ai/math/spread-and-estimates/)). The 2 makes up for the half of the signal that ReLU removes.

### Step 3: Watch two curves

A falling training loss tells you the network is fitting the data it is shown. It cannot tell you whether the network is learning the pattern or memorising the examples ([Learning from Data](/ai/ml/learning-from-data/)). So hold back some data, the **validation set**, never train on it, and plot the loss on both after every epoch.

The program trains on 100 points, some with deliberately wrong labels:

```text
epoch  100 train loss=0.362 val loss=0.371 val accuracy=0.89
epoch  300 train loss=0.176 val loss=0.193 val accuracy=0.93
epoch 2000 train loss=0.031 val loss=0.253 val accuracy=0.90
```

Up to epoch 300 both curves fall together: the network is learning the pattern. By epoch 2,000 the training loss has dropped to 0.03 and the validation loss has *risen* from 0.19 to 0.25. The network has spent 1,700 epochs memorising the wrong labels in its training set, and each one it memorises makes it a little worse on everything else.

The gap between the two curves is the single most informative thing you can look at during training.

### Step 4: Stop early

So stop where the validation loss is lowest, epoch 362 here, and keep those weights. This is **early stopping**. It costs nothing and it is the first defence against memorising. You know the lowest point only afterwards. So save the weights at every new best, and stop when no new best has come for a while, say 100 epochs. That waiting time is called the **patience**. Here it ends the run at epoch 462 and gives you the weights of epoch 362.

### Step 5: Other ways to resist memorising

**Weight decay.** Shrink every weight by a tiny fraction at each step. A weight stays large only if the gradient keeps pushing it back. Memorising single examples needs large, specific weights, and those are the ones that fade.

**Dropout.** On each training step, switch off a random fraction of the neurons. The network cannot depend on any one neuron being there, so it spreads what it knows across many. At test time all neurons are used. To keep the sums in the next layer at their usual size, the neurons that stay on are scaled up during training: with half of them off, the others count double.

**More data.** Real, or made by altering what you have: flipped and cropped images, paraphrased sentences. This beats every other method, because it attacks the cause. Memorising is harder when there is more to memorise.

### Step 6: Keep the signals well-scaled as you go

Good starting weights keep the signal's size steady at step zero. Once the weights start changing, nothing keeps it there. A **normalisation** layer does: it rescales the values flowing through it to a standard size, every time, whatever the weights have become.

That allows higher learning rates and much deeper stacks. Batch normalisation is common in vision. Transformers use **layer normalisation**, which you will meet in [The Transformer](/ai/transformers/transformer-architecture/).

### Step 7: The optimiser and its one important dial

Use Adam ([Gradient Descent](/ai/math/gradient-descent/)). It gives each weight its own step size, and its defaults work for most problems. In a library, take the variant **AdamW**. It is Adam with the weight decay of Step 5: each step first shrinks every weight by a tiny fraction, and then takes Adam's step. The shrinking must stay outside Adam. If you add it to the gradient, Adam divides it by the usual size of that gradient, and the weights with large gradients hardly shrink.

The one setting you must tune is the learning rate. Too low and training crawls. Too high and the loss jumps about or explodes. Try values a factor of three apart, such as 0.0001, 0.0003, 0.001 and 0.003, and choose by validation loss. Nothing else you can set matters as much.

Large models also raise the rate gradually from zero over the first steps, then lower it later. Such a plan is called a **schedule**. [Training](/ai/pytorch/training/) uses one, and [Pre-training](/ai/capstone/pre-training/) compares three.

### Step 8: An order for debugging

When a network will not train, do not start by adjusting settings. Work in this order.

1. **Overfit a tiny batch.** Train on eight examples only. A working network memorises them perfectly within seconds. If yours cannot, the learning rate is far off, or there is a bug in the model, the loss or the data. Find that first. No other setting will fix it.
2. **Train on everything and watch both curves.**
3. **Regularise only if the gap demands it.** If the two curves stay together, memorising is not your problem, and dropout will only slow you down.

## What people get wrong

- **"The training loss is going down, so it is working."** It is fitting the training set. Only held-out data tells you whether it has learned anything general.
- **"Train as long as you can afford."** Past the turning point, more training makes the model worse.
- **"Initialisation is a detail."** All zeros never learns at all, and a spread that is off by a modest factor per layer explodes or vanishes in a deep network.
- **"A bigger batch gives a better model."** It gives a less noisy gradient at proportionally higher cost per step. Some noise even helps.
- **"When training fails, add regularisation."** Regularisation treats memorising. If the network cannot fit eight examples, the problem is a bug or too little capacity.
- **"The validation set is untouched data."** Every decision you make by looking at it leaks a little of it into the model. That is why a third set, the test set, is kept for the very end.

## Try it yourself

{% include viz.html type="training-curves" %}

This trains a real network in your browser: two hidden layers, ReLU, Adam, mini-batches of 32, on a hundred points from two interleaved spirals. The left plot shades each spot by the network's current guess; the right plot is the training loss (amber) and the validation loss (rose), with a teal dot at the best validation epoch so far. Change any setting and press Play.

1. Choose All zeros. Nothing learns. Why not? (Hint: on its way back to a hidden neuron, the blame is multiplied by a weight.)
2. Put the initialisation back to Scaled and choose the Too high learning rate. The loss jumps, then stalls near 0.7, the cost of guessing 50%.
3. Put the rate back to Good, and set label noise to 30% and width to 64: validation loss turns upwards while training loss keeps falling. Now turn weight decay on and compare.
4. Put label noise back to 15%, turn weight decay off and set width to 4. Training loss stays high: the boundary cannot curl enough.

## Getting the data ready

- **Standardise the inputs** ([Preparing Data](/ai/ml/preparing-data/)). Networks train poorly when inputs are far from the range −1 to 1; the program divides its coordinates by 3.5 for this reason.
- **Shuffle every epoch.** If the rows arrive sorted by class, each batch pushes the weights in one direction and training oscillates.
- **Feed mini-batches.** A **mini-batch** is a small random group of rows used for one update. Sizes of 16 to 256 are typical: large enough for a steady gradient, small enough for many updates per pass.
- **Hold out a validation set** before training starts. Early stopping on this page depends on it, and it must not overlap the test set.
- **More data beats a cleverer network.** If the training curve and the validation curve are far apart, collect more examples or augment them ([Convolutional Networks](/ai/neural-networks/convolutional-networks/)) before adding layers.

## Build it by hand

**What you will have at the end.** A real training run: a network with two hidden layers and a hand-written backward pass, mini-batches, a validation set, and the moment where more training starts to hurt.

**Before you start.** [Backpropagation for Whole Layers](/ai/neural-networks/backpropagation-in-numpy/) and [Learning from Data](/ai/ml/learning-from-data/). [NumPy for this track](/ai/math/numpy/), builds 4, 6 and 7.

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

This is the backward pass you wrote in [Backpropagation for Whole Layers](/ai/neural-networks/backpropagation-in-numpy/), as one loop. `delta` is what you called `d_Z`. Before you read it, point at the three moves: blame the weights, hand it back, through the bend.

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

`delta` is the blame at the current layer, one row per example. At the output it is `p - y`, as in logistic regression, and the matrix expressions below are the ones built up in [The Gradient of a Layer](/ai/math/gradient-of-a-layer/). For each layer, going backwards: the gradient for its weights is the layer's inputs times the blame (`acts[i].T @ delta`); then the blame is handed to the layer below through the same weights (`delta @ W.T`) and switched off wherever the ReLU was off (`acts[i] > 0`). Then the weights step downhill.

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
noisy = rng.random(100) < 0.15                  # ...each label wrong with a chance of 15%
y_train = np.where(noisy, 1 - y_train, y_train)
X_val, y_val = spirals(200, rng)                # held back: never trained on
model = MLP([2, 64, 64, 1], rng)
```

A hundred training points, and two hundred clean points held back as a **validation set**: data the model never trains on, used to watch how it is really doing. Each training label is flipped with a chance of 15%, because real data has wrong labels too. In this run 10 of the 100 are wrong.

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

Training loss falls to 0.03 in the end. Validation loss falls, then rises. Print every epoch, and you will see both of them jump on the way: at epoch 800 the training loss is back at 0.78. The rate of 0.1 is high for batches this small. With 0.01 the jumps are gone, and the run takes longer. After the turning point the network is memorising the wrong labels in its training set. Stopping at the turning point is **early stopping**.

**Break it on purpose.** Change `self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]` to `self.W = [np.zeros((a, b)) for a, b in zip(sizes, sizes[1:])]` and run it again. These lines change:

```text
epoch    1 train loss=0.693 val loss=0.693 val accuracy=0.51
epoch  100 train loss=0.692 val loss=0.693 val accuracy=0.51
epoch  300 train loss=0.692 val loss=0.693 val accuracy=0.51
epoch 2000 train loss=0.693 val loss=0.693 val accuracy=0.51
validation loss was lowest at epoch 92: stop there (early stopping)
```

With every weight at zero, every hidden unit outputs zero, the blame passed back is zero, and only the bias of the last layer ever moves: the loss sits at 0.693 for 2,000 epochs. Now write `np.full((a, b), 0.1)` in place of `np.zeros((a, b))`. This time blame comes back, but identical units receive identical gradients and can never become different from each other. The training loss stops at 0.53, and 60% of the validation points are right. Random starting weights are not a detail.

### Take it further

- Add **dropout**: during training, zero a random half of each hidden layer's outputs and double the rest. Does validation loss turn upwards later? (Yes. The lowest point comes after epoch 1,500, and the loss ends near 0.2 and not at 0.25. On the way back, double the blame of the neurons that stayed on. Switch nothing off when you measure.)
- Add **weight decay**: subtract a small multiple of each weight at every step. (With 0.0003 of each weight the validation loss ends at 0.19, and the training loss at 0.17. With 0.01 the network learns nothing.)
- Replace the plain update with **Adam**: keep a running average of each weight's gradient and of its square, and divide one by the root of the other. The tiny GPT ([Build a GPT from Scratch](/ai/transformers/build-a-gpt/)) has the six lines. (Start with a rate of 0.001. The program's 0.1 is far too high for Adam.)
- Save the weights at the best validation epoch and report accuracy from those. (96%, against 90% at the end. Save copies with `W.copy()`. The step changes the arrays in place, so without a copy your saved weights go on training.)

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
    noisy = rng.random(100) < 0.15                  # ...each label wrong with a chance of 15%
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

Read the four lines as the story of a training run. At epoch 1 the network is guessing. By epoch 300 both losses have fallen together and 93% of the validation points are right. By epoch 2000 the training loss is down to 0.031, but the validation loss has climbed back to 0.253 and accuracy has slipped to 90%: with 10 of the 100 training labels wrong, the only way to keep lowering the training loss is to memorise those wrong labels. The last line is early stopping: keep the weights from epoch 362, where validation loss was lowest.

In practice you would write the same loop with a library such as PyTorch, which does the backward pass for you. This fragment is not run on this site, but each line maps onto the program above. Two things differ. The update is AdamW's, and `Linear` starts with weights 2.4 times smaller than He initialisation. With two hidden layers that does no harm. With twenty the signal would fade away.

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

## Training it in practice

A bug in ordinary code stops the program. A bug in training code gives you a slightly worse model and no message. So experienced people do not stare at the loss and guess. They read a few numbers that a healthy network is known to have, much as a doctor takes a pulse.

### Four numbers to print

- **The first loss.** Before any training, a classifier should know nothing. With `k` classes that means a loss of `log(k)`: 0.69 for two, 2.30 for ten. Far above that, the network starts out confidently wrong.
- **The relative update.** The size of one step divided by the size of the weights it changes. A long-standing rule of thumb is about 0.001, and anything from 0.0001 to 0.01 is ordinary. At 0.1 each step rewrites a tenth of the layer.
- **The loss after a while**, compared with the first.
- **The share of dead neurons**, which output 0 for every example. The table shows the worst layer.

The program trains one healthy network and five with something wrong:

```text
                          first loss  first update  last loss  dead
healthy                         0.70       6.3e-03       0.00    8%
rate 1000x too low              0.70       6.3e-06       0.60   12%
rate 30x too high               0.70       1.9e-01       0.72  100%
starting weights too big       40.70       1.7e-01       0.00   42%
one layer dead                  0.69       0.0e+00       0.69  100%
labels out of step              0.69       4.7e-03       0.66    8%
```

Cover the names and try to diagnose each row. "Labels out of step" is the nasty one. The vital signs are perfect and the loss hardly falls, because the labels were shuffled and there is nothing to learn. Healthy numbers with no progress mean: **look at the data**. Print ten examples exactly as the network receives them, next to their labels.

### From symptom to cause

| What you see | Usual cause | What to do |
| --- | --- | --- |
| Loss becomes `nan` | Rate too high, or a `log(0)` or a division by 0 | Divide the rate by 10. Compute the loss from logits, not from probabilities |
| Loss stuck at `log(k)` | Labels or inputs wrong, dead layer, rate far too low | Overfit eight examples. Print a batch |
| Loss falls, then jumps up now and then | A rare batch with a huge gradient | Clip the gradient's length. Look at that batch |
| Loss falls, then sits still | Rate too high to settle | Lower the rate over the last part of training |
| Training loss is *above* validation loss | Dropout is on only in training, or the validation set is easy | Often harmless. Measure both with dropout off |
| Validation is excellent on day one | The answer leaked into the inputs | Split the data by person, by date or by document |
| Good in testing, poor in use | Real inputs are prepared differently | Send one real input through both paths and compare the numbers |

### Finding the learning rate

Do short runs with rates ten times apart, from far too small to one that blows up. Then go three to ten times below the one that blew up and refine there. Always include a rate that fails. If the best one is at the edge of your range, you have not found it.

Search the learning rate first and alone, then weight decay and the rest. When you search several settings at once, draw them at random. A grid of 3 × 3 tries only three learning rates, and nine random draws try nine.

### Do not believe one run

Change nothing but the random seed and the result moves. Before celebrating a gain of 0.5%, train the *old* version three times and see how far apart those runs land. {% include paper.html id="wightman-2021" compact=true %} shows how much can hide in "details" as well: a network from 2015 went from 75.3% to 80.4% on ImageNet with no change to its layers, only to how it was trained. If you compare your new model with an old one, train the old one with the new recipe too.

What the *shape* of the network should be is the next page, [Choosing a Network's Layers](/ai/neural-networks/choosing-layers/).

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""Read a network's vital signs: train one healthy network and five sick ones."""
import numpy as np

def spirals(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    t, arm = rng.uniform(0.5, 3.5, n), rng.integers(0, 2, n)
    angle = t * 2 + arm * np.pi
    return np.stack([t * np.cos(angle), t * np.sin(angle)], axis=1) / 2 + rng.normal(0, 0.05, (n, 2)), arm

def loss_of(z: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean(np.logaddexp(0, z) - y * z))

def vital_signs(X: np.ndarray, y: np.ndarray, rate: float = 0.1, spread: float = 1.0,
                steps: int = 4000, dead_layer: bool = False) -> list[float]:
    rng = np.random.default_rng(1)
    sizes = [2, 64, 64, 64, 1]
    W = [rng.normal(0, spread * np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
    B = [np.zeros(b) for b in sizes[1:]]
    if dead_layer:
        B[1] -= 50                                          # what one huge step can leave behind
    for step in range(steps + 1):
        rows = rng.integers(0, len(X), 32)
        acts = [X[rows]]
        for w, b in zip(W[:-1], B[:-1]):
            acts.append(np.maximum(0, acts[-1] @ w + b))
        z = (acts[-1] @ W[-1] + B[-1])[:, 0]
        blame, moves = ((1 / (1 + np.exp(-z)) - y[rows]) / 32)[:, None], []
        for i in reversed(range(4)):
            grad, grad_b = acts[i].T @ blame, blame.sum(axis=0)
            blame = (blame @ W[i].T) * (acts[i] > 0)
            moves.append(rate * np.linalg.norm(grad) / np.linalg.norm(W[i]))
            W[i] -= rate * grad
            B[i] -= rate * grad_b
        if step == 0:
            first, update = loss_of(z, y[rows]), np.median(moves)     # change in a typical layer, relative to its weights
    h = X
    dead = 0.0
    for w, b in zip(W[:-1], B[:-1]):
        h = np.maximum(0, h @ w + b)
        dead = max(dead, np.mean(h.max(axis=0) <= 0))        # neurons that are 0 for every example
    return [first, update, loss_of((h @ W[-1] + B[-1])[:, 0], y), dead]

def main() -> None:
    np.seterr(all="ignore")
    rng = np.random.default_rng(0)
    X, y = spirals(400, rng)
    cases = {
        "healthy": {},
        "rate 1000x too low": {"rate": 0.0001},
        "rate 30x too high": {"rate": 3.0},
        "starting weights too big": {"spread": 4.0},
        "one layer dead": {"dead_layer": True},
        "labels out of step": {"y": rng.permutation(y)},
    }
    print(f"{'':24}  first loss  first update  last loss  dead")
    for name, change in cases.items():
        first, update, last, dead = vital_signs(**{"X": X, "y": y, **change})
        print(f"{name:24s}  {first:10.2f}  {update:12.1e}  {last:9.2f}  {dead:4.0%}")

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **Every training run**, from a laptop experiment to a frontier LLM, is this loop. The dashboards engineers watch (Weights & Biases, TensorBoard) are the two curves.
- **Fine-tuning** ([Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)) is the same loop with a small learning rate and early stopping.

## The papers

{% include paper.html id="kingma-2014" %}

{% include paper.html id="srivastava-2014" %}

## Limits

- Much of this is craft backed by experiment, not theory. Defaults change every few years.
- Validation loss only guards against the overfitting your validation set can detect.
- At LLM scale a single run costs millions, so you cannot try many settings. Small-scale experiments and scaling rules stand in.

## Check yourself

<details class="check">
<summary>Why does initialising every weight to zero prevent learning in a hidden layer?</summary>
<p>Every neuron in the layer computes the same output and receives the same gradient, so they stay identical however long you train. With ReLU and zero weights it is worse still: the outputs and the gradients passed back are all zero, and only the bias of the last layer can move.</p>
</details>

<details class="check">
<summary>Each layer of a 30-layer network doubles the size of the signal. What happens, and what fixes it?</summary>
<p>The signal grows by 2³⁰, about a billion, and the gradients do the same on the way back. The first step throws the weights far away, and then the numbers overflow. Scale the starting weights so that each layer keeps the signal's size roughly unchanged, and use normalisation layers to hold it there during training.</p>
</details>

<details class="check">
<summary>Training loss 0.03, validation loss rising. What is happening, and what are two things to try?</summary>
<p>The network is memorising its training set. Stop at the epoch with the lowest validation loss, add weight decay or dropout, or get more data.</p>
</details>

<details class="check">
<summary>Your network cannot fit even eight training examples. Is this an overfitting problem?</summary>
<p>No, the opposite. Any reasonable network can memorise eight examples. Failing to means a bug in the model, the loss or the data pipeline, or a learning rate that is far off.</p>
</details>

<details class="check">
<summary>Why are a hundred steps with batches of 32 usually better than one step with a batch of 3,200?</summary>
<p>The larger batch's gradient is only ten times more accurate, for a hundred times the work. A hundred noisy steps move the weights much further than one precise step.</p>
</details>

<details class="check">
<summary>What does dropout have in common with a random forest?</summary>
<p>Both average many different models. Each training step with dropout trains a different thinned network, and using all the neurons at test time approximates the average of them all.</p>
</details>
