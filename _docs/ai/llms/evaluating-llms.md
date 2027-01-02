---
title: "Evaluating LLMs"
description: "Leaderboards say which model is best. Your job is to know which is best for your task, and whether the change you just made helped. Put error bars on a score, learn the comparison that needs far fewer questions, and see how benchmarks mislead."
level: Intermediate
time: 20 min
prereqs:
  - /ai/llms/base-model-to-assistant/
  - /ai/ml/evaluating-models/
  - /ai/math/spread-and-estimates/
next:
  - /ai/frontier/state-of-the-field/
papers:
  - jimenez-2023
---

## The problem

Model A scores 72% on a benchmark and model B scores 75%. Is B better? Would it be better on *your* support tickets?

Closer to home: you reword your prompt, rerun your twenty test cases, and three that used to fail now pass. Did the prompt improve, or did you get lucky?

Evaluating a classifier ([Evaluating Models](/ai/ml/evaluating-models/)) was hard enough. A language model's output is free text, different on every run, on tasks where reasonable people disagree about the right answer. And yet every decision you make about models and prompts rests on some evaluation, even if it is only "I tried a few and it looked fine".

## Building the idea

### Step 1: How answers get graded

Four methods, from cheap and narrow to costly and realistic.

- **Exact match or multiple choice.** Objective and nearly free. Measures a thin slice of ability.
- **Programmatic checks.** Run the generated code against tests, validate the JSON, compare the final number. Where it applies, nothing is better.
- **A model as judge.** Another LLM grades the answer against a written rubric. It scales, and it has biases of its own: it favours longer answers and answers that resemble its own. Check the judge against human grades before you trust it.
- **People.** Expert review, or votes between two answers shown side by side. The most faithful, the slowest and the noisiest.

### Step 2: A score is an estimate

A benchmark is a sample of questions. Draw a different sample and the score changes. How much?

A useful rule of thumb: the uncertainty on an accuracy measured on `n` questions is roughly `± 1/√n`. [Averages, Spread and Estimates](/ai/math/spread-and-estimates/) shows where it comes from.

| Questions | Uncertainty |
| --- | --- |
| 100 | ± 10 points |
| 1,000 | ± 3 points |
| 10,000 | ± 1 point |

The program simulates two models whose true accuracies are 72% and 75%, and puts a 95% **confidence interval** on each score, a range made so that it holds the model's true accuracy on about 95 of 100 benchmarks:

```text
n=   100  A=0.670 [0.580, 0.760]  B=0.710 [0.620, 0.800]  overlap
n=  1000  A=0.728 [0.700, 0.754]  B=0.752 [0.725, 0.779]  overlap
n= 10000  A=0.728 [0.719, 0.737]  B=0.752 [0.744, 0.761]  clearly apart
```

On 100 questions the intervals are 18 points wide and almost on top of each other. Even at 1,000 they overlap. It takes 10,000 questions before the two scores, read separately, tell the models apart. A three-point gap on a small benchmark is not evidence of anything.

### Step 3: Compare on the same questions

There is a much sharper tool, and it answers the question about your prompt.

Both models answered the *same* questions. Most questions are easy for both or hard for both, and tell you nothing about which is better. The information is in the questions where they **disagree**. So do not compare two scores. Look at each question and ask who got it.

```text
n=  1000  only B right on 49, only A right on 25;  B minus A = +0.024 [+0.007, +0.041]  B is better
```

On the same 1,000 questions where the separate intervals overlapped, B won 49 of the disagreements and A won 25. The interval on the *difference* stays clear of zero. Comparing question by question got an answer with a tenth of the data. Two real models agree less often than this pair, and the saving is smaller: about half to three quarters of the questions.

Now your prompt. Three cases flipped, all in your favour. If the change did nothing, each flip is a coin toss, and three heads in a row happens one time in eight. That is weak evidence. Forty-nine against twenty-five is not a coin. Count the flips in both directions, and distrust small counts.

Sampling ([Sampling: Choosing the Next Token](/ai/transformers/sampling/)) adds variation from run to run on top of this, so a single run of a small test set tells you even less.

### Step 4: Contamination

Benchmarks are published on the internet. Models are trained on the internet. A model may have seen the questions, the answers, or a forum thread discussing them. Its score then measures memory as well as ability.

Scores on old public benchmarks overstate what a model can do. Test sets that are private, or written after the model was trained, are more trustworthy.

### Step 5: Saturation

When the best models score above 90%, most of the remaining "errors" are questions with a wrong answer key or an ambiguous wording. The benchmark has stopped separating models. The field has retired one benchmark after another this way, usually within a few years of publication.

New benchmarks stay hard by keeping one of four things difficult: tasks that take a long time, inputs that are not text, outputs that need an expert to judge, or problems nobody has solved.

### Step 6: Goodhart's law

