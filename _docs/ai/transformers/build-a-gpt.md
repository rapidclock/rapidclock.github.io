---
title: "Build a GPT from Scratch"
description: "Everything so far in one program: an autograd engine, a two-layer transformer, a training loop and a generator, in about 200 lines of NumPy. It learns a task that the bigram model cannot, and you can watch its attention do the work."
level: Advanced
time: 35 min
prereqs:
  - /ai/transformers/transformer-architecture/
  - /ai/transformers/tokenization/
  - /ai/transformers/sampling/
  - /ai/neural-networks/autograd/
next:
  - /ai/llms/gpt-1-2-3/
---

## The problem

You have now read about every part of a GPT: tokens, embeddings, attention, the block, the loss, sampling. Two doubts are reasonable.

Do the parts really fit together, with nothing important hidden inside a library? And does the result do something the simple models could not, or is attention just a more expensive way to count?

This page settles both. It builds a complete GPT in NumPy, including the code that computes gradients, trains it in about five seconds, and tests it on a task chosen so that the bigram model from [Language Models](/ai/transformers/language-models/) *provably* fails.

The task: text made of sentences like "the dog sleeps on the rug ." Each animal has its own place: cat and mat, dog and rug, bird and branch, cow and grass. The model reads and writes one character at a time. To write the "r" of "rug" it must use the word "dog", sixteen characters back. A bigram model at that moment sees only the previous character, a space. In this text a space is followed by "t" more often than by any other character, so "t" is its guess, and it is wrong every time.

## Building the idea

### Step 1: Data

Four hundred random sentences joined into one long string. It uses twenty distinct characters, so the vocabulary is 20. (Characters as tokens keep this page about the model. [Tokenization](/ai/transformers/tokenization/) covers what real systems use.)

A training example is a random window of 32 characters as input, and the same window shifted one character to the left as the target. So one window is 32 questions at once: at every position, what comes next?

### Step 2: Gradients for arrays

Training needs the gradient of the loss with respect to every weight. The `Value` class from [Build an Autograd Engine](/ai/neural-networks/autograd/) did that for single numbers. Here the same idea works on whole arrays.

A `Tensor` holds an array, a gradient of the same shape, the tensors it was computed from, and a small function that passes gradient back to them. Nine operations are enough to build a transformer: `add`, `matmul`, `scale`, `swap_last` (transpose), `relu`, `softmax`, `layer_norm`, `embed` and `cross_entropy`. Each is about ten lines that do two things: compute the result, and say how gradient flows back through it.

This is everything a framework like PyTorch does for you, at small scale. After this page, `loss.backward()` should hold no mystery.

### Step 3: The model

Twenty lines. A table of token vectors and a table of position vectors. Two blocks, each with query, key, value and output matrices for attention and a two-layer MLP. A final matrix that turns each position's vector into 20 scores.

The forward pass is a direct transcription of the pseudocode on [The Transformer](/ai/transformers/transformer-architecture/). To stay short, each block has one attention head and there are no bias terms. The whole model is 26,880 numbers.

### Step 4: The loss, and a free sanity check

The loss is `cross_entropy(model(x), y)`: the average of `−log P(correct next character)` over every position in the batch ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)).

Before any training, the weights are random and the model has no preference among 20 characters. A uniform guess has a loss of `ln(20) = 3.00`. The program checks that the first loss is close to that.

Make this a habit. If the first loss is far from the log of the vocabulary size, something is wired wrong, and you have found out before spending anything on training.

### Step 5: Training

Six hundred repetitions of five lines: draw a batch of 16 windows, clear the gradients, run the model, run backward, update every weight with Adam ([Gradient Descent](/ai/math/gradient-descent/)).

The loss falls from 3.0 to under 0.2. It can never reach zero, and it is worth knowing why. Which animal starts each sentence is random. Once the model has seen the animal's first letters, the rest of the sentence is certain; before that, no model can know. One four-way choice costs `ln(4) = 1.39`, spread over a sentence of about 29 characters: nearly 0.05 per character. The beginning of a window costs more. A window starts anywhere in a sentence, and its first letters do not say where. Counted out for windows of 32 characters, the floor is 0.105 per character. A loss below the floor would mean the model had memorised the training text.

### Step 6: Generation

Give it a prompt. Take the scores at the last position. Pick the top character (greedy decoding, from [Sampling: Choosing the Next Token](/ai/transformers/sampling/)). Append it and repeat until a full stop.

