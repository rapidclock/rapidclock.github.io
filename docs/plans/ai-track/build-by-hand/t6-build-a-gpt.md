# Build it by hand: T6. Build a GPT

Program: `code/t6_tiny_gpt.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A complete GPT in 219 lines of NumPy: an automatic differentiation engine for arrays, a two-layer transformer, a training loop, and a generator. It learns in five seconds a pattern that the bigram model cannot.

**Before you start.** N2 (the `Value` engine), T4 (the block), T5 (greedy decoding). [NumPy for this track](m0-numpy.md), all of it.

## Build 1: An engine for arrays

N2's `Value` held one number. A transformer needs the same idea for whole arrays.

```python
class Tensor:
    """An array that remembers how it was made, so gradients can flow back."""

    def __init__(self, data: np.ndarray, parents: tuple["Tensor", ...] = ()) -> None:
        self.data = np.asarray(data, dtype=np.float64)
        self.grad = np.zeros_like(self.data)
        self.parents = parents
        self.backward_fn = lambda: None

    def backward(self) -> None:
        order: list[Tensor] = []
        seen: set[int] = set()

        def visit(t: "Tensor") -> None:
            if id(t) not in seen:
                seen.add(id(t))
                for p in t.parents:
                    visit(p)
                order.append(t)
        visit(self)
        self.grad = np.ones_like(self.data)
        for t in reversed(order):
            t.backward_fn()
```

A `Tensor` wraps an array, a gradient of the same shape, the tensors it was computed from and a function that passes gradient back to them. `backward` is N2's method unchanged: list the nodes in dependency order, set the output's gradient to 1, walk the list in reverse.

## Build 2: Addition and matrix product

```python
def unbroadcast(grad: np.ndarray, shape: tuple[int, ...]) -> np.ndarray:
    """Sum out the axes NumPy added or stretched when shapes were broadcast."""
    while grad.ndim > len(shape):
        grad = grad.sum(axis=0)
    for axis, size in enumerate(shape):
        if size == 1 and grad.shape[axis] != 1:
            grad = grad.sum(axis=axis, keepdims=True)
    return grad

def add(a: Tensor, b: Tensor) -> Tensor:
    out = Tensor(a.data + b.data, (a, b))

    def back() -> None:
        a.grad += unbroadcast(out.grad, a.data.shape)
        b.grad += unbroadcast(out.grad, b.data.shape)
    out.backward_fn = back
    return out

def matmul(a: Tensor, b: Tensor) -> Tensor:
    out = Tensor(a.data @ b.data, (a, b))

    def back() -> None:
        a.grad += unbroadcast(out.grad @ np.swapaxes(b.data, -1, -2), a.data.shape)
        b.grad += unbroadcast(np.swapaxes(a.data, -1, -2) @ out.grad, b.data.shape)
    out.backward_fn = back
    return out
```

Broadcasting complicates the backward rule for addition. If a `(T, d)` array was added to every item of a `(batch, T, d)` array, its gradient must be summed over the batch axis to get back to shape `(T, d)`. `unbroadcast` does that for any pair of shapes. For `a @ b`, the gradient reaching `a` is the output's gradient times `b` transposed, and the gradient reaching `b` is `a` transposed times the output's gradient: the same rule as N3's hand-written layer, on the last two axes.

## Build 3: Small operations

```python
def scale(a: Tensor, factor: float) -> Tensor:
    out = Tensor(a.data * factor, (a,))

    def back() -> None:
        a.grad += out.grad * factor
    out.backward_fn = back
    return out

def swap_last(a: Tensor) -> Tensor:
    out = Tensor(np.swapaxes(a.data, -1, -2), (a,))

    def back() -> None:
        a.grad += np.swapaxes(out.grad, -1, -2)
    out.backward_fn = back
    return out

def relu(a: Tensor) -> Tensor:
    out = Tensor(np.maximum(0, a.data), (a,))

    def back() -> None:
        a.grad += out.grad * (a.data > 0)
    out.backward_fn = back
    return out
```

Multiplying by a constant scales the gradient by the same constant. Swapping two axes is undone by swapping the gradient's axes back. ReLU passes gradient only where its input was positive.

## Build 4: Softmax and layer norm

```python
def softmax(a: Tensor) -> Tensor:
    e = np.exp(a.data - a.data.max(axis=-1, keepdims=True))
    s = e / e.sum(axis=-1, keepdims=True)
    out = Tensor(s, (a,))

    def back() -> None:
        a.grad += s * (out.grad - (out.grad * s).sum(axis=-1, keepdims=True))
    out.backward_fn = back
    return out

