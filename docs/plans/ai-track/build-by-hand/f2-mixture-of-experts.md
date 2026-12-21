# Build it by hand: F2. Mixture of experts

Program: `code/f2_moe.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A mixture-of-experts layer with a router and eight small networks, and measurements of the two things that matter about it: how little of it runs per token, and how unevenly the work is shared.

**Before you start.** T4. [NumPy for this track](m0-numpy.md), builds 6 and 8.

## Build 1: Many small networks and a router

In a standard block every token passes through the same feed-forward network. A **mixture of experts** (MoE) layer replaces it with several, of which each token uses only a few.

```python
class MoELayer:
    def __init__(self, d: int, n_experts: int, top_k: int, rng: np.random.Generator) -> None:
        self.top_k = top_k
        self.router = rng.normal(0, 1, (d, n_experts))                    # one score per expert
        self.up = rng.normal(0, 0.1, (n_experts, d, 4 * d))               # each expert is a small MLP
        self.down = rng.normal(0, 0.1, (n_experts, 4 * d, d))
```

Each **expert** is an ordinary feed-forward network: widen, ReLU, narrow. The **router** is one matrix that turns a token's vector into one score per expert.

## Build 2: Route each token

```python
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
```

For each token: score the experts, keep the `top_k` highest, turn those scores into weights that sum to 1 with a softmax, run only those experts, and add their outputs in those proportions. The other experts do no work for this token. The loop is written for clarity; real implementations group tokens by expert.

## Build 3: Stored versus used

```python
rng = np.random.default_rng(0)
d, n_experts, top_k = 16, 8, 2
layer = MoELayer(d, n_experts, top_k, rng)
tokens = rng.normal(0, 1, (1000, d))
out, chosen = layer(tokens)
print("output shape:", out.shape)

per_expert = 2 * d * 4 * d
total, active = n_experts * per_expert, top_k * per_expert
print(f"expert parameters stored: {total:,}; used per token: {active:,} ({active / total:.0%})")
```

The layer stores eight experts and each token uses two, so a quarter of the layer's parameters do the work for any one token. Knowledge can be spread over a very large model while the cost per token stays that of a small one. Parameters used per token are called **active parameters**.

## Build 4: Who gets the traffic?

```python
load = np.bincount(chosen.ravel(), minlength=n_experts) / chosen.size
print("share of traffic per expert:", np.round(load, 2).tolist())
print(f"busiest expert gets {load.max() / load.min():.1f}x the traffic of the quietest")
```

With an untrained router some experts receive more tokens than others. Left alone during training this gets worse: a popular expert is trained more, improves, and attracts still more, while others are never chosen and never learn. Keeping the load even is called **load balancing** and is the main difficulty in training these models.

## Build 5: Real shapes

```python
# Published shapes (total vs active parameters per token):
for name, total_b, active_b in (("Mixtral 8x7B", 46.7, 12.9), ("DeepSeek-V3", 671, 37), ("Qwen3-235B-A22B", 235, 22)):
    print(f"{name:16s} {total_b:6.1f}B stored, {active_b:5.1f}B active ({active_b / total_b:.0%})")
```

## Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
output shape: (1000, 16)
expert parameters stored: 16,384; used per token: 4,096 (25%)
share of traffic per expert: [0.13, 0.11, 0.1, 0.15, 0.13, 0.13, 0.12, 0.12]
busiest expert gets 1.4x the traffic of the quietest
Mixtral 8x7B       46.7B stored,  12.9B active (28%)
DeepSeek-V3       671.0B stored,  37.0B active (6%)
Qwen3-235B-A22B   235.0B stored,  22.0B active (9%)
```

25% of expert parameters used per token, and a visibly uneven traffic share.

**Break it on purpose.** Change `d, n_experts, top_k = 16, 8, 2` to `d, n_experts, top_k = 16, 8, 8` and run it again. These lines change:

```text
expert parameters stored: 16,384; used per token: 16,384 (100%)
share of traffic per expert: [0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12]
busiest expert gets 1.0x the traffic of the quietest
```

With every expert active for every token the layer is dense again: all parameters are used, nothing is saved, and each expert gets the same traffic. Sparsity, a small `top_k` against a large expert count, is the entire point.

## Take it further

- Add a balancing term: measure each expert's share of traffic and subtract a small multiple of it from that expert's score before choosing. Watch the shares even out. DeepSeek-V3 balances its experts with a bias adjusted in this spirit.
- Rewrite the loop to process all the tokens assigned to one expert in a single matrix product.
- Add one **shared expert** that every token always uses, alongside the routed ones.
- Print which experts a given token picks as you move it a little. Routing is a hard choice, so a tiny change can switch experts. Why does that make training harder than for a dense layer?
