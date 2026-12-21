"""A mixture-of-experts layer: a router sends each token to a few of many small networks."""
import numpy as np


class MoELayer:
    def __init__(self, d: int, n_experts: int, top_k: int, rng: np.random.Generator) -> None:
        self.top_k = top_k
        self.router = rng.normal(0, 1, (d, n_experts))                    # one score per expert
        self.up = rng.normal(0, 0.1, (n_experts, d, 4 * d))               # each expert is a small MLP
        self.down = rng.normal(0, 0.1, (n_experts, 4 * d, d))

    def __call__(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        out = np.zeros_like(x)
        chosen = np.zeros((len(x), self.top_k), dtype=int)
        for i, token in enumerate(x):
            scores = token @ self.router
            top = np.argsort(-scores)[:self.top_k]                        # keep the k best experts
            gate = np.exp(scores[top] - scores[top].max())
            gate /= gate.sum()                                            # their weights sum to 1
            for g, e in zip(gate, top):                                   # only these experts run
                out[i] += g * (np.maximum(0, token @ self.up[e]) @ self.down[e])
            chosen[i] = top
        return out, chosen


def main() -> None:
    rng = np.random.default_rng(0)
    d, n_experts, top_k = 16, 8, 2
    layer = MoELayer(d, n_experts, top_k, rng)
    tokens = rng.normal(0, 1, (1000, d))
    out, chosen = layer(tokens)
    print("output shape:", out.shape)

    per_expert = 2 * d * 4 * d
    total, active = n_experts * per_expert, top_k * per_expert
    print(f"expert parameters stored: {total:,}; used per token: {active:,} ({active / total:.0%})")

    load = np.bincount(chosen.ravel(), minlength=n_experts) / chosen.size
    print("share of traffic per expert:", np.round(load, 2).tolist())
    print(f"busiest expert gets {load.max() / load.min():.1f}x the traffic of the quietest")

    # Published shapes (total vs active parameters per token):
    for name, total_b, active_b in (("Mixtral 8x7B", 46.7, 12.9), ("DeepSeek-V3", 671, 37), ("Qwen3-235B-A22B", 235, 22)):
        print(f"{name:16s} {total_b:6.1f}B stored, {active_b:5.1f}B active ({active_b / total_b:.0%})")


if __name__ == "__main__":
    main()
