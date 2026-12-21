---
title: "Build a GPT from Scratch"
description: "Everything so far in one program: an autograd engine, a two-layer transformer, a training loop and a generator, in about 220 lines of NumPy. It learns a task that counting cannot, and you can watch its attention do the work."
level: Advanced
time: 30 min
prereqs:
  - /ai/transformers/transformer-architecture/
  - /ai/transformers/tokenization/
  - /ai/transformers/sampling/
  - /ai/neural-networks/backpropagation/
next:
  - /ai/llms/gpt-1-2-3/
---

## The problem

You have read about every part. Do they really fit together, with nothing hidden inside a library? This page builds a complete GPT, trains it in five seconds, and tests it on something the bigram model from [Language Models](/ai/transformers/language-models/) provably cannot do.

The task: text made of sentences like "the dog sleeps on the rug ." where each animal has its own place (cat: mat, dog: rug, bird: branch, cow: grass). The model works character by character. To write "rug" it must use the word "dog", 15 characters back. A bigram model sees only the previous character, a space, and can do no better than guess.

## Building the idea

### Step 1: Data

400 random sentences joined into one string. Twenty distinct characters, so the vocabulary is 20 (character-level tokenization keeps this page focused; [Tokenization](/ai/transformers/tokenization/) covers real tokenizers). A training example is a random 32-character window as input and the same window shifted one character left as the target: at every position, predict the next character.

### Step 2: Autograd for arrays

The `Value` class from [Backpropagation](/ai/neural-networks/backpropagation/) worked on single numbers. Here the same idea works on NumPy arrays: a `Tensor` holds data, a gradient of the same shape, its parents and a function that pushes gradient to them. Nine operations are enough for a transformer: `add`, `matmul`, `scale`, `swap_last` (transpose), `relu`, `softmax`, `layer_norm`, `embed` and `cross_entropy`. Each is five to ten lines: compute the result, and say how gradient flows back. The only subtle helper is `unbroadcast`, which undoes NumPy's automatic shape stretching on the way back.

### Step 3: The model

Twenty lines. A token table and a position table; two blocks, each with query, key, value and output matrices and a two-layer MLP; an unembedding matrix. The forward pass is a direct transcription of the pseudocode on [The Transformer](/ai/transformers/transformer-architecture/). To keep it short each block has one attention head ([The Transformer](/ai/transformers/transformer-architecture/)'s program shows multi-head) and no biases. 26,880 parameters.

### Step 4: The loss

`cross_entropy(model(x), y)`: the average of `−log P(correct next character)` over all positions in the batch ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)). Before training it should be close to `ln(20) = 3.00`, the loss of guessing uniformly, and the program checks that. This is a standard sanity test: if the initial loss is far from `ln(vocabulary)`, something is wired wrong.

### Step 5: Training

600 steps of: sample a batch of 16 windows, zero the gradients, forward, backward, Adam update ([Gradient Descent](/ai/math/gradient-descent/); six lines). The loss falls below 0.2. It cannot reach zero: which animal comes next is random, and no model can predict a coin flip. The floor is the data's entropy ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)).

### Step 6: Generation

Feed a prompt, take the last position's logits, pick the top character (greedy, [Sampling: Choosing the Next Token](/ai/transformers/sampling/)), append, repeat until a full stop.

```text
the cat sleeps on the -> mat .
the dog sleeps on the -> rug .
the bird sleeps on the -> branch .
the cow sleeps on the -> grass .
```

All four are right. The model was never told the rule.

### Step 7: Look inside

At the moment the model must produce the first letter of the place, look at where the last position attends. For "the dog sleeps on the " the second layer puts 96% of its attention on the "o" of "dog" (91% for cow, 80% for bird). That is attention doing the job described on [Attention](/ai/transformers/attention/), discovered by gradient descent. For "cat" it barely looks at the animal at all (4%): the model has made "mat" its default answer and only needs to look when the answer is something else. Nobody designed that shortcut, and finding such things is what interpretability ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/)) is about.

### Step 8: From here to GPT-2

