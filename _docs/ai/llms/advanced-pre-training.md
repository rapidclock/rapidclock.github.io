---
title: "Advanced Pre-training Techniques"
description: "Spend a fixed compute budget, change what a model reads halfway through and measure what it forgets. Then design a controlled test of a frontier training recipe."
level: Advanced
time: 29 min
as_of: 2026-12
prereqs:
  - /ai/llms/model-pre-training/
  - /ai/transformers/build-a-gpt/
next:
  - /ai/frontier/modern-transformer-stack/
  - /ai/frontier/mixture-of-experts/
  - /ai/llms/evaluating-llms/
papers:
  - hoffmann-2022
  - deepseek-2024
  - olmo-2025
  - nvidia-2026
---

## The problem

You have a model that reads river surveys. You want it to read financial reports too. You have enough time for another 400 examples. A colleague suggests spending all 400 on finance. Another wants to spend half of them rereading the river surveys.

The first plan wins on finance. The second wins if both kinds of reader matter equally. Then a third colleague uses exactly the same 200 examples of each kind, changes their order and gets a different answer.

We will reproduce all three runs. The question behind them comes up at every scale. Given the cost of one more update, what should go into it, and how will you know whether it helped?

## Building the idea

### Step 1: Put a price on the run

A matrix weight does roughly one multiply and one add per token on the forward pass. Backpropagation does about the same work twice more, once for the input gradient and once for the weight gradient. Counting each multiply and add separately gives a useful estimate for a dense transformer.

`training operations ≈ 6 × parameters × tokens processed`

A **FLOP** is one floating-point operation. With a budget of 1.2 × 10¹⁸ FLOPs you can try any of these.

| Parameters | Tokens | Tokens per parameter |
| --- | --- | --- |
| 50 million | 4 billion | 80 |
| 100 million | 2 billion | 20 |
| 200 million | 1 billion | 5 |

The big model has more room to store distinctions. The small one gets four times as many chances to see them. The middle row is a sensible first trial given the Chinchilla experiments ({% include paper.html id="hoffmann-2022" compact=true %}). Their rough ratio came from fitting curves to particular runs. It changes with the data, architecture and the cost you care about. Millions of future requests can justify training a smaller model for longer.

To estimate your own **scaling law**, run three sizes at each of several smaller budgets. Hold the tokenizer and evaluation text fixed. At each budget mark the lowest validation loss against size. If an end point wins, widen the range. Fit the trend through the winners and try to predict a budget you held back before extrapolating further. Repeat close calls with different random seeds.

For a time estimate, measure sustained throughput with the actual sequence length and checkpoint schedule. At 50,000 tokens a second, two billion tokens take about 11.1 hours. Doubling the advertised peak FLOPs of the device need not halve that time.

### Step 2: Turn a percentage into a reading list

Suppose only 100 million of your tokens are financial text. Sampling it at 25% in the two-billion-token run asks for 500 million tokens. That is five passes on average. Sampling documents uniformly can miss the target badly if the reports are longer than the surveys. Log tokens actually scored per source.

A **data mixture** allocates those draws. A **curriculum** also says when they occur. Three ways to spend a scarce source are to repeat it, to save some for later or to generate new exercises from it. Each needs a different check.

- **Repetition.** Plot loss on fresh reports against the number of passes. If only the repeated reports improve, reduce the share or broaden the source.
- **Selection.** Train small copies with one source swapped out at a time. Give the replacement the same token budget. Check what the quality filter discarded, especially short documents and less common languages.
- **Synthetic data.** For a ledger, sample transactions, compute the balance independently and reject generated explanations with inconsistent totals. Split by underlying ledger before generating variants. A thousand phrasings of one problem still make one family of problems. Keep real reports for evaluation and count generation cost.

### Step 3: Change course without starting over

**Continued pre-training** starts from an existing checkpoint and keeps doing the prediction exercise on a new stream. The new stream might cover a profession, a language or a more recent period. **Midtraining** often means a planned stage between broad pre-training and the final task training. It can include worked solutions and instructions. Check which tokens receive loss before drawing conclusions from a stage's name.

Our model sees `bank` and has two possible next words, `erodes` and `lends`. In a batch of ten river examples one says `lends`. In ten finance examples nine do. Start with 80 updates on river batches. Save the resulting score.

Training only on finance now moves the very number the river reader relies on. This loss of an old skill while learning a new one is **catastrophic forgetting** when severe. Mixing some old examples back in is **replay**.