def layer_norm(a: Tensor) -> Tensor:
    mean = a.data.mean(axis=-1, keepdims=True)
    std = a.data.std(axis=-1, keepdims=True) + 1e-5
    y = (a.data - mean) / std
    out = Tensor(y, (a,))

    def back() -> None:
        g = out.grad
        a.grad += (g - g.mean(axis=-1, keepdims=True) - y * (g * y).mean(axis=-1, keepdims=True)) / std
    out.backward_fn = back
    return out
```

These two have the only tricky derivatives in the file. For softmax, raising one input raises its own output and lowers all the others, because the outputs must still sum to 1; the formula subtracts each row's weighted average gradient. Layer norm removes each row's mean and scale, so its gradient must have those same two components removed. Check both with the nudge test before trusting them.

## Build 5: Embedding lookup and the loss

```python
def embed(table: Tensor, ids: np.ndarray) -> Tensor:
    out = Tensor(table.data[ids], (table,))

    def back() -> None:
        np.add.at(table.grad, ids, out.grad)
    out.backward_fn = back
    return out

def cross_entropy(logits: Tensor, targets: np.ndarray) -> Tensor:
    """Mean of -log P(correct next token)."""
    z = logits.data - logits.data.max(axis=-1, keepdims=True)
    probs = np.exp(z) / np.exp(z).sum(axis=-1, keepdims=True)
    flat, tgt = probs.reshape(-1, probs.shape[-1]), targets.reshape(-1)
    out = Tensor(-np.log(flat[np.arange(len(tgt)), tgt]).mean(), (logits,))

    def back() -> None:
        g = flat.copy()
        g[np.arange(len(tgt)), tgt] -= 1                 # softmax minus one-hot
        logits.grad += out.grad * g.reshape(probs.shape) / len(tgt)
    out.backward_fn = back
    return out
```

`table.data[ids]` picks one row per token. Going backwards, each picked row receives the gradient of the place it was used; `np.add.at` adds correctly when the same row was picked many times. The loss is M4's: softmax over the vocabulary, then minus the log of the probability of the true next token, averaged over every position in the batch. Its gradient with respect to the logits is the famous "softmax minus one-hot".

## Build 6: The model

```python
class GPT:
    def __init__(self, vocab: int, d: int, context: int, layers: int, rng: np.random.Generator) -> None:
        w = lambda *shape: Tensor(rng.normal(0, 0.02, shape))
        self.d, self.context = d, context
        self.tok, self.pos = w(vocab, d), w(context, d)
        self.blocks = [{"q": w(d, d), "k": w(d, d), "v": w(d, d), "o": w(d, d),
                        "up": w(d, 4 * d), "down": w(4 * d, d)} for _ in range(layers)]
        self.unembed = w(d, vocab)
        self.params = [self.tok, self.pos, self.unembed] + [p for b in self.blocks for p in b.values()]
```

A token embedding table, a position table (learned here, where T4 used fixed sines), six matrices per block, and an **unembedding** matrix that turns the final vectors back into one score per vocabulary entry.

```python
    def __call__(self, ids: np.ndarray) -> Tensor:
        T = ids.shape[-1]
        x = add(embed(self.tok, ids), embed(self.pos, np.arange(T)))        # what + where
        mask = Tensor(np.where(np.tri(T, dtype=bool), 0.0, -1e9))           # hide the future
        for b in self.blocks:
            h = layer_norm(x)
            q, k, v = matmul(h, b["q"]), matmul(h, b["k"]), matmul(h, b["v"])
            scores = add(scale(matmul(q, swap_last(k)), self.d ** -0.5), mask)   # (batch, T, T)
            x = add(x, matmul(matmul(softmax(scores), v), b["o"]))          # attention
            x = add(x, matmul(relu(matmul(layer_norm(x), b["up"])), b["down"]))   # MLP
        return matmul(layer_norm(x), self.unembed)                          # scores for the next token
```

This is T4's block written with the engine's operations, with one attention head. Look up what each token is and where it is, and add the two. In each block: normalise, compute queries, keys and values, score, mask the future, softmax, blend, and add the result back; then normalise, widen, ReLU, narrow, and add back. Finally normalise and unembed.

## Build 7: Data that needs attention

```python
PAIRS = {"cat": "mat", "dog": "rug", "bird": "branch", "cow": "grass"}

def make_text(rng: np.random.Generator, n: int = 400) -> str:
    animals = list(PAIRS)
    return " ".join(f"the {a} sleeps on the {PAIRS[a]} ." for a in rng.choice(animals, n))
