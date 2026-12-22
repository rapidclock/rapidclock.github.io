---
title: "Model Pre-training"
description: "Train on three weather reports and keep a fourth secret. Trace one prediction all the way into the weights, then find the step where more training starts to hurt."
level: Intermediate
time: 22 min
prereqs:
  - /ai/llms/training-data/
  - /ai/math/entropy-and-cross-entropy/
  - /ai/neural-networks/training-in-practice/
next:
  - /ai/llms/advanced-pre-training/
  - /ai/transformers/build-a-gpt/
  - /ai/llms/fine-tuning-and-lora/
papers:
  - devlin-2018
  - brown-2020
---

## The problem

A weather station has sent you three messages.

```text
rain falls
rain stops
snow falls
```

Tomorrow it sends `snow stops`. Before you open the message, how much of it could you have predicted? You have seen every word. You have even seen what comes after `stops`. But every time you have seen `snow`, what came next was `falls`.

Here is the puzzle. As you train on the three messages, the model gets *better* at predicting tomorrow's message even as it gets *worse* at guessing the word after `snow`. Then, quite suddenly on the graph, the improvement runs out. We can account for every bit of that curve.

## Building the idea

### Step 1: Make the text ask the questions

**Pre-training** gives a model its starting skills before you adapt it to a particular job. In a language model the raw material can be ordinary writing. Hide part of it and ask the model to recover it. The text supplies its own answers, which is why this is called **self-supervised learning**.

What you hide decides what the model gets to practise.

| What the model sees | What it has to supply | What that buys you |
| --- | --- | --- |
| `the snow` | the next token | A decoder you can run again on its own answer to continue a passage |
| `the ___ has melted` | the hidden word | An encoder that can use both sides when representing a word, as in BERT |
| `the <gap> melted` | the missing stretch, say `snow has` | An encoder and decoder that practise turning damaged text into a repair |

The same idea works outside language. Hide patches of a photograph and predict the missing pixels. Or give a model a set of photographs and captions and ask which ones came together ([Multimodal Models](/ai/frontier/multimodal-models/)). In each case the useful thing you keep is what the model learned along the way.

We will take the first row. After training we have a **base model**. A question in its input might be followed by another question, just as it might on a worksheet. [Teaching it to answer](/ai/llms/base-model-to-assistant/) is a separate job.

### Step 2: Line up the answers

Take the cleaned documents from [Data for Language Models](/ai/llms/training-data/). For us a word is one token. Add a fifth token, `<end>`, so that stopping is something the model can learn.

```text
input     rain    falls
target    falls   <end>
```

Sliding the targets left one place has given us two questions. We supply the true second word even if the first guess was wrong. This is **teacher forcing**. It lets us work on every position at once during training. When writing fresh text we have to wait for the model's guess.

There is a trap. The answer to the first question is sitting right there in the second column of the input. A transformer uses a **causal mask** so the first position cannot read the second. A quick test in evaluation mode is to replace `falls` with `stops`. The first position's scores must stay the same.

### Step 3: Give the model somewhere to write what it learns

Draw a table with five rows and five columns. Pick the row named by the last word. The five entries are scores, one per possible next token. Start them all at zero.

This is a **bigram model**. It sees one token of history. A GPT uses [attention](/ai/transformers/attention/) to make a different representation of `falls` in `rain falls` and `the price falls`. At the exit it too hands you one score per token. From there to the loss, the two models work the same way.

Turn scores into probabilities with **softmax**. Exponentiate each score and divide by the sum. Five zeros give five ones, so each answer gets 1/5.

### Step 4: Price a mistake

Charge the model `−ln(p)` for putting probability `p` on the actual answer. At 1/5 that costs 1.609. At 1/100 it costs 4.605. A confident mistake can wipe out a lot of good guesses.

Average that charge over the scored tokens. This is [cross-entropy](/ai/math/entropy-and-cross-entropy/), measured here in **nats** because we used natural logs. Exponentiate the average to get **perplexity**. On day one it is 5, the same cost as choosing uniformly among five answers at each position.

Why logs? The probability of a whole continuation is a product. The log turns it into a sum, so we can inspect what each word cost. For the secret report we score exactly two guesses.

```text
validation loss = (−ln P(stops | snow) − ln P(<end> | stops)) / 2
```

The first word is given for free. A start token would let us score that too.

### Step 5: Do one update on paper

For softmax followed by this loss, the derivative with respect to each score is its probability minus the answer indicator. In the row for `snow` only one example contributes.

```text
                   rain    snow   falls   stops   <end>
probabilities       .2      .2      .2      .2      .2
answer               0       0       1       0       0
difference          .2      .2     −.8      .2      .2
```

There are six targets in the batch. Divide by six to get this row's contribution to the mean gradient. Subtract it with a learning rate of 1. The score for `falls` goes up by 0.133, the others go down by 0.033 each. Softmax now gives `stops` just 0.193.

