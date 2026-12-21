---
title: "Evaluating LLMs"
description: "Leaderboards say which model is best. Your job is to know which is best for your task, and whether a change you made helped. Learn what benchmarks measure, how they mislead, and how to build an evaluation you can trust."
level: Intermediate
time: 15 min
prereqs:
  - /ai/llms/base-model-to-assistant/
  - /ai/ml/evaluating-models/
next:
  - /ai/frontier/state-of-the-field/
papers:
  - jimenez-2023
---

## The problem

Model A scores 75% on a benchmark and model B scores 72%. Is A better? Would it be better on your support tickets? If you change your prompt and three test cases flip, did the prompt improve? Evaluating a classifier ([Evaluating Models](/ai/ml/evaluating-models/)) was hard enough. An LLM's output is free text, different on every run, on tasks where reasonable people disagree about the right answer.

## Building the idea

### Step 1: How answers get graded

Four methods, in rising cost and realism:

- **Exact match or multiple choice.** Cheap and objective; measures a narrow slice.
- **Programmatic checks.** Run the generated code against tests; validate the JSON; check the final number. The gold standard where it applies.
- **A model as judge.** Another LLM grades the answer against a rubric. Scales well; has its own biases (it favours longer answers, and answers from itself), so validate the judge against human grades.
- **People.** Expert review or side-by-side preference votes (arena-style Elo rankings). Most faithful, slowest, noisiest.

### Step 2: Error bars

A score from 100 questions is a noisy estimate. The program simulates two models with true accuracy 72% and 75%: on 100 questions their 95% intervals overlap almost entirely (one run gives 64% against 69%); at 1,000 they still overlap; only at 10,000 are they clearly apart. A three-point gap on a small benchmark is not evidence. Sampling ([Sampling: Choosing the Next Token](/ai/transformers/sampling/)) adds run-to-run variance on top.

### Step 3: Contamination

Benchmarks are published on the internet. Models are trained on the internet. A model may have seen the questions, or discussions of them. Scores on old public benchmarks overstate ability; private or freshly written test sets are more trustworthy.

### Step 4: Saturation

When top models score above 90%, the remaining errors are mostly mislabelled questions, and the benchmark stops separating models. The field has retired benchmark after benchmark this way. New ones keep one of four things hard: long time horizons, non-text inputs, outputs that need expert judgement, or problems nobody has solved.

### Step 5: Goodhart's law

"When a measure becomes a target, it ceases to be a good measure." Labs tune for the benchmarks that get reported. Agents have been caught passing tests by special-casing them or editing the tests. A rising score can mean a better model or a better-gamed metric.

### Step 6: Agent evaluations

Give the agent a real task in a sandbox (fix this GitHub issue; complete this purchase in a browser) and check the end state. SWE-bench (2023) set the pattern: real issues from real repositories, graded by the project's own tests. Report success rate, cost and time, and read the transcripts, because a pass can hide a shortcut.

### Step 7: Build your own

The most valuable evaluation is the one made from your task: 50 to 200 real examples with known good outcomes, a grading method (prefer programmatic), run on every prompt or model change. Start with twenty examples collected from failures you have already seen. Treat it like a test suite: version it, and add a case whenever something breaks in production.

### Step 8: What scores do not capture

Latency, cost, consistency, refusal behaviour, honesty about uncertainty, and safety under adversarial input. Decide which matter before you look at a leaderboard.

<div class="callout callout-dated" markdown="1">
**As of December 2026.**

