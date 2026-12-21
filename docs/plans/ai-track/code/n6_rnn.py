"""A recurrent network by hand: read text one character at a time, learn by
backpropagation through time, then measure why its memory fades."""
import numpy as np

SENTENCES = ["the cat sat on the mat. ", "the dog sat on the rug. "]   # 24 characters each
TEXT = "".join(SENTENCES[i] for i in np.random.default_rng(1).integers(0, 2, 40))   # random order
CHARS = sorted(set(TEXT))
V, H = len(CHARS), 32                                 # vocabulary size, hidden state size


def init(rng: np.random.Generator) -> dict[str, np.ndarray]:
    return {"Wx": rng.normal(0, 0.1, (H, V)),         # input -> hidden
            "Wh": rng.normal(0, 0.1, (H, H)),         # hidden -> hidden: the loop
            "bh": np.zeros(H),
            "Wy": rng.normal(0, 0.1, (V, H)),         # hidden -> scores for the next character
            "by": np.zeros(V)}


def step(P: dict[str, np.ndarray], char_id: int, h: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Read one character: update the memory, predict the next character."""
    h = np.tanh(P["Wx"][:, char_id] + P["Wh"] @ h + P["bh"])   # column char_id = Wx @ one-hot
    scores = P["Wy"] @ h + P["by"]
    probs = np.exp(scores - scores.max())
    return h, probs / probs.sum()


def loss_and_grads(P: dict[str, np.ndarray], ids: list[int], targets: list[int], h: np.ndarray):
    """Forward over a window of characters, then backward through the same steps."""
    hs, ps, loss = [h], [], 0.0
    for char_id, target in zip(ids, targets):          # forward through time
        h, probs = step(P, char_id, h)
        hs.append(h)
        ps.append(probs)
        loss -= np.log(probs[target])
    G = {k: np.zeros_like(v) for k, v in P.items()}
    dh_later = np.zeros(H)                             # blame arriving from later steps
    for t in reversed(range(len(ids))):                # backward through time
        d_scores = ps[t].copy()
        d_scores[targets[t]] -= 1                      # softmax minus one-hot (M4)
        G["Wy"] += np.outer(d_scores, hs[t + 1])
        G["by"] += d_scores
        dh = P["Wy"].T @ d_scores + dh_later           # blame from this step's output and from the future
        da = dh * (1 - hs[t + 1] ** 2)                 # back through tanh
        G["Wx"][:, ids[t]] += da
        G["Wh"] += np.outer(da, hs[t])
        G["bh"] += da
        dh_later = P["Wh"].T @ da                      # hand the blame one step back
    return loss / len(ids), G, hs[-1]


def train(rng: np.random.Generator, window: int = 24, epochs: int = 60) -> dict[str, np.ndarray]:
    P = init(rng)
    data = [CHARS.index(c) for c in TEXT]
    for epoch in range(1, epochs + 1):
        total, n = 0.0, 0
        for start in range(0, len(data) - window - 1, window):   # one sentence per window
            ids, targets = data[start:start + window], data[start + 1:start + window + 1]
            loss, G, _ = loss_and_grads(P, ids, targets, np.zeros(H))   # blank memory for each sentence
            for k in P:
                P[k] -= 0.02 * np.clip(G[k], -5, 5)    # clip: one huge gradient must not wreck the weights
            total, n = total + loss, n + 1
        if epoch in (1, 10, 60):
            print(f"epoch {epoch:2d} loss per character: {total / n:.3f}")
    return P


def generate(P: dict[str, np.ndarray], prompt: str, n: int) -> str:
    h = np.zeros(H)
    for c in prompt:                                   # warm up the memory on the prompt
        h, probs = step(P, CHARS.index(c), h)
    out = []
    for _ in range(n):
        nxt = int(np.argmax(probs))                    # greedy: take the likeliest character
        out.append(CHARS[nxt])
        h, probs = step(P, nxt, h)
    return "".join(out)


def influence_of_first_step(xs: np.ndarray, Wx: np.ndarray, Wh: np.ndarray, keep: float) -> list[float]:
    """Run a network and track the size of d(h_t)/d(h_1).

    keep = 0 is a plain RNN: the memory is rewritten at every step.
    keep = 0.9 is the gated idea behind LSTM and GRU: carry 90% of the old
    memory forward untouched and blend in 10% new.
    """
    n = Wh.shape[0]
    h, jac, sizes = np.zeros(n), np.eye(n), []
    for t, x in enumerate(xs):
        candidate = np.tanh(Wx @ x + Wh @ h)
        step_jac = keep * np.eye(n) + (1 - keep) * np.diag(1 - candidate ** 2) @ Wh
        h = keep * h + (1 - keep) * candidate
        if t > 0:
            jac = step_jac @ jac                       # chain rule: one more factor per step
            sizes.append(float(np.linalg.norm(jac, 2)))
    return sizes


def main() -> None:
    rng = np.random.default_rng(0)
    print(f"{len(TEXT)} characters of text, {V} distinct, {H} numbers of memory")
    P = train(rng)
    print("after 'the cat sat on the ' ->", repr(generate(P, "the cat sat on the ", 4)))
    print("after 'the dog sat on the ' ->", repr(generate(P, "the dog sat on the ", 4)))

    rng = np.random.default_rng(0)                     # part two: a fresh, untrained network
    steps = 50
    xs = rng.normal(0, 1, (steps, 4))
    Wx = rng.normal(0, 0.5, (16, 4))
    Wh = np.linalg.qr(rng.normal(0, 1, (16, 16)))[0]   # keeps vector lengths unchanged
    print("how much step 1 still matters at step:   10       25       50")
    for name, scale, keep in (("plain RNN, small weights", 0.5, 0.0),
                              ("plain RNN, careful weights", 1.0, 0.0),
                              ("gated: carry 90% forward", 1.0, 0.9)):
        s = influence_of_first_step(xs, Wx, scale * Wh, keep)
        print(f"{name:38s} {s[8]:.1e}  {s[23]:.1e}  {s[48]:.1e}")
    print(f"multiply by 0.9 fifty times: {0.9 ** 50:.4f}; by 1.1: {1.1 ** 50:.0f}")


if __name__ == "__main__":
    main()