Change four numbers and nothing else: vocabulary 20 → 50,257, width 32 → 768, layers 2 → 12, heads 1 → 12, context 32 → 1,024. You then have GPT-2 small, with 124 million parameters. The architecture is the same. The difference is data and compute, which is the subject of the next section.

## Try it yourself

TODO-TRY tiny-gpt

<!--SPEC
Stage 760×440. Runs the trained model in the browser.

- Weights are exported by `scripts/export_tiny_gpt.py`, which runs the page's program with a fixed seed and writes the 26,880 parameters, rounded to four significant digits, plus the character list to `assets/data/tiny-gpt.json` (about 200 KB, loaded when the visual scrolls into view). The module implements the forward pass in about 60 lines of JavaScript using `ml-common.js`.
- Top: the prompt as character chips. Middle: an attention heat map for the last position, one row per layer (two rows), one `cell` per earlier character. Bottom: `bars` of the next-character probabilities (top six).
- Fields: prompt (select: the four animals, or free text restricted to the 20 known characters), layer to show arcs for, decoding (Greedy, Sample with temperature slider).
- Frames: one per generated character. Caption at the key step: "To choose the first letter after 'on the ', layer 2 puts 96% of its attention on the 'o' of 'dog'. The model predicts 'r'." (Numbers come from the exported model; these are the values from the reference run.)
- "Break it" actions: "Hide the animal" masks the animal's characters from attention (set their scores to minus infinity) and the prediction falls back to the default, 'm' at about 80%, whichever animal was hidden. "Shuffle positions" removes the position table and the output becomes garbage.
- Panel: probability of the chosen character; loss on this sentence.

Things to try: step through "the bird sleeps on the " and watch where attention goes for each generated letter; hide the animal; type "the cow sleeps on the m" and see the model continue "at": it trusts the letter in front of it over the animal. SPEC-->

## Getting the data ready

- **Ids, then windows.** Convert the text to token ids once. A training example is a window of `context` ids as input and the same window shifted one place as target, so every position is a prediction to learn from.
- **Sample windows at random offsets** to fill each batch. Over many batches the model sees every part of the text in every position.
- **Split the text, not the windows.** Set aside the last part of the text for validation. Overlapping windows on both sides of a split would leak.
- **Generate text whose answer needs the context.** The program's sentences end in a word decided by an earlier word, so a model that ignores context cannot do well. When you train on your own text, expect the tiny model to learn spelling and local patterns only.
- Real corpora need the cleaning described in [Data for Language Models](/ai/llms/training-data/) before this step.

## Build it by hand

**What you will have at the end.** A complete GPT in 219 lines of NumPy: an automatic differentiation engine for arrays, a two-layer transformer, a training loop, and a generator. It learns in five seconds a pattern that the bigram model cannot.

**Before you start.** [Backpropagation](/ai/neural-networks/backpropagation/) (the `Value` engine), [The Transformer](/ai/transformers/transformer-architecture/) (the block), [Sampling: Choosing the Next Token](/ai/transformers/sampling/) (greedy decoding). [NumPy for this track](/ai/math/numpy/), all of it.

### Build 1: An engine for arrays

[Backpropagation](/ai/neural-networks/backpropagation/)'s `Value` held one number. A transformer needs the same idea for whole arrays.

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

A `Tensor` wraps an array, a gradient of the same shape, the tensors it was computed from and a function that passes gradient back to them. `backward` is [Backpropagation](/ai/neural-networks/backpropagation/)'s method unchanged: list the nodes in dependency order, set the output's gradient to 1, walk the list in reverse.

### Build 2: Addition and matrix product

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

Broadcasting complicates the backward rule for addition. If a `(T, d)` array was added to every item of a `(batch, T, d)` array, its gradient must be summed over the batch axis to get back to shape `(T, d)`. `unbroadcast` does that for any pair of shapes. For `a @ b`, the gradient reaching `a` is the output's gradient times `b` transposed, and the gradient reaching `b` is `a` transposed times the output's gradient: the same rule as [Training in Practice](/ai/neural-networks/training-in-practice/)'s hand-written layer, on the last two axes.

### Build 3: Small operations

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

### Build 4: Softmax and layer norm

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

