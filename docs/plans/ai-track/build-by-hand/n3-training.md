# Build it by hand: N3. Training in practice

Program: `code/n3_training.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A real training run: a network with two hidden layers and a hand-written backward pass, mini-batches, a validation set, and the moment where more training starts to hurt.

**Before you start.** N2 and L1. [NumPy for this track](m0-numpy.md), builds 4, 6 and 7.

## Build 1: A problem that needs a network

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

## Build 2: The network and its forward pass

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

## Build 3: The backward pass, by hand

N2's engine tracked one number at a time. Here the same chain rule is written out for whole layers.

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

## Build 4: Measure on data it did not train on

```python
def loss_and_accuracy(model: MLP, X: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    p, _ = model.forward(X)
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))), float(np.mean((p > 0.5) == y))
```

`np.clip` keeps probabilities away from exactly 0 and 1 so the logarithm stays finite.

## Build 5: Realistic data: small and noisy

```python
rng = np.random.default_rng(0)
X_train, y_train = spirals(100, rng)            # a small training set...
noisy = rng.random(100) < 0.15                  # ...with 15% wrong labels, like real data
y_train = np.where(noisy, 1 - y_train, y_train)
X_val, y_val = spirals(200, rng)                # held back: never trained on
model = MLP([2, 64, 64, 1], rng)
```

A hundred training points with 15% of the labels wrong, and two hundred clean points held back as a **validation set**: data the model never trains on, used to watch how it is really doing.

## Build 6: The training loop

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

## Check it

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

## Take it further

- Add **dropout**: during training, zero a random half of each hidden layer's outputs and double the rest. Does validation loss turn upwards later?
- Add **weight decay**: subtract a small multiple of each weight at every step.
- Replace the plain update with **Adam**: keep a running average of each weight's gradient and of its square, and divide one by the root of the other. The tiny GPT (T6) has the six lines.
- Save the weights at the best validation epoch and report accuracy from those.