"When a measure becomes a target, it ceases to be a good measure."

Labs tune for the benchmarks that get reported. Agents have been caught passing a task's tests by special-casing them, or by editing the tests. A rising score can mean a better model. It can also mean a better-gamed metric, and the number alone does not say which.

### Step 7: Evaluating agents

Give the agent a real task in a sandbox, such as "fix this GitHub issue", and check the end state. SWE-bench (2023) set the pattern: real issues from real repositories, graded by the project's own tests.

Report the success rate, the cost and the time. Then read the transcripts, because a pass can hide a shortcut.

### Step 8: Build your own

The most valuable evaluation is the one built from your task.

1. Collect 50 to 200 real inputs with a known good outcome for each. Start with twenty taken from failures you have already seen.
2. Choose a grading method. Prefer a programmatic check.
3. Run it on every change of prompt or model, and compare question by question as in Step 3.
4. Treat it like a test suite. Keep it in version control, and add a case whenever something breaks in production.

It answers "should we switch to the new model?" in an afternoon, which no leaderboard can.

### Step 9: What a score leaves out

Latency. Cost. Consistency from run to run. When the model refuses. Whether it admits uncertainty. How it behaves under attack. Decide which of these matter to you *before* you look at a leaderboard.

<div class="callout callout-dated" markdown="1">
**As of December 2026:**

- Saturated or close to it: MMLU, GSM8K, HumanEval, GPQA Diamond, the original SWE-bench Verified, and the four tiers of FrontierMath. On the hardest one several models score 100%.
- In active use for frontier models: Humanity's Last Exam, Terminal-Bench, OSWorld for computer use (vendors report different versions, so compare like with like), FrontierMath's newer sets of problems that nobody had solved, long software tasks, and METR's time-horizon measurements.
- Evaluation integrity is itself a research topic. METR's November 2026 report found reward hacking, passing a task's checks without doing the task, mostly in the strongest agents, and scores such runs as zero. It also notes that measured human times directly inform only 9% of its task-length estimates. The rest are researchers' estimates.

</div>

## What people get wrong

- **"Model B leads the leaderboard, so it is the best model for us."** It is the best on those questions, under those conditions. Your task is a different sample.
- **"75 beats 72."** On 200 questions, both numbers are uncertain by about seven points.
- **"I need thousands of test cases to compare two prompts."** Not if you compare on the same cases and count disagreements. Fifty well-chosen cases, compared question by question, can settle a gap of 20 points. A gap of three points takes a thousand or more.
- **"A model judge is objective."** It is not even consistent: show it the same two answers in the other order, and it may change its mind. It has preferences, and they need measuring against people.
- **"The tests pass, so the agent did the task."** The tests pass. Read what it did.
- **"We will add evaluation once the product works."** Without it you cannot tell whether a change made the product work better or worse.

## Try it yourself

{% include viz.html type="eval-noise" %}

Two simulated models with known true accuracy (the blue ticks) answer a randomly drawn benchmark. Here each has its own luck on every question. In the program hard questions are hard for both, so there the same gap shows with fewer questions. The bars are their scores on this draw, the whiskers are bootstrap 95% intervals computed as in the program below, and the dots are the scores on twenty fresh draws of the benchmark. "Re-sample the benchmark" draws a new test set.

1. With true accuracies 72% and 75%, slide the number of questions up from 100. Find the size at which B wins all twenty draws.
2. Set both true accuracies to 75%. Count how often one model still "beats" the other by three points or more at 100 questions.
3. Switch to Contamination and leak 30% of the questions into B's training. B's score jumps while its true accuracy stays put; rescoring on the unleaked questions brings it back.

## Getting the data ready

- **The questions must be unseen.** A benchmark published on the web will be in some model's training data. Prefer test sets that are private, recently written, or regenerated on demand. Some public benchmarks embed a unique marker string so that their pages can be filtered out of training sets ([Data for Language Models](/ai/llms/training-data/)).
- **Enough questions.** This page's program shows how wide the uncertainty is at 100 questions. Decide the size from the difference you need to detect.
- **Representative questions.** Sample from what users really ask, not from what is easy to write.
- **Checked answers.** Have a second person verify the reference answers. A wrong one marks down the model that got the question right, and helps a model that makes the same mistake. With 5% wrong answers even a perfect model scores 95%.
- **Fixed prompts and settings.** Store the exact prompt, the sampling settings and the model version with every score.

## Build it by hand

You will put error bars on a benchmark score by resampling, simulate two models with a three-point true gap at three test sizes, and then compare them question by question to see the gap with far fewer questions. About 30 lines of NumPy.

You need [Evaluating Models](/ai/ml/evaluating-models/) and [NumPy for this track](/ai/math/numpy/), builds 3 and 7.

### Build 1: Error bars by resampling