### Build 5: Embedding lookup and the loss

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

`table.data[ids]` picks one row per token. Going backwards, each picked row receives the gradient of the place it was used; `np.add.at` adds correctly when the same row was picked many times. The loss is [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)'s: softmax over the vocabulary, then minus the log of the probability of the true next token, averaged over every position in the batch. Its gradient with respect to the logits is the famous "softmax minus one-hot".

### Build 6: The model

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

A token embedding table, a position table (learned here, where [The Transformer](/ai/transformers/transformer-architecture/) used fixed sines), six matrices per block, and an **unembedding** matrix that turns the final vectors back into one score per vocabulary entry.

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

This is [The Transformer](/ai/transformers/transformer-architecture/)'s block written with the engine's operations, with one attention head. Look up what each token is and where it is, and add the two. In each block: normalise, compute queries, keys and values, score, mask the future, softmax, blend, and add the result back; then normalise, widen, ReLU, narrow, and add back. Finally normalise and unembed.

### Build 7: Data that needs attention

```python
PAIRS = {"cat": "mat", "dog": "rug", "bird": "branch", "cow": "grass"}

def make_text(rng: np.random.Generator, n: int = 400) -> str:
    animals = list(PAIRS)
    return " ".join(f"the {a} sleeps on the {PAIRS[a]} ." for a in rng.choice(animals, n))
```

Four hundred sentences in random order. The last word depends on the animal, sixteen or more characters earlier, and the model reads one character at a time. A bigram model sees only the previous character and has no chance.

### Build 8: Generate

```python
def generate(model: GPT, prompt: str, stoi: dict[str, int], itos: list[str]) -> str:
    ids = [stoi[c] for c in prompt]
    while itos[ids[-1]] != "." and len(ids) < len(prompt) + 20:          # stop at a full stop, or give up
        logits = model(np.array([ids[-model.context:]])).data[0, -1]
        ids.append(int(np.argmax(logits)))                                  # greedy: take the top token
    return "".join(itos[i] for i in ids[len(prompt):])
```

Run the model on the text so far, take the scores at the last position, pick the top character, append, repeat until a full stop.

### Build 9: Train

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

### Check it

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

### Take it further

- Run the nudge test from [Derivatives and Gradients](/ai/math/derivatives-and-gradients/) on one weight in each matrix and compare with the engine's gradient.
- Print the second block's attention weights from the last position while it predicts the word after "the dog sleeps on the ". Most of the weight sits on the letters of "dog".
- Give the model several heads per block, as in [The Transformer](/ai/transformers/transformer-architecture/).
- Train on a paragraph of real text with a larger context. Then read Karpathy's `nanoGPT`, which is this program in PyTorch at full scale.
- Replace the character tokens with [Tokenization](/ai/transformers/tokenization/)'s subwords.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
text   = training corpus
model  = transformer(vocab, width, layers, context)

repeat 600 times:
    x = batch of random windows from text
    y = the same windows shifted by one character
    loss = cross_entropy(model(x), y)
    gradients = backward(loss)
    adam_update(model.parameters, gradients)

generate(prompt):
    until the model emits ".":
        logits = model(last `context` characters) at the final position
        append argmax(logits)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""A complete GPT in NumPy: autograd, a 2-layer transformer, training and generation.

