"""LSTM and GRU by hand: forward, backward, a gradient check, and a memory test.

The task: a sequence starts with one of eight symbols, followed by noise.
After the last step the network must say which symbol it started with.
"""
import numpy as np

Params = dict[str, np.ndarray]
K = 8                                                  # symbols to remember; another K are noise


def sigmoid(a: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-a))


# ---------------------------------------------------------------- plain RNN
def weights(rows: int, cols: int, n_hid: int, rng: np.random.Generator) -> np.ndarray:
    """Small random starting weights, the same recipe for all three cells."""
    limit = 1 / np.sqrt(n_hid)
    return rng.uniform(-limit, limit, (rows, cols))


def rnn_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    return {"W": weights(n_hid + n_in, n_hid, n_hid, rng), "b": np.zeros(n_hid)}


def rnn_step(p: Params, x: np.ndarray, state: tuple) -> tuple[tuple, tuple]:
    (h,) = state
    z = np.hstack([h, x])                              # old memory and new input, side by side
    h_new = np.tanh(z @ p["W"] + p["b"])               # the memory is rewritten every step
    return (h_new,), (z, h_new)


def rnn_back(p: Params, cache: tuple, d_state: tuple) -> tuple[tuple, Params]:
    z, h_new = cache
    (dh,) = d_state
    da = dh * (1 - h_new ** 2)                         # back through tanh
    dz = da @ p["W"].T
    return (dz[:, :h_new.shape[1]],), {"W": z.T @ da, "b": da.sum(0)}


# ---------------------------------------------------------------- LSTM
def lstm_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    b = np.zeros(4 * n_hid)
    b[n_hid:2 * n_hid] = 3.0                           # forget gate starts open: remember by default
    return {"W": weights(n_hid + n_in, 4 * n_hid, n_hid, rng), "b": b}


def lstm_step(p: Params, x: np.ndarray, state: tuple) -> tuple[tuple, tuple]:
    h, c = state
    n = h.shape[1]
    z = np.hstack([h, x])
    a = z @ p["W"] + p["b"]                            # one matrix computes all four parts
    i, f, o = sigmoid(a[:, :n]), sigmoid(a[:, n:2 * n]), sigmoid(a[:, 2 * n:3 * n])
    g = np.tanh(a[:, 3 * n:])                          # candidate content
    c_new = f * c + i * g                              # keep some old, write some new: an addition
    h_new = o * np.tanh(c_new)                         # reveal part of the cell
    return (h_new, c_new), (z, c, i, f, o, g, c_new)


def lstm_back(p: Params, cache: tuple, d_state: tuple) -> tuple[tuple, Params]:
    z, c, i, f, o, g, c_new = cache
    dh, dc = d_state
    n = c.shape[1]
    tc = np.tanh(c_new)
    dc = dc + dh * o * (1 - tc ** 2)                   # blame reaching the cell from h and from later steps
    da = np.hstack([dc * g * i * (1 - i),              # input gate
                    dc * c * f * (1 - f),              # forget gate
                    dh * tc * o * (1 - o),             # output gate
                    dc * i * (1 - g ** 2)])            # candidate
    dz = da @ p["W"].T
    return (dz[:, :n], dc * f), {"W": z.T @ da, "b": da.sum(0)}   # dc * f: the gradient's open road


# ---------------------------------------------------------------- GRU
def gru_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    b = np.zeros(2 * n_hid)
    b[:n_hid] = 3.0                                    # keep gate starts open
    return {"W": weights(n_hid + n_in, 2 * n_hid, n_hid, rng), "b": b,
            "Wn": weights(n_hid + n_in, n_hid, n_hid, rng), "bn": np.zeros(n_hid)}


def gru_step(p: Params, x: np.ndarray, state: tuple) -> tuple[tuple, tuple]:
    (h,) = state
    n = h.shape[1]
    z = np.hstack([h, x])
    a = sigmoid(z @ p["W"] + p["b"])
    keep, reset = a[:, :n], a[:, n:]                   # two gates instead of three, no separate cell
    zn = np.hstack([reset * h, x])                     # reset decides how much old memory the candidate sees
    cand = np.tanh(zn @ p["Wn"] + p["bn"])
    h_new = keep * h + (1 - keep) * cand               # blend old memory with the candidate
    return (h_new,), (z, zn, h, keep, reset, cand)


def gru_back(p: Params, cache: tuple, d_state: tuple) -> tuple[tuple, Params]:
    z, zn, h, keep, reset, cand = cache
    (dh,) = d_state
    n = h.shape[1]
    d_cand = dh * (1 - keep) * (1 - cand ** 2)
    dzn = d_cand @ p["Wn"].T
    da = np.hstack([dh * (h - cand) * keep * (1 - keep),
                    dzn[:, :n] * h * reset * (1 - reset)])
    dz = da @ p["W"].T
    dh_prev = dh * keep + dzn[:, :n] * reset + dz[:, :n]
    return (dh_prev,), {"W": z.T @ da, "b": da.sum(0), "Wn": zn.T @ d_cand, "bn": d_cand.sum(0)}