With a quarter replay the expected share of `lends` is

`0.75 × 0.9 + 0.25 × 0.1 = 0.7`.

We will use the exact expected gradient, so a quarter batch can mean 2.5 examples without any rounding. That makes it easy to see the effect of order without random variation.

### Step 4: Separate the training mix from the exam

Keep two fixed exams. On river text the loss is the average of one charge for `lends` and nine for `erodes`. Reverse the weights for finance. Decide how you will value the exams *before* looking at the runs.

For equal use, average the two losses. For a product that needs to keep working on rivers, try a different rule. Minimise finance loss subject to river loss staying below 0.8. A single combined score can hide a broken promise.

Why does order matter? Suppose the model already predicts `lends` with probability 0.5. An evenly mixed batch has gradient zero. A finance batch still has gradient `0.5 − 0.9 = −0.4`. Saving all the finance batches for the end keeps pushing the score up long after the mixed run would have settled.

### Step 5: Decide how hard to push

In a large network different weights see gradients of very different sizes. **AdamW** keeps moving averages of the gradient and its square. It divides the smoothed direction by an estimate of the typical gradient size, then shrinks selected weights separately. Restoring the weights while losing those averages changes the next update.

A **warmup, stable, decay** schedule starts with small steps, climbs to a working rate, holds it, then reduces it to settle the weights. A stable stretch gives you somewhere to branch. Save a checkpoint there and try several short decays from the same point. If you change the data and the rate together, run all four combinations of old and new data with old and new rates. Otherwise you cannot say which change helped.

When loss spikes, record the batch IDs, gradient norm before clipping, learning rate and any non-finite values. Replay from the last good checkpoint with the same batch. If higher precision fixes it, inspect the numerical range. If it follows one shard, inspect its lengths, repeated tokens and masks. **Gradient clipping** rescales an excessively long gradient vector before the update. It cannot repair an invalid target.

### Step 6: Fit the update on the machines

Suppose one device holds two sequences of 2,048 tokens. On eight independent data replicas, accumulating four such **micro-batches** before updating gives `2 × 2,048 × 8 × 4 = 131,072` token positions per update. If 10% are padding, the useful count is smaller. Combine the loss sums and valid counts as in [Model Pre-training](/ai/llms/model-pre-training/).

What ran out determines what to split.

| Bottleneck | Technique | What you pay |
| --- | --- | --- |
| One device is too slow | Data parallelism processes different examples on replicas and averages gradients | Transferring gradients between replicas |
| Optimiser state and weights fill memory | Fully sharded data parallelism divides state across workers and gathers weights as layers run | Fetching each layer's weights |
| A single layer is too wide | Tensor parallelism splits its matrix products | Communication inside each layer |
| Too many layers for one device | Pipeline parallelism hands hidden states from one group of layers to the next | Idle time while the pipeline fills and drains |
| Saved intermediate results fill memory | Activation checkpointing keeps only selected results and recomputes the rest during backpropagation | Extra forward computation |

Four devices cooperating on *one* tensor do not count as four data replicas. To test your implementation, disable dropout, feed the same examples through one large batch and through accumulated micro-batches and compare the resulting gradients within rounding error.

### Step 7: Teach the model to use a longer past

Going from 2,048 to 8,192 tokens gives each query four times as many possible keys and creates four times as many queries. Full attention has roughly sixteen times the pairs per sequence. Even at fixed total tokens that part costs about four times as much. The six-times rule in Step 1 leaves out this length-dependent work.

One approach is to learn most language patterns in short windows, then train on longer documents. With rotary positions, distances turn into angles. Adjusting the rotation frequencies can put longer distances in a range the model has practised. The model still needs examples where the distant words matter. Packing unrelated short notes into a huge window rarely supplies them.

Make a test document with a random account label near the beginning, several plausible alternatives in the middle and a query at the end. Move the correct label through the document while holding length fixed. Then vary length. Finally ask for a total that requires two entries far apart. Successful lookup alone says little about combining evidence. Retest short prompts too.

### Step 8: Read a frontier recipe, December 2026

Look for three details in public reports. Each changes how you interpret a headline number.