```

Four hundred sentences in random order. The last word depends on the animal, sixteen or more characters earlier, and the model reads one character at a time. A bigram model sees only the previous character and has no chance.

## Build 8: Generate

```python
def generate(model: GPT, prompt: str, stoi: dict[str, int], itos: list[str]) -> str:
    ids = [stoi[c] for c in prompt]
    while itos[ids[-1]] != "." and len(ids) < len(prompt) + 20:          # stop at a full stop, or give up
        logits = model(np.array([ids[-model.context:]])).data[0, -1]
        ids.append(int(np.argmax(logits)))                                  # greedy: take the top token
    return "".join(itos[i] for i in ids[len(prompt):])
```

Run the model on the text so far, take the scores at the last position, pick the top character, append, repeat until a full stop.

## Build 9: Train

```python
rng = np.random.default_rng(0)
text = make_text(rng)
itos = sorted(set(text))
stoi = {c: i for i, c in enumerate(itos)}
data = np.array([stoi[c] for c in text])
context, batch = 32, 16

model = GPT(vocab=len(itos), d=32, context=context, layers=2, rng=rng)
print(f"vocabulary: {len(itos)} characters, parameters: {sum(p.data.size for p in model.params):,}")
```

The vocabulary is the set of characters in the text. `stoi` and `itos` convert characters to ids and back.

```python
m = [np.zeros_like(p.data) for p in model.params]                       # Adam's running averages
v = [np.zeros_like(p.data) for p in model.params]
first = last = 0.0
for step in range(1, 601):
    starts = rng.integers(0, len(data) - context - 1, batch)
    x = np.stack([data[s:s + context] for s in starts])
    y = np.stack([data[s + 1:s + context + 1] for s in starts])        # the same text, shifted by one
    for p in model.params:
        p.grad = np.zeros_like(p.data)
    loss = cross_entropy(model(x), y)
    loss.backward()
    for i, p in enumerate(model.params):                               # Adam update
        m[i] = 0.9 * m[i] + 0.1 * p.grad
        v[i] = 0.999 * v[i] + 0.001 * p.grad ** 2
        p.data -= 3e-3 * (m[i] / (1 - 0.9 ** step)) / (np.sqrt(v[i] / (1 - 0.999 ** step)) + 1e-8)
    first = loss.data if step == 1 else first
    last = loss.data
print(f"loss at step 1 is close to ln({len(itos)}) = {np.log(len(itos)):.2f}: {abs(first - np.log(len(itos))) < 0.1}")
print(f"loss after 600 steps is below 0.2: {last < 0.2}")
```

Each step draws 16 random windows of 32 characters. The targets `y` are the same windows shifted one character to the left, so at every position the model is asked to predict the next character: 512 predictions per step from one forward pass. Then: clear the gradients, forward, loss, backward, update. The update is **Adam**: `m` is a running average of each weight's gradient and `v` of its square; the step is `m` divided by the root of `v`, so every weight gets a step size suited to it.

```python
for animal in PAIRS:
    prompt = f"the {animal} sleeps on the "
    print(f"{prompt}-> {generate(model, prompt, stoi, itos)}")
```

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
vocabulary: 20 characters, parameters: 26,880
loss at step 1 is close to ln(20) = 3.00: True
loss after 600 steps is below 0.2: True
the cat sleeps on the -> mat .
the dog sleeps on the -> rug .
the bird sleeps on the -> branch .
the cow sleeps on the -> grass .
```

Before training, the loss should be close to `ln(20) = 3.0`: twenty characters, no knowledge, every guess equally likely. If your first loss is not near the log of the vocabulary size, something is wrong before training has started. After 600 steps it is below 0.2 and all four animals are completed correctly.

**Break it on purpose.** Change `y = np.stack([data[s + 1:s + context + 1] for s in starts])` to `y = np.stack([data[s:s + context] for s in starts])` and run it again. These lines change:

```text
the cat sleeps on the ->                     
the dog sleeps on the ->                     
the bird sleeps on the ->                     
the cow sleeps on the ->                     
```

The targets are no longer shifted, so the model is trained to predict the character it is looking at. The loss falls to almost nothing, which looks like success, and the generator prints only spaces: it copies the last character of the prompt. A low loss tells you the model solved the task you gave it, not the task you meant.

## Take it further

- Run the nudge test from M2 on one weight in each matrix and compare with the engine's gradient.
- Print the second block's attention weights from the last position while it predicts the word after "the dog sleeps on the ". Most of the weight sits on the letters of "dog".
- Give the model several heads per block, as in T4.
- Train on a paragraph of real text with a larger context. Then read Karpathy's `nanoGPT`, which is this program in PyTorch at full scale.
- Replace the character tokens with T2's subwords.