```text
the cat sleeps on the -> mat .
the dog sleeps on the -> rug .
the bird sleeps on the -> branch .
the cow sleeps on the -> grass .
```

All four are right. Nobody gave the model the rule. It was only ever asked to predict the next character, and the only way to do that well was to find the rule. (Counting could do it here, too, with a table that remembers 16 characters. It needs only 210 rows, because the text has just four different sentences. In real text the rows never end, as [Language Models](/ai/transformers/language-models/) showed.)

### Step 7: Look inside

Did it really learn to look back at the animal? You can check, because attention weights are just numbers.

At the moment the model must write the first letter of the place, read off where the last position is looking. For "the dog sleeps on the " the second layer puts 96% of its attention on the "o" of "dog". For cow it is 91%, for bird 80%. That is the mechanism described on [Attention](/ai/transformers/attention/), and gradient descent built it without being told to.

For "cat" the picture is different: 4%. The model barely looks. It has made "mat" its default answer, and only needs to look when the answer is something else. Nobody designed that shortcut. It is cheaper, so training found it.

That small surprise is the whole field of [Interpretability and Safety](/ai/frontier/interpretability-and-safety/) in miniature: the model's behaviour was right, and its method was not the one you would have guessed.

### Step 8: From here to GPT-2

Change five numbers: vocabulary 20 → 50,257, width 32 → 768, layers 2 → 12, heads 1 → 12, context 32 → 1,024. You then have the shape of GPT-2 small. Its 124 million parameters need one more trick: GPT-2 uses the token table a second time as the unembedding (**weight tying**). With two tables, as here, there would be 163 million.

The architecture is the same. The training loop is the same. What separates this page from a real language model is data and compute, and that is the subject of the next section.

## What people get wrong

- **"There must be more to it."** There is more engineering: speed, scale, stability. There is no further idea. The 200 lines are the whole algorithm.
- **"The model was taught that dogs sleep on rugs."** It was given text and asked for the next character. The rule is something it had to discover to lower the loss.
- **"A low loss means it works."** The experiment below trains a model to a loss near zero that prints only spaces. The loss measures the task you wrote down, which may not be the task you meant.
- **"Attention weights tell you how the model works."** They told us where it looked for dog, cow and bird, and that it did *not* look for cat. They are a clue. The full account of a computation needs more than one layer's attention.
- **"Loss should go to zero if training is working."** Not when the data contains real randomness. Know the floor before judging the curve.
- **"Frameworks do something cleverer than this."** They do the same thing on GPUs, with many more operations and far better memory use.

## Try it yourself

{% include viz.html type="tiny-gpt" %}

This is the model the program below trains, running in your browser: its 26,880 trained parameters are exported from the program and fed through the same forward pass. Each frame writes one character. The chips are the text so far (violet: written by the model), the two shaded rows show where the last position looks in each layer, as a percentage of its attention, and the bars are the model's probabilities for the next character.

1. Write "the bird sleeps on the " and step through each letter of "branch". At the first letter, layer 2 looks hard at "bird"; once the "b" is written, the letters in front of it are enough and attention spreads thinly over the sentence.
2. Press Hide the animal. No position may look at the animal's letters, and every animal now sleeps on the "mat": with its only clue gone, the model falls back on its default.
3. Choose Your own and type "the cow sleeps on the m". The model writes "at", not "grass": the letter right in front of it outweighs the animal.
4. Press Remove the position table. Every character now looks the same wherever it is, and the output turns to nonsense within a few letters.

## Getting the data ready

- **Ids, then windows.** Convert the text to token ids once. A training example is a window of `context` ids as input and the same window shifted one place as target, so every position is a prediction to learn from.
- **Sample windows at random offsets** to fill each batch. Over many batches the model sees every part of the text in every position.
- **Split the text, not the windows.** Set aside the last part of the text for validation. Overlapping windows on both sides of a split would leak.
- **Generate text whose answer needs the context.** The program's sentences end in a word decided by an earlier word, so a model that ignores context cannot do well. When you train on your own text, expect the tiny model to learn spelling and local patterns only.
- Real corpora need the cleaning described in [Data for Language Models](/ai/llms/training-data/) before this step.

## Build it by hand

**What you will have at the end.** A complete GPT in 202 lines of NumPy: an automatic differentiation engine for arrays, a two-layer transformer, a training loop, and a generator. It learns in five seconds a pattern that the bigram model cannot.

