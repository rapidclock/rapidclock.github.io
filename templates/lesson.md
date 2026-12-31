---
title: "The Idea, in the Reader's Words"
description: "What the lesson builds and what the reader can do afterwards, in two or three sentences."
level: Beginner
time: 90 min
math: true
prereqs:
  - /math/algebra-refresher/expressions/
next:
  - /math/algebra-refresher/inequalities-and-absolute-value/
---

<!--
A lesson of the Mathematics track. See docs/authoring.md ("Mathematics lessons").
Everything is worked by hand. Write maths as $$...$$, also inside a sentence, and
write absolute value as \lvert x \rvert: a bare | starts a table.
Every number on the page gets a line in scripts/math_answers/stage_NN.py.
-->

## The problem

A real situation with real numbers, in which the obvious approach fails. Show
it failing. End with the one question that the lesson answers.

**The question in one bold sentence.**

## Building the idea

### Step 1: One idea

Each step adds one idea, with a picture where a picture helps.

{% include figure.html name="stage-figure-name" caption="What to look at in the picture." %}

### Step 2: The next idea

Name a thing only after the reader has seen it: the term in **bold**, once.

## Where the formula comes from

The general derivation, line by line, each line with its reason. Use the
heading "Why it works" when there is an argument and no formula.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** The two or three lines from which the reader can
get the result back when the formula is forgotten.
</div>

## Worked by hand

Three examples, with less help each time. All use Asked, Plan, Work, Close.

### Example 1: The plain case

**Asked.** What is wanted, and in which unit.

**Plan.** What is unknown, what connects it to what is known, which tool fits.

**Work.** One move per line.

$$
\begin{aligned}
3x + 12 &= 45 \\
x &= 11
\end{aligned}
$$

**Close.** The checks that were run, then the answer as a sentence.

### Example 2: The reader does the middle

**Asked.** ...

**Plan.** ...

Your move: do the next step before you look. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

The step, worked.

</details>

**Close.** ...

### Example 3: Off the usual path

A case in which the method fails, does not apply, or has to be found first
because the problem is not in textbook form.

Here is the plan. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

The work.

**The wrong turn** that most people take here, and the check that exposes it.

**Answer:** in words, with units.

</details>

## What people get wrong

- **The belief, as people hold it.** What is true. *How to notice:* the check
  that would have caught it.

## Your turn

At least eight problems, in new settings, numbered through. Each is followed
by a folded solution with the work, a check and the answer.

### Warm-up

**1.** A problem.

<details class="check" markdown="1">
<summary>Solution</summary>

The work, one move per line.

**Check.** Which check, and what it gave.

**Answer:** in words, with units.

</details>

### In the wild

**2.** A problem from outside the classroom, with numbers that are not round.

<details class="check" markdown="1">
<summary>Solution</summary>

**Answer:** ...

</details>

### Stretch

**3.** Find the mistake in a solution, or a case in which the method does not apply.

<details class="check" markdown="1">
<summary>Solution</summary>

**Answer:** ...

</details>

## In a paper

> The line as it stands in the paper, or "in today's notation" if it is restated.

Source: author, title, year. Then what each symbol means, and one number from
the paper rebuilt with the lesson's tool.

## In code

Optional. Nothing later depends on it.

```python
def solve(a, b):
    return b / a


if __name__ == "__main__":
    print(solve(3, 33))
```

A small task, with its answer folded.