Do the same for the row for `stops`. Its one example says the answer is `<end>`, so the probability of ending rises to about 0.228. The product of the two correct probabilities went from 0.040 to about 0.044. That is how tomorrow's message got easier while its first prediction got harder.

### Step 6: Read the two curves

One pass through the training collection is an **epoch**. Here the whole collection fits in one batch, so an epoch takes one update. In a large run you may go thousands of updates without ever seeing the same document twice.

At first the model learns how messages end. Soon there is little more to gain there. But every pass still tells it that snow always falls. The cost of guessing `stops` keeps growing and eventually dominates. This is **overfitting**. The held-out report gives us a way to see it while there is still time to choose an earlier set of weights.

The training loss has a floor too. After `rain` the two answers occur equally often. Even a perfect fit owes two charges of `ln(2)` across six targets, or about 0.231 per target. A flat curve can be the best your inputs allow.

### Step 7: Move the loop to a transformer

In [Build a GPT from Scratch](/ai/transformers/build-a-gpt/) replace our table lookup with that network's forward pass. For 8 sequences of length 128 and a vocabulary of 4,000 you get scores of shape `(8, 128, 4000)`. Flatten the first two axes and you have 1,024 rows just like ours. Backpropagation carries each row's differences back through the shared weights.

Three bookkeeping decisions matter even on a laptop.

1. **Pack the examples.** Fit several short documents into one window to waste fewer positions on padding. An end token marks a boundary. For strict isolation also block attention across it and omit the prediction from the last token of one document to the first of the next. Our pairs do both by construction.
2. **Count the right tokens.** Exclude padding and any deliberately hidden targets from the loss. If two small batches have 90 and 10 valid targets, add their loss sums and divide by 100. Averaging the two means gives each token in the short batch nine times the influence.
3. **Keep the experiment recoverable.** Save a **checkpoint** with the weights, optimiser history, learning-rate schedule, random generator states and next data position. Record the tokenizer and data versions. Resume a short run and check the next batch IDs and loss against an uninterrupted run. A weights file alone is enough to make predictions.

## What people get wrong

- **"It needs labelled answers."** Each next token in the text is already an answer.
- **"The model must generate a sentence before it can learn from it."** All the correct prefixes are available together in training.
- **"A lower perplexity wins."** A character and a whole word are different bets. Compare on identical text with the same tokenizer and scoring rules, or sum the costs in bits and divide by the number of original bytes.
- **"The best checkpoint is the last one."** On our secret message the last one is worse than the untrained model.

## Try it yourself

{% include viz.html type="pre-training" %}

1. Choose **Held out** and press **Train**. Press **Next step** once. Which of the two probabilities moved further?
2. Scrub to update 10, then 60. Follow the validation curve up while the training curve keeps falling. Which prediction is responsible?
3. Choose **Leaked into training** and press **Train**, then **Play**. The scores now agree. Work out why the four combinations make the two averages identical.

## Build it by hand

**What you will have at the end.** A complete pre-training run with a frozen validation set, using only Python's standard library. You can check all 25 weights with pencil and paper.

### Build 1: Make six questions

```python
from math import exp, log

train = ["rain falls", "rain stops", "snow falls"]
valid = ["snow stops"]
words = ["rain", "snow", "falls", "stops", "<end>"]


def pairs(docs):
    for doc in docs:
        ids = [words.index(w) for w in doc.split()] + [4]
        yield from zip(ids, ids[1:])
```

Each document ends separately. Print `list(pairs(train))` and look for `(1, 2)`, the one example in the snow row. There should be no pair starting with 4.

### Build 2: Score without changing anything

```python
def probabilities(row):
    weights = [exp(x - max(row)) for x in row]
    total = sum(weights)
    return [w / total for w in weights]


def loss(table, docs):
    costs = [-log(probabilities(table[i])[j]) for i, j in pairs(docs)]
    return sum(costs) / len(costs)
```

Subtracting the largest score before exponentiating cancels the same factor from top and bottom. It keeps large scores from overflowing. The same function scores either split, and neither call updates the table.

### Build 3: Collect the votes before moving a weight

```python
def update(table, docs, rate):
    batch = list(pairs(docs))
    grad = [[0.0] * len(words) for _ in words]
    for i, j in batch:
        for k, p in enumerate(probabilities(table[i])):
            grad[i][k] += p - int(k == j)
    for row, changes in zip(table, grad):
        for k, change in enumerate(changes):
            row[k] -= rate * change / len(batch)
```

Two examples use the rain row. Adding their derivatives before changing anything gives both a vote on the same prediction. Updating after each word would make the result depend on which report came first.

### Build 4: Keep a training log

