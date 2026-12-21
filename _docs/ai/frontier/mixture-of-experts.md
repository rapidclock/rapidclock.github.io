---
title: "Mixture of Experts"
description: "How a model can hold a trillion parameters and use only a few percent of them for each token. A router sends every token to a handful of specialist networks. See the routing, the balancing problem, and what it means for cost."
level: Advanced
time: 15 min
prereqs:
  - /ai/transformers/transformer-architecture/
next:
  - /ai/frontier/efficient-inference/
papers:
  - deepseek-2024
  - fedus-2021
  - jacobs-1991
  - shazeer-2017
---

## The problem

Capability has tracked parameter count, and so has cost: in a standard ("dense") transformer every parameter is used for every token. Doubling the model doubles the arithmetic per token. You want the knowledge capacity of a huge model at the running cost of a small one.

## Building the idea

### Step 1: Not every token needs everything

A token inside Python code and a token inside a French poem plausibly need different processing. In a dense model the same MLP ([The Transformer](/ai/transformers/transformer-architecture/)) handles both.

### Step 2: Replace one MLP with many, and a router

In each block, in place of the single feed-forward network, put `N` smaller ones, the **experts**, and a tiny **router**: one matrix that turns the token's vector into `N` scores. Attention stays as it is.

### Step 3: Use only the top few

For each token, keep the `k` highest scoring experts (say 2 of 8, or 8 of 256), run only those, and add their outputs weighted by the softmax of their scores. The other experts do no work for this token. In the program, 8 experts with top-2 routing store 16,384 expert parameters and use 4,096 per token: 25%.

### Step 4: Total versus active

That gives two sizes. **Total** parameters determine how much the model can know and how much memory it needs. **Active** parameters per token determine the arithmetic, and so roughly the speed and cost. Model names now state both: "235B-A22B" means 235 billion total, 22 billion active.

### Step 5: The balancing problem

Left alone, the router favours a few experts early in training; those get more gradient, improve, and are favoured more, while the rest never learn (**collapse**). Two fixes are in use. An extra loss term that penalises uneven traffic (Switch Transformer). Or, with no extra loss, a per-expert bias on the routing score that is nudged up for underused experts and down for overused ones after each batch (DeepSeek-V3). The program's untrained router already spreads traffic within a factor of 1.4; trained routers need the help.

### Step 6: Design choices

Many small experts give finer-grained combinations than a few large ones. Some designs add **shared experts** that every token passes through, to hold common knowledge so the routed experts can specialise.

### Step 7: What experts learn

Do not expect a "history expert". Studies find routing follows syntax and token-level patterns more than human topics. The useful mental model is a learned hash of the token's context into a subset of parameters, not a committee of specialists.

### Step 8: What it costs to serve

All experts must sit in memory, since any token may need any of them. Across many GPUs, each token's vector must travel to wherever its experts live and back. And tokens in one batch take different paths, which makes batching harder. MoE is cheap in arithmetic and demanding in memory and networking.

## The papers

{% include paper.html id="jacobs-1991" %}

**The idea.** Several networks and a gating network trained together, so that each network specialises on part of the input space. The original formulation; Hinton is an author.

{% include paper.html id="shazeer-2017" %}

**The idea.** Make the gate **sparse**: evaluate only the top-k experts per example, so thousands of experts cost about as much as a few. Introduced noisy top-k gating and a load-balancing loss.

**What to read.** Sections 1 and 2.

{% include paper.html id="fedus-2021" %}

**The idea.** Put the experts in the transformer's feed-forward layer and route each token to a single expert. Showed sparse models beat dense ones at equal compute.

**What to read.** Section 2 and figure 2.

{% include paper.html id="deepseek-2024" %}

**The idea.** A modern open recipe at scale: 256 routed experts plus one shared expert per layer, 8 active, 671 billion total parameters with 37 billion active, and load balancing without an auxiliary loss.

**What to read.** Section 2.1.

**What it changed.** With Mixtral (2023) it made MoE the default for large open-weight models.

## Try it yourself

{% include viz.html type="moe-router" %}

Sixty tokens from a mixed sentence of prose, code and numbers pass through one mixture-of-experts layer. The first two are shown step by step: router scores, the top k kept, the chosen experts run and mixed. Then the run speeds up and the bars under the experts count their traffic. With balancing off, the module simulates the feedback of training: an expert that wins a token gets better at it, so the router favours it more.

1. Hold top k at 2 and raise the number of experts from 8 to 64. The share of parameters used per token falls from 25% to 3%, while the work per token stays the same.
2. Turn balancing off and watch two or three experts take most of the traffic while others starve. Turn bias adjustment back on and the bars even out.
3. Turn on the shared expert: every token passes through it, on top of its routed experts.

## Build it by hand

**What you will have at the end.** A mixture-of-experts layer with a router and eight small networks, and measurements of the two things that matter about it: how little of it runs per token, and how unevenly the work is shared.

**Before you start.** [The Transformer](/ai/transformers/transformer-architecture/). [NumPy for this track](/ai/math/numpy/), builds 6 and 8.

### Build 1: Many small networks and a router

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

### Build 2: Route each token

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

