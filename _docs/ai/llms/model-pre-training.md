---
title: "Model Pre-training"
description: "Train on three weather reports and keep a fourth secret. Trace one prediction all the way into the weights, then find the step where more training starts to hurt."
level: Intermediate
time: 88 min
requires:
  python: [numpy, torch]
prereqs:
  - /ai/llms/training-data/
  - /ai/math/entropy-and-cross-entropy/
  - /ai/neural-networks/training-in-practice/
  - /ai/transformers/build-a-gpt/
next:
  - /ai/llms/advanced-pre-training/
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

Here is the puzzle. As you train on the three messages, the model gets *better* at predicting tomorrow's message even as it gets *worse* at guessing the word after `snow`. Then, quite suddenly on the graph, the improvement runs out. We can account for every bit of that curve. Then you will train a small transformer and use the same trick to trace a rise in loss to a single column of its input.

## Building the idea

### First time training anything?

Start with a pencil. Cover the second word of each message and tally the endings after `rain`. Those two marks are a tiny model of the world. **Training** changes the numbers in a model using examples. **Inference** uses the numbers you have now to make a prediction. A prompt changes what the model sees. An ordinary prediction leaves the numbers alone.

Here is how to use this lesson if you have never worked with a neural network.

1. **Read through Step 4 and try the weather graph.** A token is a piece of text with a number assigned to it. A weight is a number the model can change. Loss is a bill for its guesses. Keep those three things separate. If fractions like 1/5 are unfamiliar as chances, try [Probability](/ai/math/probability/).
2. **Return to Step 5 with a calculator.** A gradient tells us how the bill would change if we nudged each weight upwards. The learning rate controls how far we move in the opposite direction. [Gradient Descent](/ai/math/gradient-descent/) lets you try the move on one number. Then build the table below. It needs no machine learning library.
3. **Follow the words through a network.** Work through [tokenization](/ai/transformers/tokenization/), [vectors](/ai/math/vectors/), [attention](/ai/transformers/attention/) and [the GPT build](/ai/transformers/build-a-gpt/) as you need them. In Lab 1 run the supplied model first. You are ready to change it when you can point to the input, the answer and the weights that changed.
4. **Continue in [experiment order](/ai/llms/#follow-the-pre-training-experiments).** Lab 2 is on the next page. You will return here for Lab 3. Keep your notes on what counts as one prediction because the unit changes from words to bytes.

**Where does this fit?** A large language model (LLM) is a program with many learned numbers called **parameters**. In this course, a decoder reads a prefix, the text supplied so far, and assigns chances to the next piece. A **corpus** is the collection it practises on. Before training, separate the examples used to change the parameters from the examples used to check them. Our first corpus has three training messages. The fourth is our **validation** message. We can read its score, but it gets no vote in a weight update.

One pass through the calculation looks like this. Turn text into IDs, compute scores from the current parameters, turn scores into probabilities, charge for the actual answer, work backwards to find which numbers affected the charge and change those numbers a little. Repeat. The forward calculation alone is enough for prediction. Updating millions of numbers this way is still the same loop.

### Step 1: Make the text ask the questions

**Pre-training** gives a model its starting skills before you adapt it to a particular job. In a language model the raw material can be ordinary writing. Hide part of it and ask the model to recover it. The text supplies its own answers, which is why this is called **self-supervised learning**.

What you hide decides what the model gets to practise.

| What the model sees | What it has to supply | What that buys you |
| --- | --- | --- |
| `the snow` | the next token | A decoder you can run again on its own answer to continue a passage |
| `the ___ has melted` | the hidden word | An encoder that can use both sides when representing a word, as in BERT |
| `the <gap> melted` | the missing stretch, say `snow has` | An encoder and decoder that practise turning damaged text into a repair |

The same idea works outside language. Hide patches of a photograph and predict the missing pixels. Or give a model a set of photographs and captions and ask which ones came together ([Learning Without Labels](/ai/images/self-supervised-vision/), [Images and Text in One Space](/ai/multimodal/images-and-text/)). In each case the useful thing you keep is what the model learned along the way.

We will take the first row. After training we have a **base model**. A question in its input might be followed by another question, just as it might on a worksheet. [Teaching it to answer](/ai/llms/base-model-to-assistant/) is a separate job.

### Step 2: Line up the answers

Take the cleaned documents from [Data for Language Models](/ai/llms/training-data/). For us a word is one token. Add a fifth token, `<end>`, so that stopping is something the model can learn.

```text
input     rain    falls
target    falls   <end>
```

Sliding the targets left one place has given us two questions. We supply the true second word even if the first guess was wrong. This is **teacher forcing**. It lets us work on every position at once during training. When writing fresh text we have to wait for the model's guess.

There is a trap. The answer to the first question is sitting right there in the second column of the input. A transformer uses a **causal mask** so the first position cannot read the second. A quick test in evaluation mode is to replace `falls` with `stops`. The first position's scores must stay the same.

**Why are there six guesses and only five choices?** Four distinct words and the end marker make five possible answers at *each* position. Each report contributes two positions. The whole **batch**, the group used to calculate one update, is small enough to list.

| Training message | First prediction | Second prediction |
| --- | --- | --- |
| `rain falls` | rain → falls | falls → end |
| `rain stops` | rain → stops | stops → end |
| `snow falls` | snow → falls | falls → end |

Do not deduplicate the two occurrences of `falls → end`. They are separate observations in two reports. Removing copied documents before constructing rows serves a different purpose. The vocabulary also includes `rain` even though it never occurs as a target here. A bad guess of `rain` still takes probability away from the right answer.

### Step 3: Give the model somewhere to write what it learns

Draw a table with five rows and five columns. Pick the row named by the last word. The five entries are scores, one per possible next token. Start them all at zero.

This is a **bigram model**. It sees one token of history. A GPT uses [attention](/ai/transformers/attention/) to make a different representation of `falls` in `rain falls` and `the price falls`. At the exit it too hands you one score per token. From there to the loss, the two models work the same way.

Turn scores into probabilities with **softmax** ([Softmax and Likelihood](/ai/math/softmax-and-likelihood/)). Exponentiate each score and divide by the sum. Five zeros give five ones, so each answer gets 1/5.

Try a row in which one score is `ln(2) ≈ 0.693` and the other four are zero. On a calculator `exp` undoes `ln`. The five positive weights for the draw are 2, 1, 1, 1 and 1. The first answer gets 2/6, the rest 1/6 each. Add 100 to every score and all five weights grow by the same factor. The probabilities stay fixed. This is why the code can safely subtract the largest score before exponentiating.

### Step 4: Price a mistake

Charge the model `−ln(p)` for putting probability `p` on the actual answer. At 1/5 that costs 1.609. At 1/100 it costs 4.605. A confident mistake can wipe out a lot of good guesses.

Average that charge over the scored tokens. This is [cross-entropy](/ai/math/entropy-and-cross-entropy/), measured here in **nats** because we used natural logs. Exponentiate the average to get **perplexity**. On day one it is 5, the same cost as choosing uniformly among five answers at each position.

Why logs? The probability of a whole continuation is a product. The log turns it into a sum ([Exponentials and Logarithms](/ai/math/exponentials-and-logarithms/)), so we can inspect what each word cost. For the secret report we score exactly two guesses.

```text
validation loss = (−ln P(stops | snow) − ln P(<end> | stops)) / 2
```

The first word is given for free. A start token would let us score that too.

Read `P(stops | snow)` aloud as “the chance of stops given snow”. The vertical bar separates the guess from the information available. A natural log of a probability is zero at certainty and negative below certainty. The minus sign makes a better guess cost less. At probability zero, the cost grows without bound.

**What does a loss mean in ordinary chances?** Suppose we give two correct answers chances of 0.9 and 0.1. Their joint chance is `0.9 × 0.1 = 0.09` using the true prefix for each. What single chance used twice gives the same product? It is `√0.09 = 0.3`. This is the **geometric mean**. The mean loss is `−ln(0.3) ≈ 1.204` and perplexity is `1/0.3 ≈ 3.33`. Throughout the labs, convert a mean loss in nats back with `exp(−loss)`. This gives a typical probability assigned to the truth. Accuracy asks a separate question about how often the truth ranked first.

### Step 5: Do one update on paper

Why should a wrong guess move *all* the scores? Suppose you raise just the score of `falls`. Its share of the probability rises. Since the shares must add up to one, every other answer loses a little.

Here is the arithmetic behind the update. Call the scores `z`, the correct answer `j` and the sum of the exponentials `S`. The loss on this answer is

`−ln(exp(z[j]) / S) = ln(S) − z[j]`.

Raise score `k` by a tiny amount. The slope of the first term is `exp(z[k]) / S`, the probability of word `k`. The slope of the second term is −1 if you raised the correct answer and zero otherwise. Add them and you get **probability minus answer indicator**. A correct answer already at 0.99 pushes its own score up only a little. One at 0.01 pushes almost a hundred times as hard.

In the row for `snow` only one example contributes.

```text
                   rain    snow   falls   stops   <end>
probabilities       .2      .2      .2      .2      .2
answer               0       0       1       0       0
difference          .2      .2     −.8      .2      .2
```

There are six targets in the batch. Divide by six to get this row's contribution to the mean gradient. Subtract it with a learning rate of 1. The score for `falls` goes up by 0.133, the others go down by 0.033 each. Softmax now gives `stops` just 0.193.

If the derivative is new, check the direction without calculus. In the `snow` row, raise only the correct score from 0 to 0.01. Its probability becomes `exp(0.01) / (4 + exp(0.01))`. The charge drops from 1.60944 to about 1.60145. Divide the change by 0.01. The result, about −0.799, is close to the predicted slope of −0.8. A negative slope means raising this score helps. Subtracting a negative gradient therefore increases it. [Derivatives and gradients](/ai/math/derivatives-and-gradients/) develops the limiting calculation.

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
3. **Keep the experiment recoverable.** Save a **checkpoint** with the weights, optimiser history, learning-rate schedule, random generator states and next data position. Record the tokenizer and data versions. Resume a short run and check the next batch IDs and loss against an uninterrupted run. For inference you can leave out the optimiser, but you still need the matching architecture and tokenizer.

### Step 8: Follow a number back into the network

Imagine that the network describes the words so far with just two numbers, `[2, −1]`. Call this its **hidden state**. To score `falls`, multiply each number by its own weight and add. With weights `[0.3, 0.1]` the score is `2 × 0.3 − 1 × 0.1 = 0.5`. Each possible answer gets its own pair of weights. These raw scores are **logits**.

Suppose the other scores make the probability of the correct answer `falls` equal to 0.2. Step 5 says its loss slope is −0.8 for this one prediction. What if we increase the first weight by 0.01? The score rises by 0.02 because the first input is 2. The loss should fall by roughly 0.016. The first weight has gradient `−0.8 × 2 = −1.6`. The second has gradient `−0.8 × (−1) = +0.8`. Even for the right word, one weight should go *down*.

Now hold the weights fixed and ask what changing the first **input** would do. This score contributes `−0.8 × 0.3 = −0.24` to its gradient. Add the contributions from the other answers too. That gives the preceding layer a training signal. Repeating this calculation backwards through the layers is [backpropagation](/ai/neural-networks/backpropagation/). A word near the beginning can get credit for helping several later predictions. Those contributions add up before we take a step.

**Why start with small random weights?** Two identical hidden units with identical connections get identical signals and keep doing the same work. Random differences let them specialise. Large initial scores can make the model very confident about nonsense. Compare a fresh model with a uniform guess on a few batches. A random model can cost more than `ln(vocabulary size)`. That number is a reference, not a ceiling.

### Step 9: Decide what counts as progress

Suppose you have 100 reports, group 10 per update and read every report once without replacement. That is 10 optimiser steps, 100 examples and, for two targets per report, 200 scored tokens. With random draws **with replacement**, the same counters can include repeated examples and leave others untouched. Log all three counts. A bigger batch gives a steadier estimate of the direction but fewer chances to correct course for the same amount of text.

Set aside whole families of related reports before fitting anything, including a learned tokenizer. Use **training** to move the weights, **validation** to choose the step or recipe, and an untouched **test** to measure the chosen recipe once. Our secret message becomes validation as soon as we use it to pick a step. We have no independent estimate of future performance from four messages. If the product predicts tomorrow's weather, reserve later dates. A random split can put a correction of tomorrow's report into yesterday's training set.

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

### Set up one folder for the labs

You can do the arithmetic above without software. To run the examples, install [Python](https://www.python.org/downloads/) with a version supported by [PyTorch](https://pytorch.org/get-started/locally/). Python 3.12 is a good starting point. Make a directory called `pretraining`, open a terminal in it and create an isolated environment for the packages. Use the block for your system.

#### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows Command Prompt

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

#### Check the active interpreter

From now on, `python` means the interpreter in that environment. Run `python -c "import sys; print(sys.executable)"`. The path should include `.venv`. In a new terminal, reopen the folder and repeat just the activation line. Use the terminal for commands beginning with `python`. Put Python code blocks in a text file ending in `.py`. If your terminal shows `>>>`, you are inside Python. Type `exit()` to get back to the terminal.

**First run.** Copy the complete Python program under [In code](#in-code) into `weather.py` and run `python weather.py`. Alternatively, join Builds 1–4 in order in that file. Use only one copy. The later labs supply complete downloads. Keep them together so `import` can find the neighbouring files. Avoid filenames like `torch.py` or `numpy.py` which would hide the installed packages. If a browser displays a program as text, save the file with the exact name shown.

You will see `i` and `j` below. A token ID is just a lookup number. Count from zero in `words`, so `snow` is 1 and `falls` is 2. `table[1][2]` is a changeable score. Raising that score leaves both IDs unchanged.

### Build 1: Make six questions

```python
from collections.abc import Iterator
from math import exp, log

train = ["rain falls", "rain stops", "snow falls"]
valid = ["snow stops"]
words = ["rain", "snow", "falls", "stops", "<end>"]


def pairs(docs: list[str]) -> Iterator[tuple[int, int]]:
    for doc in docs:
        ids = [words.index(w) for w in doc.split()] + [4]
        yield from zip(ids, ids[1:])
```

Each document ends separately. Print `list(pairs(train))` and look for `(1, 2)`, the one example in the snow row. There should be no pair starting with 4.

### Build 2: Score without changing anything

```python
def probabilities(row: list[float]) -> list[float]:
    weights = [exp(x - max(row)) for x in row]
    total = sum(weights)
    return [w / total for w in weights]


def loss(table: list[list[float]], docs: list[str]) -> float:
    costs = [-log(probabilities(table[i])[j]) for i, j in pairs(docs)]
    return sum(costs) / len(costs)
```

Subtracting the largest score before exponentiating cancels the same factor from top and bottom. It keeps large scores from overflowing. The same function scores either split, and neither call updates the table.

### Build 3: Collect the votes before moving a weight

```python
def update(table: list[list[float]], docs: list[str], rate: float) -> None:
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
def main() -> None:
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

1. Track both terms of the validation loss separately. Find the first update in which the cost of `stops` rises by more than the cost of `<end>` falls. (Update 11.)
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
from collections.abc import Iterator
from math import exp, log

train = ["rain falls", "rain stops", "snow falls"]
valid = ["snow stops"]
words = ["rain", "snow", "falls", "stops", "<end>"]


def pairs(docs: list[str]) -> Iterator[tuple[int, int]]:
    for doc in docs:
        ids = [words.index(w) for w in doc.split()] + [4]
        yield from zip(ids, ids[1:])


def probabilities(row: list[float]) -> list[float]:
    weights = [exp(x - max(row)) for x in row]
    total = sum(weights)
    return [w / total for w in weights]


def loss(table: list[list[float]], docs: list[str]) -> float:
    costs = [-log(probabilities(table[i])[j]) for i, j in pairs(docs)]
    return sum(costs) / len(costs)


def update(table: list[list[float]], docs: list[str], rate: float) -> None:
    batch = list(pairs(docs))
    grad = [[0.0] * len(words) for _ in words]
    for i, j in batch:
        for k, p in enumerate(probabilities(table[i])):
            grad[i][k] += p - int(k == j)
    for row, changes in zip(table, grad):
        for k, change in enumerate(changes):
            row[k] -= rate * change / len(batch)


def main() -> None:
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

## Lab 1: Find the prediction that went wrong

The weather table has one row for each possible last word. Give it the two prefixes `river bank` and `central bank` and it reaches for the same row. How could a model ever give two different answers?

In [Build a GPT from Scratch](/ai/transformers/build-a-gpt/), each position starts with a vector for the token and one for its position. At `bank`, attention can copy information from `river` into that vector. The final matrix reads the resulting vector to score the next word. The weights in that matrix are shared. The vector going into it can change from one sentence to the next.

Let's train that transformer, then work out what it has learned. This is the first half of one experiment. Keep the files for [the second half](/ai/llms/advanced-pre-training/#lab-2-can-one-bank-learn-two-meanings).

### Run it on a laptop

In your [lab folder](#set-up-one-folder-for-the-labs), save <a href="/assets/labs/tiny_gpt.py" download>tiny_gpt.py</a> and <a href="/assets/labs/pretrain.py" download>pretrain.py</a> in the same directory. The first file is the NumPy model from the GPT lesson. The second supplies the data, optimiser and checks. NumPy handles arrays of numbers on the CPU. [The NumPy lesson](/ai/math/numpy/) explains indexing and shapes. We switch to PyTorch in Lab 3 for automatic differentiation and accelerator support.

```bash
python -m pip install numpy
python pretrain.py
```

Read the first table for now. The rest of the output is for Lab 2. You can inspect the data in a Python prompt in the same directory.

```python
from pretrain import WORDS, RIVER, TRAIN, VALID, reports

for split in (TRAIN, VALID):
    for row in reports(RIVER, split):
        print(" ".join(WORDS[i] for i in row))
```

The reports are deliberately short. Four stations send a message on four days. Here is what happens to the north station.

| Use | Report |
| --- | --- |
| Training | `north wed river bank erodes .` |
| Training | `north thu river bank erodes .` |
| Validation | `north mon river bank erodes .` |
| Final test | `north tue river bank erodes .` |

The days rotate for each station. Monday appears in training at other stations. The model has never seen north paired with Monday. **Predict before running further.** Which of the five targets should get harder if the model memorises the timetable?

### Follow one report through memory

Read `Run.update` in the download. Each update starts with eight reports, each a row of six integer IDs. The slices overlap. Write out the first one and check that the answer to `bank` is where you expect.

```text
column         0       1       2       3       4
input          north   wed     river   bank    erodes
target         wed     river   bank    erodes  .
```

There are three arrays worth finding in the code.

| Array | Shape | What one row means |
| --- | --- | --- |
| Input IDs | 8 × 5 | Five successive prefixes of one report, stored once |
| Scores | 8 × 5 × 14 | At each position, fourteen possible next words |
| Costs | 8 × 5 | What the model paid for the five actual answers |

To read `docs[:, :-1]`, take all rows and all columns except the last. In `docs[:, 1:]` the second slice skips the first column. A **tensor** is an array with one or more axes. In `8 × 5 × 14` the axes select report, position and possible answer. For the first training row, `scores[0, 3, 11]` is the score for `erodes` after `north wed river bank`. Its probability depends on all fourteen scores at `[0, 3]`.

### What happens inside one attention head?

Open `GPT.__call__` in `tiny_gpt.py`. A **vector** is a list of numbers. We use 16 coordinates per position here. An **embedding** is a learned lookup table of these vectors. Add the vector for `bank` to the vector for position 3. The same word starts differently at position 1. The same word at position 3 in two reports starts identically. How does the previous word get into it?

1. **Prepare the row.** Layer normalisation centres and rescales the coordinates within each position. A row like `[2, 4]` has mean 3. Subtracting 3 and dividing by its standard deviation gives about `[−1, 1]`. The implementation adds a small constant to the standard deviation to handle a constant row.
2. **Choose where to look.** Three learned matrices transform each normalised row into a query, a key and a value. Compare the query at `bank` with each key by multiplying matching coordinates and adding. Divide by `√16 = 4` to keep the scale manageable as more coordinates contribute. Hide future positions and apply softmax across positions.
3. **Bring back information.** Imagine the four allowed matches after scaling are `[0, 0, ln(3), 0]`. Their shares are `[1, 1, 3, 1] / 6`. If one coordinate of the corresponding values is `[0, 2, 4, −2]`, the weighted coordinate is `(0 + 2 + 12 − 2) / 6 = 2`. Replacing the third value with −4 changes it to −2 even with the shares frozen. In the actual model the keys can change too.
4. **Keep and transform.** Project the collected values back to width 16 and add them to the original row. This addition is a **residual connection**. A second branch processes each position separately. It expands 16 coordinates to 64, sets negative values to zero with ReLU, contracts to 16 and adds another correction. These transformations are learned. Only attention moved information between positions in this block.
5. **Predict.** The final normalised row is multiplied by the output matrix to get 14 scores. The softmax for the loss now ranges over **answers**. Earlier, attention softmax divided the available weight across **positions**. Mixing these axes can produce arrays of plausible numbers that answer the wrong question.

**Check the size.** There are `14 × 16` token entries, `5 × 16` position entries and `16 × 14` output entries. Add four `16 × 16` attention matrices and two maps of 1,024 entries each for the position-wise branch. That gives 3,600 parameters. The nine thousandth report uses those same parameters again. Only the temporary values computed for that report are new.

### Go from scores to a training step

In `costs`, `take_along_axis` picks one score from each group of fourteen using the target ID. Why subtract it from `logaddexp.reduce`? Write the score for the answer as `a` and the sum of all fourteen exponentials as `S`. Its probability is `exp(a) / S`. Its cost is therefore `ln(S) − a`. Computing that difference directly avoids taking the log of a probability that rounded to zero.

Training needs the mean of the forty costs. Keep the array before averaging for diagnosis. Column 3 is the cost of the verb, even though the verb is word number five in the original report. Moving that index one place to the right measures how well the model predicts full stops.

`Run.update` clears old gradients, computes a mean charge and calls `backward()` to accumulate slopes. The loops over `m` and `v` then move the parameters. They remember the direction and typical size of previous slopes so that a noisy weight and a steady one can move differently. This is [Adam](/ai/llms/advanced-pre-training/#step-5-decide-how-hard-to-push). `costs` alone does none of that. Check that running it twice on identical data leaves the numbers unchanged.

### Prove the loop works before trusting the graph

The function `checks` runs three small tests on copies of the initial model. Try breaking one at a time, then undo the edit.

1. **Can it see tomorrow?** Change the final input from `erodes` to `lends`. Every score through position 3 must stay fixed. In `tiny_gpt.py`, temporarily replace the causal mask with `mask = Tensor(np.zeros((T, T)))`. The first assertion fails. Training with that bug can look wonderfully fast because position 3 can read the answer.
2. **Does splitting the batch change the update?** Eight reports split three ways give groups of 3, 3 and 2. Their mean gradients need weights of 3/8, 3/8 and 2/8. Replace `len(chunk) / len(docs)` by `1 / parts`. The gradient comparison fails. A report in the last group now counts one and a half times as much as one in the first.
3. **Does the gradient predict a real change?** Pick one weight, raise it by a small amount `h`, measure the loss, then lower it to `h` below its original value and measure again. Divide the difference by `2h`. This slope should agree with backpropagation at the original weight. The lab uses `h = 0.00001` and tests one entry of the output matrix. It is a spot check. A broken attention derivative can still pass it.

One more test needs no calculus. Can the network memorise *one* report? Run this in a fresh Python prompt.

```python
from pretrain import Run, RIVER, batch, costs

run = Run(0)
one = batch(RIVER)[:1]
for step in range(60):
    run.update(one)
print(round(costs(run.model, one).mean(), 3))
```

Expect about 0.031. If it stays near `ln(14) ≈ 2.64`, print the first few gradients and compare a weight before and after the update. Zero gradients point you towards the backward pass. A nonzero gradient with an unchanged weight points you towards the optimiser. This small test is cheap enough to repeat after every change to the model.

### Explain a bad result

Here is the first run, rounded to three decimals. The day, cue, bank, verb and stop columns are means over the four validation reports. The cue here is `river`.

```text
step   mean    day    cue   bank   verb   stop
   0  2.624  2.657  2.575  2.573  2.584  2.729
  10  1.375  2.027  1.379  1.181  1.139  1.151
  30  0.603  2.489  0.131  0.132  0.136  0.126
  60  0.863  4.200  0.026  0.031  0.030  0.030
```

Cover the mean column. From step 30 to step 60 four predictions improve. The day alone gets 1.711 nats worse. The other four together save about 0.41. Divide the net increase by five and you have the rise of 0.26 in the mean.

Why the day? At the instant it must guess Monday the model sees only `north`. Every training report from north says Wednesday or Thursday. A good fit to the training data gives each about half the probability and leaves little for Monday. You can check this explanation by measuring the *training* day loss. After 60 updates on all eight river reports it is about 0.765, close to the two-choice floor of 0.693.

**Make a decision.** If the job is to complete the whole report on this validation distribution, keep step 30 of the four shown. If the caller supplies everything through `bank` and wants a verb, step 60 wins. If the station already knows the date, another option is to supply it as input and leave the date prediction out of the training loss. The date can still inform later predictions. That is the difference between hiding an answer from the loss and hiding a word from attention.

**Continue to [Advanced Pre-training](/ai/llms/advanced-pre-training/)** and work through [Lab 2](/ai/llms/advanced-pre-training/#lab-2-can-one-bank-learn-two-meanings) there. It uses this program's remaining output. Come back below when you can explain why the day cost and the verb cost tell different stories.

## Lab 3: Can you trust a packed batch?

A team wants to save time by putting two reports in one window. They promise that each report will train the model exactly as it did on its own. What evidence would convince you? A falling loss is easy to get by breaking that promise.

**What carries over from Lab 2?** We still shift the targets once, hide the future and average over valid guesses. The model starts again with random parameters. Its vocabulary now counts bytes, its width grows from 16 to 32 and its optimiser includes weight decay. Do not compare its raw loss with the 14-word model's loss. Compare each with a baseline on the same task.

Save <a href="/assets/labs/packed_pretrain.py" download>packed_pretrain.py</a> in the [same folder](#set-up-one-folder-for-the-labs). It contains a complete one-block decoder, data and training loop. [PyTorch](/ai/images/pytorch/) keeps track of the arithmetic so it can compute gradients automatically. Install a compatible build once. For a particular GPU use the [official installer](https://pytorch.org/get-started/locally/) matching your operating system and driver. For a default installation use the first command below. If you installed a device-specific build, skip straight to the second command.

```bash
python -m pip install "torch>=2.6"
python packed_pretrain.py
```

The first line names the device. The single-process PyTorch labs share the same `--device` option. The two-process exercise in Lab 5 has separate launch instructions. The default `auto` takes the first available device in the order below. Pass a name explicitly to check your setup. For example, `python packed_pretrain.py --device mps` stops with a message if PyTorch cannot see that backend.

| Option | Where to use it |
| --- | --- |
| `cuda` | Supported NVIDIA GPUs, also supported AMD GPUs with a ROCm build of PyTorch |
| `mps` | Supported Macs, including Apple Silicon, through Metal |
| `xpu` | Supported Intel GPUs with an XPU build |
| `cpu` | Any of these machines, including the reference runs below |

The model, attention masks, training data tensors and optimiser updates run on the selected device. Python prepares the examples on the CPU. Small jobs can spend more time launching GPU work than doing arithmetic. Start with full precision. If a driver or operation fails, reproduce on `--device cpu` and check your build before changing the model.

<details class="check" markdown="1">
<summary>My run failed or used a different device. What do I check first?</summary>

Run `python -c "import torch; print(torch.__version__, torch.__file__)"` in the same terminal. A missing module usually means the package and script used different interpreters. A path in your exercise folder can mean a local file hid the library. If `packed_pretrain` is missing when a later script starts, check the filename and folder. Save the linked file locally, including the `.py` extension.

If `auto` prints `cpu`, this build did not report an available supported accelerator. Check the accelerator selection above and try the explicit device name. A laptop GPU needs a compatible backend, driver and PyTorch build. If a particular operation fails on it, test the same command with `--device cpu`. Record that change before comparing results. Keep one backend throughout a restart experiment.

</details>

### Predict the first check by hand

Use one token per UTF-8 byte. This handles unfamiliar spellings without learning a vocabulary. It also spends two positions on `é` and just one on `A`. Reserve 256 for start and 257 for end, outside the byte range 0 to 255. Write `S` and `E` for them. In the two documents `A` and `café`, the bytes of `é` are 195 and 169.

```text
column      0   1   2   3   4   5   6   7   8   9
input       S   A   E   S   c   a   f 195 169   E
position    0   1   2   0   1   2   3   4   5   6
target      A   E   -   c   a   f 195 169   E   -
can read    0 0…1 0…2   3 3…4 3…5 3…6 3…7 3…8 3…9
```

Trace column 3. Starting the second report at position zero gives it the same learned position vector as when it stands alone. Its attention row allows only column 3. It owes the loss a prediction of `c`. At column 2 the dash means we skip a prediction. We **do** teach the model to end at column 1. These are three independent decisions about positions, attention and loss.

Open `pack`. Comparing every document number with every other one makes a square of true and false values. Keeping the lower triangle removes the future. In `Decoder.attention`, forbidden scores become negative infinity before softmax so their probabilities vanish. Each token can still read itself. An entirely forbidden row can produce undefined probabilities even if its target is ignored. Check this when adding padding.

### Follow one update

1. In `update`, draw four reports with replacement. Form two packs. The largest allowed document uses 30 bytes plus two markers, so two fit within 64 positions. The program rejects longer lines. For longer work, choose where to split and whether to carry context across the cut. If you repeat a prefix for context, mask its repeated targets to avoid paying twice.
2. In `Decoder`, add token and position vectors. Each row has 32 numbers. A query asks which earlier rows to use, keys determine the match and values supply the information. Dividing by √32 keeps longer dot products from making softmax too sharp. The two additions back into `x` let the block preserve information while adding corrections. The final layer produces 258 scores per row.
3. In `gradients`, clear old gradients once. Each pack contributes its loss **sum** divided by the total target count across both. In the hand example the separate documents contribute 2 and 6 targets. Taking half of each document's mean would make each target in `A` count three times as much as one in `café`.
4. Clip the combined gradient, then let [AdamW](/ai/llms/advanced-pre-training/#step-5-decide-how-hard-to-push) update the weights once. If the gradient vector were `[3, 4]`, its length would be 5. Clipping to length 1 gives `[0.6, 0.8]`. Clipping the pieces separately could change the direction. AdamW then applies its own scaling, so the bound is on the gradient.
5. In `evaluate`, switch to evaluation mode and disable gradient recording. The first controls layers such as dropout, the second saves memory. Divide the total bill by the total targets again. Leave the optimiser alone.

### Read the evidence

The default corpus pairs four stations with four weather conditions. Hold out one condition per station. Here is a CPU run with seed 0. Expect small numerical differences across installations.

```text
Device: cpu
Pack matches separate documents: 10 positions, 8 targets, all gradients agree
step   0  targets     0  validation 5.730  weather 5.916
step  10  targets   827  validation 4.179  weather 4.984
step  50  targets  4106  validation 0.919  weather 2.604
step 100  targets  8248  validation 0.302  weather 2.312
Restart matches: next batch, target count and final weights (atol=rtol=0)
```

The packing audit checks the labels against a hand-written answer, compares every logit with independent runs and compares every parameter gradient. The last line comes from serialising a snapshot in memory at step 50, finishing normally and rebuilding from that snapshot. Restoring the random generator *after* constructing the replacement network matters because initialisation also draws random numbers. Here we demand exact equality on one CPU setup. GPU reductions can round differently. On a GPU we still demand identical sample indices and counts, but compare weights with absolute and relative tolerances of 0.0001. If this fails, compare the first replayed update before chasing drift across fifty. This model uses randomness only on the CPU. Adding GPU dropout requires saving and restoring the device random state too.

There are only twelve training reports. At step 100 we have drawn 400 reports. Predicting the common word `reports`, with its two spaces, can make the average look good. The weather column scores just the first weather byte after the space. All four conditions begin differently. Compare against always giving each condition probability 1/4, which costs 1.386 nats there. **At step 100 the model still loses to that simple guess.** Its 2.312 nats correspond to a geometric mean probability of about 10% for the correct byte. It can put some probability on bytes outside the four choices. To separate that problem from learning the wrong associations, restrict the four scores to the initials of fog, rain, sun and light snow, apply softmax again and compare. Then replace each station with the same neutral string and repeat. Four reports are enough to find a failure and far too few to estimate how common it is.

### Break one promise at a time

Make each change on a fresh copy. Predict which check will complain first.

| Edit | Evidence to look for | Why |
| --- | --- | --- |
| Replace the comparison before `.tril()` with `torch.ones_like(g[:, None] == g[None, :])` | Packed scores disagree with separate scores | The second report can now read the first |
| Drop `.tril()` entirely | The changed-byte check fails | The first byte of the accent can see the second byte coming |
| Replace `/ total` with `/ (len(packs) * count(packed))` | Scores agree but gradients differ | The two document lengths no longer get their proper shares |
| Remove `torch.set_rng_state(rng)` | The next batch or final weights differ | The replacement model consumed random draws |
| Remove `other.load_state_dict(state)` | Same next batch, different weights | The optimiser has forgotten fifty updates |

### Bring a small corpus

Collect short lines you wrote or have permission to use, such as descriptions from a field notebook. Keep names and private details out. Save one document per line in UTF-8. Group revisions together, reserve a later notebook for validation and seal another for the final test. The loader catches identical lines across splits. You still need to check paraphrases and shared templates.

```bash
python packed_pretrain.py --files train.txt valid.txt --seed 1
python packed_pretrain.py --files train.txt valid.txt --seed 1 --shuffle-words
```

Run seeds 0, 1 and 2. Compare with a second run that shuffles the words within each training line once, keeping the validation text intact. Keep the same line order and byte lengths, seeds and number of updates. Write down what you expect to happen to punctuation and to word order separately. Report all three paired differences. Score the selected recipe on the sealed file once. For example, if you chose the original order, seed 1 and step 50, run `python packed_pretrain.py --files train.txt test.txt --seed 1 --test-at 50`. This retrains from the same seed and reports only that step. Keep the training file and software unchanged. If you change the recipe after seeing those numbers, set aside a new test.

This lab uses a dense square mask to make the rules visible. It still computes forbidden pairs. Real variable-length attention kernels can take offsets such as `[0, 3, 10]` and work on the two triangles separately. Keep the slow implementation as a reference when you replace it.

**Continue to [Optimisation and Training Dynamics](/ai/llms/training-dynamics/)**. Take the 1.386 weather baseline with you. You will change how updates are made while keeping these reports fixed. After that, the [sensor experiment](/ai/llms/synthetic-data/) changes what evidence the model gets.

## Lab 4: What did the model learn from six winters?

A station asks you to complete a tag at the end of a report. A colleague says their model gets every day in a new year right. Would you trust it to warn of a cold night **before** the temperature arrives?

We can test the distinction using measurements from Chicago O'Hare. This lab supplies the data for three more experiments on this same page sequence. Keep the files together. There is no account, network request or external model required at training time.

| File | Job |
| --- | --- |
| <a href="/assets/labs/chicago.csv" download>chicago.csv</a> | 2,191 dates and measured daily minima |
| <a href="/assets/labs/packed_pretrain.py" download>packed_pretrain.py</a> | The decoder from Lab 3, now also able to process batches of rows |
| <a href="/assets/labs/station.py" download>station.py</a> | Data checks, training, restart and evaluation |

Download a fresh copy of the decoder if you did Lab 3 earlier. Run `python station.py` for automatic device selection or `python station.py --device cpu` to repeat the reference experiment.

### Separate observations from decisions we made

The source is [NOAA NCEI's Global Historical Climatology Network Daily](https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily), station USW00094846. We kept the dates and daily minimum temperatures for 2018–23. Read the first line of data. The number −227 means −22.7 °C. In the CSV each unit is one tenth of a degree. The CSV holds measurements. **We wrote the template and defined the tags.** Here `cold` means strictly below 0 °C and `mild` means everything else, including zero. Neither is an official warning.

```text
source row      20180101,-227
model document  20180101 low -227 cold
boundary case   20231130 low +000 mild
```

Why insist on a plus sign and leading zeros? Every temperature then takes four bytes, from `-305` to `+272` in this sample. It makes batching easy and puts a potentially decisive clue at a fixed location. That convenience can become a shortcut. A future feed might omit plus signs or give Fahrenheit.

<details class="check" markdown="1">
<summary>Rebuild the snapshot and check the source fields</summary>

Save the [station file](https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/USW00094846.dly) and <a href="/assets/labs/extract_chicago.py" download>extract_chicago.py</a>. Read the [format specification](https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt) for the units and quality flag.

```bash
python extract_chicago.py USW00094846.dly > candidate.csv
```

One source line covers one month and one variable. After the first 21 characters come eight characters per day. The first five give the value, followed by measurement, quality and source flags. We select TMIN, visit actual calendar days and stop on a missing value or a nonblank quality flag. Check February 2020. Dropping the 29th would shift every subsequent row index.

The downloaded `chicago.csv` is pinned. The loader checks the SHA-256 of its text with normalised line endings and verifies the date sequence. Compare a regenerated file by date and value before changing a digest. An archive correction should produce a new data version. Keep the original file with earlier run records. For a publication, follow the dataset's citation instructions and record the station, dates, extraction code and source version.

</details>

### Write the prediction contract

Use 2018–22 for training and 2023 for validation. Split **before** shuffling. There are 1,826 training days and 365 validation days. The next year stays outside this exercise. Using 2023 to tune four experiments makes it development data. Reserve a new period or a new station for any final claim, depending on what must generalise.

Draw a line under the last space in `20180101 low -227 cold`. What can the model see when it must predict `c`? Count from zero.

```text
input indices    0      1–8     9–13    14   15–17   18    19–22
input            START  20180101 " low "  -     227   space   cold
next target      2      …                 2            c       … END
```

The raw tensor includes the end marker at position 23. In `forward` we feed columns 0 through 22 and in `update` we score columns 1 through 23. That is 23 targets, one for every text byte plus the end marker. At column 18 the sign is available. At column 13, just before predicting the sign, the network sees only the date and the fixed words. A forecast and a tag completion ask about different columns.

Trace the shapes for a width of 32. Eight rows enter as `8 × 23` token IDs. The token and position embeddings give `8 × 23 × 32`. Each row's queries meet that same row's keys in a `23 × 23` square. Transposing just the last two axes of the keys leaves the batch axis in place. The shared causal mask hides the future. The output has `8 × 23 × 258` scores. Flattening for cross-entropy gives 184 separate questions with 258 possible answers each. There is no attention across days, even if two adjacent rows describe successive dates.

**First prediction to write down.** If every score starts equal, one answer costs `ln(258) ≈ 5.553` nats. There are 76 cold validation days. Always guessing mild achieves `289 / 365 ≈ 79.2%` accuracy and misses all 76 cold days. Can one number describe both risks?

### Resume the stream at the committed example

The loader needs to answer a deceptively hard question after a crash. Which eight days should be processed next?

1. Number updates from zero. Before update 80, the first 640 examples have affected the saved weights. Divide 640 by 1,826. Quotient zero selects the first permutation. Remainder 640 selects its next position.
2. Use a separate shuffle generator seeded with `42 + epoch`. It reconstructs the same permutation even if initialising a replacement network consumed random numbers. The first eight row IDs after the checkpoint start with 324, 899 and 1,434 on the reference run.
3. Try update 228. Its start is 1,824. Take the final two IDs from the first permutation and six from the second. An ID can appear on both sides of the boundary. An epoch should still contain each ID exactly once.
4. Restore the model, AdamW state and next update number. The rate follows from the step and the unchanged run length. Rebuild the next batch. The program checks its IDs and compares every final weight with an uninterrupted run. It keeps the snapshot in memory for the exercise. A process crash needs a durable copy.

Imagine a loader has prepared three further batches when update 79 commits. Its read position is already 664. Restoring that position would silently skip 24 examples. Save the **committed cursor** with the weights and regenerate pending batches. For a corpus too large for a global permutation, first shuffle a versioned list of file shards. Within each shard fill a bounded buffer, draw a random entry, replace it with the next record and finally drain the buffer. Save the buffer contents or record IDs, file offset, shuffle state and shard order at a consistent boundary. A small buffer can leave whole topics adjacent. Measure runs of repeated source IDs as well as total frequencies.

For multiple workers, assign non-overlapping slices of the same global order. Log a sample of IDs per worker. At a restart with a different worker count, redistribute the remaining global IDs. Changing the grouping of those IDs into optimiser steps can still change learning. Preserve the global batch and verify the next update before claiming an exact restart.

### Read the result in three units

Here is seed 0 on CPU. Lower losses are better. Cold and mild each score the first byte of the tag on that group alone.

```text
step nats bits/byte cold mild
0 5.537 7.983 6.361 5.536
40 0.888 1.337 1.454 0.427
80 0.828 1.248 0.752 0.335
160 0.764 1.152 0.031 0.010
```

The first loss includes ending the report. **Bits per byte** here sums the negative log probabilities of the 22 actual text bytes, divides by `ln(2)` to turn nats into bits and divides by the byte count. The start is supplied and the artificial end is excluded. Simply dividing the first column by `ln(2)` answers a different question. For variable lengths, sum bills and bytes before dividing. When comparing tokenizers freeze the source bytes, normalisation, document boundaries and which context is free. A tokenizer that drops accents has discarded part of the task.

At update 80 we have spent 14,720 targets. The 0.752 cost on cold days corresponds to a geometric mean probability of about 47% for the correct initial. A uniform bet between two initials costs 0.693. The model still wastes probability on other bytes. At 160 updates it has read 1,280 distinct training days and spent 29,440 targets. It has yet to finish its first epoch.

### Test a base model without asking it to chat

Score two complete continuations after the same prefix. For `cold`, add the log probabilities of `c`, then `o` given `c`, then `l`, `d` and the end marker, always keeping the original prefix too. Do the same for `mild`. Giving the true previous letters while scoring a candidate is called **teacher forcing**. Each candidate needs its own previous letters. Reusing the hidden states for `cold` to score `mild` after the first letter would give the wrong probabilities.

Suppose one model assigns the two strings probabilities 0.006 and 0.004. Among those two choices, cold wins with 60%. Together they cover only 1% of the distribution. An unconstrained completion could easily be malformed. Track the total probability of the pair as well as the winner. The lab uses log-sum-exp for the pair, then reports the geometric mean of those masses. Both candidates have the same length. With unequal lengths, summing gives the probability of the exact string while dividing by length favours high average token confidence. Choose the scoring rule for the actual task before seeing results.

| Same trained model | Correct of 365 | Cold days missed of 76 | Geometric mean pair mass |
| --- | --- | --- | --- |
| Original prefix | 365 | 0 | 0.970 |
| Sign replaced by a space | 229 | 15 | 0.964 |

The second run changes one input byte and keeps both answers and dates fixed. The model still puts nearly all its mass on legal answers. It makes 136 mistakes, including 121 false cold alarms. Even always choosing mild beats its accuracy on this unusual input. The sign matters. A space in that position was never in training, so the comparison also introduces an unfamiliar format.

**Try a stronger control.** For nonzero readings, make a pair of reports with the same date and magnitude, one positive and one negative. Recompute both reference tags. Measure the fraction of pairs where the model gets **both** right. Repeat with the day and month permuted among valid dates. These are constructed probes. Keep them separate from real observations. For genuine forecasting move the decision to column 13 and compare against a month-by-month baseline fitted on training years only. Never give that forecast the number it must predict.

Next, use these same files to [allocate compute](/ai/llms/advanced-pre-training/#lab-5-how-much-model-can-you-afford), [compare optimiser updates](/ai/llms/training-dynamics/#workshop-change-one-set-of-weights) or [generate new reports](/ai/llms/synthetic-data/#workshop-let-two-models-write-the-tags).

**First time through?** Finish [Lab 5](/ai/llms/advanced-pre-training/#lab-5-how-much-model-can-you-afford) and both Chicago workshops before changing datasets. In Lab 6 the author supplies ordinary prose and there is no temperature rule to check.

## Lab 6: Can a transformer beat a table?

Imagine paying a typist for each letter they have to guess. You give them the opening of a chapter. Half a page later they need to look back. Do you charge them again for the words they reread? That decision can change which model wins.

Train the decoder from Lab 3 on continuous prose. Keep a second predictor beside it that can remember only the previous byte. **Predict the winner before you run either one.**

### Get one reproducible edition

Save [Lewis Carroll's Alice's Adventures in Wonderland, Project Gutenberg ebook 11](https://www.gutenberg.org/ebooks/11) as [pg11.txt in UTF-8](https://www.gutenberg.org/cache/epub/11/pg11.txt) beside [prose_lab.py](/assets/labs/prose_lab.py) and [packed_pretrain.py](/assets/labs/packed_pretrain.py). The work is public domain in the US. Check the terms and local rights for your use. The program reads local files and sends nothing away.

Use Python 3.10+ and [PyTorch 2.6+](https://pytorch.org/get-started/locally/). Run from that directory. The same command selects an available CUDA, MPS or XPU device, falling back to CPU. Add `--device cpu` for the reference setup.

```bash
python prose_lab.py pg11.txt --policy plain --schedule flat
```

The loader finds standalone chapter headings, drops the front matter and footer, and joins whitespace-separated chunks with a single space. It keeps punctuation, titles and case. The printed SHA-256, a fingerprint that changes if the input changes, identifies the resulting chapters joined with line feeds. The reference digest began with `d880f979c17b6000`. Record the full digest, source, software versions and device. A different edition is a new experiment.

| Chapters | Role | What you may change after seeing the score |
| --- | --- | --- |
| I–IX | Fit the weights and count tables | Any training choice |
| X–XI | Compare recipes | Pick a recipe and investigate errors |
| XII | Final test | Report the outcome and retire this test if you tune again |

You can instead pass a folder of twelve distinct UTF-8 `.txt` files named `01.txt` through `12.txt`, each at least 65 bytes after normalisation. A 65-byte chapter gives just one legal window. The copying probe draws up to 32 distinct windows without replacement and skips repeated byte strings. If fewer exist, the program warns you and prints the actual denominator. With twelve 65-byte chapters that means at most two validation windows and one test window. Use longer chapters before applying any 32-window success criterion. Even distinct windows can overlap.

The later experiment reserves `@`, `#` and digits 0 through 3. Check related editions and copied passages before splitting. Holding out chapters measures transfer within a book. To claim transfer to new authors, separate authors **before** constructing examples.

### Follow one byte through training and evaluation

There are 114,094 training bytes in this edition. Draw a random legal start across all nine chapters, read 65 bytes and slide the targets one byte to the left. Input 0 predicts byte 1 and input 63 predicts byte 64. Each of eight rows stays inside one chapter. There are no artificial boundary tokens in these rows. A byte can be part of a multi-byte character. Keep windows as bytes until you need to display them.

The first 160 updates form a shared starting point. Another 160 continue on plain text at the same learning rate. That makes `320 × 8 × 64 = 163,840` predictions. Sampling with replacement allows repeats. A byte near a chapter edge belongs to fewer windows than one in the middle. Spending more predictions than there are bytes does **not** guarantee seeing every byte.

For validation, open `evaluation_rows`. The stride is the maximum number of **new** targets per row. Trace a 70-byte chapter with stride 32 and zero-based indices.

| Bytes copied into the row | Targets counted | Why |
| --- | --- | --- |
| 0–32 | 1–32 | Supply the first byte free |
| 0–64 | 33–64 | Keep the prefix for context |
| 5–69 | 65–69 | Move the window just far enough to finish |

You should get 69 charges. Counting every available prediction would give 160. The causal mask prevents looking ahead, including into right padding. The loss mask removes repeated targets and padding from the bill. These masks solve different problems. Dividing by three rows would also give the short tail too much influence. Sum losses and divide by all **22,797** scored validation bytes.

### Why did the table win?

In `baselines`, a **unigram** table counts each next byte regardless of context. A bigram table keeps one such row for each possible previous byte. Suppose a row has 100 observations including 20 spaces. Adding 0.1 to every possible count gives a space probability of `20.1 / (100 + 25.6)`. An unseen continuation still has a finite cost. An entirely unseen row predicts uniformly.

| Predictor | Validation bits per byte, lower wins |
| --- | --- |
| Unigram | 4.647 |
| Bigram | 3.322 |
| Decoder at update 160, CPU seed 0 | 3.473 |
| Decoder at update 320, CPU seed 0 | 3.362 |

The table counted every training pair directly. The decoder had to learn useful associations through noisy updates, and 320 of them are too few to make use of a long history. Limited to the newest two bytes (`span=2` in `prose`), the same weights score 3.275 and beat the table. The extra context is an opportunity, with no guarantee it pays for itself. The final gap of about 0.039 bits per byte amounts to roughly 890 extra bits on these chapters under ideal coding, excluding storage for either predictor.

**Change one thing.** In `prose`, pass `stride=64` to `evaluation_rows` and repeat. Check the scored byte count first. Some predictions now have a shorter history and different learned positions, and the decoder's score improves to 3.326. The bigram score should stay fixed. To isolate the effect of accessible history, restore stride 32 and compare `span=1` against `span=64` in `prose` using the same weights. This cuts off attention to earlier inputs without renumbering positions. It measures the trained model's dependence on that history (3.564 against 3.362). A model trained from scratch with a short span could adapt.

In the output, `base` is the loss in bits per byte (BPB) before the extra training. Read `BPB` in the `plain flat` row for the final score. Ignore the columns to its right for now. They test a digit-copying task that the plain model has never practised. A zero there means no groups passed, not zero loss.

Keep the files for three follow-ups. [Plant a verifiable task](/ai/llms/synthetic-data/#workshop-plant-a-copying-task-in-prose), [watch the updates](/ai/llms/training-dynamics/#workshop-when-does-copying-emerge) and [test how far the skill transfers](/ai/llms/advanced-pre-training/#workshop-can-the-model-find-the-right-clue).

## Where it shows up

- **Text completion.** The GPT family scales up this same shifted-target exercise ({% include paper.html id="brown-2020" compact=true %}).
- **Search.** A masked encoder can use the words on either side of a search term to represent it. Read the masking experiment in the paper below, then compare what the first position is allowed to see.

## The papers

{% include paper.html id="devlin-2018" %}

## Limits

A table cannot share what it learns about rain with snow. A transformer can, but a falling average loss still tells you very little about a rare language, factual accuracy or following instructions. Keep separate evaluation sets for the things you care about. [Advanced Pre-training Techniques](/ai/llms/advanced-pre-training/) starts with two such sets that disagree.

## Check yourself

<details class="check">
<summary>Why can a model score every tag correctly yet be a poor forecaster?</summary>
<p>The sign is visible at the tag position. Score the sign before showing the measurement, and compare with a seasonal baseline on later dates.</p>
</details>

<details class="check">
<summary>Why would a correct restart reread some documents from storage?</summary>
<p>A reader may have fetched documents that never contributed to a committed step. Restore the committed cursor and reconstruct the pending batches.</p>
</details>

<details class="check">
<summary>Your model predicts the verb perfectly but the day poorly. Would you block attention to the day?</summary>
<p>If the day is supplied by the caller, leave it visible to later words and exclude the cost of predicting it. Blocking attention would remove a potentially useful clue.</p>
</details>

<details class="check">
<summary>Why test raw scores when you change a future word? Would comparing the most likely word be enough?</summary>
<p>No. A leak can change the scores without changing the winner. In a causal model the earlier scores should agree to numerical precision.</p>
</details>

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
