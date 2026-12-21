# Build it by hand: G3. Fine-tuning and LoRA

Program: `code/g3_lora.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A frozen weight matrix adapted to a new task by training 256 numbers instead of 4,096, with gradients worked out by hand.

**Before you start.** N3. [NumPy for this track](m0-numpy.md), build 6.

## Build 1: A pretrained layer and a new task

```python
rng = np.random.default_rng(0)
d, rank = 64, 2
W = rng.normal(0, 1, (d, d)) / np.sqrt(d)            # pretrained weights: frozen
shift = rng.normal(0, 1, (d, 2)) @ rng.normal(0, 1, (2, d)) / d
W_target = W + shift                                 # the behaviour the new task needs

X = rng.normal(0, 1, (512, d))
Y = X @ W_target.T
```

`W` stands for one weight matrix of a trained model. The new task needs slightly different behaviour, `W_target`, and the difference between them is built from two thin matrices, so it has **rank** 2: every row of the change is a mixture of just two patterns. That is the bet LoRA makes about real fine-tuning: the change a task needs is simple even when the model is large. `X` and `Y` are example inputs and the outputs the task wants.

## Build 2: Two thin matrices beside the frozen one

```python
A = rng.normal(0, 0.01, (rank, d))                   # trainable, small random start
B = np.zeros((d, rank))                              # trainable, starts at zero: no change at first
before = np.mean((X @ W.T - Y) ** 2)
```

Leave `W` alone. Add a correction `B @ A`, where `A` is `(rank, d)` and `B` is `(d, rank)`. `B` starts at zero, so at first the correction is zero and the model behaves exactly as before.

## Build 3: Train only the correction

```python
for _ in range(2000):
    error = X @ (W + B @ A).T - Y                    # W is used but never updated
    grad_delta = 2 * error.T @ X / len(X)            # gradient for the full d x d update...
    grad_B, grad_A = grad_delta @ A.T, B.T @ grad_delta   # ...routed into the two thin matrices
    B -= 0.02 * grad_B
    A -= 0.02 * grad_A
after = np.mean((X @ (W + B @ A).T - Y) ** 2)
```

The layer's output uses `W + B @ A`, and only `A` and `B` are updated. `grad_delta` is the gradient the full matrix would have received; the chain rule routes it into the two factors: `B` gets it times `A` transposed, `A` gets `B` transposed times it.

## Build 4: Count what was trained

```python
full, lora = d * d, rank * d * 2
print(f"error before: {before:.4f}  after: {after:.6f}")
print(f"trainable numbers: {lora} instead of {full} ({lora / full:.1%})")

# Real scale: one 4096 x 4096 attention matrix, rank 8.
print(f"at d=4096, rank 8: {2 * 8 * 4096:,} instead of {4096 * 4096:,} ({2 * 8 * 4096 / 4096 ** 2:.2%})")
merged = W + B @ A                                   # after training, fold it in: zero extra cost
print("merged matrix has the original shape:", merged.shape)
```

After training, `B @ A` can be added into `W` once, so the adapted model runs at exactly the original speed. This technique is **LoRA** (low-rank adaptation).

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
error before: 0.0355  after: 0.000000
trainable numbers: 256 instead of 4096 (6.2%)
at d=4096, rank 8: 65,536 instead of 16,777,216 (0.39%)
merged matrix has the original shape: (64, 64)
```

The error should fall from about 0.035 to almost zero with 6% of the parameters trained.

**Break it on purpose.** Change `d, rank = 64, 2` to `d, rank = 64, 1` and run it again. These lines change:

```text
error before: 0.0355  after: 0.011432
trainable numbers: 128 instead of 4096 (3.1%)
```

The task's change has rank 2 and the adapter now has rank 1, so it can capture only one of the two patterns. The error falls and then stops well above zero. If a LoRA fine-tune plateaus, the rank may be too small for the task.

## Take it further

- Initialise `B` randomly instead of at zero. The model's behaviour changes before any training has happened. Why is that a problem for fine-tuning?
- Make the task's change full rank and plot the final error against adapter rank 1, 2, 4, 8, 16.
- Train two adapters for two different tasks on the same `W` and switch between them at run time.
- Compare with full fine-tuning: update `W` directly with `grad_delta` and count how many numbers changed.
