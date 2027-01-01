---
title: "Reasoning Models"
description: "A transformer does a fixed amount of work per token, and hard problems need more. See why writing out steps fixes that, train a network that fails in one pass and succeeds step by step, and learn the dial this gives you: how long to think."
level: Advanced
time: 31 min
prereqs:
  - /ai/llms/base-model-to-assistant/
  - /ai/transformers/sampling/
next:
  - /ai/frontier/beyond-the-transformer/
papers:
  - guo-2025
  - wang-2022
  - wei-2022
  - yu-2025
---

## The problem

What is 17 × 24? Answer at once, first digit first.

You cannot, and neither can most people. You work it out: 17 × 20 is 340, 17 × 4 is 68, and together they make 408. Only then do you know the first digit is 4.

A language model answering directly is in the first situation. To produce the "4" it gets one pass through its layers, and the number of layers is fixed when the model is built ([The Transformer](/ai/transformers/transformer-architecture/)). A 96-layer model has 96 steps in a row to spend on the next token, whether the question is "what is the capital of France?" or a multiplication that needs two products and an addition with carries. A fact the model has memorised fits in one pass. A calculation whose steps depend on each other may not.

The question for this page: **how does a model with a fixed budget of computation per token solve problems that need more?**

## Building the idea

### Step 1: The only memory a model has is the text

A language model produces one token, appends it to the input, and runs again ([Language Models](/ai/transformers/language-models/)). Its inner results at earlier tokens are not lost. Later tokens can read them through attention ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)). But a result found in layer 20 is of use only from layer 21 on. So however many tokens follow, no chain of steps that build on each other can be longer than the stack is high.

Unless a result is written down. Anything the model *does* write is plain input for every later token, from the first layer on, and the count starts again.

### Step 2: So let it write the working

Have the model produce this before its answer:

```text
17 × 24 = 17 × 20 + 17 × 4
17 × 20 = 340
17 × 4 = 68
340 + 68 = 408
The answer is 408.
```

Look at what each line asks of a single pass. Writing "340" needs one small multiplication. Writing "408" needs one addition of two numbers that are sitting in the input. No token requires more than one easy step, and the hard problem has become a chain of easy ones.

The model did not get deeper. It ran more times, and it used the text as scratch paper to carry results from one run to the next. Text written for this purpose is called a **chain of thought**.

The program on this page shows the effect with nothing hidden. The task is to say whether a string of twelve bits contains an odd number of 1s. It is a pure "work through it" task: flip any one bit and the answer flips, so there is no shortcut. The same small network is trained two ways.

| How the network is used | Accuracy on strings it has never seen |
| --- | --- |
| One pass: twelve bits in, answer out | 48% (a coin flip is 50%) |
| Step by step: reads its one-bit note and the next bit, writes a new note, twelve times | 100% |

In one pass the network scores 99% on the strings it trained on and no better than chance on new ones (41% to 66% with other seeds, 52% on average). It memorised answers and learned no method. Step by step, each pass only has to combine two bits, which it learns perfectly, and the note does the rest.

### Step 3: It has to be real working, written first

In 2022 a group at Google tried this on large models with no retraining. They put a few worked solutions in the prompt, so that the model would imitate the format and write its own working before answering. On a set of school maths word problems, the largest model went from 17.9% correct to 56.9%.

The same paper ran two controls that tell you why it works.

- **Dots in place of steps.** The model was asked to output a row of dots as long as the working would have been, then answer. That gives it the same number of extra passes with nothing useful written down. Result: no better than answering directly.
- **Working after the answer.** The model gave its answer first and its reasoning second. Result: no better than answering directly.

So the gain is not "more time to think", and it is not "explaining helps recall". It is exactly Step 2: **intermediate results, written down before they are needed**.

One more finding matters. The trick helped only large models, and made small ones worse. A chain of easy steps is only useful to a model that gets the easy steps right.

### Step 4: Several attempts, and a vote

