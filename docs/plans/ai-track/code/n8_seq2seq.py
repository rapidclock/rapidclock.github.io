"""Recurrent networks in combination: stacked, bidirectional, and an encoder-decoder
trained by hand to copy a sequence through one fixed-size vector."""
import numpy as np

Params = dict[str, np.ndarray]
K = 8                                                  # symbols 0..7; id 8 is the START signal


def sigmoid(a: np.ndarray) -> np.ndarray:
    return 1 / (1 + np.exp(-a))


# ---------------------------------------------------------------- the GRU cell from N7
def gru_init(n_in: int, n_hid: int, rng: np.random.Generator) -> Params:
    limit = 1 / np.sqrt(n_hid)
    w = lambda rows, cols: rng.uniform(-limit, limit, (rows, cols))
    b = np.zeros(2 * n_hid)
    b[:n_hid] = 1.0                                    # keep gate starts fairly open
    return {"W": w(n_hid + n_in, 2 * n_hid), "b": b, "Wn": w(n_hid + n_in, n_hid), "bn": np.zeros(n_hid)}


def gru_step(p: Params, x: np.ndarray, h: np.ndarray) -> tuple[np.ndarray, tuple]:
    n = h.shape[1]
    z = np.hstack([h, x])
    a = sigmoid(z @ p["W"] + p["b"])
    keep, reset = a[:, :n], a[:, n:]
    zn = np.hstack([reset * h, x])
    cand = np.tanh(zn @ p["Wn"] + p["bn"])
    return keep * h + (1 - keep) * cand, (z, zn, h, keep, reset, cand)


def gru_back(p: Params, cache: tuple, dh: np.ndarray) -> tuple[np.ndarray, Params]:
    z, zn, h, keep, reset, cand = cache
    n = h.shape[1]
    d_cand = dh * (1 - keep) * (1 - cand ** 2)
    dzn = d_cand @ p["Wn"].T
    da = np.hstack([dh * (h - cand) * keep * (1 - keep), dzn[:, :n] * h * reset * (1 - reset)])
    dh_prev = dh * keep + dzn[:, :n] * reset + (da @ p["W"].T)[:, :n]
    return dh_prev, {"W": z.T @ da, "b": da.sum(0), "Wn": zn.T @ d_cand, "bn": d_cand.sum(0)}


def run(p: Params, xs: np.ndarray, h: np.ndarray) -> np.ndarray:
    """Feed a whole sequence (steps, batch, n_in); return the memory after every step."""
    states = []
    for x in xs:
        h, _ = gru_step(p, x, h)
        states.append(h)
    return np.stack(states)


# ---------------------------------------------------------------- encoder-decoder
def one_hot(ids: np.ndarray) -> np.ndarray:
    return np.eye(K + 1)[ids]


def init_model(n_hid: int, rng: np.random.Generator) -> dict[str, Params]:
    return {"enc": gru_init(K + 1, n_hid, rng), "dec": gru_init(K + 1, n_hid, rng),
            "out": {"W": rng.normal(0, 0.1, (n_hid, K))}}


def loss_and_grads(model: dict[str, Params], src: np.ndarray):
    """src: (steps, batch) symbol ids. The decoder must reproduce src."""
    steps, batch = src.shape
    n_hid = model["out"]["W"].shape[0]
    h, enc_caches = np.zeros((batch, n_hid)), []
    for x in one_hot(src):                             # encoder: read the source
        h, cache = gru_step(model["enc"], x, h)
        enc_caches.append(cache)
    # h is now the only thing the decoder knows about the source.
    dec_in = np.vstack([np.full((1, batch), K), src[:-1]])   # teacher forcing: START, then the right answers
    dec_caches, states, d_logits, loss = [], [], [], 0.0
    for x, target in zip(one_hot(dec_in), src):        # decoder: write it out again
        h, cache = gru_step(model["dec"], x, h)
        dec_caches.append(cache)
        states.append(h)
        logits = h @ model["out"]["W"]
        prob = np.exp(logits - logits.max(1, keepdims=True))
        prob /= prob.sum(1, keepdims=True)
        loss -= np.mean(np.log(prob[np.arange(batch), target] + 1e-9)) / steps
        prob[np.arange(batch), target] -= 1            # softmax minus one-hot
        d_logits.append(prob / (batch * steps))
    grads = {name: {k: np.zeros_like(v) for k, v in p.items()} for name, p in model.items()}
    dh = np.zeros((batch, n_hid))
    for cache, state, d in zip(reversed(dec_caches), reversed(states), reversed(d_logits)):
        grads["out"]["W"] += state.T @ d
        dh, g = gru_back(model["dec"], cache, dh + d @ model["out"]["W"].T)
        for k in g:
            grads["dec"][k] += g[k]
    for cache in reversed(enc_caches):                 # the blame crosses the bridge into the encoder
        dh, g = gru_back(model["enc"], cache, dh)
        for k in g:
            grads["enc"][k] += g[k]
    return loss, grads


