"""One complete transformer block, forward pass only, with shapes printed."""
import numpy as np


def softmax(x: np.ndarray) -> np.ndarray:
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def layer_norm(x: np.ndarray) -> np.ndarray:
    return (x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)


def positions(seq_len: int, d_model: int) -> np.ndarray:
    """The sine/cosine position signal from the 2017 paper."""
    pos = np.arange(seq_len)[:, None]
    freq = 1 / 10000 ** (np.arange(0, d_model, 2) / d_model)
    out = np.zeros((seq_len, d_model))
    out[:, 0::2], out[:, 1::2] = np.sin(pos * freq), np.cos(pos * freq)
    return out


class Block:
    def __init__(self, d_model: int, n_heads: int, rng: np.random.Generator) -> None:
        self.n_heads, self.d_head = n_heads, d_model // n_heads
        init = lambda *shape: rng.normal(0, 0.1, shape)
        self.W_q, self.W_k, self.W_v, self.W_o = (init(d_model, d_model) for _ in range(4))
        self.W_up, self.W_down = init(d_model, 4 * d_model), init(4 * d_model, d_model)

    def attend(self, x: np.ndarray) -> np.ndarray:
        T = len(x)
        split = lambda m: (x @ m).reshape(T, self.n_heads, self.d_head).transpose(1, 0, 2)
        q, k, v = split(self.W_q), split(self.W_k), split(self.W_v)      # (heads, T, d_head)
        scores = q @ k.transpose(0, 2, 1) / np.sqrt(self.d_head)         # (heads, T, T)
        scores = np.where(np.tri(T, dtype=bool), scores, -np.inf)        # causal mask
        mixed = softmax(scores) @ v                                       # (heads, T, d_head)
        return mixed.transpose(1, 0, 2).reshape(T, -1) @ self.W_o        # glue heads back together

    def __call__(self, x: np.ndarray) -> np.ndarray:
        x = x + self.attend(layer_norm(x))                               # 1. words talk to each other
        hidden = np.maximum(0, layer_norm(x) @ self.W_up)                # 2. each word thinks alone
        return x + hidden @ self.W_down                                  # "+" is the residual stream


def main() -> None:
    rng = np.random.default_rng(0)
    d_model, seq_len = 16, 5
    tokens = rng.normal(0, 1, (seq_len, d_model))                        # 5 token embeddings
    block = Block(d_model, n_heads=4, rng=rng)

    out = block(tokens + positions(seq_len, d_model))
    print("in:", tokens.shape, "out:", out.shape)

    # Causal: changing the last token must not change earlier outputs.
    changed = tokens.copy()
    changed[-1] = rng.normal(0, 1, d_model)                              # a different last token
    out2 = block(changed + positions(seq_len, d_model))
    print("earlier positions unchanged:", bool(np.allclose(out[:-1], out2[:-1])))

    # Without positions, attention cannot tell order: swap two tokens and
    # the last position's output stays the same.
    swapped = tokens[[1, 0, 2, 3, 4]]
    same_without = np.allclose(block(tokens)[-1], block(swapped)[-1])
    same_with = np.allclose(out[-1], block(swapped + positions(seq_len, d_model))[-1])
    print("order ignored without positions:", bool(same_without), "| with positions:", bool(same_with))

    n_params = 4 * d_model * d_model + 2 * 4 * d_model * d_model
    print(f"parameters in this block: {n_params:,}")


if __name__ == "__main__":
    main()