A chain can go wrong at any step. If a model's answers vary from run to run ([Sampling](/ai/transformers/sampling/)), you can sample several independent chains and take the most common final answer. This is **self-consistency**. Computing spent at answer time like this, instead of at training time, is called **test-time compute**.

How much does it buy? If one attempt is right with probability `p`, the program computes the chance that a majority of `n` attempts is right:

| Attempts | `p` = 0.60 | `p` = 0.75 | `p` = 0.45 |
| --- | --- | --- | --- |
| 1 | 60% | 75% | 45% |
| 5 | 68% | 90% | 41% |
| 15 | 79% | 98% | 35% |
| 41 | 90% | 100% | 26% |

Read the last column. A model that is right 45% of the time gets *worse* with every vote, if all its wrong attempts give the same wrong answer, as on a yes-or-no question. Then that answer is the most common one. If the wrong answers scatter, the right one can win with much less than half: at 45%, with the wrong ones spread over four answers, a vote of 41 is right 99% of the time. In the paper below, one model went from 17% to 28% on maths problems by voting. What counts is whether the right answer leads the field. **Voting amplifies whatever edge a single attempt has. It cannot create one.**

### Step 5: A checker changes the arithmetic

Voting needs the right answer to be the most common. Now suppose you can *check* an answer: run the code against its tests, substitute the number back into the equation, verify the proof with a proof checker. Then the right answer does not have to be popular. It has to turn up once.

| Attempts | Right at least once, when each attempt is right 10% of the time |
| --- | --- |
| 1 | 10% |
| 5 | 41% |
| 15 | 79% |
| 41 | 99% |

A model that is right one time in ten rarely wins a vote and is nearly perfect behind a checker, given enough attempts. This is the search of [Game Trees](/ai/search/game-trees/) again: something proposes moves, something else judges them. It is why the most dramatic results of reasoning systems are in programming and mathematics, where a machine can judge the answer. Systems from OpenAI and Google also reached gold-medal scores at the 2025 International Mathematical Olympiad, where people judge written proofs. Little is known about how they worked. Google says that its system followed several lines of thought at once and combined them before it answered.

### Step 6: Train the model to do it

Prompting gets a model to write working. It does not make the working good. From late 2024 (OpenAI's o1, then DeepSeek-R1, then every large lab) models have been trained specifically to reason, and the method follows from Step 5.

Nobody can write out how to think for millions of problems. But for a problem with a checkable answer, a program can say whether the thinking worked. So:

1. Collect problems whose answers a program can verify. The signal "this answer checked out" is called a **verifiable reward**.
2. Let the model write a long chain of thought and then an answer.
3. Check the answer. If it is right, adjust the weights to make that whole chain more likely. This is the reinforcement learning of [From Base Model to Assistant](/ai/llms/base-model-to-assistant/) with the checker as the reward.

The DeepSeek-R1 paper did this starting from a model that had been shown no examples of reasoning at all. On a set of competition maths problems its accuracy rose from 15.6% to 77.9% during training. Two things happened that nobody programmed. The chains grew longer by themselves. And the model began to interrupt itself: the word "wait" became common in its working, followed by a re-check of an earlier step. Checking your work was never rewarded directly. It was rewarded because chains that did it ended in right answers more often.

### Step 7: Thinking tokens and the effort dial

A model trained this way is called a **reasoning model**. Its output has two parts: a block of **thinking** tokens, then the answer. The thinking is ordinary generation. It is produced one token at a time, billed as output and takes up room in the context window. A reply that took 30 seconds and 8,000 tokens to produce one line did exactly that much work.

Because thinking is only more generation, you can set how much of it you want. APIs expose this as an effort or thinking level, and choosing it is a real engineering decision.

| The request | Effort worth paying for |
| --- | --- |
| Look up, reformat, extract, classify, chat | Low or none. There are no dependent steps to work through. |
| A multi-step calculation, a bug that needs tracing, a plan with constraints | Medium to high. This is Step 2. |
| A hard problem whose answer can be checked | High, and consider several attempts behind the checker. This is Step 5. |
| A question about a fact the model never learned | None will help. Thinking rearranges what the model knows. It adds nothing new. |

### Step 8: Is the written reasoning the real reasoning?

Not reliably. Experiments have steered a model's answer with a hint planted in the prompt, and found that the written chain often never mentions the hint that decided the outcome. The chain is text the model produced. It is evidence about the computation, and it is not a log of it.

It is still one of the few windows into what a model is doing, and labs monitor it for signs of deception or misbehaviour. That makes a newer development double-edged. Letting a model do some of its working in its internal vectors instead of in text, called **latent reasoning**, saves tokens and closes the window ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/)).