### Build 3: Stored versus used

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

### Build 4: Who gets the traffic?

```python
load = np.bincount(chosen.ravel(), minlength=n_experts) / chosen.size
print("share of traffic per expert:", np.round(load, 2).tolist())
print(f"busiest expert gets {load.max() / load.min():.1f}x the traffic of the quietest")
```

With an untrained router some experts receive more tokens than others. Left alone during training this gets worse: a popular expert is trained more, improves, and attracts still more, while others are never chosen and never learn. Keeping the load even is called **load balancing** and is the main difficulty in training these models.

### Build 5: Real shapes

```python
# Published shapes (total vs active parameters per token):
for name, total_b, active_b in (("Mixtral 8x7B", 46.7, 12.9), ("DeepSeek-V3", 671, 37), ("Qwen3-235B-A22B", 235, 22)):
    print(f"{name:16s} {total_b:6.1f}B stored, {active_b:5.1f}B active ({active_b / total_b:.0%})")
```

### Check it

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

### Take it further

- Add a balancing term: measure each expert's share of traffic and subtract a small multiple of it from that expert's score before choosing. Watch the shares even out. DeepSeek-V3 balances its experts with a bias adjusted in this spirit.
- Rewrite the loop to process all the tokens assigned to one expert in a single matrix product.
- Add one **shared expert** that every token always uses, alongside the routed ones.
- Print which experts a given token picks as you move it a little. Routing is a hard choice, so a tiny change can switch experts. Why does that make training harder than for a dense layer?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
moe_layer(token):
    scores = token · router                 # one score per expert
    chosen = the k experts with the highest scores
    weights = softmax(scores of chosen)
    return sum over chosen of weights[e] * expert[e](token)

# during training, keep traffic even
after each batch:
    for each expert:
        if it received more than its share: lower its routing bias
        else: raise it
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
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
```

</div>
</div>

Output:

```text
output shape: (1000, 16)
expert parameters stored: 16,384; used per token: 4,096 (25%)
share of traffic per expert: [0.13, 0.11, 0.1, 0.15, 0.13, 0.13, 0.12, 0.12]
busiest expert gets 1.4x the traffic of the quietest
Mixtral 8x7B       46.7B stored,  12.9B active (28%)
DeepSeek-V3       671.0B stored,  37.0B active (6%)
Qwen3-235B-A22B   235.0B stored,  22.0B active (9%)
```

`MoELayer` holds a router and eight experts, each a small MLP stored as one slice of the `up` and `down` arrays. For every token, `token @ self.router` gives eight scores, `np.argsort(-scores)[:self.top_k]` keeps the indices of the two highest, and the softmax over just those two gives their weights. The inner loop runs only the chosen experts; the other six are never touched for that token, which is the whole saving.

`main` counts what that buys: 16,384 expert parameters stored, 4,096 used per token. `np.bincount` over the chosen indices measures the traffic: with an untrained router it is already uneven, 1.4 times more for the busiest expert than the quietest. The last lines print the same total-against-active split for three published models.

## Where it shows up

<!-- callout-dated -->

**As of December 2026.** MoE is the norm for large open-weight models: roughly 70% of open-weight releases above 50 billion total parameters in 2025 and 2026 use it (third-party analysis), with sparsity commonly between 10 and 30 times.

| Model | Total | Active | Experts (routed, active) |
| --- | --- | --- | --- |
| Mixtral 8x7B (2023) | 46.7B | 12.9B | 8, 2 |
| DeepSeek-V3 (2024) | 671B | 37B | 256, 8, plus 1 shared |
| Qwen3-235B-A22B (2025) | 235B | 22B | 128, 8 |
| Kimi K2 (2025) | about 1T | about 32B | 384, 8, plus 1 shared |
| Llama 4 Maverick (2025) | about 400B | about 17B | not confirmed here |

Later releases (DeepSeek V4 and V4.1, Qwen4, GLM-5.x, Kimi K3) continue the pattern; check their model cards for exact shapes before publishing. Closed frontier models do not disclose their architecture; MoE use there is widely assumed and unconfirmed.

<!-- /callout-dated -->

## Limits

- Memory follows total parameters: a 671B model needs memory for 671B even though each token touches 37B. Poor fit for a single small device.
- Communication between GPUs can dominate serving time.
- Training is more delicate (routing collapse, instability).
- Harder to fine-tune and to quantise uniformly than a dense model.

## Check yourself

<details class="check">
<summary>A model is labelled 235B-A22B. What do the two numbers mean, and which one sets the memory requirement?</summary>
<p>235 billion total parameters, 22 billion used per token. Memory follows the total.</p>
</details>

<details class="check">
<summary>Why does routing collapse happen?</summary>
<p>An expert that gets slightly more traffic gets more gradient, improves, and attracts still more traffic.</p>
</details>

<details class="check">
<summary>Which part of the transformer block does MoE replace?</summary>
<p>The feed-forward (MLP) part. Attention stays dense.</p>
</details>

<details class="check">
<summary>Why are many small experts preferred to a few large ones?</summary>
<p>More possible combinations of experts per token for the same active budget, so finer-grained specialisation.</p>
</details>