Character-level, trained on sentences where the last word depends on a word
far back ("the dog sleeps on the rug"). A bigram model cannot learn that.
Attention can.
"""
import numpy as np

# ---------------------------------------------------------------- autograd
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

# ---------------------------------------------------------------- the model
class GPT:
    def __init__(self, vocab: int, d: int, context: int, layers: int, rng: np.random.Generator) -> None:
        w = lambda *shape: Tensor(rng.normal(0, 0.02, shape))
        self.d, self.context = d, context
        self.tok, self.pos = w(vocab, d), w(context, d)
        self.blocks = [{"q": w(d, d), "k": w(d, d), "v": w(d, d), "o": w(d, d),
                        "up": w(d, 4 * d), "down": w(4 * d, d)} for _ in range(layers)]
        self.unembed = w(d, vocab)
        self.params = [self.tok, self.pos, self.unembed] + [p for b in self.blocks for p in b.values()]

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

# ---------------------------------------------------------------- data, training, generation
PAIRS = {"cat": "mat", "dog": "rug", "bird": "branch", "cow": "grass"}

def make_text(rng: np.random.Generator, n: int = 400) -> str:
    animals = list(PAIRS)
    return " ".join(f"the {a} sleeps on the {PAIRS[a]} ." for a in rng.choice(animals, n))

def generate(model: GPT, prompt: str, stoi: dict[str, int], itos: list[str]) -> str:
    ids = [stoi[c] for c in prompt]
    while itos[ids[-1]] != "." and len(ids) < len(prompt) + 20:          # stop at a full stop, or give up
        logits = model(np.array([ids[-model.context:]])).data[0, -1]
        ids.append(int(np.argmax(logits)))                                  # greedy: take the top token
    return "".join(itos[i] for i in ids[len(prompt):])

def main() -> None:
    rng = np.random.default_rng(0)
    text = make_text(rng)
    itos = sorted(set(text))
    stoi = {c: i for i, c in enumerate(itos)}
    data = np.array([stoi[c] for c in text])
    context, batch = 32, 16

    model = GPT(vocab=len(itos), d=32, context=context, layers=2, rng=rng)
    print(f"vocabulary: {len(itos)} characters, parameters: {sum(p.data.size for p in model.params):,}")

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

    for animal in PAIRS:
        prompt = f"the {animal} sleeps on the "
        print(f"{prompt}-> {generate(model, prompt, stoi, itos)}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
vocabulary: 20 characters, parameters: 26,880
loss at step 1 is close to ln(20) = 3.00: True
loss after 600 steps is below 0.2: True
the cat sleeps on the -> mat .
the dog sleeps on the -> rug .
the bird sleeps on the -> branch .
the cow sleeps on the -> grass .
```

TODO-INCODE

<!--INCODE
The full program, `t6_tiny_gpt.py`, in the Python tab; in the Pseudocode tab,
the listing above. Present the program in four collapsible parts with a
sentence each: autograd (about 130 lines), model (25), data and generation
(20), training (35). It runs in about five seconds.

Then a short fragment, not run, to show how little remains when a framework supplies autograd:

```python
# The same model in PyTorch (not run on this site): the 130 lines of
# autograd disappear, the rest is nearly identical.
class Block(nn.Module):
    def forward(self, x):
        x = x + self.attn(self.ln1(x))
        return x + self.mlp(self.ln2(x))
```

Credit: the approach of building a GPT in a single small file follows Andrej Karpathy's minGPT, nanoGPT and micrograd; link them as the natural next step for readers who want to train on real text. INCODE-->

## Where it shows up

- This is, structurally, **GPT-2**. Hugging Face's `GPT2Model` and nanoGPT have the same components in the same order.
- The **training loop** is the one used for every LLM, with data loading, mixed precision and many GPUs added.

## Limits

- Character-level and tiny: it knows four facts.
- Trains on one CPU core with a hand-written autograd; real training uses GPUs and a framework, and is about a billion times more compute.
- No KV cache: generation re-runs the whole context for each character ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/) fixes this).
- One head per block and no dropout; fine at this size.

## Check yourself

<details class="check">
<summary>Why should the loss before training be about <code>ln(20)</code>?</summary>
<p>With random weights the model is roughly uniform over 20 characters, and the cross-entropy of a uniform guess is the log of the number of options.</p>
</details>

<details class="check">
<summary>Why can the loss not reach zero on this data?</summary>
<p>The choice of animal in each sentence is random. The model can learn everything else, but not a coin flip.</p>
</details>

<details class="check">
<summary>What would a bigram character model predict after "on the "?</summary>
<p>The same distribution every time, a mix of m, r, b and g, because it sees only the preceding space.</p>
</details>

<details class="check">
<summary>Which parts of the program would change to turn this into GPT-2 small?</summary>
<p>Only the sizes (vocabulary, width, depth, heads, context) and the tokenizer. The architecture and training loop are the same.</p>
</details>