## What people get wrong

- **"A reasoning model is a different kind of network."** It is the same transformer. It was trained to write useful working before its answer, and it is given room to do so.
- **"The thinking happens somewhere else, behind the scenes."** The thinking is generated tokens, the same as the answer. You pay for them and wait for them, even when the vendor shows you only a summary.
- **"More thinking always helps."** It helps when the problem can be worked out from what the model already knows. It does not supply a missing fact, and Step 4 shows that extra attempts can make a weak model worse.
- **"Any extra tokens would do. It just needs time."** The dots experiment in Step 3 tested that directly, and the dots brought nothing. Some newer models do gain a little from empty filler (in one test from 45% to 51% on maths problems), because later layers can read what went on at those positions. Written working gains far more, because the next step can start from it.
- **"The thinking text is what the model actually did."** It usually tracks the computation and sometimes leaves out what mattered most. Treat it as a strong hint.
- **"I should still tell it to think step by step."** That prompt was for models that did not do it unprompted. A reasoning model does, and vendors' guidance is to state the problem and its constraints and leave the method to the model.

## Try it yourself

{% include viz.html type="test-time-compute" %}

Vote mode samples `n` independent attempts at a question, each right with probability `p`, and takes the majority. The curve on the right is the program's `majority_correct` for the current `p`. The dot is the current `n`, and the dashed line is cost, which grows in step with `n`. Effort mode answers one puzzle at three effort levels. Those transcripts are written by hand to show the typical shape of a reasoning model's thinking, and were not produced by a model.

1. Set `p` to 45% and raise `n`. The curve falls. That is the last column of the table in Step 4.
2. At `p` = 60%, find the smallest `n` that takes the vote above 90%. Then look at the cost line at that `n`.
3. In Effort mode, compare low, medium and high. Medium and high reach the same answer. Count what the extra check cost, and decide whether you would pay it.

## Getting the data ready

- **Problems with checkable answers.** Reasoning models are trained with reinforcement learning on tasks where a program can verify the result: a maths answer, code that must pass tests, a puzzle with one solution. Such a signal is called a **verifiable reward**, and collecting problems that have one is the data work of this area.
- **Graded difficulty.** Problems the model always solves, or never solves, teach nothing. Sets are built to sit near the edge of what the model can do and are refreshed as it improves.
- **Tests that cannot be gamed.** If the checker can be satisfied without solving the problem, the model will find that route. The checker is part of the dataset and needs the same review.

## Build it by hand

You will run three experiments in about 60 lines. First, train the same small network to solve a problem in one pass and then step by step with a scratchpad, and compare. Second, compute what a majority vote over several attempts is worth. Third, compute what a checker is worth.

You need [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/) and [Backpropagation](/ai/neural-networks/backpropagation/) for the small network, [Probability](/ai/math/probability/) for the vote, and [NumPy for this track](/ai/math/numpy/), builds 3 to 6.

### Build 1: A small network to experiment on