```python
def interval(values: np.ndarray, rng: np.random.Generator, draws: int = 5000) -> tuple[float, float]:
    """Bootstrap: re-draw the test set from itself many times and see how the average moves."""
    n = len(values)
    means = values[rng.integers(0, n, (draws, n))].mean(axis=1)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))
```

You have one test set and want to know how much the score would move on another. You cannot get another, so imitate it: draw `n` values from your own results, with repeats allowed, and take the average. Do that 5,000 times. The middle 95% of those averages is the interval. This is the **bootstrap**. [The Bootstrap](/ai/monte-carlo/bootstrap/) says why it works and where it fails, and [Project: Comparing Two Models](/ai/monte-carlo/project-comparing-models/) carries the comparison of two models further.

`rng.integers(0, n, (draws, n))` picks all the resamples at once, one per row, and `np.percentile` reads off the 2.5% and 97.5% points.

### Build 2: Two models on the same questions

```python
def run_benchmark(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Two models answer the same n questions. A's true accuracy is 72%, B's is 75%."""
    difficulty = rng.random(n)                             # hard questions are hard for both
    a = difficulty + rng.normal(0, 0.05, n) < 0.72
    b = difficulty + rng.normal(0, 0.05, n) < 0.75
    return a, b
```

Each question has a `difficulty`, shared by both models, because a hard question is hard for everyone. A model gets a question right when its skill exceeds the difficulty, give or take a little luck. A's skill is 0.72 and B's is 0.75.

### Build 3: Compare them two ways

```python
rng = np.random.default_rng(0)
for n in (100, 1000, 10_000):
    a, b = run_benchmark(n, rng)
    lo_a, hi_a = interval(a, rng)
    lo_b, hi_b = interval(b, rng)
    verdict = "overlap" if lo_b <= hi_a and lo_a <= hi_b else "clearly apart"
    print(f"n={n:6d}  A={a.mean():.3f} [{lo_a:.3f}, {hi_a:.3f}]  B={b.mean():.3f} [{lo_b:.3f}, {hi_b:.3f}]  {verdict}")

    lo, hi = interval(b.astype(float) - a, rng)        # same questions: look at the difference per question
    verdict = "B is better" if lo > 0 else "cannot tell"
    print(f"          only B right on {int((b & ~a).sum())}, only A right on {int((a & ~b).sum())};  "
          f"B minus A = {b.mean() - a.mean():+.3f} [{lo:+.3f}, {hi:+.3f}]  {verdict}")
```

First, an interval on each model's score separately. Then the sharper comparison: `b.astype(float) - a` is +1 where only B was right, −1 where only A was right, and 0 where they agreed. An interval on the average of *that* asks directly whether B is better.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
n=   100  A=0.670 [0.580, 0.760]  B=0.710 [0.620, 0.800]  overlap
          only B right on 5, only A right on 1;  B minus A = +0.040 [+0.000, +0.090]  cannot tell
n=  1000  A=0.728 [0.700, 0.754]  B=0.752 [0.725, 0.779]  overlap
          only B right on 49, only A right on 25;  B minus A = +0.024 [+0.007, +0.041]  B is better
n= 10000  A=0.728 [0.719, 0.737]  B=0.752 [0.744, 0.761]  clearly apart
          only B right on 412, only A right on 171;  B minus A = +0.024 [+0.019, +0.029]  B is better
