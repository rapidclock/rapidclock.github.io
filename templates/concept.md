---
title: Concept Name
description: One or two sentences on what the reader will understand and be able to build after this page, in plain words.
level: Intermediate
time: 20 min
prereqs:
  - /distributed-systems/foundations/partial-failure/
next:
  - /distributed-systems/consensus/raft-leader-election/
papers:
  - lamport-1978
---

<!--
Concept page (Distributed Systems, AI). The H2 sections below are required,
in this order. See docs/authoring.md ("Concept pages") for what goes in each.
Write for an engineer who has not met this idea before: explain every term
in bold where it is first used, and add it to the track's glossary.
Delete these comments as you write.
-->

## The problem

<!-- A concrete situation with real numbers where the obvious approach
breaks. End with the one question this page answers. -->

## Building the idea

### Step 1: The first idea

<!-- One new idea per step, each building on the one before. Introduce each
term in **bold** and say what it means in the same sentence. Carry one small
example through every step, try the obvious approach and show where it
fails, and say for each rule what breaks without it. See "Teaching the idea,
not summarising it" in docs/authoring.md. -->

### Step 2: The next idea

## What people get wrong

<!-- Four to six beliefs a newcomer is likely to hold after a first read.
Quote each in bold, then correct it in a sentence or two. -->

- **"A plausible wrong belief."** What is actually true, and why.

## Try it yourself

{% include viz.html type="your-visual" %}

<!-- One sentence on what the stage shows, then a numbered list of things to
try, naming the exact buttons and fields and saying what to watch for. -->

1. Press **Run** and watch ...
2. ...

## Build it by hand

<!-- What you will build, and how long the program is. Then build the
complete program from "In code" one piece at a time. Every fragment must be
a contiguous run of lines from that program, in order. -->

### Build 1: The data

```python
from dataclasses import dataclass
```

<!-- What each part does and why. -->

### Build 2: The core step

### Build 3: Run it

### Check it

- The output to expect, and what it shows.
- **Break it on purpose:** change one thing and say what happens. Run the
  changed program for real and report its actual output.

### Take it further

1. An extension the reader can now attempt alone. (What must come out.)

<details class="check" markdown="1">
<summary>Hint for exercise 1</summary>

The next question to ask, not the answer.

</details>

<details class="check" markdown="1">
<summary>Solution 1: what it shows</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    print("only what is new")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
the algorithm in plain steps
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


def main() -> None:
    print("the complete program the walkthrough builds")


if __name__ == "__main__":
    main()
```

</div>
</div>

<!-- Optional, for pages that train a model.
## Training it in practice

What goes wrong when you train this for real. One ### heading per symptom, in
the reader's words. Show it with numbers from a program that ran, then say
what practitioners do and what research found. See docs/authoring.md. -->

<!-- Distributed Systems: the same idea with the real thing (threads, a
database, processes). A complete program that shows the fault first and then
the repair, a table with the names of the settings in real software, and a
few situations to decide. See "From the demo to real work" in
docs/authoring.md. -->
## At work: the same with a real database

## Where it shows up

<!-- Real systems and how they use the idea. -->

### The paper

{% include paper.html id="lamport-1978" %}

<!-- The card prints the paper's notes from _data/papers.yml (problem, idea,
impact, read). Add a paragraph only for something specific to this page.
List the id under `papers:` above. -->

## Limits

<!-- What it costs, and when it is the wrong tool. -->

## Check yourself

<details class="check">
<summary>A question that needs the mental model, not recall?</summary>
<p>The answer, with the reason.</p>
</details>