```python
def main():
    table = [[0.0] * len(words) for _ in words]
    for step in range(61):
        if step in (0, 1, 5, 10, 20, 60):
            p = probabilities(table[1])[3]
            print(f"{step:2}  {loss(table, train):.3f}  {loss(table, valid):.3f}  {p:.3f}")
        if step < 60:
            update(table, train, 1.0)


main()
```

Step zero is the sanity check. If you do not get `ln(5)` there, inspect the lookup and normalisation before tuning the learning rate.

### Check it

The columns are updates completed, training loss, validation loss and the probability of `stops` after `snow`.

```text
 0  1.609  1.609  0.200
 1  1.448  1.562  0.193
 5  0.989  1.433  0.162
10  0.700  1.386  0.125
20  0.472  1.471  0.076
60  0.302  1.912  0.024
```

Of these checkpoints, step 10 wins on validation. The one secret message has now helped choose a checkpoint. For a fair final score you would need a fresh **test set**.

**Break it on purpose.** Change the call to `update(table, train + valid, 1.0)`. At step 60 validation loss drops from 1.912 to 0.423. You can get a spectacular improvement just by showing the model tomorrow's news.

### Take it further

1. Track both terms of the validation loss separately. Find the first update where the extra cost on `stops` exceeds the saving on `<end>`.
2. Add a start token, expand the table and score the first word. Predict the new initial perplexity before running.
3. Take the tiny GPT, fit one batch repeatedly until its loss is small, then restart on a document split. Plot both losses against tokens seen. Check for overlapping windows if the two curves seem too good to be true.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
start with a row of equal scores for every word
repeat:
    measure both losses without changing the scores
    for each training pair (word, answer):
        add softmax(row[word]) minus one-hot(answer) to its gradient
    subtract the mean gradient times the learning rate
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import exp, log

train = ["rain falls", "rain stops", "snow falls"]
valid = ["snow stops"]
words = ["rain", "snow", "falls", "stops", "<end>"]


def pairs(docs):
    for doc in docs:
        ids = [words.index(w) for w in doc.split()] + [4]
        yield from zip(ids, ids[1:])


def probabilities(row):
    weights = [exp(x - max(row)) for x in row]
    total = sum(weights)
    return [w / total for w in weights]


def loss(table, docs):
    costs = [-log(probabilities(table[i])[j]) for i, j in pairs(docs)]
    return sum(costs) / len(costs)


def update(table, docs, rate):
    batch = list(pairs(docs))
    grad = [[0.0] * len(words) for _ in words]
    for i, j in batch:
        for k, p in enumerate(probabilities(table[i])):
            grad[i][k] += p - int(k == j)
    for row, changes in zip(table, grad):
        for k, change in enumerate(changes):
            row[k] -= rate * change / len(batch)


def main():
    table = [[0.0] * len(words) for _ in words]
    for step in range(61):
        if step in (0, 1, 5, 10, 20, 60):
            p = probabilities(table[1])[3]
            print(f"{step:2}  {loss(table, train):.3f}  {loss(table, valid):.3f}  {p:.3f}")
        if step < 60:
            update(table, train, 1.0)


if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
 0  1.609  1.609  0.200
 1  1.448  1.562  0.193
 5  0.989  1.433  0.162
10  0.700  1.386  0.125
20  0.472  1.471  0.076
60  0.302  1.912  0.024
```

## Where it shows up

- **Text completion.** The GPT family scales up this same shifted-target exercise ({% include paper.html id="brown-2020" compact=true %}).
- **Search.** A masked encoder can use the words on either side of a search term to represent it. Read the masking experiment in the paper below, then compare what the first position is allowed to see.

## The papers

{% include paper.html id="devlin-2018" %}

## Limits

A table cannot share what it learns about rain with snow. A transformer can, but a falling average loss still tells you very little about a rare language, factual accuracy or following instructions. Keep separate evaluation sets for the things you care about. [Advanced Pre-training Techniques](/ai/llms/advanced-pre-training/) starts with two such sets that disagree.

## Check yourself

<details class="check">
<summary>Why can the model learn to end tomorrow's report?</summary>
<p>It has already seen the pair stops → end after rain. Both reports use the same row for stops.</p>
</details>

<details class="check">
<summary>You shift the labels in the data loader and the model shifts them again. What job did you give it?</summary>
<p>It predicts two tokens ahead. Print the input and the actual target entering the loss at position zero to catch this.</p>
</details>

<details class="check">
<summary>Can the model get training loss to zero by training longer?</summary>
<p>No. The same rain row has to give probability to two different answers. Their best split is half each.</p>
</details>

<details class="check">
<summary>Two batches have 90 targets at loss 1 and 10 at loss 3. What should the log show?</summary>
<p>The mean per token is (90 + 30) / 100 = 1.2. The mean per batch would be 2.</p>
</details>