def translate(model: dict[str, Params], src: np.ndarray) -> np.ndarray:
    """No teacher now: the decoder is fed its own previous output."""
    steps, batch = src.shape
    h = run(model["enc"], one_hot(src), np.zeros((batch, model["out"]["W"].shape[0])))[-1]
    token, out = np.full(batch, K), []
    for _ in range(steps):
        h, _ = gru_step(model["dec"], one_hot(token), h)
        token = (h @ model["out"]["W"]).argmax(1)
        out.append(token)
    return np.stack(out)


def train(n_hid: int, rng: np.random.Generator, iterations: int = 3000) -> dict[str, Params]:
    model = init_model(n_hid, rng)
    learned = [w for p in model.values() for w in p.values()]
    m, v = [np.zeros_like(w) for w in learned], [np.zeros_like(w) for w in learned]
    for t in range(1, iterations + 1):
        src = rng.integers(0, K, (rng.integers(2, 13), 32))   # a batch of one random length, 2 to 12
        _, grads = loss_and_grads(model, src)
        for j, g in enumerate(g for p in grads.values() for g in p.values()):
            g = np.clip(g, -1, 1)
            m[j] = 0.9 * m[j] + 0.1 * g
            v[j] = 0.999 * v[j] + 0.001 * g ** 2
            learned[j] -= 0.005 * (m[j] / (1 - 0.9 ** t)) / (np.sqrt(v[j] / (1 - 0.999 ** t)) + 1e-8)
    return model


def main() -> None:
    rng = np.random.default_rng(0)
    xs = one_hot(rng.integers(0, K, (6, 1)))           # one sequence of 6 symbols

    # 1. Stacked: the second layer reads the first layer's memories, not the raw input.
    layer1, layer2 = gru_init(K + 1, 16, rng), gru_init(16, 16, rng)
    low = run(layer1, xs, np.zeros((1, 16)))
    high = run(layer2, low, np.zeros((1, 16)))
    print("stacked: input", xs.shape, "-> layer 1", low.shape, "-> layer 2", high.shape)

    # 2. Bidirectional: one network reads left to right, another right to left; glue the two.
    back = gru_init(K + 1, 16, rng)

    def both_ways(seq: np.ndarray) -> np.ndarray:
        forward = run(layer1, seq, np.zeros((1, 16)))
        backward = run(back, seq[::-1], np.zeros((1, 16)))[::-1]
        return np.concatenate([forward, backward], axis=2)

    changed = xs.copy()
    changed[4] = one_hot(np.array([(xs[4].argmax() + 1) % K]))   # alter the symbol at position 4
    moved_one_way = np.abs(run(layer1, changed, np.zeros((1, 16))) - low).max(axis=(1, 2)) > 1e-9
    moved_both = np.abs(both_ways(changed) - both_ways(xs)).max(axis=(1, 2)) > 1e-9
    print("change position 4; positions whose output moves, one direction: ", np.flatnonzero(moved_one_way).tolist())
    print("change position 4; positions whose output moves, both directions:", np.flatnonzero(moved_both).tolist())

    # 3. Encoder-decoder: copy a sequence through one vector, for two vector sizes.
    print("copying a sequence through one vector: share of sequences copied perfectly")
    print("memory   length 4   length 8   length 12")
    for n_hid in (8, 32):
        model = train(n_hid, rng)
        scores = []
        for length in (4, 8, 12):
            src = rng.integers(0, K, (length, 500))
            scores.append(np.mean((translate(model, src) == src).all(axis=0)))
        print(f"{n_hid:6d}   " + "   ".join(f"{s:8.0%}" for s in scores))
    src = np.array([[3], [1], [4], [1], [5]])
    print("source", src[:, 0].tolist(), "-> output", translate(model, src)[:, 0].tolist())


if __name__ == "__main__":
    main()