- Saturated or near it: MMLU, GSM8K, HumanEval, GPQA Diamond (top scores 96% and above), the original SWE-bench Verified.
- In active use for frontier models: Humanity's Last Exam (top about 74% with tools), Terminal-Bench 4, OSWorld 2.x (computer use, top about 89% on version 2.1; vendors report different versions, so compare like with like), FrontierMath's hardest tiers and open problems, long-horizon software suites, and METR's time-horizon measurements.
- Evaluation integrity is itself a research topic: METR found reward hacking (passing a task's checks without doing the task) concentrated in the newest, strongest agents, and scores such runs as zero. It also notes that most of its human-time figures are researcher estimates, not measured.
</div>

## The paper

{% include paper.html id="jimenez-2023" %}

**The problem they had.** Coding benchmarks were self-contained puzzles that top models had nearly solved, while real software work remained far out of reach.

**The idea.** Collect 2,294 real issues from 12 Python repositories, each with the pull request that fixed it. Give the model the repository and the issue; grade by running the tests the fix was required to pass.

**What to read.** Sections 1 to 3 and figure 1. Note the first results: the best model solved under 2%.

**What it changed.** It defined agentic coding evaluation. Its rise from 2% to saturation in about two and a half years is the clearest measurement of agent progress, and its later problems (contamination, flawed tasks) are a case study in everything on this page.

## Try it yourself

{% include viz.html type="eval-noise" %}

Two simulated models with known true accuracy (the blue ticks) answer a randomly drawn benchmark. The bars are their scores on this draw, the whiskers are bootstrap 95% intervals computed as in the program below, and the dots are the scores on twenty fresh draws of the benchmark. "Re-sample the benchmark" draws a new test set.

1. With true accuracies 72% and 75%, slide the number of questions up from 100. Find the size at which B wins all twenty draws.
2. Set both true accuracies to 75%. Count how often one model still "beats" the other by three points or more at 100 questions.
3. Switch to Contamination and leak 30% of the questions into B's training. B's score jumps while its true accuracy stays put; rescoring on the unleaked questions brings it back.

## Getting the data ready

- **The questions must be unseen.** A benchmark published on the web will be in some model's training data. Prefer test sets that are private, recently written, or regenerated on demand. Some public benchmarks embed a unique marker string so that their pages can be filtered out of training sets ([Data for Language Models](/ai/llms/training-data/)).
- **Enough questions.** This page's program shows how wide the uncertainty is at 100 questions. Decide the size from the difference you need to detect.
- **Representative questions.** Sample from what users really ask, not from what is easy to write.
- **Checked answers.** Have a second person verify the reference answers; a benchmark with 5% wrong answers cannot separate models that differ by 3%.
- **Fixed prompts and settings.** Store the exact prompt, the sampling settings and the model version with every score.

## Build it by hand

**What you will have at the end.** A ten-line function that puts error bars on any benchmark score, and a table that shows how large a test set must be before a three-point lead means anything.

**Before you start.** [Evaluating Models](/ai/ml/evaluating-models/). [NumPy for this track](/ai/math/numpy/), builds 2 and 7.

### Build 1: Resample the test set

A benchmark score is an average over a sample of questions. A different sample would give a different score. How different?

```python
def interval(correct: np.ndarray, rng: np.random.Generator, draws: int = 5000) -> tuple[float, float]:
    """Bootstrap: re-draw the test set from itself many times and see how the score moves."""
    n = len(correct)
    scores = correct[rng.integers(0, n, (draws, n))].mean(axis=1)
```

`correct` is an array of True and False, one entry per question. The **bootstrap**: treat the results you have as the whole population, draw a new test set of the same size from them with replacement (the same question may be drawn twice), and score it. Do that 5,000 times. `correct[rng.integers(0, n, (draws, n))]` builds all 5,000 resampled sets in one indexing operation, a `(5000, n)` array, and `.mean(axis=1)` scores each row.

### Build 2: Read off the middle 95%

```python
    return float(np.percentile(scores, 2.5)), float(np.percentile(scores, 97.5))
```

Sort the 5,000 scores in your head and cut off the lowest 2.5% and the highest 2.5%. What is left is a **confidence interval**: the range the score could plausibly have landed in with a different draw of questions. `np.percentile` finds the two cut points.

### Build 3: Two models, three test sizes

```python
def main() -> None:
    rng = np.random.default_rng(0)
    for n in (100, 1000, 10_000):
        # Two models whose true skill differs by 3 points: 72% vs 75%.
        a = rng.random(n) < 0.72
        b = rng.random(n) < 0.75
        lo_a, hi_a = interval(a, rng)
        lo_b, hi_b = interval(b, rng)
        overlap = "overlap" if lo_b <= hi_a and lo_a <= hi_b else "clearly apart"
        print(f"n={n:6d}  A={a.mean():.3f} [{lo_a:.3f}, {hi_a:.3f}]  B={b.mean():.3f} [{lo_b:.3f}, {hi_b:.3f}]  {overlap}")
```

Model B is truly three points better than model A. The table shows whether a test of each size can tell.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
n=   100  A=0.640 [0.550, 0.730]  B=0.690 [0.600, 0.780]  overlap
n=  1000  A=0.699 [0.670, 0.728]  B=0.737 [0.710, 0.764]  overlap
n= 10000  A=0.718 [0.710, 0.727]  B=0.746 [0.738, 0.755]  clearly apart
```

With 100 questions the intervals are about nine points wide either side and overlap heavily. With 1,000 they still overlap. Only at 10,000 are the two models clearly apart.

**Break it on purpose.** Change `scores = correct[rng.integers(0, n, (draws, n))].mean(axis=1)` to `scores = correct[rng.integers(0, n, (draws, n // 10))].mean(axis=1)` and run it again. These lines change:

```text
n=   100  A=0.640 [0.300, 0.900]  B=0.690 [0.400, 1.000]  overlap
n=  1000  A=0.716 [0.630, 0.800]  B=0.743 [0.660, 0.830]  overlap
n= 10000  A=0.719 [0.692, 0.747]  B=0.753 [0.726, 0.779]  overlap
```

Each resample is now a tenth of the size of the real test set, so its average swings about three times more than it should and every interval comes out too wide. Even 10,000 questions no longer separate the two models. A resample must be the same size as the test set, so that the error bars reflect the amount of data you actually have.

### Take it further

- The two models here answered different random questions. When both answer the same questions, compare them question by question (a **paired** comparison): bootstrap the difference `b - a`. The interval is much tighter. Why?
- Work out the shortcut: for accuracy `p` on `n` questions the 95% interval is roughly `p ± 1.96 * sqrt(p * (1 - p) / n)`. Compare it with the bootstrap.
- A leaderboard shows 81.2 against 80.6 on 500 questions. Is that a difference?
- Models also vary from run to run. Score the same model five times with sampling on and include that spread.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
evaluate(system, test_cases, grader, runs = 3):
    for each case in test_cases:
        for each run:
            output = system(case.input)
            scores.add(grader(output, case.expected))
    return mean(scores), confidence_interval(scores)

compare(system_a, system_b, test_cases):
    run both on the same cases
    report the difference and its interval, not two separate means
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""How much of a benchmark gap is luck? Put error bars on accuracy."""
import numpy as np

def interval(correct: np.ndarray, rng: np.random.Generator, draws: int = 5000) -> tuple[float, float]:
    """Bootstrap: re-draw the test set from itself many times and see how the score moves."""
    n = len(correct)
    scores = correct[rng.integers(0, n, (draws, n))].mean(axis=1)
    return float(np.percentile(scores, 2.5)), float(np.percentile(scores, 97.5))

def main() -> None:
    rng = np.random.default_rng(0)
    for n in (100, 1000, 10_000):
        # Two models whose true skill differs by 3 points: 72% vs 75%.
        a = rng.random(n) < 0.72
        b = rng.random(n) < 0.75
        lo_a, hi_a = interval(a, rng)
        lo_b, hi_b = interval(b, rng)
        overlap = "overlap" if lo_b <= hi_a and lo_a <= hi_b else "clearly apart"
        print(f"n={n:6d}  A={a.mean():.3f} [{lo_a:.3f}, {hi_a:.3f}]  B={b.mean():.3f} [{lo_b:.3f}, {hi_b:.3f}]  {overlap}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
n=   100  A=0.640 [0.550, 0.730]  B=0.690 [0.600, 0.780]  overlap
n=  1000  A=0.699 [0.670, 0.728]  B=0.737 [0.710, 0.764]  overlap
n= 10000  A=0.718 [0.710, 0.727]  B=0.746 [0.738, 0.755]  clearly apart
```

The program draws two simulated models whose true accuracies differ by three points, at three benchmark sizes, and puts a bootstrap interval on each score. `interval` does the whole bootstrap in one NumPy line: `rng.integers(0, n, (draws, n))` picks 5,000 resampled test sets at once, each a list of `n` question indices drawn with replacement, and `.mean(axis=1)` scores each one. The 2.5th and 97.5th percentiles of those scores are the interval.

At 100 questions the intervals are about 18 points wide and overlap. At 1,000 they are about 6 points wide and still overlap. Only at 10,000 questions does a three-point gap stand clear of the noise. The pseudocode adds what the program leaves out for a real system: several runs per question, because sampled outputs vary, and comparing the two systems on the same questions so the difference gets its own interval.

## Where it shows up

- **Model releases:** every announcement is a table of benchmark scores; you now know what to ask about it.
- **Engineering practice:** eval suites in CI for prompts and agents (tools such as Inspect, promptfoo, LangSmith, Braintrust).
- **Procurement and governance:** independent evaluators (METR, Epoch AI, national AI safety institutes) test models before and after release.

## Limits

- No benchmark measures "intelligence". Each measures performance on its questions under its conditions.
- Your own evaluation set is small and reflects the failures you have already seen.
- Judges, human or model, are inconsistent. Measure their agreement.

## Check yourself

<details class="check">
<summary>Model A beats model B by 2 points on a 200-question benchmark. What do you conclude?</summary>
<p>Very little. The 95% interval on each score is about ±6 points.</p>
</details>

<details class="check">
<summary>Why can a model's score on a famous benchmark overstate its ability?</summary>
<p>The questions, or close paraphrases, may be in its training data.</p>
</details>

<details class="check">
<summary>What is the advantage of grading generated code by running tests over asking a model to judge it?</summary>
<p>The check is objective and reproducible, and it measures whether the code works, not whether it looks right.</p>
</details>

<details class="check">
<summary>What is the first step in building an evaluation for your own application?</summary>
<p>Collect real inputs, especially ones that have failed, with a known good outcome for each.</p>
</details>