1. **Which weights work on each token?** In a [mixture of experts](/ai/frontier/mixture-of-experts/) a router picks a few networks per token. Active parameters give a first estimate of matrix work. All experts still need storage, and sending tokens to busy experts can dominate step time. Measure the busiest worker as well as the mean.
2. **How many predictions train each position?** In DeepSeek-V3, the main prediction after `rain` targets `falls`. An extra module combines the hidden state with the actual next token `falls` to predict `<end>`. Its weighted loss gives the shared network another learning signal. Keep that future token out of the main prediction. Compare this **multi-token prediction** scheme with spending the extra compute on more ordinary tokens ({% include paper.html id="deepseek-2024" compact=true %}).
3. **Which operations use fewer bits?** A small number rounded to zero cannot contribute to an update. Scaling groups of values before rounding helps them use the available range. In NVIDIA's 2026 Nemotron 3 Super run, many matrix operations used four-bit floating point, while attention projections and the final 15% of the network used 16-bit BF16. Try a short higher-precision reference run and compare loss, gradient norms and tokens per second before accepting the saving.

## What people get wrong

- **"Twenty tokens per parameter is the stopping rule."** It is a starting estimate for a particular allocation problem. Measure the return on the next block of tokens.
- **"The corpus is half finance, so training is half finance."** Sampling weights, lengths, repeats and loss masks all change the share.
- **"A larger context window means better memory."** It gives the model access. Measure what it uses at each distance.
- **"A faster step means a cheaper model."** Count how many steps reach the same quality and what it cost to prepare the examples.

## Try it yourself

{% include viz.html type="pre-training-replay" %}

1. Choose **Finance only** and press **Continue**, then **Play**. How soon does the river loss overtake the finance loss?
2. Try **50% river**. Find the final mean loss. Change to **River first** and press **Continue**, then **Play**. The same total exposure gives a different curve. Find the update where the source changes.
3. Try **25% river**. Would you ship that checkpoint under the river limit of 0.8? Compare it with the evenly mixed run.

## Build it by hand

**What you will have at the end.** A controlled continuation experiment with one shared weight, two exams and five branches from the same base. It runs in plain Python.

### Build 1: Reduce the table to one number

```python
from math import exp, log


def probability(score):
    return 1 / (1 + exp(-score))


def loss(score, share):
    p = probability(score)
    return -share * log(p) - (1 - share) * log(1 - p)
```

Give `erodes` score zero and `lends` score `score`. Softmax over those two gives the sigmoid above. A score of zero splits the bets equally. The exam averages the two possible charges in the proportions given by `share`.

### Build 2: Continue a checkpoint

```python
def advance(score, replay, steps):
    share = (1 - replay) * 0.9 + replay * 0.1
    for _ in range(steps):
        score -= 0.5 * (probability(score) - share)
    return score
```

The derivative for one example is the probability minus either zero or one. Average the answers and you get `share`. The rate is fixed at 0.5 in every branch so the schedule cannot explain a difference.

### Build 3: Give every branch the same exams

```python
def report(name, score):
    river = loss(score, 0.1)
    money = loss(score, 0.9)
    mean = (river + money) / 2
    print(f"{name:10} {probability(score):.3f}  {river:.3f}  {money:.3f}  {mean:.3f}")
```

The exam shares never follow the training mixture. We know the two populations exactly here. With real text you would estimate these losses on separate held-out documents.

### Build 4: Change one decision at a time

```python
def main():
    base = advance(0.0, 1.0, 80)
    report("base", base)
    for replay in (0, 0.25, 0.5, 1):
        report(f"{replay:.0%} river", advance(base, replay, 40))
    early = advance(base, 1.0, 20)
    report("money last", advance(early, 0.0, 20))


main()
```

A Python float is immutable, so each branch receives the same starting value. With arrays use independent copies, including the optimiser state. The final branch does 20 river steps and 20 finance steps. Compare it with 40 half-and-half steps.

### Check it

Read across as probability of `lends`, river loss, finance loss and equal-weight mean.

```text
base       0.102  0.325  2.061  1.193
0% river   0.874  1.879  0.328  1.104
25% river  0.694  1.103  0.447  0.775
50% river  0.497  0.688  0.698  0.693
100% river 0.100  0.325  2.079  1.202
money last 0.803  1.483  0.360  0.921
```

Half replay wins on the mean. Finance alone gets within 0.004 of the best possible finance loss, about 0.325, at a large cost to the other reader. Among the listed continuations, half replay also wins on finance under the river limit.