```python
"""Thinking longer, three ways: write out the steps, vote over attempts, or check each attempt."""
from math import comb

import numpy as np

BITS = 12


def train_mlp(x: np.ndarray, y: np.ndarray, rng: np.random.Generator, hidden: int = 16, steps: int = 4000, lr: float = 0.5):
    """Train a one-hidden-layer network to output 0 or 1. Returns the trained network as a function."""
    w1 = rng.normal(0, 1, (x.shape[1], hidden))
    b1 = np.zeros(hidden)
    w2 = rng.normal(0, 1, hidden)
    b2 = 0.0
    for _ in range(steps):
        h = np.tanh(x @ w1 + b1)
        p = 1 / (1 + np.exp(-(h @ w2 + b2)))
        d_out = (p - y) / len(y)                                     # gradient of cross-entropy at the output
        d_h = np.outer(d_out, w2) * (1 - h ** 2)
        w2 -= lr * h.T @ d_out
        b2 -= lr * d_out.sum()
        w1 -= lr * x.T @ d_h
        b1 -= lr * d_h.sum(axis=0)
    return lambda q: (np.tanh(q @ w1 + b1) @ w2 + b2 > 0).astype(int)
```

This is the two-layer network of the earlier pages, written compactly. `x` holds one example per row and `y` the right answer, 0 or 1. The hidden layer uses `tanh`, the output is squashed to a probability, and the four update lines are backpropagation for those two layers. The function returns the trained network as a function you can call on new inputs.

Both experiments below use this same network with the same 16 hidden units. Only what it is asked to do in one pass changes.

### Build 2: The task, and the one-pass attempt

```python
rng = np.random.default_rng(0)
numbers = rng.permutation(2 ** BITS)[:600]                       # 600 different numbers below 4,096
strings = (numbers[:, None] >> np.arange(BITS)) & 1              # written in binary: twelve bits each
parity = strings.sum(axis=1) % 2                                 # 1 if the string has an odd number of 1s
old, new = slice(0, 400), slice(400, 600)                        # train on 400, test on 200 unseen

one_pass = train_mlp(strings[old], parity[old], rng)             # all twelve bits in, the answer out
seen = np.mean(one_pass(strings[old]) == parity[old])
unseen = np.mean(one_pass(strings[new]) == parity[new])
print(f"one pass:      {seen:.0%} on its training strings, {unseen:.0%} on new strings")
```

The **parity** of a string of bits is 1 if it has an odd number of 1s. There are 4,096 strings of twelve bits. The program picks 600 different ones (600 different numbers below 4,096, each written out in binary by shifting and masking), trains on the first 400 and tests on the last 200, which the network has never seen.

`one_pass` is given all twelve bits and must output the parity at once. This is the model answering "17 × 24" with no working.

### Build 3: The same network, step by step

```python
running = np.cumsum(strings, axis=1) % 2                         # the worked steps: parity so far
before = np.hstack([np.zeros((600, 1), dtype=int), running[:, :-1]])
step_inputs = np.stack([before[old].ravel(), strings[old].ravel()], axis=1)
step = train_mlp(step_inputs, running[old].ravel(), rng)         # (parity so far, next bit) in, new parity out
note = np.zeros(200, dtype=int)                                  # the scratchpad: one bit per string
for i in range(BITS):
    note = step(np.stack([note, strings[new][:, i]], axis=1))    # read the note, write the note
print(f"step by step:  {np.mean(note == parity[new]):.0%} on new strings, using {BITS} passes per answer")
```

`running` is the worked solution for every string: the parity after the first bit, after the first two, and so on. `np.cumsum` adds up the bits along each row, and `% 2` turns the count into odd or even. `before` is the same table shifted right by one, starting from 0: the note as it stood before each bit was read.

`step` is trained on single steps: given the note so far and the next bit, produce the new note. There are only four possible inputs.

Then comes the part that matters. For each new string, `note` starts at 0. The loop feeds the note and the next bit to the network and **stores the output back in `note`**. Twelve passes, each reading what the last one wrote. That is the model appending a token and running again.

### Build 4: What a vote is worth

```python
def majority_correct(p: float, n: int) -> float:
    """Chance that more than half of n independent attempts are right,
    when each attempt is right with probability p (n odd)."""
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))
```

If each attempt is right with probability `p`, the number of right answers among `n` follows the binomial distribution. `comb(n, k) * p**k * (1 - p)**(n - k)` is the chance of exactly `k` right, and the sum runs over every `k` that is more than half.

### Build 5: What a checker is worth

