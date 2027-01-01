---
title: "Advanced Pre-training Techniques"
description: "Spend a fixed compute budget, change what a model reads halfway through and measure what it forgets. Then design a controlled test of a frontier training recipe."
level: Advanced
time: 98 min
requires:
  python: [numpy, torch]
as_of: 2026-12
prereqs:
  - /ai/llms/model-pre-training/
  - /ai/transformers/build-a-gpt/
next:
  - /ai/llms/training-dynamics/
  - /ai/llms/synthetic-data/
  - /ai/frontier/modern-transformer-stack/
  - /ai/frontier/mixture-of-experts/
  - /ai/llms/evaluating-llms/
papers:
  - deepseek-2024
  - olmo-2025
  - nvidia-2026
---

## The problem

You have a model that reads river surveys. You want it to read financial reports too. You have enough time for another 400 examples. A colleague suggests spending all 400 on finance. Another wants to spend half of them rereading the river surveys.

Start with the simplest possible model. It remembers just one number. With that limitation, spending everything on finance wins on finance and mixing wins when both readers matter equally. Can the transformer escape that trade-off by reading the word before `bank`?

**Two experiments share this question.** Keep their units separate. In the first we can calculate the answer by hand. In the second we can change a word and see whether an actual network notices.

| What changes | One score in this lesson | Lab 2 with the [Lab 1 decoder](/ai/llms/model-pre-training/#lab-1-find-the-prediction-that-went-wrong) |
| --- | --- | --- |
| Evidence available at prediction | Only `bank` | Station, day, `river` or `central`, then `bank` |
| Verb labels | 9 in 10 follow the usual meaning | All follow the cue unless we deliberately hide it |
| Starting point | 80 river steps | 60 river steps |
| Additional work per branch | 40 × 10 verb predictions | 40 × 8 reports × 5 predictions |
| Decision | Choose a replay share | Check verb loss for each reader and seed |

On your first visit, work through Steps 1–5, then [try the replay experiment](#try-it-yourself), [build it](#build-it-by-hand) and continue to [Lab 2](#lab-2-can-one-bank-learn-two-meanings). Return to Steps 6–8 with the packed-batch and Chicago labs. The [experiment order](/ai/llms/#follow-the-pre-training-experiments) shows where each sits.

## Building the idea

### Step 1: Put a price on the run

A matrix weight does roughly one multiply and one add per token on the forward pass. Backpropagation does about the same work twice more, once for the input gradient and once for the weight gradient. Counting each multiply and add separately gives a useful estimate for a dense transformer.

`training operations ≈ 6 × parameters × tokens processed`

**Try one connection.** If `y = w × x` contributes to a sum, the forward calculation multiplies by `w` and adds the result. Suppose the slope reaching `y` is `g`. The backward calculation adds `g × x` to the weight gradient and `g × w` to the input gradient. That is three multiply-add pairs. In a **dense** layer, every input connects to every output, so almost every matrix weight does this work for every position. The estimate leaves out attention between positions and other operations. A lookup table that reads only a single row is a poor fit for this rule.

**Keep two counters.** A masked target has no direct charge in the loss. Its input position can still use computation and help later guesses. In Lab 1, eight rows of five inputs give 40 processed positions and 40 charges. In the upcoming packing lab, ten inputs cost computation but only eight charges count. Use positions processed for the compute estimate and scored targets for the training objective. Include settings like padding when measuring throughput.

A **FLOP** is one floating-point operation. With a budget of 1.2 × 10¹⁸ FLOPs you can try any of these.

| Parameters | Tokens | Tokens per parameter |
| --- | --- | --- |
| 50 million | 4 billion | 80 |
| 100 million | 2 billion | 20 |
| 200 million | 1 billion | 5 |

The big model has more room to store distinctions. The small one gets four times as many chances to see them. Use [the Chinchilla estimate from GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/#step-7-scaling-laws-predicting-the-result-before-paying-for-it) to pick the middle row as a first trial. Millions of future requests can justify training a smaller model for longer.

To estimate your own **scaling law**, run three sizes at each of several smaller budgets. Try [the measured comparison in Lab 5](#lab-5-how-much-model-can-you-afford). Hold the tokenizer and evaluation text fixed. At each budget mark the lowest validation loss against size. If an end point wins, widen the range. Fit the trend through the winners and try to predict a budget you held back before extrapolating further. Repeat close calls with different random seeds.

For a time estimate, measure sustained throughput with the actual sequence length and checkpoint schedule. At 50,000 tokens a second, two billion tokens take about 11.1 hours. Doubling the advertised peak FLOPs of the device need not halve that time.

### Step 2: Turn a percentage into a reading list

Suppose only 100 million of your tokens are financial text. Sampling it at 25% in the two-billion-token run asks for 500 million tokens. That is five passes on average. Sampling documents uniformly can miss the target badly if the reports are longer than the surveys. Log tokens actually scored per source.

A **data mixture** allocates those draws. A **curriculum** also says when they occur. Three ways to spend a scarce source are to repeat it, to save some for later or to generate new exercises from it. Step 4 comes back to saving it for later. The other two, and the choice of sources, each need a check.

- **Repetition.** Plot loss on fresh reports against the number of passes. If only the repeated reports improve, reduce the share or broaden the source.
- **Selection.** Train small copies with one source swapped out at a time. Give the replacement the same token budget. Check what the quality filter discarded, especially short documents and less common languages.
- **Synthetic data.** For a ledger, sample transactions, compute the balance independently and reject generated explanations with inconsistent totals. Split by underlying ledger before generating variants. A thousand phrasings of one problem still make one family of problems. Keep real reports for evaluation and count generation cost. In [Synthetic Data Engineering](/ai/llms/synthetic-data/) you will train five variants to see what a perfect filter can miss.

#### Let a small experiment choose the mix

An archive of exchange rates costs 4 nats per token. Instructions for reading a statement cost 2. Which source needs more work? Imagine that a reference model trained on a reasonable mix costs 3.9 and 1.2 on those same sources. The gaps are 0.1 and 0.8. Tomorrow's exchange rate may simply be hard to guess, while the instructions have room for improvement.

[DoReMi](https://arxiv.org/abs/2305.10429) uses a small trial model and a reference model to estimate this sort of excess loss. It shifts emphasis towards domains with larger gaps as the trial model learns, then uses averaged domain weights for a larger run. To test a proposed mixture, keep an untouched evaluation set per domain. Compare to the original mix and to a simple hand adjustment. Include the cost of finding the weights. A weak reference on a minority language can make the gap look small even when both models fail its readers.

#### Change the task by moving the words

An editor often knows what comes *after* the missing code. Split `total = price * count` into prefix `"total = "`, missing text `"price"` and suffix `" * count"`. Write a training example in this order, with dedicated marker tokens.

```text
<prefix>total = <suffix> * count<middle>price<end>
```

By the time the causal decoder predicts `price`, it has seen both neighbours. This is [fill-in-the-middle training](https://arxiv.org/abs/2207.14255). At inference, supply everything through the middle marker. Split by repository before making variants, check that truncation keeps the answer and use the same marker IDs at serving time. Compare ordinary completion and infilling at a fixed budget including the markers. Measure whether completed code passes tests as well as whether it matches the author's spelling.

### Step 3: Change course without starting over

**Continued pre-training** starts from an existing checkpoint and keeps doing the prediction exercise on a new stream. The new stream might cover a profession, a language or a more recent period. **Midtraining** often means a planned stage between broad pre-training and the final task training. It can include worked solutions and instructions. Check which tokens receive loss before drawing conclusions from a stage's name.

Our model sees `bank` and has two possible next words, `erodes` and `lends`. In a batch of ten river examples one says `lends`. In ten finance examples nine do. Start with 80 updates on river batches. Save the resulting score.

Training only on finance now moves the very number the river reader relies on. This loss of an old skill while learning a new one is **catastrophic forgetting** when severe. Mixing some old examples back in is **replay**.

**Why can we use just one number?** Scores matter through their differences. Subtract the score for `erodes` from both scores. Now `erodes` has score 0, `lends` has score `s` and its probability is `exp(s) / (1 + exp(s))`. Divide top and bottom by `exp(s)` to get `1 / (1 + exp(−s))`, the **sigmoid** used below. A 9-to-1 bet on `lends` means `s = ln(9) ≈ 2.197`. A 1-to-9 bet needs the negative of that number. With no cue to choose between them, one score cannot satisfy both groups.

Recall [probability minus answer](/ai/llms/model-pre-training/#step-5-do-one-update-on-paper). For a model predicting 0.5, nine negative examples each contribute +0.5 and one positive contributes −0.5. Their mean is +0.4. Subtracting half that at rate 0.5 gives a new score of −0.2. Its sigmoid is 0.450. We moved towards the river share without jumping straight there.

With a quarter of the batch drawn by {% include term.html t="replay" %}, the expected share of `lends` is

`0.75 × 0.9 + 0.25 × 0.1 = 0.7`.

We will use the exact expected gradient, so a quarter batch can mean 2.5 examples without any rounding. That makes it easy to see the effect of order without random variation.

### Step 4: Separate the training mix from the exam

Keep two fixed exams. On river text the loss is the average of one charge for `lends` and nine for `erodes`. Reverse the weights for finance. Decide how you will value the exams *before* looking at the runs.

For equal use, average the two losses. For a product that needs to keep working on rivers, try a different rule. Minimise finance loss subject to river loss staying below 0.8. A single combined score can hide a broken promise.

Why does order matter? Suppose the model already predicts `lends` with probability 0.5. An evenly mixed batch has gradient zero. A finance batch still has gradient `0.5 − 0.9 = −0.4`. Saving all the finance batches for the end keeps pushing the score up long after the mixed run would have settled.

### Step 5: Decide how hard to push

In a large network different weights see gradients of very different sizes. **AdamW** keeps moving averages of the gradient and its square. It divides the smoothed direction by an estimate of the typical gradient size, then shrinks selected weights separately. Restoring the weights while losing those averages changes the next update.

Look inside the lab's `Run.update` to see the Adam part. Imagine the first gradient for a weight is 0.2. The first average starts at zero and keeps 10% of the new gradient, giving 0.02. The second keeps 0.1% of its square, giving 0.00004. Those tiny numbers partly reflect the zeros we started with. Divide by 0.1 and 0.001 respectively to undo that bias on the first step. Now the direction is `0.2 / √0.04 = 1`, ignoring a tiny constant that prevents division by zero. A gradient of 2 gives the same first direction. Later, each weight has its own history to compare the new gradient with.

The NumPy transformer uses plain Adam. To see what the W adds, suppose a weight is 2, the rate is 0.01 and the decay coefficient is 0.1. Before subtracting the Adam update, multiply the weight by `1 − 0.01 × 0.1`. It becomes 1.998. This shrinkage happens even if the gradient is zero, and it stays out of the running averages.

A **warmup, stable, decay** schedule starts with small steps, climbs to a working rate, holds it, then reduces it to settle the weights. A stable stretch gives you somewhere to branch. Save a checkpoint there and try several short decays from the same point. If you change the data and the rate together, run all four combinations of old and new data with old and new rates. Otherwise you cannot say which change helped.

When loss spikes, record the batch IDs, gradient norm before clipping, learning rate and any non-finite values. Replay from the last good checkpoint with the same batch. If higher precision fixes it, inspect the numerical range. If it follows one *shard*, a chunk of the dataset stored separately, inspect its lengths, repeated tokens and masks. **Gradient clipping** rescales an excessively long gradient vector before the update. It cannot repair an invalid target.

#### Tune a recipe without spending the whole budget

Suppose one step uses 8,192 targets. With 8,192,000 targets you get 1,000 updates. Doubling the batch leaves 500. Doubling the learning rate would preserve the total distance in a toy world where every update points the same way. Real gradients change as you move. Adam's averages also span twice as many tokens at the same decay settings. Above some batch size more examples barely improve the direction, and losing updates hurts.

Run a short pilot. Try the original batch and twice that batch. For each, bracket the candidate peak rate with half and twice its value, using identical initial weights and the same ordered documents. Set warmup and evaluation points in tokens. Plot validation loss against both targets and seconds. Reject unstable candidates, repeat close ones and extend the best two before committing. If the highest rate wins and is stable, you have only found the edge of your search. [The capstone rate finder](/ai/capstone/pre-training/#step-3-find-the-rate-before-the-long-run) offers a cheaper way to narrow it first.

Run this comparison yourself in [Optimisation and Training Dynamics](/ai/llms/training-dynamics/). You will also measure how far the weights actually moved after clipping.

#### What changes with Muon?

Imagine two input features that almost always move together. A layer's gradient matrix may push very hard along their common direction and very little along their difference. Adam adapts each entry separately. **Muon** takes a momentum matrix, a smoothed record of recent gradients, and approximately orthogonalises it. Think of a matrix as stretching different perpendicular directions by different amounts. This operation aims to make the stretches more alike. A diagonal update with entries 10 and 1 would approach entries 1 and 1 under exact orthogonalisation, before an overall scale is applied.

Practical versions use a few rounds of matrix multiplication called Newton–Schulz iterations. They approximate this transformation on the update. The weights themselves remain free to learn unequal stretches. Typically hidden weight matrices use Muon while embeddings, output weights and one-dimensional parameters use a separate optimiser such as AdamW. [The Moonlight experiments](https://arxiv.org/abs/2502.16982) highlight weight decay and the scale of the update per parameter. Copying AdamW's rate can spoil the comparison. Tune both under equal pilot budgets, log the size of each layer's update relative to its weights, and time the extra matrix operations and communication when a matrix is split between workers.

**Pause for the first experiment.** [Try the replay control](#try-it-yourself) now if you came from Lab 1. If you are returning from Lab 4, keep its 23 targets per report in mind. The same calculation that gives each guess a fair share within a batch must still work when that batch lives on several machines.

### Step 6: Do one update on two machines

Return to our one score for `lends`. Set it to zero so the model gives each verb probability 0.5. Use plain gradient descent for this calculation. Give one machine ten river examples and the other ten finance examples. Each machine, or *worker*, has its own copy of the same model. This is **data parallelism**.

| Worker | Share saying `lends` | Mean gradient | Score if it updated alone at rate 0.5 |
| --- | --- | --- | --- |
| River | 0.1 | 0.5 − 0.1 = +0.4 | −0.2 |
| Finance | 0.9 | 0.5 − 0.9 = −0.4 | +0.2 |

The two workers disagree completely. What would a single machine do with all twenty examples? Ten say `lends`. The model already gives that answer half the time, so the gradient is zero.

To reproduce that result, sum the gradients and give the sum back to every worker. This communication operation is called an **all-reduce**. Divide by two and apply the same update on both machines. Exchange gradients before Adam decides the step. If you let each worker run Adam separately, it builds its own history of squared gradients. Averaging the weights afterwards cannot undo that difference.

**Now make it fail.** Give the river worker three batches of ten and the finance worker only one. The two local means are still +0.4 and −0.4. Averaging them would leave the model stuck. Count the examples instead.

```text
river gradient sum       30 × (+0.4) = +12
finance gradient sum     10 × (−0.4) =  −4
global mean              (12 − 4) / 40 = +0.2
new score                0 − 0.5 × 0.2 = −0.1
```

Check the sign. Only 12 of the 40 examples say `lends`. Its probability should fall. With variable-length reports, sum over the scored tokens and exchange their counts too. A padding token gets no vote.

#### Split one prediction instead

What if even one copy of a layer is too large? Give the workers different parts of the **same matrix**. This is **tensor parallelism**.

Suppose the hidden vector at `bank` is `[2, 1]`. The columns of the output matrix score `erodes` and `lends`. Split by rows so each worker owns one input feature and its weights.

```text
                         erodes   lends
worker A sees 2     2 × [  1,      −1 ] = [ 2, −2 ]
worker B sees 1     1 × [ −1,       2 ] = [−1,  2 ]
sum the contributions                       [ 1,  0 ]
```

The two contributions belong to *one* prediction. Add them. Dividing by two here would keep the winning word but change its probability from about 0.73 to 0.62. The loss would change too.

Run both splits in a Python prompt with NumPy. The assertions compare what the two workers produce with a single machine. The arrays stand in for messages between machines.

```python
import numpy as np

river = np.array([1] + [0] * 9)   # 1 means lends
finance = 1 - river
workers = [np.tile(river, 3), finance]
sums = [(0.5 - answers).sum() for answers in workers]
gradient = sum(sums) / sum(len(answers) for answers in workers)
np.testing.assert_allclose(gradient, (0.5 - np.concatenate(workers)).mean())

x = np.array([2, 1])
w = np.array([[1, -1], [-1, 2]])
scores = x[0] * w[0] + x[1] * w[1]
np.testing.assert_array_equal(scores, x @ w)
print(round(gradient, 2), scores.tolist())
```

Expect `0.2 [1, 0]`. Try splitting by *columns*. One worker can now compute the entire `erodes` score and the other the entire `lends` score. Both need the full input vector. To get probabilities they still need a shared denominator, the sum of both exponentials.

#### Work out what fills memory

Before buying another device, count the bytes. Suppose you have 100 million parameters. For each one you keep a two-byte working weight, a two-byte gradient, a four-byte master copy for updates and two four-byte Adam averages. That is 16 bytes per parameter, or 1.6 GB in decimal units. Other implementations store different copies. Check the actual arrays.

Now take the score tensor alone. Eight sequences of length 2,048, a vocabulary of 50,000 and two bytes per score cost `8 × 2,048 × 50,000 × 2 = 1,638,400,000` bytes if you materialise all the scores. A single temporary array can be larger than the entire training state. That explains a run that fits until it reaches the loss.

**Gradient accumulation** means adding up gradients from several small batches before making one update. Try processing those eight sequences in two groups of four. Keep the weights fixed between groups. If both groups have the same number of scored tokens, give each mean gradient half the weight. You still learn from all eight sequences in one update, but only four sequences’ scores need to fit in memory at once.

Halving the group size and doubling the number of groups per update keeps the total batch size fixed. If peak memory drops a lot, inspect the arrays whose size depends on the batch. If memory runs out while creating Adam's averages, shrinking the batch will buy you much less. You can also compute the output projection and loss a chunk of positions at a time, releasing intermediates as you go.

**Which memory do you need to free?** Weights, gradients and optimiser history can survive across examples. **Activations** are intermediate results such as the hidden vectors and attention weights needed to differentiate the current computation. Shrinking one micro-batch can release activations sooner. It cannot shrink the parameter table. A **training checkpoint** writes enough state to recover after interruption. **Activation checkpointing** deliberately forgets some intermediate results during a step, then recomputes them from saved inputs. The latter will not restart a crashed job.

#### Choose what to keep on each machine

Imagine two workers sharing that 1.6 GB of training state. With ordinary data parallelism each keeps all 1.6 GB. With **fully sharded data parallelism**, each owns roughly 0.8 GB between computations. Before a layer runs, each worker collects the missing pieces of that layer's weights from its neighbour. It can release them afterwards and gather them again for the backward pass. Each worker updates only its share after combining the corresponding gradients. Leave room for the temporary full layer and the arrays created while processing the batch.

With **pipeline parallelism**, keep the early layers on A and the later ones on B. Divide the batch for one update into smaller groups called **micro-batches**. Send the hidden vectors across the boundary. If each half takes one tick, the forward pass for three small batches looks like this.

```text
tick       1       2       3       4
A        batch 1 batch 2 batch 3   idle
B          idle  batch 1 batch 2 batch 3
```

Each worker is busy three quarters of the time. With one batch each would be busy only half the time. Training also needs gradients travelling back. If saved intermediate vectors consume the remaining memory, **activation checkpointing** keeps a few and recomputes the others on the backward pass. That trade costs arithmetic.

**Check your count.** You have eight devices. Four cooperate to evaluate one copy of the model, leaving two independent data replicas. Each replica processes two sequences of 2,048 tokens four times before the update. That gives `2 × 2 × 2,048 × 4 = 32,768` positions before masking. Count the distinct examples, even when many machines touch each one.

**Diagnose the constraint before choosing a split.** A full copy fits and you want more examples per second? Try data parallelism. Optimiser state fills memory but an individual layer fits? Shard state. One giant matrix cannot fit even temporarily? Split its products across workers. Many layers fit separately but the stack does not? Consider a pipeline and measure idle time. These choices can coexist. In each case draw a box around all workers collaborating on one example before counting independent data replicas.

#### Reproduce a single-worker update across replicas

A **collective** is an operation all participating workers call together. An all-reduce can sum a number or a whole gradient across workers and give everyone the result. In sharded training, a reduce-scatter can instead give each worker just its part of the sum. An all-gather collects the parts so everybody can use the whole layer.

Here is a subtlety in [PyTorch distributed data parallel training](https://docs.pytorch.org/docs/stable/generated/torch.nn.parallel.DistributedDataParallel.html). Suppose the framework **averages** gradients across two replicas. One scores 90 targets and the other 10. We want the gradient of the combined loss sum divided by 100. If each worker divides its sum by 100, the framework halves the answer again. Multiply each local sum by `2 / 100` before backpropagation. If the framework sums instead, use `1 / 100`.

1. Count valid targets over the entire accumulation window. Sum those counts across the data replicas. If the global count is zero, all replicas skip together.
2. Clear gradients once. For each micro-batch use its loss sum times the factor above. With PyTorch's `no_sync()`, put both forward and backward inside the context for all but the last micro-batch. Every worker must reach the same synchronisation calls. A worker with zero targets can contribute a differentiable zero using a summed loss.
3. After synchronisation, undo any numerical loss scaling, check for non-finite gradients, clip the global norm and step once. For sharded weights use the framework's sharded norm routine. Each worker sees only part of the length.
4. Compare the gradient and next weights with one worker reading the union of the examples, with dropout disabled. Use unequal lengths and inspect gradients before clipping. Adam's first step can conceal a constant scaling error.

If a job hangs at an epoch boundary, compare the last batch IDs, counts and collective calls for each worker. A replica that discarded its last short batch can leave its peers waiting forever. If the job runs but learns slowly, check for the opposite mistake. Each worker may be reading the same files in the same order. Record a few document IDs per worker and verify the intended overlap.

#### Find the bottleneck before adding machines

Time a stretch after startup, synchronising the accelerator at the boundaries so you measure completed work. Suppose four devices process 32,768 positions in 0.4 seconds. That is 81,920 positions per second. If only 24,576 count towards the objective, you buy **61,440 targets per second**. A new packing scheme can raise the second number even if the first falls. Include evaluation and checkpoint time in a second, end-to-end measurement.

For a dense billion-parameter model, the short-context estimate gives `6 × 10⁹ × 81,920 ≈ 492 trillion` useful model operations per second if all those positions require the dense layers. Against four devices rated at 250 trillion each in the chosen format, that is about 49% **model FLOPs utilisation** under this estimate. Count attention for longer contexts. Exclude extra work done just to reconstruct activations from the useful operation count. Check whether the advertised peak assumes sparsity your model actually uses.

| Observation in a timing trace | One controlled change | What a speedup suggests |
| --- | --- | --- |
| Gaps before each forward pass | Reuse a prepared batch already on the device | Inspect reading, decompression, tokenisation and transfer separately |
| Long wait for gradient exchange | Compare one device with several at the same local batch | Inspect network traffic, overlap with backward work and the slowest worker |
| Peak memory grows rapidly with context | Try [tiled attention](/ai/frontier/modern-transformer-stack/#step-8-making-attention-fit-in-memory) on the same lengths | Storing attention scores was expensive |
| Only some workers finish late | Log lengths and expert assignments by worker | Balance work by cost, including long sequences and popular experts |

A faster diagnostic run on cached examples is useful for timing only. Restore the real data path before reporting training quality.

### Step 7: Find out how far the clue can move

In `river bank erodes`, the clue is next to `bank`. In `river tue bank erodes`, a field comes between them. Both fit in the same tiny window. Would you trust a model trained on the first format to handle the second? [Lab 2](#change-the-exam-without-changing-the-words) tests exactly this move while holding the vocabulary, token count and answer position fixed.

Longer gaps can require larger windows, and those get expensive. Going from 2,048 to 8,192 tokens gives each query four times as many possible keys and creates four times as many queries. Full attention has roughly sixteen times the pairs per sequence. At a fixed total number of tokens you have a quarter as many sequences, so that part still costs about four times as much. The six-times estimate in Step 1 leaves out this work.

One approach is to learn common patterns in short windows and then spend a smaller budget on long documents, as in the Olmo 3 report below. The lab uses a table of learned positions. In models with [rotary positions](/ai/frontier/modern-transformer-stack/#step-3-rotate-instead-of-add), distances turn into angles. Changing the rotation frequencies can put longer distances into a range the model has practised. Neither approach gives the model much reason to read across a long gap if all the answers are nearby.

To separate length from distance, put an account number at the start of an 8,192-token ledger and ask for it at the end. Move the number closer without shortening the ledger. Then keep the gap fixed and add unrelated entries before both. If moving the number closer helps, distance is a suspect. A drop in the second comparison implicates something else, such as absolute position or distracting entries. Finally, ask for the sum of two distant entries. Finding one number and combining two are different skills.

### Step 8: Read a frontier recipe, December 2026

Two changes in recent training reports affect what one update buys you. You can work out both on a single report.

#### Give the hidden state a second job

At the word `river`, the next answer is almost always `bank`. An easy prediction gives a small gradient. The word after that is more interesting. It tells us which kind of bank we have.

In DeepSeek-V3, an extra module takes the hidden state at `river` together with the true next token `bank` and predicts `erodes`. The main predictor still has to guess `bank` without seeing it. This is **multi-token prediction** ({% include paper.html id="deepseek-2024" compact=true %}).

Suppose the main predictor gives `bank` probability 0.9 and the extra module gives `erodes` probability 0.2. Give the second loss a weight of 0.1 for this example.

```text
main loss           −ln(0.9)         ≈ 0.105
extra contribution  0.1 × −ln(0.2)   ≈ 0.161
combined loss                         ≈ 0.266
```

The extra job contributes more to this loss even at a tenth of the weight. Both gradients reach the shared layers. A bigger loss term alone does not tell you which gradient is larger. To judge the added module, compare the **main** validation loss with a baseline that spent the same compute on ordinary next-token training. The combined loss would charge only one competitor for the extra job.

#### What does a shorter number lose?

Think about writing `1.23 × 10⁵`. The exponent tells you how far the point moves. The digits determine which nearby numbers can be distinguished. A floating-point format stores a sign, an exponent and leading significant information in binary. **Range** limits how large or small a magnitude you can store. **Precision** limits how small a change you can detect at that magnitude. Overflow can turn a large result into infinity. Underflow can erase a small one. Rounding can lose a change even when both operands fit.

With only three significant decimal digits, `1.00 + 0.001` rounds back to `1.00`. Repeat ten times, rounding after every addition, and nothing moves. Accumulate in more digits and the result is `1.01`. This is one reason to keep a higher-precision copy for weight updates. Reducing the bits in a matrix multiplication and reducing the bits in the optimiser's memories are different experiments.

#### Spend fewer bits where the error is tolerable

Suppose two gradient values are 6 and 0.03. The four-bit E2M1 format uses one sign bit, two exponent bits and one fraction bit. Its positive values are 0.5, 1, 1.5, 2, 3, 4 and 6. It can also represent zero and the corresponding negative values. With a shared scale of 1 and nearest rounding, 6 survives and 0.03 becomes zero. If small values occupy a separate block with scale 0.01, then 0.03 can be stored as `3 × 0.01`. The scale costs space too.

That is a simplified calculation. NVIDIA's Nemotron 3 Super report describes block scales and randomised rounding of gradients. It also lists exceptions. Attention projections and the final 15% of the network used **BF16**, a 16-bit floating-point format with the same number of exponent bits as standard 32-bit floats. It covers a similar range of magnitudes with fewer significant digits.

Before switching a run, replay the same batches from one checkpoint in both formats. Compare the fraction of zero gradients by layer, the loss on each source and the time to reach the same quality. For a [mixture of experts](/ai/frontier/mixture-of-experts/), inspect each expert too. A rarely used expert can disappear in a network-wide average.

#### Choose which parts of a modern model to try

Start with a dense decoder that fits and learns. Trace the input of one block through [the capstone model](/ai/capstone/the-model/). It rescales each incoming vector by its typical magnitude (RMSNorm), rotates query and key components to represent position (RoPE), and lets one branch of the feed-forward network gate another (SwiGLU). The residual path adds each correction to the running vector. Normalising before a branch leaves a direct route for gradients through the addition. If deeper runs become unstable, plot vector sizes by depth and the ratio of each correction to its input. Check the initialisation of the matrices that write back into the residual path.

Choose the next experiment by the constraint.

- **Too much state during generation.** Grouped-query attention shares keys and values across several query heads. Eight query heads with two key/value heads need a quarter of the stored key and value vectors of eight independent heads of the same width. All eight queries still need answers. Check training loss and generation memory separately.
- **More capacity for a fixed amount of arithmetic.** Replace one feed-forward layer with eight [experts](/ai/frontier/mixture-of-experts/). A learned router scores them and sends each token to two. If each expert has a million weights, eight million must be stored but only two million expert weights are used per token. Add the common layers and routing cost when estimating compute. With 1,024 tokens, balanced traffic means 256 assignments per expert. If one gets 700 and can handle only 320, find out whether the implementation drops assignments, reroutes them or waits. Track the largest load, dropped fraction, routing by language and time spent exchanging tokens. An auxiliary balancing loss can spread traffic, but too much pressure can fight useful specialisation.
- **Long documents dominate cost.** A sliding window limits each query to nearby keys. Occasional full-attention layers let distant passages interact directly. A [hybrid with recurrent layers](/ai/frontier/beyond-the-transformer/) instead compresses history into a running state between attention layers. Test exact copying, combining distant facts and short-context quality. A compressed summary can retain the topic and lose an account number.

#### Get to four bits in stages

First reproduce a short full-precision run. In mixed precision, matrix products can use fewer bits while reductions such as sums of squares, optimiser statistics and sensitive loss calculations retain more. **FP16** can lose very small gradients. **Loss scaling** multiplies the loss by a large factor before backpropagation to lift small gradients into range. Divide them back down before clipping. A dynamic scaler can skip an overflowing update and reduce the factor. Track skipped updates separately from tokens read and advance an update-based schedule only when the optimiser steps. BF16's wider range often avoids the need for scaling.

For **FP8**, a scale maps a tensor or block into the representable range. A single unusually large value can force small neighbours to round away. A scale based on previous batches can also lag behind a sudden change. Monitor the largest magnitude, the fraction hitting the format limit and the fraction rounded to zero. Repeat the same short trial before considering four bits. Speed depends on hardware support and time spent converting formats. Keep a higher-precision evaluation path to check whether apparent gains come from a changed measurement.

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


def probability(score: float) -> float:
    return 1 / (1 + exp(-score))


def loss(score: float, share: float) -> float:
    p = probability(score)
    return -share * log(p) - (1 - share) * log(1 - p)
```

Give `erodes` score zero and `lends` score `score`. Softmax over those two gives the sigmoid above. A score of zero splits the bets equally. The exam averages the two possible charges in the proportions given by `share`.

### Build 2: Continue a checkpoint

```python
def advance(score: float, replay: float, steps: int) -> float:
    share = (1 - replay) * 0.9 + replay * 0.1
    for _ in range(steps):
        score -= 0.5 * (probability(score) - share)
    return score
```

The derivative for one example is the probability minus either zero or one. Average the answers and you get `share`. The rate is fixed at 0.5 in every branch so the schedule cannot explain a difference.

### Build 3: Give every branch the same exams

```python
def report(name: str, score: float) -> None:
    river = loss(score, 0.1)
    money = loss(score, 0.9)
    mean = (river + money) / 2
    print(f"{name:10} {probability(score):.3f}  {river:.3f}  {money:.3f}  {mean:.3f}")
```

The exam shares never follow the training mixture. We know the two populations exactly here. With real text you would estimate these losses on separate held-out documents.

### Build 4: Change one decision at a time

```python
def main() -> None:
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

A 50% {% include term.html t="replay" %} share wins on the mean. Finance alone gets within 0.004 of the best possible finance loss, about 0.325, at a large cost to the other reader. Among the listed continuations, half replay also wins on finance under the river limit.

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


def probability(score: float) -> float:
    return 1 / (1 + exp(-score))


def loss(score: float, share: float) -> float:
    p = probability(score)
    return -share * log(p) - (1 - share) * log(1 - p)


def advance(score: float, replay: float, steps: int) -> float:
    share = (1 - replay) * 0.9 + replay * 0.1
    for _ in range(steps):
        score -= 0.5 * (probability(score) - share)
    return score


def report(name: str, score: float) -> None:
    river = loss(score, 0.1)
    money = loss(score, 0.9)
    mean = (river + money) / 2
    print(f"{name:10} {probability(score):.3f}  {river:.3f}  {money:.3f}  {mean:.3f}")


def main() -> None:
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

## Lab 2: Can one bank learn two meanings?

The one-number model had a good excuse for forgetting. It had nowhere to store a second answer. The transformer from [Lab 1](/ai/llms/model-pre-training/#lab-1-find-the-prediction-that-went-wrong) has 3,600 weights. Can it learn to use the word before `bank`? How would you prove that it did?

Use the same <a href="/assets/labs/tiny_gpt.py" download>tiny_gpt.py</a> and <a href="/assets/labs/pretrain.py" download>pretrain.py</a> files. Run `python pretrain.py` with NumPy installed. This time read the output below the first table. The examples use a fixed seed for each run. Small differences in numerical libraries can move the last few digits.

### Write down the bet before looking at the results

A new station feed uses `north wed central bank lends .` alongside `north wed river bank erodes .`. The caller supplies the first four words. Our score is the cost of the **verb**. It is easy to predict the full stop in both feeds, so including it would flatter a model that gets the verb wrong.

Each run begins with 60 river updates. We can afford 40 more. Suppose each reader requires a mean verb loss below 0.3 nats **for every seed we try**. This asks for a geometric mean probability above `exp(−0.3) ≈ 0.74` on the correct verb in each group. Choose the rule first so that a lucky run cannot talk you into changing it.

### Audit the comparison

Read `schedule`. Each row below spends 40 updates × 8 documents × 5 targets, or 1,600 scored tokens.

| Branch | First 20 updates | Last 20 updates | Question |
| --- | --- | --- | --- |
| Finance | 8 finance | 8 finance | How much does specialisation cost? |
| Staged | 8 river | 8 finance | Does a final block of finance erase the earlier practice? |
| Mixed | 4 of each | 4 of each | What changes if we interleave the same documents? |
| Blind | 4 of each, same cue | 4 of each, same cue | Can the model solve the task without the clue? |

In the mixed run, alternating halves of each source ensures each of its eight reports appears twenty times. The staged run also shows each report twenty times. You can check the match without reading the sampler.

```python
from collections import Counter
from pretrain import schedule

def exposures(name: str) -> Counter[tuple[int, ...]]:
    return Counter(tuple(row) for batch in schedule(name, 40) for row in batch)

assert exposures("mixed") == exposures("staged")
assert set(exposures("mixed").values()) == {20}
```

That comparison isolates how the examples are grouped and ordered. Comparing finance with mixed changes the amount of finance too. A claim about order based on that pair would be hard to defend.

The same care applies to the starting point. `deepcopy(base)` gives every branch its own weights, Adam averages and update number. The data order is fixed by the loop counter. Copying just the weights would give the new batches a different influence. For one weight with a previous average gradient of +0.2 and a new gradient of −0.1, Adam's new average is `0.9 × 0.2 + 0.1 × (−0.1) = +0.17`. Starting the average at zero gives −0.01. The first step can even go in the opposite direction.

### Don't stop at the average

These are validation losses. Each seed starts from a different random set of weights. Within one seed all the branches start from the same river checkpoint.

| Schedule | River mean | Finance mean | Worst single loss across the six scores |
| --- | --- | --- | --- |
| Finance | 5.187 | 0.025 | 5.458 |
| Staged | 3.893 | 0.109 | 4.366 |
| Mixed | 0.257 | 0.263 | 0.736 |
| Blind | 0.705 | 0.718 | 0.780 |

Both mixed means are below 0.3. Look at the individual runs before shipping.

```text
          river   finance
seed 0    0.686     0.736
seed 1    0.047     0.031
seed 2    0.037     0.021
```

**No schedule met the requirement.** Seed 0 is near the cost of tossing a coin. That is also where the blind run lands. Perhaps two models learned the clue and the third learned only that the two answers are equally common. We can test that idea directly.

### Remove the clue in two different ways

An **ablation** removes one part of a system to find out what depended on it.

1. In the blind run, replace `central` with `river` during continuation and evaluation. For every prefix one example ends in `erodes` and one in `lends`. No causal model can beat `ln(2)` averaged equally over the two answers. A much lower loss would be evidence of leakage or a scoring bug.
2. Take the trained mixed model and change the cue **only at evaluation**. Keep the expected verb fixed. The line labelled `cue removed at evaluation` shows the result. We are deliberately giving the finance examples a misleading cue.

For seed 1 the finance loss jumps from 0.031 to 4.678. For seed 0 it barely moves, from 0.736 to 0.743. The river examples were left alone, so their scores should be identical. That unchanged column is a useful check on the experiment itself.

The first intervention asks whether the information is necessary in this dataset. The second asks whether a particular trained model uses it. Neither tells us that the model understands banks. A two-word lookup rule could solve this collection perfectly.

### Buy another 1,600 targets, or stop?

If the 40-update budget is firm, report the failure. If you can double it, make a prediction. Extra updates might let the slow seed learn the clue. They might also make the staged model forget even more.

```bash
python pretrain.py --steps 80
```

The mixed losses for seed 0 fall to 0.045 and 0.029. Its finance loss with the misleading cue rises to 4.016. The staged mean river loss rises to 5.876. The blind mean stays near 0.7 on each source. The extra updates bought a large gain on the weaker mixed run. They also gave the staged model twice as long to forget its river examples.

### Change the exam without changing the words

Freeze the mixed schedule at 80 updates. We want to answer two different questions. Will it handle an unfamiliar pairing of station and day? Does it still find the clue if the station changes its report format?

Use the same reserved reports three ways. Treat each report as a row of fields. The verb always follows `bank`, so the column we score stays fixed.

```text
Original format    north  tue    river  bank  erodes  .
Swap station/day   tue    north  river  bank  erodes  .
Move cue earlier   north  river  tue    bank  erodes  .
```

Predict which change will hurt a model that learned to read the field immediately before `bank`. Run all three tests together, once.

```bash
python pretrain.py --steps 80 --test mixed
```

Each pair below gives river and finance losses. The first column of scores comes from validation. The remaining three come from the test command.

| Seed | Validation | Original format | Swap station/day | Move cue earlier |
| --- | --- | --- | --- | --- |
| 0 | 0.045 / 0.029 | 0.045 / 0.029 | 0.045 / 0.029 | 0.270 / 0.029 |
| 1 | 0.026 / 0.013 | 0.026 / 0.013 | 0.026 / 0.013 | 0.473 / 1.082 |
| 2 | 0.023 / 0.010 | 0.023 / 0.010 | 0.023 / 0.010 | 6.496 / 0.014 |

Validation and the original test agree to three decimals for every seed. That should make you suspicious of the **question**. The two fields that changed never determine the verb. A rule that looks only at the word before `bank` would pass both exams. Even swapping the first two fields, our control for a different word order, hardly matters.

Move the cue and seed 2 goes from the best river result to the worst. Convert its losses back to geometric mean probabilities. The correct verb goes from `exp(−0.023) ≈ 98%` to `exp(−6.496) ≈ 0.15%`. The model can be confidently wrong with every required word still in view.

We have evidence of sensitivity to the report format. We cannot tell from this swap alone whether the problem is the cue's new absolute position, its distance from `bank` or the intervening day. For a follow-up, keep the cue fixed and move `bank` one place later. Check that you score the verb at its new index. Reserve fresh reports for that experiment.

**Decision.** All three seeds passed the 0.3 requirement on new station/day pairs in the original format. If the caller can send either format, the same model family fails the requirement. State which input contract you tested before recommending a release.

### Design a run somebody else can reproduce

Try to beat the 40-update result without increasing its token budget. One idea is to alternate whole river and finance batches. Another is to begin with mixed batches and lower the learning rate over the last ten updates. Change one thing per run.

Before you start, write down the following on one page.

- The exact base checkpoint, tokenizer, held-out groups, seeds and maximum number of updates. Count useful targets and the cost of any failed runs.
- Your proposed change, the baseline and a prediction that would make you abandon the idea.
- Both losses for every seed, the result of removing the cue and the time spent. Include the worst run.
- A fresh final exam if you already used the supplied test. For example, reserve an entire new sentence pattern when you extend the data.

A good result can be a failed idea. Someone reading your page should be able to rerun it, find the same failure and explain which comparison ruled the idea out.

**Before Lab 3**, explain why the mixed and staged branches can disagree even when every report occurs equally often. The weights and Adam memories seen by a report depend on earlier updates. Now [audit a packed batch](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch). There the question changes. Can we group the **same update's** examples differently and keep the calculation unchanged?

## Lab 5: How much model can you afford?

Coming back from Chicago? Read [Steps 6–8](#step-6-do-one-update-on-two-machines) for memory, parallelism and precision. Then return here. On a first visit from the word experiment, [Lab 3](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch) introduces the PyTorch files used below.

You can pay for a wider decoder or for more updates. [Lab 4](/ai/llms/model-pre-training/#lab-4-what-did-the-model-learn-from-six-winters) supplied a real distribution of temperatures and a fixed validation year. Use its `station.py`, `packed_pretrain.py` and `chicago.csv`. Run the comparison below. It trains one-block decoders at four widths, three budgets and three initialisations. For a short trial use the graph first.

```bash
python station.py --scale
```

### Derive the budget instead of copying a ratio

At this scale the two embedding tables take a large share of the parameter count. An input lookup reads one row. Multiplying every position by the full output matrix costs much more. Also, the decoder computes a full attention square before applying the mask. Let's count the dominant matrix products actually computed by this implementation.

Let `w` be the width, `T = 23` the input length and `B = 8` the number of reports. For each input position count the multiply-add pairs.

| Operation | Pairs per position | Reason |
| --- | --- | --- |
| Queries, keys, values and output projection | 4w² | Four width-to-width maps |
| Feed-forward expansion and contraction | 8w² | w to 4w and 4w back to w |
| Vocabulary projection | 258w | One score for each byte or marker |
| Query-key scores and weighted values | 2Tw | Compare against T keys and combine T values |

A multiply and an add make two operations. Counting the forward pass and roughly two more passes for gradients gives `6BT × (12w² + 258w + 2Tw)` operations per update. This **compute proxy** excludes embedding reads, normalisation, nonlinearities, optimiser work and evaluation. Use a profiler for time and memory. When changing context length, the last term inside the brackets grows with T too.

At width 32 we get `6 × 184 × 22,016 = 24,305,664` operations per update. A billion operations buys 41 whole updates or 7,544 targets. At width 64 it buys only 13. Round **down** and report the unused budget. At width 64 those 13 updates use about 985 million operations. Compare the actual spending as well as the ceiling.

An **IsoFLOP curve** plots validation loss against model size while keeping the compute budget approximately fixed. Here the width uniquely selects a size. Every run gets the same permutation of days, but a cheaper model can read further along it. Each uses the same peak rate with warmup over the first tenth and a cooldown over the final quarter of its own run. The rate is sampled at update boundaries. With only 13 updates, that schedule is very coarse.

{% include viz.html type="station-scale" %}

1. Set **Budget** to **1 billion** and **Initialisation** to **Mean**. Which width would you order? Check how many more updates it received than width 64.
2. Choose **2 billion**. Switch from **Seed 0** to **Seed 1**. Is the smallest width still the right answer? Check the individual losses before averaging.
3. Keep **4 billion** hidden until you have written a prediction for the next budget.

### Make a prediction that can fail

Here are the first two budgets. Values are mean validation nats per target from CPU runs. The visual averages the three rounded seed values, which can move the last digit.

| Budget | Width 8 | Width 16 | Width 32 | Width 64 |
| --- | --- | --- | --- | --- |
| 1 billion | 0.846 | 0.787 | 0.855 | 1.103 |
| 2 billion | 0.785 | 0.789 | 0.802 | 0.814 |

A common first attempt is to assume the winning width grows as a power of compute, `w = a × Cᵇ`. Measure C in billions. The winner at one gives `a = 16`. The winner at two suggests `2ᵇ = 8/16`, hence `b = −1`. That predicts width 4 next. Would you buy a narrower network on this evidence?

At two billion, subtract width 16's loss from width 8's loss for each seed. The differences are +0.043, −0.027 and −0.028. Negative favours width 8. One strong reversal almost cancels the other two. Moreover, width 8 sits at the boundary of the search. The true minimum could lie outside it. The fitted exponent magnifies two uncertain choices.

<details class="check" markdown="1">
<summary>Open the four-billion result and decide what to do next</summary>

| Width | Updates | Scored targets | Seed 0 | Seed 1 | Seed 2 | Mean |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | 1,132 | 208,288 | 0.848 | 0.774 | 0.727 | 0.783 |
| 16 | 456 | 83,904 | 0.761 | 0.749 | 0.723 | 0.744 |
| 32 | 164 | 30,176 | 0.762 | 0.763 | 0.729 | 0.751 |
| 64 | 52 | 9,568 | 0.807 | 0.814 | 0.808 | 0.810 |

The observed winner returns to 16. To test the literal prediction, change the width tuple in `scale` to `(4,)` and the budget tuple to `(4,)`. Width 4 buys 2,573 updates. We measured losses of 0.792, 0.794 and 0.773. The mean is 0.786. The predicted size loses to 16 on all three seeds. A sensible next pilot brackets the minimum with 12, 16, 24 and 32, searches a few rates at each width and repeats with new data orders. Keep a larger compute budget in reserve for a genuine forecast check.

There are just `1,826 × 23 = 41,998` distinct training targets by row and position. Width 8 reads almost five passes at the largest budget. Width 64 sees only 416 reports. New examples and repetition need separate prices. Try a cap of one pass. A width that finishes the data early now has unused compute. Report that explicitly.

</details>

### Fit a curve when you have enough evidence

With more pilots, fit within a budget before fitting across budgets. Space the candidates equally in log size. If the three losses surrounding a minimum are L, M and R, the bottom of a parabola through them lies `(L − R) / (2 × (L − 2M + R))` grid intervals from the middle. At four billion the widths 8, 16 and 32 give `0.032 / 0.092 ≈ 0.35`. Since each interval doubles width, the suggestion is about `16 × 2⁰·³⁵ ≈ 20`. Train width 20 to check. A flat or downward-opening curve, a predicted point outside the bracket or a minimum at the edge calls for more measurements.

<details class="check" markdown="1">
<summary>Check the interpolation on a width the curve never saw</summary>

At width 20, the same four-billion budget bought 333 updates and 61,272 targets. The measured losses were 0.766, 0.744 and 0.712. Their mean of 0.741 narrowly beats 0.744 at width 16. Width 20 loses on seed 0. The interpolation suggested a useful additional trial. It used the four-billion results, so it cannot count as a prediction made before seeing that budget.

</details>

For an actual scaling study, plot log **parameter count** at each well-resolved minimum against log compute. Width and parameter count scale differently. Fit a line and test its predictions on untouched budgets. Repeat the fit after resampling matched seed runs and validation document families. With time-correlated weather reports, resample contiguous time blocks, keeping the same blocks for each candidate. Inspect how often the selected size changes. Three seeds and one station give little precision.

Finally price the model's life after training. Imagine recipe S spends an extra 20 trillion operations in training but saves 40 million per generated token at the expected context. It breaks even after 500,000 generated tokens. If the quality requirement rules it out, that saving is irrelevant. Compare actual serving throughput and memory before treating arithmetic as money.

### Verify an update on two real processes

The budget calculation assumes that every target contributes its proper share. Now use <a href="/assets/labs/replica_check.py" download>replica_check.py</a> with the Lab 3 decoder to break that assumption. This uses two processes on one machine. The default uses PyTorch's Gloo communication backend and two CPU workers. On a system with two supported GPUs and NCCL, append `--device cuda` **after** the file name. One GPU is sufficient for the other labs.

```bash
python -m torch.distributed.run --standalone --nproc-per-node=2 replica_check.py
```

The launcher gives each worker a **rank**, its number in the group. Rank zero scores `A` with two targets and rank one scores `café` with six. Every worker also builds the tiny single-model reference for this test. Let the two local loss sums be A and B. PyTorch's distributed wrapper averages the two gradients.

| What each rank differentiates | Effective objective after averaging |
| --- | --- |
| A/2 and B/6 | A/4 + B/12 |
| 2A/8 and 2B/8 | (A + B)/8 |

Both objectives can produce plausible training curves. The first gives every short-report target three times the influence of a long-report target. The program all-reduces the counts, then runs both backwards passes at unchanged weights, clearing gradients in between. It checks **every** parameter against the single-worker reference. On CPU the largest absolute error fell from 0.33148 to zero. It takes one plain gradient-descent step with the repaired gradients and checks the new weights too.

**Break it again.** Remove `dist.get_world_size()` from the second scale. The gradient points the right way at half the size. A cosine similarity check would pass. The magnitude check fails. Restore the factor, then consider what the count collective would have to include if each rank accumulated four local packs before an update. Revisit [the accumulation protocol](#reproduce-a-single-worker-update-across-replicas) before adding more workers.

**Next in Chicago.** If the gradient check passed, try [changing the optimiser on four matrices](/ai/llms/training-dynamics/#workshop-change-one-set-of-weights). Keep `station.py`, `packed_pretrain.py` and `chicago.csv`. The following workshop uses different data from [Lab 6](/ai/llms/model-pre-training/#lab-6-can-a-transformer-beat-a-table).

## Workshop: Can the model find the right clue?

A model accepts a 64-byte context. Can it use a fact 56 bytes away? Can it still use that fact when another number appears in between? Measure these separately. You can do the first part without training anything.

### Find the boundary by hand

Read the grid from left to right. The `@` introduces a digit. The `#` asks for it again. Each row continues the same sequence. Muted cells fall outside the query's attention window. Press Run after choosing a new test. The diagram shows which inputs the single attention layer **can** use, independent of its learned weights.

{% include viz.html type="context-probe" %}

1. Start on Far. Position 63 holds the query predicting byte 64. The original digit sits at 8. With 55 visible inputs, the first is `63 − 55 + 1 = 9`. No path connects that digit to the prediction.
2. Increase to 56. The digit just entered the window. Increase to 57 to admit its marker too. With only one digit in a passage, could a model pass without understanding the marker?
3. Select Far with decoy. Now a 3 sits at 56. A rule that always copies the nearest digit gives the wrong answer even with all 64 inputs.
4. Switch to Shifted and set the span to 8. The query moved to 39, so it can see positions 32–39. Although the training row contains the answer at 40, causal masking must hide it.

The single layer matters. With two local layers of span 55, the representation at 9 after layer one can already carry information from 8. Position 63 in layer two can read that representation. For L layers of ordinary sliding attention with span S, the maximum backward distance is `L × (S − 1)`, capped by available history. That bound describes a possible path. Test actual recall. For deeper networks, remove the clue from the input entirely if you need to guarantee that its information is unavailable.

### Make a shortcut fail

Use [Lab 6's files](/ai/llms/model-pre-training/#lab-6-can-a-transformer-beat-a-table). The [moving policy](/ai/llms/synthetic-data/#workshop-plant-a-copying-task-in-prose) trains with several clue distances and answer positions. Compare three initialisations.

```bash
python prose_lab.py pg11.txt --policy moving --schedule flat --seed 0
python prose_lab.py pg11.txt --policy moving --schedule flat --seed 1
python prose_lab.py pg11.txt --policy moving --schedule flat --seed 2
```

For each of the 32 distinct passages sampled from this edition, change the clue through all four digits and update the reference answer. Predict using the entire 258-way vocabulary. Restricting the choice to four digits would hide malformed answers. The score counts passages where the top prediction follows **every** change. Keep the same passages throughout. For your own chapters read the denominator the script prints. A score of one out of one is evidence from just one passage. The distractor stays fixed within each group, sometimes agreeing with the clue.

| Test | What changes | CPU seed 0 | Seed 1 | Seed 2 |
| --- | --- | --- | --- | --- |
| 8 | Short gap, answer at 64 | 32 | 32 | 0 |
| 32 | Medium gap | 32 | 32 | 0 |
| 56 | Long gap | 32 | 32 | 0 |
| shifted | Gap 8, answer at 40 | 32 | 32 | 0 |
| unseen | Gap 20, answer at 64 | 0 | 28 | 0 |
| decoy | Gap 56, extra unmarked digit at gap 8 | 8 | 0 | 0 |
| blind | Gap 56 with span 55 | 0 | 0 | 0 |

**Start with the last row.** All four visible prefixes at the query are identical within a group. A deterministic predictor must make the same choice for all four. Even one successful group means you should investigate a leak or a scoring bug. Check the query index, the causal mask and whether the four backgrounds really match.

Next compare 56 with 20. The first model succeeded at the longer, familiar gap and failed at the shorter, unfamiliar one. Distance alone cannot explain that pattern. The decoder adds a learned vector for each absolute position. Keeping the answer at 64 while changing the gap moves the clue to a different slot. Compare answer 40 with answer 64 at gap 8 to hold distance fixed. That shift is familiar to moving and new to the varied policy. With seed 0, varied passed 29 near groups and only one shifted group.

Finally inspect the decoy. The model may have learned to seek a prominent digit, or it may prefer a particular position. A single decoy location cannot separate those stories. Move the unmarked digit to several positions on either side of a middle clue, holding the two values fixed. Swap which one carries the marker. A reliable model should follow the marked value in **both** orders. Repeat with an irrelevant letter in place of the distractor to measure the effect of disturbing the prose.

### Decide what you can claim

These seeds share the same sampled passages and training order. They test sensitivity to initial weights. Overlapping windows from two chapters are weak evidence about different books. Report the three scores separately. For a larger study, sample multiple books, compute paired policy differences per book and resample whole books to estimate uncertainty. Resampling the four variations as independent examples would create false precision.

Write down the policy, schedule, seed rule, minimum recall under distraction and allowable increase in ordinary bits per byte. If nothing qualifies, keep the last chapter sealed. When a recipe qualifies, append `--test` to **one** locked command with explicit policy and schedule. It rebuilds the model and evaluates chapter XII. The program can enforce the command format. You have to keep the experiment log that prevents repeated tuning on that chapter.

At long context lengths, repeat the distance and position sweep with multiple plausible facts, different document boundaries and naturally phrased questions. Track short-text quality and the [cost of the schedule](/ai/llms/training-dynamics/#workshop-when-does-copying-emerge) alongside recall. Passing a planted single-digit test supports a narrow retrieval claim. Real tasks can also require combining, comparing or rejecting the retrieved facts.

## Workshop: Would you start the full run?

A team has permission to train on public river surveys and financial reports. It wants document completion in both domains. You have 12 hours on four devices, including evaluation and recovery. The proposed dense model has 100 million parameters. You have 100 million distinct finance tokens and ample surveys. Reserve a quarter of the draws for finance. Work out your plan before reading the answer.

### Write the run card

Use the following pilot measurements. Treat them as an exercise. Real numbers must come from your own loader and machines.

| Quantity | Pilot result |
| --- | --- |
| Global batch | 32,768 positions per update, seven eighths scored |
| Throughput during training | 50,000 positions per second across all devices |
| Planned evaluation and saving | 1 hour in total |
| Allowance for interruptions | 1 hour |
| Required validation losses | River at most 0.80, finance at most 0.65 |
| Baseline after 20,000 updates | River 0.72, finance 0.73 |
| Branch A after another 5,000 updates | River 0.83, finance 0.54 |
| Branch B after another 5,000 updates | River 0.77, finance 0.64 |

How many complete updates can one uninterrupted training trajectory afford? How often will it see the finance text if the mixture is maintained by **processed positions**, assuming no padding and equal masking rates? Which branch deserves another trial? Can you promise a two-billion-position run?

<details class="check">
<summary>Check your arithmetic and decision</summary>
<p>Ten training hours buy 1.8 billion positions. Round down to 54,931 updates of 32,768 positions, each scoring 28,672 targets. That is about 1.575 billion targets and 450 million finance positions, or 4.5 passes on average. Two billion positions would take 11.11 training hours alone. Budget for both 5,000-update branches if you run both. Starting from one shared 20,000-update checkpoint, that spends 30,000 updates and leaves 24,931, even though each candidate is only 25,000 updates old.</p>
<p>A has the better equal-weight average, 0.685 against 0.705. Only B meets both limits. Its finance margin is just 0.01. Repeat that comparison before committing the balance. If the requirement applies to every seed, one passing seed cannot settle it.</p>
</details>

### Make the result defensible

Freeze a list of held-out document families and an evaluation script. Compare candidates on the same documents. For a simple uncertainty check, draw as many families as you have, with replacement, and reuse that draw for both candidates. Sum losses and counts within each draw, divide to get each token mean and subtract. Repeat 1,000 times and sort the differences. The middle 95% gives a rough **paired bootstrap interval**. If it spans zero, resist claiming a clear winner. To check a hard threshold, also look at the interval for the absolute loss. This measures sensitivity to the evaluation sample. Repeat training with separate seeds to measure a different uncertainty.

Save a small manifest alongside the checkpoint. Include the code revision, package and accelerator versions, model dimensions, tokenizer files and special IDs, source permissions and hashes, split and sampling rules, seeds, precision exceptions, batch layout, schedule and counts of processed and scored tokens. Keep a record of discarded data and the reason. For a streaming loader save the shard, offset, shuffle buffer and random state per worker, or enough information to reconstruct them. Prefetched examples may have been read without contributing a gradient.

### Rehearse the failure

At update 24,000 the loss jumps. The training log says the norm is exactly 1.0. You clip at 1.0. What evidence is missing?

- **Before restarting**, preserve the suspect batch IDs, source counts, lengths, rate, pre-clip norm and the last finite checkpoint. A clipped length of 1 could have started at 1.01 or 10,000. If values are non-finite, stop the update on all workers. Check inputs and the first layer where values stop being finite.
- **Replay the same step**, first unchanged and then in higher precision. Try the preceding healthy batch from the same weights. A failure tied to one batch suggests a data or masking issue. A failure across batches after a rate change suggests an optimisation issue. A failure on just one device warrants checking that worker's inputs and hardware logs. Record the evidence before excluding data.
- **Practise recovery** by stopping during a save. On shared storage, write a new generation of shards, verify every part and publish a completion record last. Retain the last complete generation. Resume at an update boundary and compare the next IDs, rate, loss and update with an uninterrupted run. [The PyTorch workshop](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch) lets you remove pieces of this state one by one.

### Hand over the model

Export the selected weights, architecture and tokenizer together. Load them in a clean process. Compare the token IDs and next-token scores for several fixed prefixes with the training program, including non-ASCII text and an end marker. Fix sampling settings for example completions. Give the next team a record of source coverage, overlap checks, known copying risks, failure cases, costs and the frozen test results. State whether you tested raw completion or applied identical [post-training](/ai/llms/base-model-to-assistant/) to each candidate. A fluent sample alone cannot answer either evaluation question.

For your own final project, start with [the plan](/ai/capstone/the-plan/), prepare [stories](/ai/capstone/the-data/) and [tokens](/ai/capstone/the-tokenizer/), check [the model](/ai/capstone/the-model/) and then [run the rehearsal](/ai/capstone/pre-training/). Submit a budget prediction and its measured error, a baseline and one controlled change, an interrupted run, one failure you can reproduce and a recommendation supported by per-group results. Ask another person to reproduce one update from the manifest. If they need to guess a setting, add it.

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
<summary>A budget doubles and the smallest model wins. Does that identify a scaling exponent?</summary>
<p>The minimum is at the edge of the search. Test smaller sizes, retune rates and repeat with different seeds and document orders before fitting a trend.</p>
</details>

<details class="check">
<summary>The distributed gradient has the right direction. What else must match?</summary>
<p>Check its magnitude before clipping and compare the next weights with a single-worker reference. A second division by the number of workers preserves the direction.</p>
</details>

<details class="check">
<summary>Both workers can add their results. Why divide by two for equal batches but leave the matrix sum alone?</summary>
<p>Each worker with an equal batch estimates the same mean from different examples. Each worker with a row of the matrix computes just one term of a single score. Dividing that sum would change the probabilities.</p>
</details>

<details class="check">
<summary>All models pass on new station and day combinations. What can still fail if you change the order of the fields?</summary>
<p>A model may rely on the word immediately before bank. Moving the cue tests that shortcut. Swapping two other fields gives you a control for a change of order that leaves the cue in place.</p>
</details>

<details class="check">
<summary>A model beats the coin-toss loss on the blind task. What would you inspect first?</summary>
<p>Pair the prefixes and count the answers. Each identical prefix should occur with each verb equally often. Then check that you scored the verb, that the attention mask hides it and that the reported number averages both groups equally.</p>
</details>

<details class="check">
<summary>Why can a schedule pass both mean thresholds and still fail the release rule?</summary>
<p>The rule applies to each seed. Averaging can hide a run that fails both readers. In the mixed run, two seeds learned to use the cue while the first barely responded to it.</p>
</details>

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
