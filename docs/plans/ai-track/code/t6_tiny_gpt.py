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
