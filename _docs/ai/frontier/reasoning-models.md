---
title: "Reasoning Models"
description: "A transformer does a fixed amount of computation per token. Hard problems need more. Reasoning models get it by writing out intermediate steps before answering, and are trained to do that well. Learn the mechanism and the new dial it gives you: how long to think."
level: Advanced
time: 20 min
prereqs:
  - /ai/llms/base-model-to-assistant/
  - /ai/transformers/sampling/
next:
  - /ai/frontier/beyond-the-transformer/
papers:
  - guo-2025
  - wang-2022
  - wei-2022
---

## The problem

Ask "what is 17 × 24?" and a model must emit the first digit of the answer after one pass through its layers. There is no scratch paper: the depth of the network bounds how much it can compute before committing to a token ([The Transformer](/ai/transformers/transformer-architecture/)). People do not answer that way. We work through steps.

## Building the idea

### Step 1: Tokens are the scratch paper

Each generated token is fed back as input ([Language Models](/ai/transformers/language-models/)). So if the model writes "17 × 24 = 17 × 20 + 17 × 4 = 340 + 68 = 408", each step is computed with the earlier steps in view. Writing intermediate text turns a fixed-depth network into one that can compute for as long as it keeps writing.

### Step 2: Chain-of-thought prompting (2022)

Simply showing worked examples in the prompt, or adding "let's think step by step", raised accuracy on maths word problems dramatically for large models. Nothing was retrained. The ability was latent.

### Step 3: More attempts, then vote

Sample several independent chains ([Sampling: Choosing the Next Token](/ai/transformers/sampling/)) and take the most common final answer: **self-consistency**. The program computes the effect. If one attempt is right 60% of the time, the majority of 15 is right 79% of the time, and of 41, 90%. If one attempt is right 45% of the time, voting makes it *worse*. Extra compute amplifies whatever edge the model has; it does not create one.

### Step 4: Train for it

