# Build it by hand: F5. Efficient inference

Program: `code/f5_quantization.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A quantiser in six lines, and a table of what storing weights in 8, 4, 3 and 2 bits costs in accuracy.

**Before you start.** [NumPy for this track](m0-numpy.md), builds 3 and 4.

## Build 1: Round weights to a few levels

A weight is normally stored as a 16- or 32-bit decimal number. **Quantisation** stores it as a small integer that selects one of a few evenly spaced levels.

```python
def quantize(w: np.ndarray, bits: int) -> np.ndarray:
    """Round each row to 2**bits evenly spaced levels, then map back to floats."""
    levels = 2 ** bits - 1
    lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)
    scale = (hi - lo) / levels
    codes = np.round((w - lo) / scale)                       # small integers: this is what gets stored
    return codes * scale + lo
```

With `bits` bits there are `2**bits` levels. For each row of the matrix, find its smallest and largest value, divide that range into equal steps, and round every weight to the nearest step. `codes` holds the small integers that would be saved to disk; the last line converts them back to the values the model computes with. Per-row ranges matter: a single range for the whole matrix would be stretched by its most extreme row.

## Build 2: Measure the damage on the layer's output

```python
rng = np.random.default_rng(0)
W = rng.normal(0, 0.05, (256, 256)).astype(np.float32)
x = rng.normal(0, 1, (1000, 256)).astype(np.float32)
exact = x @ W.T
```

What matters is not how much the weights moved but how much the layer's output did. So push a thousand inputs through the exact matrix and keep the result for comparison.

```python
print("bits  size vs float32  output error")
for bits in (8, 4, 3, 2):
    approx = x @ quantize(W, bits).T
    error = np.linalg.norm(approx - exact) / np.linalg.norm(exact)
    print(f"{bits:4d}  {bits / 32:14.1%}  {error:11.2%}")
```

## Build 3: What it buys

```python
for name, params_b in (("7B model", 7), ("70B model", 70)):
    print(f"{name}: {params_b * 4:.0f} GB at 32-bit, {params_b * 2:.0f} GB at 16-bit, {params_b * 0.5:.1f} GB at 4-bit")
```

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
bits  size vs float32  output error
   8           25.0%        0.65%
   4           12.5%       10.96%
   3            9.4%       23.50%
   2            6.2%       55.08%
7B model: 28 GB at 32-bit, 14 GB at 16-bit, 3.5 GB at 4-bit
70B model: 280 GB at 32-bit, 140 GB at 16-bit, 35.0 GB at 4-bit
```

Under 1% output error at 8 bits, around 10% at 4, and over half at 2. Four bits is an eighth of the size of 32-bit storage. The steep rise below 4 bits is why 4-bit is the common choice and why going lower needs cleverer methods than rounding.

**Break it on purpose.** Change `lo, hi = w.min(axis=1, keepdims=True), w.max(axis=1, keepdims=True)` to `lo, hi = w.min(), w.max()` and run it again. These lines change:

```text
   8           25.0%        1.05%
   4           12.5%       17.80%
   3            9.4%       38.09%
   2            6.2%       95.10%
```

One range for the whole matrix means rows with a narrow spread waste most of their levels on values they never take. The error rises at every bit width. Choosing the range well, per row or per small group of weights, is most of what separates a good quantiser from a bad one.

## Take it further

- Plot a histogram of the weights with the 16 levels of 4-bit quantisation marked. Most weights sit near zero where levels are no denser than elsewhere. Try levels spaced more closely near zero.
- Quantise using a **calibration set**: choose each row's range to minimise the output error on real inputs instead of covering the minimum and maximum.
- Round each weight, then adjust the weights not yet rounded in the same row to cancel the error just made. That is the idea of GPTQ.
- Quantise the KV cache from F1 to 8 bits and compute the memory saved for a long context.