CELLS = {"plain RNN": (rnn_init, rnn_step, rnn_back, 1),
         "GRU": (gru_init, gru_step, gru_back, 1),
         "LSTM": (lstm_init, lstm_step, lstm_back, 2)}


# ---------------------------------------------------------------- run a whole sequence
def loss_and_grads(cell: str, p: Params, readout: np.ndarray, xs: np.ndarray, y: np.ndarray):
    """xs: (steps, batch, n_in). Returns loss, accuracy and gradients for p and the readout."""
    _, step, back, n_states = CELLS[cell]
    state = tuple(np.zeros((xs.shape[1], readout.shape[0])) for _ in range(n_states))
    caches = []
    for x in xs:                                       # forward through time
        state, cache = step(p, x, state)
        caches.append(cache)
    logits = state[0] @ readout                        # read the answer off the final memory
    prob = np.exp(logits - logits.max(1, keepdims=True))
    prob /= prob.sum(1, keepdims=True)                 # softmax over the K possible answers
    rows = np.arange(len(y))
    loss = -np.mean(np.log(prob[rows, y] + 1e-9))      # cross-entropy (M4)
    d_logit = prob.copy()
    d_logit[rows, y] -= 1                              # softmax minus one-hot
    d_logit /= len(y)
    grads = {k: np.zeros_like(v) for k, v in p.items()}
    d_state = (d_logit @ readout.T,) + tuple(np.zeros_like(s) for s in state[1:])
    for cache in reversed(caches):                     # backward through time
        d_state, g = back(p, cache, d_state)
        for k in grads:
            grads[k] += g[k]                           # same weights at every step: gradients add up
    return loss, float(np.mean(prob.argmax(1) == y)), grads, state[0].T @ d_logit


def make_batch(steps: int, batch: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """One-hot symbols: 0 to K-1 are answers, K to 2K-1 are noise. The first symbol is the answer."""
    ids = rng.integers(K, 2 * K, (steps, batch))
    y = rng.integers(0, K, batch)
    ids[0] = y
    return np.eye(2 * K)[ids], y


def gradient_check(cell: str, rng: np.random.Generator) -> float:
    """Compare the hand-written gradient with nudging one weight at a time."""
    init = CELLS[cell][0]
    p, readout = init(2 * K, 5, rng), rng.normal(0, 1, (5, K))
    xs, y = make_batch(6, 3, rng)
    _, _, grads, _ = loss_and_grads(cell, p, readout, xs, y)
    worst = 0.0
    for k in p:
        for _ in range(5):
            idx = tuple(rng.integers(0, s) for s in p[k].shape)
            old = p[k][idx]
            p[k][idx] = old + 1e-5
            up = loss_and_grads(cell, p, readout, xs, y)[0]
            p[k][idx] = old - 1e-5
            down = loss_and_grads(cell, p, readout, xs, y)[0]
            p[k][idx] = old
            worst = max(worst, abs((up - down) / 2e-5 - grads[k][idx]))
    return worst


def train(cell: str, steps: int, seed: int, n_hid: int = 32, iterations: int = 500) -> float:
    rng = np.random.default_rng(seed)
    p = CELLS[cell][0](2 * K, n_hid, rng)
    readout = rng.normal(0, 0.1, (n_hid, K))
    learned = list(p.values()) + [readout]
    m = [np.zeros_like(w) for w in learned]            # Adam's running averages (N3)
    v = [np.zeros_like(w) for w in learned]
    for t in range(1, iterations + 1):
        xs, y = make_batch(steps, 32, rng)
        _, _, grads, d_readout = loss_and_grads(cell, p, readout, xs, y)
        for j, g in enumerate(list(grads.values()) + [d_readout]):
            g = np.clip(g, -1, 1)                      # gradient clipping: cap exploding gradients
            m[j] = 0.9 * m[j] + 0.1 * g
            v[j] = 0.999 * v[j] + 0.001 * g ** 2
            learned[j] -= 0.005 * (m[j] / (1 - 0.9 ** t)) / (np.sqrt(v[j] / (1 - 0.999 ** t)) + 1e-8)
    xs, y = make_batch(steps, 500, rng)                # fresh sequences it has never seen
    return loss_and_grads(cell, p, readout, xs, y)[1]


def main() -> None:
    rng = np.random.default_rng(0)
    for cell in CELLS:
        print(f"{cell:9s} gradient check: largest error {gradient_check(cell, rng):.1e}")

    print("remember the first symbol through N steps of noise: 3 training runs each")
    for steps in (5, 30):
        for cell in CELLS:
            scores = [train(cell, steps, seed) for seed in range(3)]
            solved = sum(s > 0.95 for s in scores)
            print(f"N={steps:2d} {cell:9s} solved {solved} of 3   accuracies " + " ".join(f"{s:4.0%}" for s in scores))

    n_hid, n_in = 32, 2 * K
    for cell in CELLS:
        size = sum(w.size for w in CELLS[cell][0](n_in, n_hid, rng).values())
        print(f"{cell:9s} weights for {n_hid} hidden units: {size}")


if __name__ == "__main__":
    main()