**Break it on purpose.** Change `advance(base, replay, 40)` to `advance(0.0, replay, 40)`. The half replay row now reports 0.500 immediately and forever. The initial model already matches the mixture. You accidentally removed the thing you wanted to measure, the effect of previous training.

### Take it further

1. Sweep replay in steps of one percentage point. Find the lowest finance loss with river loss below 0.8. Repeat with 10 updates instead of 40.
2. Add a second score chosen by a preceding word such as `river` or `central`. When the cue is always present, can you improve both exams at once? Remove it from half the examples.
3. Repeat on the [tiny GPT](/ai/transformers/build-a-gpt/) with two sources you can redistribute. Reserve whole documents from each, freeze a shared tokenizer and save a base checkpoint. Compare finance-only, mixed and staged runs at equal scored tokens over three seeds. Report both losses, elapsed time, peak memory and variation across seeds. Keep a final test split untouched until you choose a run.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train a starting score on river examples
for each schedule:
    restore the starting score
    for each batch:
        subtract rate × (predicted share of lends − batch share)
    test on rivers and finance separately
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import exp, log


def probability(score):
    return 1 / (1 + exp(-score))


def loss(score, share):
    p = probability(score)
    return -share * log(p) - (1 - share) * log(1 - p)


def advance(score, replay, steps):
    share = (1 - replay) * 0.9 + replay * 0.1
    for _ in range(steps):
        score -= 0.5 * (probability(score) - share)
    return score


def report(name, score):
    river = loss(score, 0.1)
    money = loss(score, 0.9)
    mean = (river + money) / 2
    print(f"{name:10} {probability(score):.3f}  {river:.3f}  {money:.3f}  {mean:.3f}")


def main():
    base = advance(0.0, 1.0, 80)
    report("base", base)
    for replay in (0, 0.25, 0.5, 1):
        report(f"{replay:.0%} river", advance(base, replay, 40))
    early = advance(base, 1.0, 20)
    report("money last", advance(early, 0.0, 20))


if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
base       0.102  0.325  2.061  1.193
0% river   0.874  1.879  0.328  1.104
25% river  0.694  1.103  0.447  0.775
50% river  0.497  0.688  0.698  0.693
100% river 0.100  0.325  2.079  1.202
money last 0.803  1.483  0.360  0.921
```

## Where it shows up

To follow a full run, start with [AI2's OLMo-core training code](https://github.com/allenai/OLMo-core). Find the data mixture, sequence length and global batch in a training configuration. Compute the expected number of updates from the token budget. Then use the Olmo 3 report to see which choices changed between stages. For a systems exercise, work through the profiling and distributed training assignments in [Stanford CS336](https://stanford-cs336.github.io/).

## The papers

Read the first report for what changed in the data. Read the second for what changed in the arithmetic. In both, look for the smaller experiments that justified the expensive run.

{% include paper.html id="olmo-2025" %}

{% include paper.html id="nvidia-2026" %}

## Limits

We forced two meanings to share one number. A transformer can learn to distinguish them from context. The toy run isolates interference and order effects, and gives no estimate of the right replay share for a real model. Even a good small-scale experiment can reverse at larger scale. Confirm the winning change at an intermediate size and check [downstream tasks](/ai/llms/evaluating-llms/) after identical fine-tuning.

## Check yourself

<details class="check">
<summary>At the same dense training budget, what happens to the token allowance if you double the parameters?</summary>
<p>It roughly halves under the six-times estimate. Recheck attention cost if the sequence length changes too.</p>
</details>

<details class="check">
<summary>A 30-million-token source supplies 15% of a billion-token run. How often is it read?</summary>
<p>About five times on average. The sampler requests 150 million tokens from that source.</p>
</details>

<details class="check">
<summary>Why does the last branch favour finance even though half its examples are river examples?</summary>
<p>Early river batches barely move a model that already fits them. The later finance batches move it a long way, with no later river batch to pull it back.</p>
</details>

<details class="check">
<summary>You have eight devices in two groups of four. Each group jointly processes two sequences of length 1,024. You accumulate three times. How large is the update?</summary>
<p>Two data replicas × two sequences × 1,024 positions × three accumulations gives 12,288 positions before masking.</p>
</details>

<details class="check">
<summary>A new data mix and a longer decay together help. Which experiment is missing?</summary>
<p>Try the old mix with the longer decay and the new mix with the old decay, starting from the same checkpoint. Compare all four at equal token budgets to see whether the changes interact.</p>
</details>