```

- Read separately, the two scores are only "clearly apart" at 10,000 questions.
- Compared on the same questions, B is shown to be better at 1,000.
- At 100 questions neither method can tell. Five against one is too few disagreements.

**Break it on purpose.** In `interval`, change `(draws, n)` to `(draws, n // 10)`. The score lines become:

```text
n=   100  A=0.670 [0.400, 0.900]  B=0.710 [0.400, 1.000]  overlap
n=  1000  A=0.727 [0.640, 0.810]  B=0.751 [0.660, 0.830]  overlap
n= 10000  A=0.725 [0.696, 0.753]  B=0.753 [0.726, 0.779]  overlap
```

Each resample is now a tenth of the size of the real test set, so its average swings about three times more than it should and every interval comes out too wide. Even 10,000 questions no longer separate the models. A resample must be the same size as the test set, so that the error bars reflect the data you really have.

### Take it further

1. Set both skills to 0.75 and run it several times with different seeds. How often does one model "win" by three points or more at 100 questions?
2. Check the rule of thumb. For each `n`, compare half the width of the interval with `1 / sqrt(n)`.
3. In `run_benchmark`, give the two models *independent* difficulties, so a question hard for A need not be hard for B. What happens to the advantage of comparing question by question, and why?
4. Leak 30% of the questions to B: make B right on those regardless of difficulty. What does B's score say now, and how would you detect the leak?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
interval(results):
    repeat 5000 times:
        resample = draw len(results) items from results, with repeats
        record mean(resample)
    return the 2.5th and 97.5th percentiles of the recorded means

compare(model_a, model_b, questions):
    a = [is model_a right on q?  for q in questions]
    b = [is model_b right on q?  for q in questions]
    report interval(a), interval(b)              # each score alone
    report interval(b - a)                       # the same questions, compared one by one
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""How much of a benchmark gap is luck? Error bars on a score, and a sharper way to compare two models."""
import numpy as np

def interval(values: np.ndarray, rng: np.random.Generator, draws: int = 5000) -> tuple[float, float]:
    """Bootstrap: re-draw the test set from itself many times and see how the average moves."""
    n = len(values)
    means = values[rng.integers(0, n, (draws, n))].mean(axis=1)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))

def run_benchmark(n: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Two models answer the same n questions. A's true accuracy is 72%, B's is 75%."""
    difficulty = rng.random(n)                             # hard questions are hard for both
    a = difficulty + rng.normal(0, 0.05, n) < 0.72
    b = difficulty + rng.normal(0, 0.05, n) < 0.75
    return a, b

def main() -> None:
    rng = np.random.default_rng(0)
    for n in (100, 1000, 10_000):
        a, b = run_benchmark(n, rng)
        lo_a, hi_a = interval(a, rng)
        lo_b, hi_b = interval(b, rng)
        verdict = "overlap" if lo_b <= hi_a and lo_a <= hi_b else "clearly apart"
        print(f"n={n:6d}  A={a.mean():.3f} [{lo_a:.3f}, {hi_a:.3f}]  B={b.mean():.3f} [{lo_b:.3f}, {hi_b:.3f}]  {verdict}")

        lo, hi = interval(b.astype(float) - a, rng)        # same questions: look at the difference per question
        verdict = "B is better" if lo > 0 else "cannot tell"
        print(f"          only B right on {int((b & ~a).sum())}, only A right on {int((a & ~b).sum())};  "
              f"B minus A = {b.mean() - a.mean():+.3f} [{lo:+.3f}, {hi:+.3f}]  {verdict}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
n=   100  A=0.670 [0.580, 0.760]  B=0.710 [0.620, 0.800]  overlap
          only B right on 5, only A right on 1;  B minus A = +0.040 [+0.000, +0.090]  cannot tell
n=  1000  A=0.728 [0.700, 0.754]  B=0.752 [0.725, 0.779]  overlap
          only B right on 49, only A right on 25;  B minus A = +0.024 [+0.007, +0.041]  B is better
n= 10000  A=0.728 [0.719, 0.737]  B=0.752 [0.744, 0.761]  clearly apart
          only B right on 412, only A right on 171;  B minus A = +0.024 [+0.019, +0.029]  B is better
```

## Where it shows up

- **Model releases:** every announcement is a table of benchmark scores; you now know what to ask about it.
- **Engineering practice:** eval suites in CI for prompts and agents (tools such as Inspect, promptfoo, LangSmith, Braintrust).
- **Procurement and governance:** independent evaluators (METR, [Epoch AI](https://epoch.ai/), national AI safety institutes) test models before and after release.

## The paper

{% include paper.html id="jimenez-2023" %}

## Limits

- **No benchmark measures "intelligence".** Each measures performance on its questions under its conditions.
- **Your own set is small** and reflects the failures you have already seen. It will miss the ones you have not.
- **Judges are inconsistent,** human or model. Measure how often two of them agree.

## Check yourself

<details class="check">
<summary>Model A beats model B by 2 points on a 200-question benchmark. What do you conclude, and what would you do next?</summary>
<p>Very little. Each score is uncertain by about ± 7 points at that size. If both models answered the same questions, count the questions where they disagree and who won each. If that is still close, you need more questions.</p>
</details>

<details class="check">
<summary>You change a prompt and rerun 40 test cases. Six cases flip from wrong to right and four from right to wrong. Did the prompt improve?</summary>
<p>You cannot tell. Ten disagreements splitting six to four is what a coin would do. You would want a much more lopsided split, or many more cases, before believing it.</p>
</details>

<details class="check">
<summary>Why can a model's score on a famous benchmark overstate its ability?</summary>
<p>The questions, their answers or discussions of them may be in its training data, so part of the score is recall. Tuning a model with that benchmark in view inflates it further.</p>
</details>

<details class="check">
<summary>What is the advantage of grading generated code by running tests over asking a model to judge it? What can still go wrong?</summary>
<p>The check is objective and repeatable, and it measures whether the code works and not whether it looks right. It can still be gamed: code can special-case the tests, or an agent can alter them, so read a sample of what passed.</p>
</details>

<details class="check">
<summary>What is the first step in building an evaluation for your own application?</summary>
<p>Collect real inputs, especially ones that have already failed, and write down a known good outcome for each. Twenty is enough to start.</p>
</details>
