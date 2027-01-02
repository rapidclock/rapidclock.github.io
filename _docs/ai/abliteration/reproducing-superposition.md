---
title: "Research Lab: Two Features, One Hidden Unit"
description: "Reproduce a small part of Toy Models of Superposition. Train ten initialisations together, declare the scoring rule first and test how seed choice changes the conclusion."
kind: list
level: Advanced
time: 45 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/abliteration/feature-audit/
next:
  - /ai/abliteration/decoder-intervention/
papers:
  - elhage-2022
---

You have to review a proposal to remove one neuron that responds to billing. Someone points out that it also responds to access. Is that a training accident or a useful way of fitting two signals into a tiny space?

Rather than take an explanation on trust, reproduce one result from [Toy Models of Superposition, “Superposition as a Phase Change”](https://transformer-circuits.pub/2022/toy_model/index.html#phase-change). Read as far as the first experiment with two features and one hidden dimension. Leave the theoretical discussion closed until you have made a prediction.

## Turn the paper into a contract

A feature is a positive strength between zero and one when present, otherwise zero. The authors vary how often features are absent and the importance of reconstructing the second feature. They train multiple models per setting. We will reproduce a slice of the experiment, on a CPU, with an explicit local scoring rule.

Write this contract in your lab book **before** running [replicate.py](/assets/labs/llm/replicate.py).

| Question | Decision for this replication |
| --- | --- |
| What varies? | Probability of absence 0, 0.6 or 0.95. Weight 0.3 or 1 on the second feature's squared error, which the paper calls its importance. |
| What stays fixed? | Independent features, uniform active strengths, one hidden number, tied weights and a rectified output. |
| When do we count opposite use? | Weights have opposite signs and both magnitudes exceed 0.5. |
| What would support the claim? | Within each importance setting, more opposite use at 0.95 than at 0. |
| What will we preserve? | All ten runs and a second count after omitting the worst validation run. |
| What differs from the paper? | A small grid, chosen training schedule, explicit threshold and validation protocol. |

The aim is to check a qualitative change, not to recover an entire published figure. Record your Python and PyTorch versions. Keep the first result even if changing the seed gives a cleaner picture.

## Work one network by hand

Use two weights, 1 and −1. With zero biases our hidden number is the first feature minus the second. Decode with those same weights. Keep only positive results.

| Input | Hidden | Reconstructed pair |
| --- | ---: | --- |
| (1, 0) | 1 | (1, 0) |
| (0, 1) | −1 | (0, 1) |
| (1, 1) | 0 | (0, 0) |
| (0.8, 0.3) | 0.5 | (0.5, 0) |

The first two examples explain the attraction of sharing. The third shows the collision. If both features appear independently on one request in twenty, only about one in four hundred has both. With the very same weights, the frequency of interference changes dramatically.

Now ablate the single hidden number. With zero biases all four inputs reconstruct as zero. Label the neuron from examples with positive activation only and you will completely miss what a negative value was doing. That mistake could survive a review of the largest positive activations.

## Translate the methods paragraph into code

Use `python -m pip install torch` in your project environment if needed. Try to implement the generator and the tied decoder before reading the solution. All ten models should see the same samples at each step. A sample is one pair of strengths. The ten models need independent parameters, not ten copies of a single parameter tensor.

<details class="check" markdown="1">
<summary>Check shapes, then check the hand calculation</summary>

```python
import torch


def sample(n: int, sparse: float, rng: torch.Generator) -> torch.Tensor:
    active = torch.rand(n, 2, generator=rng) >= sparse
    return active * torch.rand(n, 2, generator=rng)


def reconstruct(x: torch.Tensor, w: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    h = x @ w.T
    return torch.relu(h[:, :, None] * w + b)
```

With a batch of 256 rows, `x @ w.T` gives 256 by 10 hidden numbers. Appending a singleton dimension lets each model multiply by its own two weights. The result has shape 256 by 10 by 2. The test in the main block uses one model and the first three hand examples.

</details>

Inside `risk`, sum the two squared errors after multiplying the second by its importance. Average across examples. Keep one loss per initialisation. Summing those ten scalars for backpropagation works because the parameter rows are independent. Inspect what would happen if you averaged over models before selecting the worst.

## Run and read a small replication

Run `python replicate.py`. The program draws fresh training rows, then separate validation and evaluation batches. It ranks models by validation loss and reports the mean evaluation loss of the remaining nine. In the reference run every setting started its own generator at seed 13.

| Missing probability | Second importance | Opposite use among nine | Among all ten | Mean loss among nine |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0.3 | 0 | 0 | 0.0252 |
| 0.6 | 0.3 | 3 | 4 | 0.0284 |
| 0.95 | 0.3 | 8 | 8 | 0.0012 |
| 0 | 1 | 0 | 0 | 0.0835 |
| 0.6 | 1 | 5 | 5 | 0.0689 |
| 0.95 | 1 | 5 | 5 | 0.0072 |

Both endpoint comparisons meet the contract. The middle of the table deserves caution. Zero opposite-use classifications does not imply the second feature was reconstructed well or ignored completely. Inspect both weights and both biases of each model to see which cases your threshold grouped together.

Why might the very sparse row show a small average loss even for a poor model? At 0.95 absence, just over 90% of rows have two zeros. Report error conditional on an active feature and on collisions separately before deciding which network you trust.

## Review the experiment like a sceptic

1. Change the generator seed to 14. Do the endpoint comparisons survive? Do all counts reproduce?
2. Replace `loss.sum()` with `loss[0]`. Which models now receive useful gradients? Explain why reporting ten independent trained models would be false.
3. Keep the marginal activation rate fixed but make the two features always appear together. Write down which part of the argument about rarity fails.

<details class="check" markdown="1">
<summary>Reference results and a new hypothesis</summary>

At seed 14 the counts among the selected nine were 0, 1, 8 at importance 0.3 and 0, 4, 4 at importance 1. Both endpoint comparisons survived. Exact counts depend on optimisation and random data. The ten models share batches, so they do not represent ten independent samples of training data.

Only the first row of weights and bias learns from `loss[0]`. The other nine still produce outputs. Look at parameter changes, not just the shape of the result.

For the third test draw one presence flag per row with `torch.rand(n, 1, generator=rng) >= sparse`. Broadcasting applies it to both strengths. At 0.95 absence, collisions now occur in about one row in twenty instead of one in four hundred. Record your new prediction before training.

</details>

## Submit a reproduction note

Include the exact section of the source, the contract, your environment, code revision, raw counts, deviations and a counterexample to any overly broad interpretation. Explain why finding opposite use in a deliberately tiny model does not establish that a particular feature in [your BERT dictionary](/ai/abliteration/feature-audit/) has the same mechanism.

**Hint.** Preserve the model IDs when changing which input rows count. Ask whether a collision is rare *given* that one feature is present.

<details class="check" markdown="1">
<summary>Read the rare cases and draft a reproduction note</summary>

Averaging the validation losses first would collapse ten model IDs to one scalar. Keep the original `valid` vector. In `experiment` add this just after `errors = risk(test)`.

```python
        active = (test > 0).sum(1)
        for mask in (active >= 1, active == 2):
            if mask.any():
                print("subset", int(mask.sum()), float(risk(test[mask])[keep].mean()))
        print(torch.cat([w, b], dim=1))
```

The first mask includes collisions. The second excludes everything else. Select the same nine models for each so the harder rows cannot change who gets tested. The last print puts the two weights next to the two biases for each model. A model with weights (1, −0.4) uses opposite signs but misses our magnitude threshold.

At seed 13 with importance 0.3 and absence 0.95, 777 rows have at least one active feature. Their mean loss is 0.0126. The 19 collisions average 0.2295. The overall 0.0012 hides a difficult slice.

For the dependent-features extension change **only** the shape of the first random draw in `sample` to `(n, 1)`. Keep the strength draw at `(n, 2)` and seed 13. At importance 0.3 I get 0, 0, 0 opposite-use models among nine. At importance 1 I get 0, 3, 3. The first setting no longer meets the endpoint criterion. Sharing a presence flag makes even a rare event collide every time it occurs.

An example note for the original run follows. Attach your version output from `python --version` and `python -m pip show torch`, plus the exact script and its revision.

> I tested the two-feature experiment in “Superposition as a Phase Change” with independent presence flags, 800 updates and ten initialisations per setting. At missing rates 0, 0.6 and 0.95 my counts among ten were 0/4/8 and 0/5/5 for importance 0.3 and 1 respectively. After omitting one model per setting on validation loss they were 0/3/8 and 0/5/5. Both endpoint comparisons passed our local threshold. The shared-flag run broke one comparison. The paper inspired the experiment. The threshold and validation protocol are ours. A signed hidden number can carry two signals in this toy task. We did not observe the training process or feature co-occurrences that produced a particular BERT activation.

</details>

{% include paper.html id="elhage-2022" %}

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
verify a hand-designed one-unit model
for six combinations of importance and absence rate
train ten tied models on common fresh examples
select on validation and evaluate on another draw
report opposite use with and without the omitted run
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import torch


def sample(n: int, sparse: float, rng: torch.Generator) -> torch.Tensor:
    active = torch.rand(n, 2, generator=rng) >= sparse
    return active * torch.rand(n, 2, generator=rng)


def reconstruct(x: torch.Tensor, w: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    h = x @ w.T
    return torch.relu(h[:, :, None] * w + b)


def experiment(sparse: float, importance: float) -> None:
    rng = torch.Generator().manual_seed(13)
    w = torch.randn(10, 2, generator=rng).requires_grad_()
    b = torch.zeros(10, 2, requires_grad=True)
    cost = torch.tensor([1., importance])
    opt = torch.optim.Adam([w, b], lr=0.02)

    def risk(x):
        error = reconstruct(x, w, b) - x[:, None, :]
        return (error.square() * cost).sum(2).mean(0)

    for _ in range(800):
        loss = risk(sample(256, sparse, rng))
        opt.zero_grad()
        loss.sum().backward()
        opt.step()

    with torch.no_grad():
        valid = risk(sample(4096, sparse, rng))
        keep = valid.argsort()[:-1]
        test = sample(8192, sparse, rng)
        errors = risk(test)
        shared = (w[:, 0] * w[:, 1] < 0) & (w.abs().min(1).values > 0.5)
        print(sparse, importance, int(shared[keep].sum()), int(shared.sum()),
              round(float(errors[keep].mean()), 4))


if __name__ == "__main__":
    torch.set_num_threads(1)
    cases = torch.tensor([[1., 0.], [0., 1.], [1., 1.]])
    pred = reconstruct(cases, torch.tensor([[1., -1.]]), torch.zeros(1, 2))
    torch.testing.assert_close(pred[:, 0], torch.tensor([[1., 0.], [0., 1.], [0., 0.]]))
    for importance in [0.3, 1.]:
        for sparse in [0., 0.6, 0.95]:
            experiment(sparse, importance)
```

</div>
</div>
