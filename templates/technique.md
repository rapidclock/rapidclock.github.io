---
title: Name of the family
kind: technique
description: What kind of problem this is and what the reader can do afterwards. One to three sentences.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/dynamic-programming/from-zero/
next:
  - /algorithms/dynamic-programming/workshop/
---

## The problem

<!-- One case with small numbers. Try the obvious thing, and show with numbers that it fails. -->

## Building the idea

### Step 1: One decision

### Step 2: What is left afterwards?

### Step 3: The table, by hand

### Step 4: Seen from another side

<!-- The same thing as a map, a story or a picture, for readers who did not like the first one. -->

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Name of the problem |
| --- | --- |
| Question | `best(i)`: one sentence that says exactly what this number means |
| Choices | what can be decided now |
| Rule | the answer from smaller answers |
| Stop | the smallest questions, answered by hand |
| Order | which fields have to be ready first |
| Answer | which field, or the best of which fields |
| Cost | number of questions × work for each |

</div>

## What people get wrong

- **"A belief in quotation marks."** What is true instead, and why.

## Try it yourself

{% include viz.html type="dp-table" problem="stalls" %}

1. Something to do, with the exact label of the button, and what to watch for.

## In code

<!-- Complete programs in three tabs, then the output. -->

## Put it to work

### A relative of the problem

<!-- What changed on the card? Then the programs. -->

## How to recognise it

<!-- Words, numbers, and the look-alikes that are something else. -->

## Check yourself

<details class="check">
<summary>A question that needs the idea and not the memory?</summary>
<p>The answer, with the reason.</p>
</details>

## Practice

1. **Name.** One or two sentences, with an example and its answer.

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> What to look at, not what to write.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
def first_exercise() -> int:
    ...


if __name__ == "__main__":
    print(first_exercise())  # the answer
```

</details>