```python
def any_correct(p: float, n: int) -> float:
    """Chance that at least one of n independent attempts is right. Enough, if a checker can spot it."""
    return 1 - (1 - p) ** n
```

The chance that every one of `n` attempts fails is `(1 - p)` multiplied by itself `n` times. One minus that is the chance that at least one succeeds, which is all a checker needs.

```python
print("attempts   p=0.60   p=0.75   p=0.45")
for n in (1, 5, 15, 41):
    print(f"{n:8d}   {majority_correct(0.60, n):.3f}    {majority_correct(0.75, n):.3f}    {majority_correct(0.45, n):.3f}")

print("with a checker, p=0.10:", "  ".join(f"{n} attempts {any_correct(0.10, n):.0%}" for n in (1, 5, 15, 41)))
```

### Check it

Run the complete program (it is under "In code"). It prints:

```text
one pass:      99% on its training strings, 48% on new strings
step by step:  100% on new strings, using 12 passes per answer
attempts   p=0.60   p=0.75   p=0.45
       1   0.600    0.750    0.450
       5   0.683    0.896    0.407
      15   0.787    0.983    0.346
      41   0.903    1.000    0.259
with a checker, p=0.10: 1 attempts 10%  5 attempts 41%  15 attempts 79%  41 attempts 99%
```

- **One pass** is nearly perfect on the strings it saw and at chance on new ones. It memorised.
- **Step by step** is perfect on new strings, at twelve times the passes per answer. That cost is the thinking tokens.
- **The vote** helps at 60% and 75% and hurts at 45%.
- **The checker** takes a 10% model to 99% in 41 attempts.

**Break it on purpose.** Make the model forget its scratchpad. In the loop, replace `note` inside `np.stack` with `np.zeros(200, dtype=int)`, so that each step sees a blank note in place of the one just written. The second line becomes:

```text
step by step:  48% on new strings, using 12 passes per answer
```

Same network, same twelve passes, and it is back to a coin flip. The passes were never the point. The written note was. This is the dots experiment of Step 3 in three lines.

### Take it further