**Before you start.** [Build an Autograd Engine](/ai/neural-networks/autograd/) (the `Value` class), [Backpropagation for Whole Layers](/ai/neural-networks/backpropagation-in-numpy/) (the array expressions), [The Transformer](/ai/transformers/transformer-architecture/) (the block), [Sampling: Choosing the Next Token](/ai/transformers/sampling/) (greedy decoding). [NumPy for this track](/ai/math/numpy/), all of it.

### Build 1: An engine for arrays

The `Value` in [Build an Autograd Engine](/ai/neural-networks/autograd/) held one number. A transformer needs the same idea for whole arrays.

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

These two have the only tricky derivatives in the file. For softmax, raising one input raises its own output and lowers all the others, because the outputs must still sum to 1; the formula subtracts each row's weighted average gradient. Layer norm removes each row's mean and scale, so its gradient must have those same two components removed. Check both with the nudge test before trusting them. Softmax agrees to eight digits or more, layer norm only to four or five. Its backward step leaves out the `1e-5` that keeps `std` away from 0. For training that is close enough.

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

- Run the nudge test from [Gradients and the Chain Rule](/ai/math/derivatives-and-gradients/) on one weight in each matrix and compare with the engine's gradient. (Only `unembed` agrees to eight digits. Expect three to five in all the others, because their gradients come back through `layer_norm`.)
- Print the second block's attention weights from the last position while it predicts the word after "the dog sleeps on the ". Most of the weight sits on the letters of "dog".
- Give the model several heads per block, as in [The Transformer](/ai/transformers/transformer-architecture/). (The engine needs two more operations. One cuts `(batch, T, 32)` into `(batch, 4, T, 8)`, the other joins the pieces again, and each sends the gradient back in the old shape. Divide the scores by the root of 8. With 4 heads the model still has 26,880 parameters, and the loss on unseen text stays at 0.113: here one question is enough.)
- Train on a paragraph of real text with a larger context, and measure the loss on other text, too. (On 1,000 characters of English with a context of 64 the loss falls to 0.18. On other text it is 5.2, worse than guessing at ln(27) = 3.3: the model knows the paragraph by heart. With 100,000 characters both losses are near 2.0.) Then read Karpathy's `nanoGPT`, which is this program in PyTorch at full scale.
- Replace the character tokens with [Tokenization](/ai/transformers/tokenization/)'s subwords. (With 20 merges the loss per token rises from 0.116 to 0.141, and the model is no worse. A sentence now has 11 tokens in place of 30, so the loss per sentence falls from 3.4 to 1.6. Do not compare two tokenizers by their loss per token.)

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

The first line counts the model: 20 characters and 26,880 parameters. The loss checks are the two ends of training. At step 1 the loss is close to ln 20 = 3.00, the loss of a model that spreads its bets evenly over 20 characters, which is what small random weights do. After 600 steps it is below 0.2: most characters of these sentences are now near-certain. The last four lines are the real test. Each animal gets its own place, and the place depends on a word about fifteen characters back, which a model that only sees the previous character or two could never get right.

## Training it in practice

You have a model that trains in five seconds. That is a rare chance to find out what each setting does, because everything can be tried. Each row below changes one thing in the complete program. The model trains on 90% of the text. The loss is on the other 10%, and the last column counts how many of the four sentences it finishes correctly.

| Change | Parameters | Loss on unseen text | Sentences right |
| --- | --- | --- | --- |
| None: width 32, 2 blocks, rate 0.003, 600 steps | 26,880 | 0.112 | 4 |
| Rate 0.0003 | 26,880 | 0.329 | 3 |
| Rate 0.001 | 26,880 | 0.135 | 4 |
| Rate 0.01 | 26,880 | 0.115 | 4 |
| Rate 0.03 | 26,880 | 0.889 | 0 |
| Width 16 | 7,296 | 0.138 | 4 |
| Width 64 | 102,912 | 0.116 | 4 |
| 1 block | 14,592 | 0.117 | 3 |
| 4 blocks | 51,456 | 0.117 | 4 |
| Context of 8 characters | 26,112 | 0.264 | 1 |
| 150 steps | 26,880 | 0.232 | 1 |

### What the table teaches

**The learning rate has a cliff.** From 0.001 to 0.01 hardly anything changes. At 0.03 the model is ruined. The best rate usually sits just below the cliff, so find the cliff first.

**Size hardly matters once there is enough.** Four times the parameters gains nothing, because the text has no more to teach. If a bigger model does not lower the loss, look at the data.