From late 2024 (OpenAI's o1, then DeepSeek-R1 and every major lab), models were trained specifically to reason. The recipe is the reinforcement learning of [From Base Model to Assistant](/ai/llms/base-model-to-assistant/) with a different reward: give the model problems whose answers can be checked automatically (maths, code with tests, puzzles), let it generate long chains of reasoning, and reinforce the chains that end in correct answers. The model learns habits no one wrote down: try an approach, check it, notice a contradiction, backtrack.

### Step 5: Thinking tokens

A reasoning model's output has two parts: a block of **thinking** tokens, then the answer. Thinking tokens are generated and billed like any others, and may be hidden or summarised. A response that took 30 seconds and 8,000 tokens to produce a one-line answer did exactly that.

### Step 6: Effort is a parameter

Because reasoning is just more generation, you can choose how much. APIs expose it as an effort or thinking level. Low effort is fast and cheap; high effort is slower, costlier and better on hard problems, with diminishing returns. Choosing it per task is a real engineering decision: most requests do not need it.

### Step 7: This is search

Trying several lines, evaluating them and keeping the promising ones is the tree search of section 2 ([Game Trees: Minimax and Alpha-Beta](/ai/search/game-trees/)), with a learned policy proposing steps and the model's own judgement, or an external checker, as the evaluation. Systems that reached gold-medal level at the International Mathematical Olympiad in 2025 combine exactly these parts: long reasoning, many attempts, verification.

### Step 8: Is the written reasoning the real reasoning?

Not reliably. Studies find chains that omit the factor that actually decided the answer. Still, visible reasoning is one of the few windows into what a model is doing, and labs monitor it for signs of deception or misbehaviour. That makes a newer development double-edged: letting models do some reasoning in their hidden vectors instead of in text (**latent reasoning**, [Beyond the Transformer](/ai/frontier/beyond-the-transformer/)) is efficient and harder to inspect.

## The papers

{% include paper.html id="wei-2022" %}

**The problem they had.** Large models failed multi-step arithmetic and logic problems that seemed within their knowledge.

**The idea.** Put worked solutions, with their intermediate steps, in the few-shot examples. The model then writes its own steps before answering.

**What to read.** Sections 1 and 2 and figure 1.

**What it changed.** It showed that reasoning ability scales with model size and can be elicited, the starting point for reasoning models.

{% include paper.html id="wang-2022" %}

**The idea.** Sample diverse reasoning paths and take a majority vote over final answers.

**What to read.** Section 2 and figure 1.

{% include paper.html id="guo-2025" %}

**The idea.** The first detailed public account of training a reasoning model: reinforcement learning on verifiable tasks makes long, self-checking reasoning emerge, even with no human reasoning examples (the R1-Zero variant).

**What to read.** Sections 2.2 and 2.3; the example of the model's "aha moment" mid-reasoning.

**What it changed.** With open weights and a published recipe, it made reasoning training reproducible outside the largest labs.

## Try it yourself

{% include viz.html type="test-time-compute" %}

Vote mode samples `n` independent attempts at a question, each right with probability `p`, and takes the majority. The curve on the right is the program's `majority_correct` for the current `p`; the dot is the current `n`, and the dashed line is cost, which grows in step with `n`. Effort mode answers one puzzle at three effort levels. The transcripts are written by hand to show the typical shape of a reasoning model's thinking, not produced by a model.

1. Set `p` to 45% and raise `n`. The curve falls: voting amplifies whatever edge one attempt has, including a negative one.
2. At `p` = 60%, find the smallest `n` that takes the vote above 90%.
3. In Effort mode, compare low, medium and high. Medium and high reach the same answer; count what the extra check cost.

## Getting the data ready

- **Problems with checkable answers.** Reasoning models are trained with reinforcement learning on tasks where a program can verify the result: a maths answer, code that must pass tests, a puzzle with one solution. Such a signal is called a **verifiable reward**, and collecting problems that have one is the data work of this area.
- **Graded difficulty.** Problems the model always solves, or never solves, teach nothing. Sets are built to sit near the edge of what the model can do and are refreshed as it improves.
- **Tests that cannot be gamed.** If the checker can be satisfied without solving the problem, the model will find that route. The checker is part of the dataset and needs the same review.

## Build it by hand

**What you will have at the end.** The arithmetic of "thinking longer" as majority voting, in one function, showing when extra compute buys accuracy and when it makes things worse.

**Before you start.** [Probability](/ai/math/probability/). Uses only Python's standard library.

### Build 1: The chance that the majority is right

One way to spend more compute on a question: sample several independent answers and take the most common. Compute spent while answering, not while training, is called **test-time compute**.

```python
def majority_correct(p: float, n: int) -> float:
    """Chance that more than half of n independent attempts are right,
    when each attempt is right with probability p (n odd)."""
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))
```

If each attempt is right with probability `p`, the number of right answers among `n` follows the binomial distribution. `comb(n, k) * p**k * (1 - p)**(n - k)` is the chance of exactly `k` right; sum that over every `k` that is more than half.

### Build 2: Three models, four budgets

```python
def main() -> None:
    print("attempts   p=0.60   p=0.75   p=0.45")
    for n in (1, 5, 15, 41):
        print(f"{n:8d}   {majority_correct(0.60, n):.3f}    {majority_correct(0.75, n):.3f}    {majority_correct(0.45, n):.3f}")
```

One column per model: a single attempt right 60% of the time, 75% of the time, and 45% of the time. One row per number of attempts.

### Build 3: Count the cost

```python
print("Cost grows linearly with attempts. Accuracy climbs only if a single attempt beats a coin flip.")
```

Forty-one attempts cost forty-one times as much as one. For the 60% model that buys thirty points of accuracy, most of them from the first fifteen attempts; for the 75% model nearly all of the gain has arrived by fifteen. The gain per extra attempt shrinks quickly, which is why real systems choose the budget per question.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
attempts   p=0.60   p=0.75   p=0.45
       1   0.600    0.750    0.450
       5   0.683    0.896    0.407
      15   0.787    0.983    0.346
      41   0.903    1.000    0.259
Cost grows linearly with attempts. Accuracy climbs only if a single attempt beats a coin flip.
```

A model right 60% of the time reaches 90% with 41 votes. One right 75% of the time is nearly perfect by 15. One right 45% of the time gets worse with every extra vote. More thinking amplifies whatever the single attempt tends towards.

**Break it on purpose.** Change `for k in range(n // 2 + 1, n + 1)` to `for k in range(n // 2, n + 1)` and run it again. These lines change:

```text
       1   1.000    1.000    1.000
       5   0.913    0.984    0.744
      15   0.905    0.996    0.548
      41   0.947    1.000    0.369
```

The sum now starts one too low, so it counts cases where the right answer did not have a majority. With a single attempt it reports 100% accuracy for every model, which is plainly impossible. Check formulas at the smallest case, where you know the answer without computing.

### Take it further

- Check the formula by simulation: draw 41 attempts at `p = 0.6` ten thousand times with `random.random()` and count majorities.
- Real attempts are not independent: a model that misreads a question tends to misread it every time. Simulate attempts that share a common mistake 30% of the time and see how much of the gain disappears.
- Voting needs answers that can be compared for equality. What would you do for an essay? (One answer: have a model judge or rank the candidates.)
- A reasoning model spends its extra compute differently, on one long chain of thought with self-correction. Write down what `p` and `n` correspond to in that setting, and where the analogy breaks.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
answer_with_reasoning(question, effort):
    thinking = generate(question, budget = tokens allowed at this effort)
    return generate(question + thinking)       # the answer, conditioned on the thinking

self_consistency(question, n):
    answers = [final answer of answer_with_reasoning(question) for n samples]
    return the most common answer

# training
for each problem with a checkable answer:
    chain, answer = model.generate(problem)
    reward = 1 if check(answer) else 0
    reinforce the chain in proportion to reward
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Thinking longer as a dial: sample several answers and take the majority."""
from math import comb

def majority_correct(p: float, n: int) -> float:
    """Chance that more than half of n independent attempts are right,
    when each attempt is right with probability p (n odd)."""
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))

def main() -> None:
    print("attempts   p=0.60   p=0.75   p=0.45")
    for n in (1, 5, 15, 41):
        print(f"{n:8d}   {majority_correct(0.60, n):.3f}    {majority_correct(0.75, n):.3f}    {majority_correct(0.45, n):.3f}")
    print("Cost grows linearly with attempts. Accuracy climbs only if a single attempt beats a coin flip.")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
attempts   p=0.60   p=0.75   p=0.45
       1   0.600    0.750    0.450
       5   0.683    0.896    0.407
      15   0.787    0.983    0.346
      41   0.903    1.000    0.259
Cost grows linearly with attempts. Accuracy climbs only if a single attempt beats a coin flip.
```

`majority_correct` is the binomial distribution added up: `comb(n, k) * p ** k * (1 - p) ** (n - k)` is the chance that exactly `k` of `n` independent attempts are right, and the sum runs over every `k` that is more than half of `n`. `main` prints it for three values of `p`. At 60% and 75% the chance climbs towards certainty as attempts are added, each one buying less than the last. At 45% it falls. The formula assumes the attempts are independent; real attempts share mistakes, so treat the table as the best case.

## Where it shows up

- **Every flagship model** has reasoning built in with a selectable effort level.
- **Coding agents** plan, test and revise using it.
- **Mathematics and science:** competition-level problem solving, proof search with formal verifiers, and reported progress on open problems.

<!-- callout-dated -->

**As of December 2026.** Vendors expose three to five effort or thinking levels (Gemini 4 Neon documents four, with "high" the default). Reasoning traces are typically summarised, not shown in full. Several models reported to use some latent reasoning shipped in 2026 (see [Beyond the Transformer](/ai/frontier/beyond-the-transformer/)).

<!-- /callout-dated -->

## Limits

- Cost and latency grow with effort; returns diminish.
- More thinking does not supply missing knowledge. It helps with problems that can be worked out, not with facts the model never learned.
- Visible reasoning is not a guaranteed account of the computation.
- Models can reason their way to confident wrong answers, and can overthink easy questions.

## Check yourself

<details class="check">
<summary>Why does writing out steps help a transformer?</summary>
<p>Each written token becomes input to later computation, so the model is no longer limited to what its fixed number of layers can do in one pass.</p>
</details>

<details class="check">
<summary>One attempt is right 45% of the time. Does majority voting help?</summary>
<p>No. It makes the result worse: voting amplifies the more common outcome, which here is a wrong one.</p>
</details>

<details class="check">
<summary>How is a reasoning model's training different from instruction tuning?</summary>
<p>The reward comes from automatically checking final answers on verifiable problems, which reinforces whatever reasoning led there.</p>
</details>

<details class="check">
<summary>When should you choose low effort?</summary>
<p>For simple lookups, formatting and routine requests, where extra thinking adds cost and delay and no accuracy.</p>
</details>