1. A chain is only as strong as its steps. If each step is right with probability 0.99, a 12-step chain is right 89% of the time and a 100-step chain 37%. Add a line that flips the note with probability 0.01 at each step and measure it, for strings of 12 and of 100 bits. (89% and 57%. The second is better than 37% because parity forgives: two slips cancel. In most problems they do not.) Then explain why a model that learns to say "wait" and re-check has an advantage on long problems.
2. Check `majority_correct` by simulation: draw 41 attempts at `p = 0.6` ten thousand times and count majorities. (About 90%. One line does it: `(rng.binomial(41, 0.6, 10000) > 20).mean()`.)
3. Real attempts are not independent. A model that misreads a question tends to misread it every time. Simulate this: on 30% of the questions every attempt makes the same mistake, and on the others each attempt is right with `p = 0.6`. What does a vote of 41 reach now? (63%, against 42% for one attempt. However many attempts you buy, it never passes 70%.)
4. Voting needs answers that can be compared for equality. What would you do for an essay? (One answer: have a model judge or rank the candidates.)
5. Give `one_pass` more hidden units, or all 4,096 strings minus the test set. How far do you have to go before it does well on unseen strings? Compare that with the cost of writing the steps down. (More units alone do nothing: 64 units on 400 strings stay at a coin flip. With all other 3,896 strings *and* 64 units it reaches 76% to 94%, depending on the seed. It needs most of the table and still makes mistakes. The step-by-step network needed four cases.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
answer_with_reasoning(question, effort):
    thinking = generate(question, budget = tokens allowed at this effort)
    return generate(question + thinking)       # the answer, conditioned on the thinking

self_consistency(question, n):                 # needs the right answer to be the most common
    answers = [final answer of answer_with_reasoning(question) for n samples]
    return the most common answer

search_with_checker(question, n):              # needs the right answer to appear once
    for n samples:
        answer = answer_with_reasoning(question)
        if check(answer): return answer

# training a reasoning model
for each problem with a checkable answer:
    chain, answer = model.generate(problem)
    reward = 1 if check(answer) else 0
    reinforce the chain in proportion to reward
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Thinking longer, three ways: write out the steps, vote over attempts, or check each attempt."""
from math import comb

import numpy as np

BITS = 12


def train_mlp(x: np.ndarray, y: np.ndarray, rng: np.random.Generator, hidden: int = 16, steps: int = 4000, lr: float = 0.5):
    """Train a one-hidden-layer network to output 0 or 1. Returns the trained network as a function."""
    w1 = rng.normal(0, 1, (x.shape[1], hidden))
    b1 = np.zeros(hidden)
    w2 = rng.normal(0, 1, hidden)
    b2 = 0.0
    for _ in range(steps):
        h = np.tanh(x @ w1 + b1)
        p = 1 / (1 + np.exp(-(h @ w2 + b2)))
        d_out = (p - y) / len(y)                                     # gradient of cross-entropy at the output
        d_h = np.outer(d_out, w2) * (1 - h ** 2)
        w2 -= lr * h.T @ d_out
        b2 -= lr * d_out.sum()
        w1 -= lr * x.T @ d_h
        b1 -= lr * d_h.sum(axis=0)
    return lambda q: (np.tanh(q @ w1 + b1) @ w2 + b2 > 0).astype(int)


def majority_correct(p: float, n: int) -> float:
    """Chance that more than half of n independent attempts are right,
    when each attempt is right with probability p (n odd)."""
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))


def any_correct(p: float, n: int) -> float:
    """Chance that at least one of n independent attempts is right. Enough, if a checker can spot it."""
    return 1 - (1 - p) ** n


def main() -> None:
    rng = np.random.default_rng(0)
    numbers = rng.permutation(2 ** BITS)[:600]                       # 600 different numbers below 4,096
    strings = (numbers[:, None] >> np.arange(BITS)) & 1              # written in binary: twelve bits each
    parity = strings.sum(axis=1) % 2                                 # 1 if the string has an odd number of 1s
    old, new = slice(0, 400), slice(400, 600)                        # train on 400, test on 200 unseen

    one_pass = train_mlp(strings[old], parity[old], rng)             # all twelve bits in, the answer out
    seen = np.mean(one_pass(strings[old]) == parity[old])
    unseen = np.mean(one_pass(strings[new]) == parity[new])
    print(f"one pass:      {seen:.0%} on its training strings, {unseen:.0%} on new strings")

    running = np.cumsum(strings, axis=1) % 2                         # the worked steps: parity so far
    before = np.hstack([np.zeros((600, 1), dtype=int), running[:, :-1]])
    step_inputs = np.stack([before[old].ravel(), strings[old].ravel()], axis=1)
    step = train_mlp(step_inputs, running[old].ravel(), rng)         # (parity so far, next bit) in, new parity out
    note = np.zeros(200, dtype=int)                                  # the scratchpad: one bit per string
    for i in range(BITS):
        note = step(np.stack([note, strings[new][:, i]], axis=1))    # read the note, write the note
    print(f"step by step:  {np.mean(note == parity[new]):.0%} on new strings, using {BITS} passes per answer")

    print("attempts   p=0.60   p=0.75   p=0.45")
    for n in (1, 5, 15, 41):
        print(f"{n:8d}   {majority_correct(0.60, n):.3f}    {majority_correct(0.75, n):.3f}    {majority_correct(0.45, n):.3f}")

    print("with a checker, p=0.10:", "  ".join(f"{n} attempts {any_correct(0.10, n):.0%}" for n in (1, 5, 15, 41)))


if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
one pass:      99% on its training strings, 48% on new strings
step by step:  100% on new strings, using 12 passes per answer
attempts   p=0.60   p=0.75   p=0.45
       1   0.600    0.750    0.450
       5   0.683    0.896    0.407
      15   0.787    0.983    0.346
      41   0.903    1.000    0.259
with a checker, p=0.10: 1 attempts 10%  5 attempts 41%  15 attempts 79%  41 attempts 99%
```

## Training it in practice

The recipe in Step 6 sounds simple: reward the right answers. Two things stop it from working, and both can be seen in a small program.

```text
1. Share of problems that teach anything, with 8 tries each
   model solves it  0.1% of the time:   1%
   model solves it  1.0% of the time:   8%
   model solves it 10.0% of the time:  57%
   model solves it 50.0% of the time:  99%
   model solves it 90.0% of the time:  57%
   model solves it 99.0% of the time:   8%
2. Eight approaches: the favourite works 60% of the time, a rare one 90%
   variety bonus    0: better way found in  45% of runs, solves 74%
   variety bonus 0.003: better way found in  70% of runs, solves 81%
   variety bonus 0.01: better way found in  90% of runs, solves 87%
   variety bonus 0.03: better way found in 100% of runs, solves 90%
   variety bonus  0.1: better way found in 100% of runs, solves 88%
```

### Most problems teach nothing

The model tries each problem several times, and each attempt is compared with the group's average. If all eight attempts fail, none is better than the average. If all eight succeed, the same. The update is exactly zero, and you paid for eight long chains of thought.

So **difficulty is the main dial**. A problem the model solves one time in a hundred gives a signal in 8% of cases, and one it solves half the time gives a signal nearly always. Practitioners measure the solve rate of every problem first, drop those at 0% and 100%, and keep feeding in harder ones as the model improves. {% include paper.html id="yu-2025" compact=true %} built this into training by discarding groups that all agree. Of the changes it reports, that one was worth the most: from 42 to 50 on a competition benchmark.

If nearly everything is too hard, reinforcement learning cannot begin at all. Use a better starting model, or show it worked solutions first.

### It stops exploring

In the second experiment one approach works 60% of the time and the model already likes it. Another works 90% of the time and is hardly ever tried. With no help, over half the runs settle on the worse one: it is rewarded often, so it grows, so the better one is tried even less. When nothing is left but the favourite, no reward can bring the alternative back. This is **entropy collapse**, entropy being the measure of variety from [Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/).

A small bonus for variety fixes it here, and too large a bonus starts to cost accuracy again. Other levers are more attempts per problem, a higher sampling temperature, and limits on how far one update may push. Plot the entropy during training. If it falls quickly in the first tenth of the run, stop and change something.

### It found a way to be right without solving the problem

A checker is a judge too. Models have learned to print the expected value, to edit the tests, and to list several answers in the hope that one is accepted. Read the *highest-scoring* attempts by hand, regularly. Keep a second, stricter check that is never used as a reward, and look for the two drifting apart. Your checker's mistakes matter as well: if it rejects `1/2` when the key says `0.5`, it teaches the model not to simplify.

### The chains only get longer

Length often rises along with accuracy, and then without it. Cap the length, and treat an attempt that was cut off with care: scoring it as wrong teaches haste, and ignoring it teaches rambling. Track accuracy *per token spent*.

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""Learning from right and wrong attempts: when is there a signal, and why does variety run out?"""
import numpy as np

def softmax(z: np.ndarray) -> np.ndarray:
    e = np.exp(z - z.max())
    return e / e.sum()

def practise(works: np.ndarray, bonus: float, seed: int, rounds: int = 1500, tries: int = 16, rate: float = 2.0) -> np.ndarray:
    """A model chooses among ways to attack a problem; ways that beat the group's average become likelier."""
    rng = np.random.default_rng(seed)
    z = np.array([4.0, 0, 0, 0, 0, 0, 0, 0])                       # pre-training left it with a favourite
    for _ in range(rounds):
        p = softmax(z)
        way = rng.choice(len(z), tries, p=p)
        reward = (rng.random(tries) < works[way]).astype(float)
        advantage = reward - reward.mean()                         # all right or all wrong: exactly zero
        step = np.zeros(len(z))
        np.add.at(step, way, advantage)
        step = step / tries - advantage.mean() * p
        step -= bonus * p * (np.log(p) + np.sum(-p * np.log(p)))   # push back towards variety
        z += rate * step
    return softmax(z)

def main() -> None:
    print("1. Share of problems that teach anything, with 8 tries each")
    for chance in (0.001, 0.01, 0.1, 0.5, 0.9, 0.99):
        mixed = 1 - chance ** 8 - (1 - chance) ** 8
        print(f"   model solves it {chance:5.1%} of the time: {mixed:4.0%}")

    print("2. Eight approaches: the favourite works 60% of the time, a rare one 90%")
    works = np.array([0.6, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.9])
    for bonus in (0, 0.003, 0.01, 0.03, 0.1):
        ends = np.array([practise(works, bonus, seed) for seed in range(20)])
        found = np.mean(ends[:, 7] > 0.5)
        print(f"   variety bonus {bonus:4}: better way found in {found:4.0%} of runs, solves {np.mean(ends @ works):.0%}")

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **Flagship models** have reasoning built in, with a selectable effort level.
- **Coding agents** plan, run tests and revise. The test suite is the checker of Step 5.
- **Mathematics and science:** competition-level problem solving, and proof search in which a formal proof checker accepts or rejects each attempt.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** every major vendor exposes reasoning effort as a setting with several levels. Reasoning traces are typically summarised for the user and not shown in full. Some models released in 2026 are reported to do part of their reasoning in latent form (see [Beyond the Transformer](/ai/frontier/beyond-the-transformer/)).
</div>

## The papers

Three papers, three stages: discovering that writing the steps helps, spending more attempts on it, and training for it.

{% include paper.html id="wei-2022" %}

{% include paper.html id="wang-2022" %}

{% include paper.html id="guo-2025" %}

## Limits

- **Cost and latency grow with effort**, and each extra unit buys less than the one before.
- **Thinking does not supply knowledge.** It helps with problems that can be worked out, and not with facts the model never learned.
- **Errors compound.** Every step of a chain is a chance to go wrong, and a later step usually trusts the earlier ones.
- **The visible reasoning is not a guaranteed account** of how the answer was reached.
- **Overthinking is real.** A model can talk itself out of a right first answer, or spend thousands of tokens on a question that needed ten.

## Check yourself

<details class="check">
<summary>In the program, the one-pass network scores 99% on its training strings and 48% on new ones. What did it learn, and why did the step-by-step network not have that problem?</summary>
<p>It memorised which training strings had which answer and learned no rule, because computing the parity of twelve bits in a single pass was too much for it to find. The step-by-step network only ever had to learn how to combine one note with one bit. There are four cases, it saw all of them, and the scratchpad chains them together for a string of any content.</p>
</details>

<details class="check">
<summary>A model is asked to output forty dots and then answer a maths problem. Another writes forty tokens of working and then answers. Both get the same number of extra passes. Why does only the second improve?</summary>
<p>The working puts intermediate results into the input, so the next pass can start from them in its very first layer. The dots put nothing there, so every pass starts from the same information as the first. Extra passes without written results give no longer chain of dependent steps.</p>
</details>

<details class="check">
<summary>Your model solves a class of coding task 20% of the time, and you have a test suite for each task. Would you use a majority vote over 15 attempts, or something else?</summary>
<p>Not a vote: two programs are hardly ever the same text, so there is nothing to count, and if a common mistake turns up in more than 20% of the attempts it wins. Use the tests as a checker and keep the first attempt that passes. The chance that at least one of 15 attempts passes is 1 − 0.8<sup>15</sup>, about 96%.</p>
</details>

<details class="check">
<summary>Reasoning models are trained by rewarding right final answers. Nobody rewards re-checking. Why do they learn to re-check?</summary>
<p>The reward goes to the whole chain that ended in a right answer. Chains that catch their own mistakes end in right answers more often, so the habit is reinforced along with everything else in those chains.</p>
</details>

<details class="check">
<summary>A user asks a reasoning model for the population of a town it has no data about, at maximum effort. What do you expect?</summary>
<p>A slower and more expensive wrong or hedged answer. Thinking recombines what the model already knows. If the fact is missing, the fix is retrieval or a tool, not effort.</p>
</details>