**The loss has a floor above zero.** Which animal comes next is random, and no model can know it. Where in a sentence a window starts is random, too. Together they cost 0.105 per character (Step 5). When several good runs all stop at the same loss, 0.11 here, that is the randomness in your data and not a fault.

**No setting repairs missing information.** With a context of 8 characters, "dog" is out of sight when the model has to write "rug". The loss of 0.264 looks mediocre, not broken. The sentences show what is really wrong.

**A slightly higher loss can hide a large failure.** One block scores 0.117 against 0.112, and gets a sentence wrong. Most characters are easy, and they drown the few that matter. Always test the thing you care about as well as the loss. And do not trust a single run: this is seed 0. With seeds 1 to 5 one block gets all four sentences right, and with seed 4 the two blocks miss one.

### When you scale it up

Read the first loss: it should be close to `ln(vocabulary)`, as Step 4 explained. Then make the model memorise one batch. If it cannot get close to zero on 16 pieces of text, there is a bug, for example gradients that were not reset between steps (then the loss climbs to 8). Two other usual bugs pass this test, and *suspiciously* well: targets that are not shifted by one, and a mask that lets the model see the answer. After 600 steps on one batch the correct program stands between 0.02 and 0.04, because some windows begin alike and go on differently. With either of these two bugs it stands at 0.003. So also read what the model writes, and run the causality test from [The Transformer](/ai/transformers/transformer-architecture/).

After that, spend in this order: more and cleaner text, then a longer run, then a larger model. Do every search on the small model, and keep a written log of what you changed. [Model Pre-training](/ai/llms/model-pre-training/) continues from here, with batches, checkpoints and a run you can restart.

## Where it shows up

- This is, structurally, **GPT-2**. Hugging Face's `GPT2Model` and nanoGPT have the same components in the same order.
- The **training loop** is the one used for every LLM, with data loading, mixed precision and many GPUs added.

## Limits

- Character-level and tiny: it knows four facts.
- Trains on one CPU core with a hand-written autograd; real training uses GPUs and a framework. GPT-3 took about six trillion times as much compute as this run.
- No KV cache: generation re-runs the whole context for each character ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/) fixes this).
- One head per block and no dropout; fine at this size.

## Check yourself

<details class="check">
<summary>Why should the loss before training be about <code>ln(20)</code>, and what would you suspect if it were 7?</summary>
<p>With random weights the model is roughly uniform over 20 characters, and a uniform guess has cross-entropy equal to the log of the number of options. A first loss of 7 means the model is confidently wrong before learning anything: the initial weights are too large. (With a spread of 1 in place of 0.02 this program starts at 8.9.) Or the vocabulary is larger than you think: ln(1,100) = 7. Targets that do not line up with the outputs do not show here, because an untrained model is equally bad at all of them.</p>
</details>

<details class="check">
<summary>Why can the loss not reach zero on this data?</summary>
<p>Which animal begins each sentence is random. The model can learn everything else, but no model can predict a coin flip, so the loss has a floor: about <code>ln(4)</code> per sentence, spread over its characters. Each window also begins at a random place in a sentence, and its first letters do not say where. That lifts the floor from 0.05 to 0.105 per character.</p>
</details>

<details class="check">
<summary>What would a bigram character model predict after "on the "?</summary>
<p>What it predicts after every space, because the space is all it sees: "t" in 2 of 7 cases, then "s", "o" and the full stop. It does not even know that a place comes next. The letters m, r and g get 1 in 28 each and b gets 2 in 28, so its best guess is never right here.</p>
</details>

<details class="check">
<summary>The targets are accidentally not shifted, so target equals input. What happens to the loss, and to the generated text?</summary>
<p>The loss falls almost to zero, because copying the current character is trivial. Generation then repeats the last character of the prompt for ever. The model solved the task it was given.</p>
</details>

<details class="check">
<summary>For "cat" the model puts only 4% of its attention on the animal, yet answers correctly. How?</summary>
<p>It learned "mat" as a default and overrides it only when it sees evidence of another animal. Not looking is itself the signal.</p>
</details>

<details class="check">
<summary>Which parts of the program would change to turn this into GPT-2 small?</summary>
<p>The sizes (vocabulary, width, depth, context), the tokenizer and a few details: 12 heads in a block, bias terms, GELU in place of ReLU, and the token table used a second time as the unembedding. The rest of the architecture and the training loop stay the same.</p>
</details>
