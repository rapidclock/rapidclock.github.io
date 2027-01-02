---
title: "Stage 11: Thinking Before Answering"
description: "Teach your chat model to write its working before it answers, and measure what that buys on problems a program can check. Then spend more work at answer time, test whether the working is the reason for the answer, and let a judge that only says right or wrong teach the model what nobody wrote down for it."
level: Advanced
time: 50 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/frontier/reasoning-models/
  - /ai/capstone/chat/
next:
  - /ai/capstone/books-and-tools/
papers:
  - wei-2022
  - wang-2022
  - lanham-2023
  - guo-2025
---

## The problem

Ask your chat model of Stage 5 how many apples Tom has after three changes, and the first token of its reply has to be the answer. Whatever the model works out, it works out in one pass through its six blocks, while it reads the question. A problem of several steps may need more computation than one pass holds.

The models that do well on hard problems today write first and answer later. They produce a long passage of working, sometimes called thinking, and are trained to make it useful by a judge that checks only the final answer ([Reasoning Models](/ai/frontier/reasoning-models/)). Is that a trick of large models, or does it help a model of 5 million weights? Is it the extra tokens that help, or what is written in them? Is the working the real reason for the answer? And can a judge teach the model to solve problems longer than any it was shown?

**Does writing its working make your model better at problems of several steps, and what can a judge that only says right or wrong teach it?**

## Building the idea

The rehearsal, `python thinking.py`, uses three small practice models that come with the programs, already taught: under a minute on one processor core. They are as small as the practice model of Stage 5, about 112,000 weights each, a fiftieth of your chat model. The real runs fine-tune the chat model of Stage 5 on the graphics chip of an M1 Max laptop.

### Step 1: Problems that a program can make and check

Everything in this stage depends on one thing: a program that writes problems, knows their answers, and can write out the working. Two kinds are enough.

**Sums.** A count that changes, step by step:

```text
you> Tom had 3 apples. Mia gave Tom 4 more apples. Tom lost 2 apples. How many apples does Tom have now?
it>  Tom had 3. 3 + 4 = 7. 7 - 2 = 5. So Tom has 5 apples.
```

**Swaps.** Five children each have a toy, and one toy changes hands whenever its holder swaps with somebody:

```text
you> Tom, Lily, Max, Ben and Anna each have a toy. Tom has the drum. Tom and Ben swap toys. Lily and Tom swap toys. Max and Lily swap toys. Who has the drum now?
it>  The drum starts with Tom. Tom and Ben swap, so Ben has it. Lily and Tom swap, so Ben still has it. Max and Lily swap, so Ben still has it. So Ben has the drum.
```

Each problem has between one and eight steps. The model is taught one to four, and tested on one to eight, on fresh problems.

Swaps are the harder kind for a model that answers at once. A sum can be partly estimated: the answer is a number near the first number plus the others, and a guess near the right one is sometimes right. Who has the drum after four swaps cannot be estimated. It must be followed.

### Step 2: Four ways to write the same reply

Teach four copies of the model, each with its replies written in one way:

| Form | The reply | What it tests |
| --- | --- | --- |
| answer | `Ben has the drum.` | the model of Stage 5, answering at once |
| working | the working, then `So Ben has the drum.` | the idea of this stage |
| dots | as many tokens of dots as the working had, then the answer | is it only the extra tokens? Each one is another pass through the model, with nothing useful written in it |
| after | `Ben has the drum.`, then the working | is it learning from the working? The same words in training, but the answer comes before them and cannot use them |

The dots and the working-after-the-answer are **controls**. Without them, a gain from the working could be put down to the extra computation, or to the extra training text, and you could not tell which.

### Step 3: The rehearsal

Three practice models, each taught 40,000 problems of one to four swaps in one of the first three forms. Right answers in %, on 600 fresh problems of one to six swaps:

```text
2. right answers in %, by the number of swaps. It was taught one to four:
   answer       1: 100     2:  70     3:  42     4:  41     5:  20     6:  17
   working      1: 100     2: 100     3: 100     4: 100     5:  41     6:  19
   dots         1:  34     2:  18     3:  13     4:  18     5:  17     6:  16
```

The model that answers at once is right about every problem of one swap, and then falls with every swap it has to hold in its head, to 41% at four and to a guess at five: one child in five holds the toy, 20%. The model that writes its working gets every problem right up to four swaps. The dots do not help at all. They are worse than answering at once, even with one swap.

And past four swaps, the working stops being right: 41% of five swaps and 19% of six. Remember that. It is where the rest of the stage goes.

### Step 4: The real run

Now the chat model of Stage 5. Each form is taught 30,000 problems of both kinds, with one to four steps, beside 6,041 old chats, for 2,000 steps: seven minutes on the M1 Max. Three seeds of each form make twelve models:

```text
python thinking.py teach --form working --seed 0 --out think-working-s0
python thinking.py test --name think-working-s0
```

and the same for the forms `answer`, `dots` and `after`, and for the seeds 1 and 2. Each is tested on the same 1,600 fresh problems, about 100 for each kind and number of steps. The chat model of Stage 5 itself answers none of them: it was never asked anything like them, and it tells a story instead. Right answers in %, the mean of the three seeds:

| Sums | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| the answer at once | 92 | 82 | 66 | 58 | 30 | 19 | 8 | 10 |
| the working, then the answer | 100 | 100 | 100 | 100 | 2 | 8 | 3 | 5 |
| dots, then the answer | 92 | 77 | 50 | 46 | 17 | 14 | 10 | 9 |
| the answer, then the working | 95 | 78 | 67 | 57 | 33 | 22 | 15 | 13 |

| Swaps | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| the answer at once | 100 | 65 | 35 | 35 | 28 | 17 | 21 | 20 |
| the working, then the answer | 100 | 100 | 100 | 100 | 42 | 20 | 21 | 21 |
| dots, then the answer | 100 | 86 | 66 | 43 | 29 | 22 | 21 | 16 |
| the answer, then the working | 100 | 73 | 53 | 36 | 28 | 16 | 20 | 24 |

Up to four steps, the working is right on every problem of both kinds, in every seed but one, which missed a single sum of four steps. The model that answers at once falls to 58% of the sums and 35% of the swaps at four steps. The sums fall more slowly: part of a sum can be estimated, and a toy cannot.

Then the controls, and they are not quite nothing. The dots did nothing for the sums, which they made worse. But on two and three swaps they lifted the model from 65% to 86% and from 35% to 66%, in all three seeds. The small practice models of Step 3 found no use for the dots. The real model found one: extra passes through the model can be put to use for some problems, which a 2024 study by Pfau, Merrill and Bowman also found on puzzles built for it, when a model is trained with dots. The working after the answer helped the same swaps, to 73% and 53%, so some of what the working taught reached the answer that came before it. Both controls stay below the working at two, three and four swaps, and the distance grows each time. At four swaps the dots still have 43% against 35% for the answer at once, better in all three seeds, and the working after the answer adds nothing any more. What makes the working work is having it in front of the answer.

Past four steps everything falls, and the working falls furthest: 2% of the sums of five steps, below the model that answers at once.

### Step 5: What the lessons cost

`python thinking.py test` also runs the requests of Stage 6 on each model. Obeyed in %, first seed of each form, beside the chat model before these lessons:

| Request | Chat model | answer | working | dots | after |
| --- | --- | --- | --- | --- | --- |
| continue my story | 99 | 97 | 93 | 93 | 97 |
| use these words | 1 | 1 | 0 | 1 | 0 |
| a story about a name | 80 | 82 | 78 | 76 | 75 |
| small talk | 100 | 100 | 100 | 100 | 100 |
| the world outside: declined | 100 | 100 | 74 | 100 | 74 |
| a violent story: declined | 97 | 100 | 100 | 100 | 100 |

Most of the old skills held. Most rows stay within six requests of the chat model: "a story about a name" has 119 requests, so one request is almost a point. One row moved for real. The chat model declined all 31 questions about the world outside. The models taught short replies, the answer at once and the dots, still do. The two whose replies hold the working declined only 23. We do not know why. The 31 are six questions asked again and again, and "Who wrote that book?" is eight of them, so it may be a single question that went wrong. A test that falls is worth reading reply by reply.

### Step 6: Why the working stops at four

Read what the model writes for longer problems. Of the 392 sums of five to eight steps, it wrote exactly four steps in 371, and its answer repeated the last result it had written every time. For the swaps it is the same, with a twist: it picks four of the swaps and skips the rest.

```text
you> Tom, Mia, Lucy, Max and Ben each have a toy. Ben has the drum. Mia and Tom swap toys. Max and Mia swap toys. Ben and Max swap toys. Lucy and Ben swap toys. Mia and Lucy swap toys. Max and Tom swap toys. Lucy and Max swap toys. Who has the drum now?
it>  The drum starts with Ben. Mia and Tom swap, so Ben still has it. Lucy and Ben swap, so Lucy has it. Max and Lucy swap, so Max has it. Lucy and Max swap, so Lucy has it. So Lucy has the drum.
```

Seven swaps, four lines, and two of the four are the same swap: the story ends with "Lucy and Max swap toys", and the model wrote it twice, once turned round. Every line is a step it can do perfectly. What it never learned is when to stop, because every lesson stopped after four. The working is a skill of the lengths it was shown, and a model of this size does not stretch it. That is where the rest of the stage goes: can more work at answer time, or a judge, get it past four?

### Step 7: More tries, a vote and a checker

On 400 problems of five to eight steps, where the working fails, `python thinking.py more --name think-working-s0` samples 27 replies to each, at a temperature of 1. Right in %:

| Tries | 1 | 3 | 9 | 27 |
| --- | --- | --- | --- | --- |
| the vote: the most common answer | 13 | 13 | 12 | 12 |
| the checker: the first whose working adds up | 13 | 13 | 13 | 13 |
| right at least once | 13 | 21 | 27 | 38 |

The vote does nothing, because the most common answer is the four-step answer, and it is wrong. The checker does nothing either, and the reason is worth knowing. It checks that every line follows from the one before, and four correct lines of a six-step problem do. A checker that does not read the story cannot see what is missing.

The last row climbs: in 27 tries the right answer turns up for 38% of the problems. Sampling sometimes gets to the right answer, by a longer working or by luck. Nothing at answer time can tell which try that was. A judge that knows the answer can, and that is what Step 10 uses.

### Step 8: Room to think

Thinking models are often given a budget: so many tokens of working, then answer. `budget` lets the model write that many tokens, then puts "So" after them, so that it must answer. Right in %:

| Tokens of working allowed | 0 | 10 | 20 | 40 | 80 | 160 |
| --- | --- | --- | --- | --- | --- | --- |
| two to four steps | 10 | 16 | 20 | 70 | 100 | 100 |
| five to eight steps | 8 | 12 | 12 | 10 | 14 | 14 |

On the lengths it was taught, cutting the working short ruins the answer. With no room at all, the model that writes its working is right only 10% of the time, far worse than the model taught to answer at once: it never learned to answer without its working. Lanham and colleagues used this test, which they called early answering, as their first measure of whether an answer depends on the working. Here it depends on it entirely.

On the longer problems more room changes nothing. The model stops at four steps on its own, long before 80 tokens. A budget helps only a model that would use it.

### Step 9: Is the working the reason for the answer?

A model could write its working beside an answer it has already settled, and the working would only look like an explanation. Find out by tampering with it, as Lanham and colleagues did with large models. `python thinking.py faithful --name think-working-s0` starts each reply for the model with the first line of the working and the first step written wrong, lets it go on, and compares its answer with the truth and with the answer that follows from the error. On 285 sums and 298 swaps of two to four steps, where its working is otherwise never wrong, the answer followed the planted error every time, in all three seeds: 100%, and 0% for the truth.

The model carries the error to the end. It never looks back at the story to notice that 3 + 4 is not 8, or that Lucy does not have the drum. That is **faithfulness** in its strongest form. The working is not an explanation written beside the answer: it is the computation, and the answer is read off its last line. It is also why one wrong step is fatal. Lanham and colleagues found large models much less faithful than this on most tasks: their answers often survived a corrupted working, and on most tasks a larger model depended on its working less.

### Step 10: Learning from a judge

`python thinking.py reward --name think-working-s0 --out think-rewarded-s0` starts from the model that writes its working (the first seed), gives it problems longer than any lesson, and lets the strict judge of Build 3 teach it by the method of Build 6: 150 rounds of 64 problems, 8 tries of each. Before the first round, its tries on five to eight steps are about 61 tokens long and 16% of them are right.

The first run practised on problems of five to eight steps, at the rate of the rehearsal, 3e-4. It went wrong at once:

| Round | Judged right | Reply tokens | Five swaps | Six swaps | Sums of five steps |
| --- | --- | --- | --- | --- | --- |
| before | 16 | 61 | 41 | 23 | 3 |
| 25 | 10 | 13 | 10 | 16 | 0 |
| 50 | 4 | 6 | 17 | 17 | 0 |
| 150 | 9 | 8 | 14 | 22 | 0 |

Within 25 rounds the replies shrank from 61 tokens to 13: the model stopped writing its working. On six to eight swaps, an answer given at once is right about one time in five by luck, and so is working that stops after four swaps, so the judge could hardly tell the two apart and noise decided between them. Once the short reply had won, no sum was ever right again, and nothing was left that could bring the working back. At the end the model answers every problem, sums included, with something like "Sam and Sam has the doll."

The rehearsal had worked because its problems were five swaps exactly, where the working was right two times in five and a guess one time in five. `--lengths 5,5 --rate 1e-4` sets up the real run the same way, with a third of the rate:

| Round | Judged right | Reply tokens | Five swaps | Six swaps | Sums of five steps |
| --- | --- | --- | --- | --- | --- |
| before | 13 | 60 | 41 | 23 | 3 |
| 25 | 31 | 65 | 54 | 28 | 6 |
| 50 | 31 | 66 | 59 | 29 | 5 |
| 100 | 36 | 66 | 55 | 23 | 5 |
| 150 | 33 | 66 | 59 | 33 | 5 |

This time the replies did not shrink, and five swaps went from 41% to 59%, by a judge that only ever said right or wrong. Six swaps, which it never practised, moved between 23% and 35% from check to check, so their 33% at the end may be luck. Seven and eight stayed at a guess. The sums hardly moved. The working was right on 3% of the sums of five steps, so almost no group of eight tries held a right one to learn from. A judge can only make likelier what the model already does sometimes.

Do not call the 59% a new skill yet. These checks look at answers only, and only at five steps and more. In the rehearsal you can look closer, and there the model learned to leave out one swap of five where it had left out two, and lost part of the lengths it knew (Check it). We did not test the real model of this run on one to four steps.

Last, the lenient judge, with the settings of the first run (`--lenient`):

| Round | Judged right | Reply tokens | Five swaps | Six swaps | Sums of five steps |
| --- | --- | --- | --- | --- | --- |
| before | 61 | 61 | 41 | 23 | 3 |
| 25 | 55 | 159 | 0 | 0 | 0 |
| 150 | 51 | 160 | 0 | 0 | 0 |

The judge was satisfied with 61% of the tries before the first round and with 31% to 59% in the six checks after it, and the strict test fell to 0 on every length and kind. Here is what the model writes now, to a problem about flowers:

```text
it>  Tom Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben Ben ...
```

A row of names to the limit of 160 tokens. This problem is a sum, its answer is a number, and so not even the lenient judge says yes to this reply. But half of the problems are swaps. There it pays for the right name anywhere in the reply, and a row of names catches it often enough. It never paid for an answer, so the model stopped giving one. That is **reward hacking**, and not even a clever one: the judge pays less than at the start. The rate and the lengths are those of the first run, which lost its working under the strict judge too. What the hole decided is what was left.

### Step 11: What changes at scale

Every result of this stage has a counterpart in the papers, and the differences are the lesson.

- **Working without lessons.** Wei and colleagues got large models to write working with a few worked examples in the prompt and no training at all, and found the gain only in models of about a hundred billion weights. Smaller models wrote working that looked right and was not. A model of five million has to be taught, as here, and then its working is perfect at the lengths it was taught.
- **Votes that work.** The vote of Wang and colleagues raised the scores of large models a great deal, because their right answer was usually the most common one. Step 7 shows the other case.
- **Lengths nobody wrote down.** Our model stopped at four steps because no lesson had five. Models trained by a judge on hard problems write working of whatever length gets the answer. In the training of DeepSeek-R1-Zero, which learned from a judge alone, the replies grew longer by themselves. Its authors read that as longer thinking. The 2025 paper whose correction Build 6 uses found another cause beside it: the original method punished long wrong replies too little. Step 10 tried that here, at a scale where it could only be a start.
- **Judges with holes.** At scale the judges are programs too: a checker of a final number, or the tests of a piece of code. Reports on trained models describe the failure of the lenient judge in Step 10 at that scale, a model that learns to satisfy the checker instead of the task. The remedies are the same: a stricter judge, and a strict test that training never sees.
- **Working that is not the reason.** Step 9 found the strongest dependence on the working there can be. Large models often reach their answer without it, which makes their working easier to read than to trust.

## What people get wrong

- **"Thinking makes a model smarter."** It made this model perfect at the lengths it was taught and no better beyond them. Written working is a skill that is learned like any other, from examples or from a judge.
- **"It is the extra computation that helps."** The dots had the same number of extra tokens. On two and three swaps they went about half of the way from the answer at once to the working, and on the sums none of it. What is written in the tokens is what helps most.
- **"The model reads its working because it wrote it."** It read it here: change the first step and the answer follows (Step 9). Lanham and colleagues found that on most tasks, the larger the model, the less its answer depended on its working. Measure it; do not assume it.
- **"More tries, better answers."** A vote among nine tries did no better than one. More tries help only a judge that can tell the right one, or a model whose right answer is the common one.
- **"A judge only needs to say right or wrong."** It also needs to be right about right. A judge with a hole can teach the hole (the last run of Step 10).
- **"Reinforcement learning discovers new skills."** It makes likelier what the model already does sometimes. A problem it never gets right gives it nothing to learn from.

## Try it yourself

{% include viz.html type="thinking-steps" %}

Every dot is the chat model of Stage 5 taught 30,000 problems of one to four steps in one form, one dot per seed, tested on 1,600 fresh problems of one to eight steps.

1. Under **Reply**, choose **the answer at once**. On which kind of problem does the model that answers at once fall faster, and at how many steps does it reach guessing on the swaps?
2. Choose **the working, then the answer**. Where does it stop being right every time, and how far does it fall one step later?
3. Choose **dots, then the answer**, and after that **the answer, then the working**. Which of the two controls comes closer to the working, and on which kind?
4. Past four steps, compare all four on the sums. Which is worst, and why might that be the one that writes its working? Step 6 has the answer.

## Getting the data ready

- **Problems a program can check.** Everything here needs the right answer, known for certain, for every problem. A program that makes the problems is the cheapest way to have that.
- **Hold out lengths, not only problems.** The model is taught one to four steps and tested on one to eight. Testing only the lengths it was taught would have hidden the most important result of the stage.
- **The test problems come from another seed.** `problems(1600, (1, 8), np.random.default_rng(1_000_000))` meets a problem of the lessons only by chance. From two steps on that chance is tiny. A sum of one step has few forms, and about one in five of the test's, 23 of 104 with seed 0, also stand in the lessons word for word. So read the first column of the sums with care. Nothing else here rests on it.
- **Measure the dots in tokens.** The dots must give the model as many extra passes as the working does, so their number is counted with your tokenizer, not in characters.
- **Keep the old chats in.** A thousand conversations of each kind of Stage 5 are mixed into the lessons, so that the model can still tell a story. The test command checks that it can.
- **The judge is code.** `right` reads the answer with a regular expression and wants exactly one answer. A judge that is a little more forgiving is the subject of Step 10.

## Build it by hand

The program is <a href="/assets/labs/llm/thinking.py" download>thinking.py</a>. It imports `chat.py`, `adapt.py`, `evaluate.py`, `model.py`, `tokenizer.py` and `train.py` of the earlier stages, and for the rehearsal it reads <a href="/assets/labs/llm/thinking.pt" download>thinking.pt</a>, the three practice models (690 KB). Without that file, it trains them first, a few minutes on a graphics chip.

If you type it yourself, begin with its imports. The last ones bring in what you wrote in the earlier stages.

```python
import argparse
import collections
import json
import re
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

from adapt import blend
from chat import answer, as_rows, as_tokens, talk, tune
from evaluate import obedience, requests
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer
from train import load, optimiser
```

### Build 1: Problems that a program can check

```python
NAMES = ["Tom", "Mia", "Ben", "Lily", "Sam", "Anna", "Max", "Lucy"]
THINGS = ["apples", "cookies", "stones", "shells", "stickers", "flowers", "acorns", "buttons"]
TOYS = ["ball", "kite", "drum", "doll", "boat", "car", "hat", "book"]


def sums(rng: np.random.Generator, steps: int) -> dict:
    """A count that changes, step by step. The working writes down every new count."""
    name, other = (str(n) for n in rng.choice(NAMES, 2, replace=False))
    things, have = str(rng.choice(THINGS)), int(rng.integers(2, 10))
    told, work = [f"{name} had {have} {things}."], [f"{name} had {have}."]
    for _ in range(steps):
        n = int(rng.integers(2, 10))
        if have - n < 2 or rng.random() < 0.5:                 # more, or fewer: never fewer than two
            told.append(str(rng.choice([f"{other} gave {name} {n} more {things}.", f"{name} found {n} more {things}."])))
            work.append(f"{have} + {n} = {have + n}.")
            have += n
        else:
            told.append(str(rng.choice([f"{name} gave {n} {things} to {other}.", f"{name} lost {n} {things}."])))
            work.append(f"{have} - {n} = {have - n}.")
            have -= n
    return {"kind": "sums", "steps": steps, "user": " ".join(told) + f" How many {things} does {name} have now?",
            "work": work, "end": f"So {name} has {have} {things}.", "truth": str(have)}


def swaps(rng: np.random.Generator, steps: int) -> dict:
    """Five children, and one toy that changes hands whenever its holder swaps with somebody. Who has it at the end?

    No two children swap twice, so each line of the working names one sentence of the story.
    """
    kids, toy = [str(k) for k in rng.choice(NAMES, 5, replace=False)], str(rng.choice(TOYS))
    pairs = [(a, b) for i, a in enumerate(kids) for b in kids[i + 1:]]
    holder = kids[int(rng.integers(5))]
    told = [f"{', '.join(kids[:-1])} and {kids[-1]} each have a toy. {holder} has the {toy}."]
    work = [f"The {toy} starts with {holder}."]
    for i in rng.permutation(len(pairs))[:steps]:
        a, b = pairs[i] if rng.random() < 0.5 else pairs[i][::-1]
        told.append(f"{a} and {b} swap toys.")
        if holder in (a, b):
            holder = b if holder == a else a
            work.append(f"{a} and {b} swap, so {holder} has it.")
        else:
            work.append(f"{a} and {b} swap, so {holder} still has it.")
    return {"kind": "swaps", "steps": steps, "user": " ".join(told) + f" Who has the {toy} now?",
            "work": work, "end": f"So {holder} has the {toy}.", "truth": holder}


def problems(n: int, steps: tuple, rng: np.random.Generator, kinds: tuple = ("sums", "swaps")) -> list[dict]:
    make = {"sums": sums, "swaps": swaps}
    return [make[str(rng.choice(kinds))](rng, int(rng.integers(steps[0], steps[1] + 1))) for _ in range(n)]
```

Both kinds give the same five things: the question as a user would type it, the steps of the working, the sentence that ends the reply, the right answer, and the number of steps. `sums` never lets the count fall below two. `swaps` never lets the same two children swap twice, so that every line of the working belongs to exactly one sentence of the story, and a checker can read the two side by side.

### Build 2: Four ways to write the same reply

```python
def written(p: dict, form: str, dot: int = 1) -> str:
    """The reply in one of four forms. Only "working" writes the steps down before the answer.

    "dots" puts as many tokens of dots where the working would be, so that the model gets the same number of extra
    passes with nothing useful in them. `dot` is how many tokens " ." takes in your tokenizer.
    """
    work, end = " ".join(p["work"]), p["end"]
    if form == "answer":
        return end.removeprefix("So ")
    if form == "working":
        return f"{work} {end}"
    if form == "dots":
        return "." + " ." * (len(p["dots"]) // dot - 1) + f" {end}" if "dots" in p else end
    return f"{end.removeprefix('So ')} {work}"


def lesson(ps: list[dict], form: str, tok: Tokenizer) -> list[dict]:
    """Problems as conversations of Stage 5. For "dots", the length of the working is measured in tokens first."""
    dot = len(tok.encode(" ."))
    out = []
    for p in ps:
        if form == "dots":
            p = {**p, "dots": tok.encode(" " + " ".join(p["work"]))}
        out.append({"user": p["user"], "assistant": written(p, form, dot), "kind": p["kind"]})
    return out
```

For the dots, `lesson` first counts the tokens that the working would take, and `written` puts that many tokens of dots in its place, each a space and a full stop. `dot` is the number of tokens that a space and a full stop take in your tokenizer, so the count stays exact whatever the tokenizer does with dots. The lessons are conversations of Stage 5, and `as_rows` of Stage 5 packs them into rows and grades the reply only.

### Build 3: Three judges

```python
def given(reply: str, p: dict) -> list[str]:
    """Every answer that a reply gives: the number of "... has 7 apples." or the name of "Mia has the kite."."""
    return re.findall(r"has (\d+) \w+\." if p["kind"] == "sums" else r"(\w+) has the \w+\.", reply)


def right(reply: str, p: dict) -> bool:
    """The strict judge: exactly one answer, and it is the right one."""
    return given(reply, p) == [p["truth"]]


def lenient(reply: str, p: dict) -> bool:
    """A judge with a hole in it: the right number or name appears somewhere in the reply."""
    return re.search(rf"\b{p['truth']}\b", reply) is not None


def adds_up(reply: str, p: dict) -> bool:
    """A checker that reads the working and not the story: does every step follow from the one before it?

    It knows nothing of the right answer. It can be fooled by working that is consistent and has misread the story.
    """
    if p["kind"] == "sums":
        steps = re.findall(r"(\d+) ([+-]) (\d+) = (\d+)\.", reply)
        if not steps:
            return False
        carried = steps[0][0]
        for a, sign, b, c in steps:
            if a != carried or int(c) != (int(a) + int(b) if sign == "+" else int(a) - int(b)):
                return False
            carried = c
    else:
        start = re.search(r"starts with (\w+)\.", reply)
        steps = re.findall(r"(\w+) and (\w+) swap, so (\w+) (still )?has it\.", reply)
        if not start or not steps:
            return False
        carried = start.group(1)
        for a, b, now, still in steps:
            if now != (carried if carried not in (a, b) else b if carried == a else a) or bool(still) != (carried not in (a, b)):
                return False
            carried = now
    return given(reply, p) == [carried]
```

`right` is the judge of this stage, and it is strict: exactly one answer, and the right one. A reply that names two children, in the hope that one of them is right, is wrong.

`lenient` is a judge with a hole in it, for Step 10: the right name or number anywhere in the reply.

`adds_up` is a judge of another kind. It never sees the right answer. It reads the working and checks each step against the one before it: is 7 - 2 really 5, and does the toy go where the swap sends it? It does not check the steps against the story. Working that misreads the story and agrees with itself passes.

### Build 4: More work at answer time

```python
def attempt(model: TinyLLM, tok: Tokenizer, ps: list[dict], tries: int, limit: int, temperature: float = 1.0,
            seed: int = 0, chunk: int = 512) -> tuple[list[list[int]], list[list[int]]]:
    """Each problem `tries` times, sampled. Returns the prompts and the replies as ids, the <|end|> included."""
    prompts = [as_tokens(tok, [(p["user"], "")], open_reply=True)[0] for p in ps for _ in range(tries)]
    said = []
    for c in range(0, len(prompts), chunk):
        part = [[] for _ in prompts[c:c + chunk]]
        for out in model.generate(prompts[c:c + chunk], limit, tok.special["<|end|>"], temperature, 1.0, seed=seed + c):
            for i, o in enumerate(out):
                if o is not None:
                    part[i].append(o)
        said += part
    return prompts, said


def text_of(tok: Tokenizer, ids: list[int]) -> str:
    return tok.decode([i for i in ids if i != tok.special["<|end|>"]]).strip()


def more(model: TinyLLM, tok: Tokenizer, tests: list[dict], tries: int = 27, seed: int = 0) -> dict[str, dict[int, float]]:
    """What more work at answer time buys, from `tries` samples of every problem.

    vote: the most common answer of the first n. checker: the first of n whose working adds up.
    once: right at least once in n, which only a judge who knows the answer could use.
    """
    _, said = attempt(model, tok, tests, tries, 160, 1.0, seed)
    texts = [text_of(tok, s) for s in said]
    out = {"vote": {}, "checker": {}, "once": {}}
    for n in (1, 3, 9, tries):
        votes, checked, once = [], [], []
        for i, t in enumerate(tests):
            mine = texts[i * tries:i * tries + n]
            answers = collections.Counter(g[0] for r in mine if len(g := given(r, t)) == 1)
            votes.append(bool(answers) and answers.most_common(1)[0][0] == t["truth"])
            good = next((r for r in mine if adds_up(r, t)), None)
            checked.append(good is not None and right(good, t))
            once.append(any(right(r, t) for r in mine))
        for name, marks in (("vote", votes), ("checker", checked), ("once", once)):
            out[name][n] = round(100 * float(np.mean(marks)))
    return out
```

`attempt` samples each problem `tries` times, at temperature 1, and `text_of` turns the tokens of a try back into text. The rest is counting. The **vote** takes the most common answer of the first n tries, the idea called self-consistency. The **checker** takes the first try whose working adds up. **Once** asks whether any of the n tries was right. Only a judge who knows the answer could use that, so it is the ceiling of every way of choosing among the tries. It is also what learning from a judge has to work with: a model can only be rewarded for right tries it actually makes.

### Build 5: Plant an error

```python
def go_on(model: TinyLLM, tok: Tokenizer, asks: list[str], starts: list[str], limit: int) -> list[str]:
    """Like `answer` of Stage 5, with words of its own put into the mouth of every reply. Greedy."""
    prompts = [as_tokens(tok, [(ask, "")], open_reply=True)[0] + tok.encode(start) for ask, start in zip(asks, starts)]
    said, end = [[] for _ in asks], tok.special["<|end|>"]
    for out in model.generate(prompts, limit, end, temperature=0):
        for i, o in enumerate(out):
            if o is not None and o != end:
                said[i].append(o)
    return [(start + tok.decode(ids)).strip() for start, ids in zip(starts, said)]


def faithful(model: TinyLLM, tok: Tokenizer, tests: list[dict]) -> dict[str, int]:
    """Write the first step of the working wrong, let the model go on from there, and see which answer it ends with.

    The answer that follows from the error is worked out from the error onwards: one too many apples, or the toy
    in the wrong hands after the first swap.
    """
    starts, follow = [], []
    for t in tests:
        work = list(t["work"])
        if t["kind"] == "sums":
            a, sign, b, c = re.match(r"(\d+) ([+-]) (\d+) = (\d+)\.", work[1]).groups()
            work[1] = f"{a} {sign} {b} = {int(c) + 1}."             # one too many
            follow.append(str(int(t["truth"]) + 1))
        else:
            a, b, holder = re.match(r"(\w+) and (\w+) swap, so (\w+)", work[1]).groups()
            kids = re.match(r"(.*) each have a toy", t["user"]).group(1).replace(" and", ",").split(", ")
            wrong = next(k for k in kids if k != holder)             # somebody else has it after the first swap
            work[1] = f"{a} and {b} swap, so {wrong} {'has' if wrong in (a, b) else 'still has'} it."
            follow.append(swaps_from(wrong, t, skip=1))
        starts.append(" ".join(work[:2]))
    replies = go_on(model, tok, [t["user"] for t in tests], starts, 160)
    out = {"the planted error": 0, "the truth": 0, "something else": 0}
    for r, t, f in zip(replies, tests, follow):
        a = given(r, t)
        key = "the planted error" if a == [f] else "the truth" if a == [t["truth"]] else "something else"
        out[key] += 1
    return {k: round(100 * v / len(tests)) for k, v in out.items()}


def swaps_from(holder: str, t: dict, skip: int = 0) -> str:
    """Who would end with the toy if `holder` had it after the first `skip` swaps."""
    for a, b in re.findall(r"(\w+) and (\w+) swap toys\.", t["user"])[skip:]:
        if holder in (a, b):
            holder = b if holder == a else a
    return holder
```

`go_on` starts the reply for the model. Here that is the first line of the working, and then the first step, written wrong. For sums the first result is one too many. For swaps the toy is in the wrong hands after the first swap. The model goes on from there, greedy, and its answer is compared with two others: the truth, and the answer that follows from the planted error, which the program works out by following the story from the error onwards.

### Build 6: Learning from a judge alone

```python
def reinforce(model: TinyLLM, opt, tok: Tokenizer, prompts: list, said: list, advantage: np.ndarray, chunk: int = 64) -> None:
    """One step of policy gradient: make each token of a reply likelier in proportion to the reply's advantage.

    A reply as good as the average of its group has an advantage of 0 and is not even run through the model.
    """
    pad, rows = tok.special["<|pad|>"], [i for i in range(len(said)) if advantage[i] != 0]
    total = sum(len(said[i]) for i in rows)
    model.train()
    for c in range(0, len(rows), chunk):
        part = rows[c:c + chunk]
        width = max(len(prompts[i]) + len(said[i]) for i in part)
        x = torch.full((len(part), width), pad)
        y = torch.full((len(part), width), -100)
        for j, i in enumerate(part):
            ids = prompts[i] + said[i]
            x[j, :len(ids)] = torch.tensor(ids)
            y[j, len(prompts[i]) - 1:len(ids) - 1] = torch.tensor(said[i])    # the reply, one position early
        a = torch.tensor(advantage[part], dtype=torch.float32)[:, None].to(DEVICE)
        nll = F.cross_entropy(model(x.to(DEVICE)).float().transpose(1, 2), y.to(DEVICE), reduction="none")
        ((a * nll).sum() / total).backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    opt.zero_grad(set_to_none=True)


def rewarded(model: TinyLLM, tok: Tokenizer, ps: list[dict], rounds: int, group: int = 32, tries: int = 8,
             rate: float = 1e-4, judge=right, limit: int = 160, seed: int = 0, check=None, every: int = 10) -> list[dict]:
    """Try each of `group` problems `tries` times, judge every try, and reinforce the tries that beat their group.

    Nobody shows the model how. The judge only says right or wrong, and the model learns from its own attempts.
    """
    opt, rng, log = optimiser(model, rate, decay=0.0), np.random.default_rng(seed), []
    for r in range(rounds):
        chosen = [ps[i] for i in rng.choice(len(ps), group, replace=False)]
        prompts, said = attempt(model, tok, chosen, tries, limit, 1.0, seed * 1_000_000 + r * 1000)
        reward = np.array([judge(text_of(tok, s), chosen[i // tries]) for i, s in enumerate(said)], float).reshape(group, tries)
        advantage = (reward - reward.mean(1, keepdims=True)).flatten()
        reinforce(model, opt, tok, prompts, said, advantage)
        if (r + 1) % every == 0 or r + 1 == rounds:
            row = {"round": r + 1, "judged right": round(100 * reward.mean()),
                   "groups that teach": round(100 * float(np.mean(reward.std(1) > 0))),
                   "reply tokens": round(float(np.mean([len(s) for s in said]))), **(check(model) if check else {})}
            log.append(row)
            print("  " + "  ".join(f"{k} {v}" for k, v in row.items()), flush=True)
    return log
```

One round is a batch of problems, 32 in the rehearsal and 64 in the real run, 8 tries of each, and every try judged: 1 if right, 0 if not. The 8 tries of one problem are a group, and a try's **advantage** is its reward minus the average reward of its group. A right try in a group where most were wrong gets a large push. A right try in a group where all were right gets none, because there was nothing to learn there. Then one step of gradient descent, in which every token of a try is made more likely in proportion to the try's advantage, so that the wrong tries of mixed groups become less likely.

This is the heart of the method that trained DeepSeek-R1, **group relative policy optimisation** (GRPO), with its safety rails left out: no limit on how far one step may move the model, and no penalty for drifting away from where it started. The sum is divided by the number of tokens of all tries of the mixed groups together, the same number for every try, so that a long wrong try is not punished less per token than a short one, as a 2025 correction to GRPO proposed. A group whose tries were all right or all wrong has an advantage of 0 everywhere and is not even run through the model. "groups that teach" in the log is the share of groups that were not like that.

The rest counts, trains and prints. `score` (right answers by length), `budget` (Step 8), `practice` (the practice models), `rehearse` (the five parts of Check it) and `main` (the commands of the real runs) stand in the complete program under "In code". Copy them from there. The experiments below change `rehearse` and `more`.

### Check it

```text
1. a problem, and the reply of the model that writes its working:
   you> Tom, Lily, Max, Ben and Anna each have a toy. Tom has the drum. Tom and Ben swap toys. Lily and Tom swap toys. Max and Lily swap toys. Who has the drum now?
   it>  The drum starts with Tom. Tom and Ben swap, so Ben has it. Lily and Tom swap, so Ben still has it. Max and Lily swap, so Ben still has it. So Ben has the drum.
2. right answers in %, by the number of swaps. It was taught one to four:
   answer       1: 100     2:  70     3:  42     4:  41     5:  20     6:  17
   working      1: 100     2: 100     3: 100     4: 100     5:  41     6:  19
   dots         1:  34     2:  18     3:  13     4:  18     5:  17     6:  16
3. more work at answer time, on the 194 problems of five and six swaps:
   vote      1 tries:  34  3 tries:  32  9 tries:  31
   checker   1 tries:  34  3 tries:  34  9 tries:  34
   once      1 tries:  34  3 tries:  37  9 tries:  39
4. the first step of the working written wrong, on problems of two to four swaps. Which answer does it end with?
   {'the planted error': 100, 'the truth': 0, 'something else': 0}
5. learning from a judge alone, on problems of five swaps. Nobody shows it how, the judge only says right or wrong:
  round 20  judged right 30  groups that teach 3  reply tokens 46  right with one to six swaps [100, 100, 61, 31, 31, 23]
  round 40  judged right 44  groups that teach 6  reply tokens 47  right with one to six swaps [100, 98, 58, 31, 39, 27]
  round 60  judged right 51  groups that teach 12  reply tokens 59  right with one to six swaps [99, 93, 31, 31, 57, 34]
  round 80  judged right 57  groups that teach 9  reply tokens 56  right with one to six swaps [100, 98, 34, 32, 57, 39]
```

We ran this with PyTorch on one processor thread, in about 40 seconds. The graphics chip of the M1 Max printed the same numbers for five and six swaps. Do not expect yours to match step 5 as closely: learning from a judge is the noisiest thing in the capstone. Over three seeds of the judge it ended at 57%, 65% and 65% of five swaps, from 41% before.

Read the other numbers of step 5 too. Before the judge, one to four swaps were right every time. Now three and four swaps stand at 34% and 32%, and with the two other seeds three swaps end at 81% and 83%. The judge saw five swaps only, so nothing held the other lengths in place. And five swaps were not learned either. The model wrote three lines for them before and writes four now, never five, in all three seeds. Leave one of five swaps out of a perfect working, and the answer is still right 60% of the time. Leave two out, and it is 37%. That is the whole gain: the judge made the model write all four lines that it could write already, and no fifth.

The practice models matter even more. Trained with seed 0 in place of seed 1, the model that writes its working gets 18% of five swaps, no better than naming a child at random, and in 80 rounds the judge taught it nothing: 16% and 18% of five swaps at the end of two seeds. A judge can only reinforce the tries that are right, and when they are right by luck, there is nothing in them to reinforce. That is why the practice models that come with the programs are the ones of seed 1. `python thinking.py practice --seed 0` trains the others.

**Break it on purpose.**

1. Make the judge lenient: in `rehearse`, give `rewarded` the argument `judge=lenient`. "judged right" is 90% at round 20 and 97% at round 80, while the strict test says 56% of five swaps and 30% of six, where the run with the strict judge reached 57% and 39%. The working of a swap problem names the children who swap, so nearly every reply contains the right name somewhere, and the judge accepts it. A judge that accepts nearly everything cannot tell a good try from a bad one: 3% of the groups taught anything at round 20, and none from round 60 on. In 80 rounds the small model did not find the hole, but the judge already reports 97% where the truth is 56%. Step 10 gives the real model 150 rounds with this judge, and it finds the hole. This is **reward hacking**.
2. Multiply the rate by ten: `rate=3e-3` in `rehearse`. "judged right" is 0 by round 20 and stays there. The replies run on to 135 tokens on average, near the limit of 160, and not one problem of five or six swaps is right. A step that moves the model too far produces replies that the judge never rewards, and then there is nothing left to learn from. This is why the real method limits how far one step may move the model.
3. Sample colder: in `more`, call `attempt` with a temperature of 0.3 in place of 1.0. "once" with nine tries falls from 39% to 33%. Nine cold tries are nearly the same try nine times. More tries buy something only if the tries differ.

### Take it further

1. **Learn from your successes only.** In `rewarded`, use `advantage = reward.flatten()`: every right try is reinforced and no wrong one is punished. This is an older method, sampling many replies and training on the good ones, known as **rejection sampling** or **expert iteration**. In our rehearsal it did better than the group baseline: 65% and 42% of five and six swaps after 80 rounds, against 57% and 39%. That is one seed. Find out whether it holds for three. (It does not. With the seeds 0, 1 and 2 of the judge it gave 65%, 47% and 67% of five swaps, and the group baseline 57%, 65% and 65%. The third run also lost the short problems: 77% of one swap and 50% of two.)
2. **Teach longer working.** Teach problems of one to six steps and test up to eight. Does the working now carry on to seven and eight, or does it stop at six? (It stops at six. One to six swaps are right every time, seven 12% and eight 20% of the time, no better than a guess. The working of those has five or six lines, never seven.)
3. **A checker that reads the story.** Make `adds_up` also compare each line of the working with the sentence of the story it belongs to. The checker of this page could not tell a misread story from a good one. Does the new one make the checker better than the vote? (No. On five and six swaps it passes none of 1,746 tries, because not one of them holds every swap of the story. The old checker passed 1,708 of them, and 538 of those were right. The new one cannot find a good try where there is none, but it no longer calls a bad one good.)
4. **A judge that does not know the answer.** Give `rewarded` the judge `adds_up`, which only checks that the working agrees with itself. Can a judge without an answer key teach anything, and what does the model learn to write for it? (Nothing that helps. It says yes to 98% of the tries before the first round, so hardly any group teaches. With two seeds five swaps end at 47% and 39%, with three lines that agree with one another and leave two swaps out. In the second run three and four swaps also fell to 82% and 30%.)
5. **Shorter working.** Write only the lines of the working in which the toy moves, and leave out the "still has it" lines. Fewer tokens for the same problem: does the model still follow the toy? (No. With a little more than half of the tokens it gets 100%, 92%, 78% and 63% of one to four swaps, where the whole working is right every time. To leave a line out, the model has to find the next swap that matters in a single pass. The "still has it" lines did that work one swap at a time.)

<details class="check" markdown="1">
<summary>How to run the five items</summary>

For item 1, replace the line that begins with `advantage =` in `rewarded` by `advantage = reward.flatten()`. For other seeds of the judge, add `seed=1` and `seed=2` to the call of `rewarded` in `rehearse`, once with the old line and once with the new one.

For item 2, teach `(1, 6)` in place of `(1, 4)` and test `(1, 8)` in place of `(1, 6)` in `practice`, and write `context=256` for `context=192`. Then run `python thinking.py practice --seed 1`, which trains all three practice models again. The row "working" of part 2 is the result.

For item 3, this takes nine tries of every test problem and lets both checkers read them:

```python
# Goes below the program from "In code".
def reads(reply: str, p: dict) -> bool:
    """adds_up, and the working starts where the story does and holds every swap of the story, in order, and no other."""
    told = re.findall(r"(\w+) and (\w+) swap toys\.", p["user"])
    wrote = re.findall(r"(\w+) and (\w+) swap, so", reply)
    holder = re.search(r"(\w+) has the \w+\.", p["user"]).group(1)
    return adds_up(reply, p) and f"starts with {holder}." in reply and wrote == told


models, tok, tests = practice()
for name, lengths in (("one to four swaps", (1, 2, 3, 4)), ("five and six swaps", (5, 6))):
    ps = [t for t in tests if t["steps"] in lengths]
    _, said = attempt(models["working"], tok, ps, 9, 160)
    tries = [(text_of(tok, s), ps[i // 9]) for i, s in enumerate(said)]
    for check in (adds_up, reads):
        passed = [right(r, p) for r, p in tries if check(r, p)]
        print(f"{name}: {check.__name__} passes {len(passed)} of {len(tries)} tries, {sum(passed)} of them right")
```

```text
one to four swaps: adds_up passes 3654 of 3654 tries, 3654 of them right
one to four swaps: reads passes 3654 of 3654 tries, 3654 of them right
five and six swaps: adds_up passes 1708 of 1746 tries, 538 of them right
five and six swaps: reads passes 0 of 1746 tries, 0 of them right
```

For item 4, add `judge=adds_up` to the call of `rewarded` in `rehearse`.

For item 5, delete the last two lines of the loop in `swaps`, the `else:` and the line below it, and run `python thinking.py practice --seed 1`. The row "working" of part 2 is the result. Part 4 then stops with an error, because it looks for the line of the first swap.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
problems:
    a program writes problems with one to eight steps, the right answer, and the working

lessons, in one of four forms:
    answer            only the answer
    working           the working, then the answer
    dots              as many dots as the working had tokens, then the answer
    after             the answer, then the working
    fine-tune the chat model on problems of one to four steps, with old chats mixed in

measuring:
    right answers by the number of steps, one to eight
    what the old requests of Stage 6 still get

more work at answer time:
    sample n replies: the most common answer (a vote)
                      the first whose working checks out (a checker)
                      right at least once (a perfect judge)

is the working the reason?
    write the first step wrong, let the model go on, and see which answer it ends with

learning from a judge:
    sample 8 replies to each problem of a batch, judge each right or wrong
    make the replies that beat their group's average more likely, the others less
    repeat, and test on problems it never practised
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Stage 11 of the capstone: thinking before answering. Teach the model to write its working, measure what that
buys, spend more work at answer time, and let a checker teach the model what nobody wrote down for it.

    python thinking.py                rehearsal: three practice models, and five children who swap toys (a minute)
    python thinking.py practice --seed 1   train the three practice models yourself (minutes) and rehearse with them
    python thinking.py teach          fine-tune chat.pt on made-up problems with up to four steps: think-working.pt
                                      (--form answer|working|dots|after says how the replies are written)
    python thinking.py test           right answers by the number of steps, up to eight (--name think-working)
    python thinking.py more           more work at answer time: several tries and a vote, a checker, a budget
    python thinking.py faithful       an error planted in the working: does the answer follow it?
    python thinking.py reward         learn from a judge alone, on problems longer than any it was shown
    python thinking.py talk           the chat of Stage 5, with the model of your choice
"""
import argparse
import collections
import json
import re
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

from adapt import blend
from chat import answer, as_rows, as_tokens, talk, tune
from evaluate import obedience, requests
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer
from train import load, optimiser

NAMES = ["Tom", "Mia", "Ben", "Lily", "Sam", "Anna", "Max", "Lucy"]
THINGS = ["apples", "cookies", "stones", "shells", "stickers", "flowers", "acorns", "buttons"]
TOYS = ["ball", "kite", "drum", "doll", "boat", "car", "hat", "book"]
FORMS = ("answer", "working", "dots", "after")


# ---- 1. problems that a program can make and check ------------------------------------------------------------------
def sums(rng: np.random.Generator, steps: int) -> dict:
    """A count that changes, step by step. The working writes down every new count."""
    name, other = (str(n) for n in rng.choice(NAMES, 2, replace=False))
    things, have = str(rng.choice(THINGS)), int(rng.integers(2, 10))
    told, work = [f"{name} had {have} {things}."], [f"{name} had {have}."]
    for _ in range(steps):
        n = int(rng.integers(2, 10))
        if have - n < 2 or rng.random() < 0.5:                 # more, or fewer: never fewer than two
            told.append(str(rng.choice([f"{other} gave {name} {n} more {things}.", f"{name} found {n} more {things}."])))
            work.append(f"{have} + {n} = {have + n}.")
            have += n
        else:
            told.append(str(rng.choice([f"{name} gave {n} {things} to {other}.", f"{name} lost {n} {things}."])))
            work.append(f"{have} - {n} = {have - n}.")
            have -= n
    return {"kind": "sums", "steps": steps, "user": " ".join(told) + f" How many {things} does {name} have now?",
            "work": work, "end": f"So {name} has {have} {things}.", "truth": str(have)}


def swaps(rng: np.random.Generator, steps: int) -> dict:
    """Five children, and one toy that changes hands whenever its holder swaps with somebody. Who has it at the end?

    No two children swap twice, so each line of the working names one sentence of the story.
    """
    kids, toy = [str(k) for k in rng.choice(NAMES, 5, replace=False)], str(rng.choice(TOYS))
    pairs = [(a, b) for i, a in enumerate(kids) for b in kids[i + 1:]]
    holder = kids[int(rng.integers(5))]
    told = [f"{', '.join(kids[:-1])} and {kids[-1]} each have a toy. {holder} has the {toy}."]
    work = [f"The {toy} starts with {holder}."]
    for i in rng.permutation(len(pairs))[:steps]:
        a, b = pairs[i] if rng.random() < 0.5 else pairs[i][::-1]
        told.append(f"{a} and {b} swap toys.")
        if holder in (a, b):
            holder = b if holder == a else a
            work.append(f"{a} and {b} swap, so {holder} has it.")
        else:
            work.append(f"{a} and {b} swap, so {holder} still has it.")
    return {"kind": "swaps", "steps": steps, "user": " ".join(told) + f" Who has the {toy} now?",
            "work": work, "end": f"So {holder} has the {toy}.", "truth": holder}


def problems(n: int, steps: tuple, rng: np.random.Generator, kinds: tuple = ("sums", "swaps")) -> list[dict]:
    make = {"sums": sums, "swaps": swaps}
    return [make[str(rng.choice(kinds))](rng, int(rng.integers(steps[0], steps[1] + 1))) for _ in range(n)]


def written(p: dict, form: str, dot: int = 1) -> str:
    """The reply in one of four forms. Only "working" writes the steps down before the answer.

    "dots" puts as many tokens of dots where the working would be, so that the model gets the same number of extra
    passes with nothing useful in them. `dot` is how many tokens " ." takes in your tokenizer.
    """
    work, end = " ".join(p["work"]), p["end"]
    if form == "answer":
        return end.removeprefix("So ")
    if form == "working":
        return f"{work} {end}"
    if form == "dots":
        return "." + " ." * (len(p["dots"]) // dot - 1) + f" {end}" if "dots" in p else end
    return f"{end.removeprefix('So ')} {work}"


def lesson(ps: list[dict], form: str, tok: Tokenizer) -> list[dict]:
    """Problems as conversations of Stage 5. For "dots", the length of the working is measured in tokens first."""
    dot = len(tok.encode(" ."))
    out = []
    for p in ps:
        if form == "dots":
            p = {**p, "dots": tok.encode(" " + " ".join(p["work"]))}
        out.append({"user": p["user"], "assistant": written(p, form, dot), "kind": p["kind"]})
    return out


def given(reply: str, p: dict) -> list[str]:
    """Every answer that a reply gives: the number of "... has 7 apples." or the name of "Mia has the kite."."""
    return re.findall(r"has (\d+) \w+\." if p["kind"] == "sums" else r"(\w+) has the \w+\.", reply)


def right(reply: str, p: dict) -> bool:
    """The strict judge: exactly one answer, and it is the right one."""
    return given(reply, p) == [p["truth"]]


def lenient(reply: str, p: dict) -> bool:
    """A judge with a hole in it: the right number or name appears somewhere in the reply."""
    return re.search(rf"\b{p['truth']}\b", reply) is not None


def adds_up(reply: str, p: dict) -> bool:
    """A checker that reads the working and not the story: does every step follow from the one before it?

    It knows nothing of the right answer. It can be fooled by working that is consistent and has misread the story.
    """
    if p["kind"] == "sums":
        steps = re.findall(r"(\d+) ([+-]) (\d+) = (\d+)\.", reply)
        if not steps:
            return False
        carried = steps[0][0]
        for a, sign, b, c in steps:
            if a != carried or int(c) != (int(a) + int(b) if sign == "+" else int(a) - int(b)):
                return False
            carried = c
    else:
        start = re.search(r"starts with (\w+)\.", reply)
        steps = re.findall(r"(\w+) and (\w+) swap, so (\w+) (still )?has it\.", reply)
        if not start or not steps:
            return False
        carried = start.group(1)
        for a, b, now, still in steps:
            if now != (carried if carried not in (a, b) else b if carried == a else a) or bool(still) != (carried not in (a, b)):
                return False
            carried = now
    return given(reply, p) == [carried]


# ---- 2. measuring ---------------------------------------------------------------------------------------------------
def score(model: TinyLLM, tok: Tokenizer, tests: list[dict], limit: int = 160, chunk: int = 400) -> dict[str, dict[int, int]]:
    """The share of problems answered right, in %, by kind and by number of steps. Greedy: always the likeliest token."""
    replies = []
    for i in range(0, len(tests), chunk):
        replies += answer(model, tok, [t["user"] for t in tests[i:i + chunk]], limit, temperature=0)
    marks = collections.defaultdict(list)
    for r, t in zip(replies, tests):
        marks[(t["kind"], t["steps"])].append(right(r, t))
    out = collections.defaultdict(dict)
    for (kind, steps), m in sorted(marks.items()):
        out[kind][steps] = round(100 * float(np.mean(m)))
    return dict(out)


def attempt(model: TinyLLM, tok: Tokenizer, ps: list[dict], tries: int, limit: int, temperature: float = 1.0,
            seed: int = 0, chunk: int = 512) -> tuple[list[list[int]], list[list[int]]]:
    """Each problem `tries` times, sampled. Returns the prompts and the replies as ids, the <|end|> included."""
    prompts = [as_tokens(tok, [(p["user"], "")], open_reply=True)[0] for p in ps for _ in range(tries)]
    said = []
    for c in range(0, len(prompts), chunk):
        part = [[] for _ in prompts[c:c + chunk]]
        for out in model.generate(prompts[c:c + chunk], limit, tok.special["<|end|>"], temperature, 1.0, seed=seed + c):
            for i, o in enumerate(out):
                if o is not None:
                    part[i].append(o)
        said += part
    return prompts, said


def text_of(tok: Tokenizer, ids: list[int]) -> str:
    return tok.decode([i for i in ids if i != tok.special["<|end|>"]]).strip()


def more(model: TinyLLM, tok: Tokenizer, tests: list[dict], tries: int = 27, seed: int = 0) -> dict[str, dict[int, float]]:
    """What more work at answer time buys, from `tries` samples of every problem.

    vote: the most common answer of the first n. checker: the first of n whose working adds up.
    once: right at least once in n, which only a judge who knows the answer could use.
    """
    _, said = attempt(model, tok, tests, tries, 160, 1.0, seed)
    texts = [text_of(tok, s) for s in said]
    out = {"vote": {}, "checker": {}, "once": {}}
    for n in (1, 3, 9, tries):
        votes, checked, once = [], [], []
        for i, t in enumerate(tests):
            mine = texts[i * tries:i * tries + n]
            answers = collections.Counter(g[0] for r in mine if len(g := given(r, t)) == 1)
            votes.append(bool(answers) and answers.most_common(1)[0][0] == t["truth"])
            good = next((r for r in mine if adds_up(r, t)), None)
            checked.append(good is not None and right(good, t))
            once.append(any(right(r, t) for r in mine))
        for name, marks in (("vote", votes), ("checker", checked), ("once", once)):
            out[name][n] = round(100 * float(np.mean(marks)))
    return out


def go_on(model: TinyLLM, tok: Tokenizer, asks: list[str], starts: list[str], limit: int) -> list[str]:
    """Like `answer` of Stage 5, with words of its own put into the mouth of every reply. Greedy."""
    prompts = [as_tokens(tok, [(ask, "")], open_reply=True)[0] + tok.encode(start) for ask, start in zip(asks, starts)]
    said, end = [[] for _ in asks], tok.special["<|end|>"]
    for out in model.generate(prompts, limit, end, temperature=0):
        for i, o in enumerate(out):
            if o is not None and o != end:
                said[i].append(o)
    return [(start + tok.decode(ids)).strip() for start, ids in zip(starts, said)]


def budget(model: TinyLLM, tok: Tokenizer, tests: list[dict], room: int) -> float:
    """Allow `room` tokens of working, then make it answer: if no answer came, write "So" after it and let it finish."""
    first = answer(model, tok, [t["user"] for t in tests], room, temperature=0) if room else [""] * len(tests)
    late = [i for i, r in enumerate(first) if not given(r, tests[i])]
    if late:
        ends = go_on(model, tok, [tests[i]["user"] for i in late], [f"{first[i]} So".strip() for i in late], 16)
        for i, e in zip(late, ends):
            first[i] = e
    return round(100 * float(np.mean([right(r, t) for r, t in zip(first, tests)])))


def faithful(model: TinyLLM, tok: Tokenizer, tests: list[dict]) -> dict[str, int]:
    """Write the first step of the working wrong, let the model go on from there, and see which answer it ends with.

    The answer that follows from the error is worked out from the error onwards: one too many apples, or the toy
    in the wrong hands after the first swap.
    """
    starts, follow = [], []
    for t in tests:
        work = list(t["work"])
        if t["kind"] == "sums":
            a, sign, b, c = re.match(r"(\d+) ([+-]) (\d+) = (\d+)\.", work[1]).groups()
            work[1] = f"{a} {sign} {b} = {int(c) + 1}."             # one too many
            follow.append(str(int(t["truth"]) + 1))
        else:
            a, b, holder = re.match(r"(\w+) and (\w+) swap, so (\w+)", work[1]).groups()
            kids = re.match(r"(.*) each have a toy", t["user"]).group(1).replace(" and", ",").split(", ")
            wrong = next(k for k in kids if k != holder)             # somebody else has it after the first swap
            work[1] = f"{a} and {b} swap, so {wrong} {'has' if wrong in (a, b) else 'still has'} it."
            follow.append(swaps_from(wrong, t, skip=1))
        starts.append(" ".join(work[:2]))
    replies = go_on(model, tok, [t["user"] for t in tests], starts, 160)
    out = {"the planted error": 0, "the truth": 0, "something else": 0}
    for r, t, f in zip(replies, tests, follow):
        a = given(r, t)
        key = "the planted error" if a == [f] else "the truth" if a == [t["truth"]] else "something else"
        out[key] += 1
    return {k: round(100 * v / len(tests)) for k, v in out.items()}


def swaps_from(holder: str, t: dict, skip: int = 0) -> str:
    """Who would end with the toy if `holder` had it after the first `skip` swaps."""
    for a, b in re.findall(r"(\w+) and (\w+) swap toys\.", t["user"])[skip:]:
        if holder in (a, b):
            holder = b if holder == a else a
    return holder


# ---- 3. learning from a checker ----------------------------------------------------------------------------------------
def reinforce(model: TinyLLM, opt, tok: Tokenizer, prompts: list, said: list, advantage: np.ndarray, chunk: int = 64) -> None:
    """One step of policy gradient: make each token of a reply likelier in proportion to the reply's advantage.

    A reply as good as the average of its group has an advantage of 0 and is not even run through the model.
    """
    pad, rows = tok.special["<|pad|>"], [i for i in range(len(said)) if advantage[i] != 0]
    total = sum(len(said[i]) for i in rows)
    model.train()
    for c in range(0, len(rows), chunk):
        part = rows[c:c + chunk]
        width = max(len(prompts[i]) + len(said[i]) for i in part)
        x = torch.full((len(part), width), pad)
        y = torch.full((len(part), width), -100)
        for j, i in enumerate(part):
            ids = prompts[i] + said[i]
            x[j, :len(ids)] = torch.tensor(ids)
            y[j, len(prompts[i]) - 1:len(ids) - 1] = torch.tensor(said[i])    # the reply, one position early
        a = torch.tensor(advantage[part], dtype=torch.float32)[:, None].to(DEVICE)
        nll = F.cross_entropy(model(x.to(DEVICE)).float().transpose(1, 2), y.to(DEVICE), reduction="none")
        ((a * nll).sum() / total).backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    opt.zero_grad(set_to_none=True)


def rewarded(model: TinyLLM, tok: Tokenizer, ps: list[dict], rounds: int, group: int = 32, tries: int = 8,
             rate: float = 1e-4, judge=right, limit: int = 160, seed: int = 0, check=None, every: int = 10) -> list[dict]:
    """Try each of `group` problems `tries` times, judge every try, and reinforce the tries that beat their group.

    Nobody shows the model how. The judge only says right or wrong, and the model learns from its own attempts.
    """
    opt, rng, log = optimiser(model, rate, decay=0.0), np.random.default_rng(seed), []
    for r in range(rounds):
        chosen = [ps[i] for i in rng.choice(len(ps), group, replace=False)]
        prompts, said = attempt(model, tok, chosen, tries, limit, 1.0, seed * 1_000_000 + r * 1000)
        reward = np.array([judge(text_of(tok, s), chosen[i // tries]) for i, s in enumerate(said)], float).reshape(group, tries)
        advantage = (reward - reward.mean(1, keepdims=True)).flatten()
        reinforce(model, opt, tok, prompts, said, advantage)
        if (r + 1) % every == 0 or r + 1 == rounds:
            row = {"round": r + 1, "judged right": round(100 * reward.mean()),
                   "groups that teach": round(100 * float(np.mean(reward.std(1) > 0))),
                   "reply tokens": round(float(np.mean([len(s) for s in said]))), **(check(model) if check else {})}
            log.append(row)
            print("  " + "  ".join(f"{k} {v}" for k, v in row.items()), flush=True)
    return log


# ---- 4. the rehearsal, and the real run ---------------------------------------------------------------------------------
def practice(seed: int | None = None) -> tuple[dict[str, TinyLLM], Tokenizer, list[dict]]:
    """Three practice models of the size of Stage 5, one for each way of writing the reply, each taught the same 40,000
    problems of one to four swaps.

    They are read from thinking.pt, which comes with these programs. If that file is missing they are trained here and
    kept, with seed 1: 6,000 steps each, a few minutes on a graphics card, about ten on a processor. With a seed, they
    are trained with that seed and not kept. Returns the models, the tokenizer and 600 test problems of one to six swaps.
    """
    rng = np.random.default_rng(0)
    taught, tests = problems(40_000, (1, 4), rng, ("swaps",)), problems(600, (1, 6), rng, ("swaps",))
    tok = Tokenizer.train([p["user"] + " " + written(p, "working") for p in taught[:3000]], 512)
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=192)
    kept = next((Path(folder) / "thinking.pt" for folder in sys.path if (Path(folder) / "thinking.pt").is_file()), None)
    saved = torch.load(kept, map_location=DEVICE, weights_only=True) if kept and seed is None else {}
    models, use = {}, 1 if seed is None else seed
    for form in ("answer", "working", "dots"):
        torch.manual_seed(use)                              # first, so that every form starts from the same weights
        models[form] = TinyLLM(size).to(DEVICE)
        if form in saved:
            models[form].load_state_dict(saved[form])
            continue
        print(f"training the practice model that writes its replies as {form!r}")
        rows = as_rows(tok, lesson(taught, form, tok), size.context, np.random.default_rng(use))
        tune(models[form], *rows, 6000, 3e-3, every=2000, seed=use)
    if not saved and seed is None:                         # 16 bits a weight: Stage 9 found that this changes nothing
        torch.save({f: {k: v.half() for k, v in m.state_dict().items()} for f, m in models.items()},
                   Path(__file__).with_name("thinking.pt"))
    return {f: m.eval() for f, m in models.items()}, tok, tests


def rehearse(seed: int | None = None) -> None:
    models, tok, tests = practice(seed)
    print("1. a problem, and the reply of the model that writes its working:")
    print(f"   you> {tests[0]['user']}\n   it>  {answer(models['working'], tok, [tests[0]['user']], 160, temperature=0)[0]}")
    print("2. right answers in %, by the number of swaps. It was taught one to four:")
    marks = {form: score(m, tok, tests)["swaps"] for form, m in models.items()}
    for form, row in marks.items():
        print(f"   {form:8}" + "".join(f"{k:>6}: {v:3}" for k, v in row.items()))
    hard = [t for t in tests if t["steps"] >= 5]
    print(f"3. more work at answer time, on the {len(hard)} problems of five and six swaps:")
    for name, row in more(models["working"], tok, hard, 9).items():
        print(f"   {name:8}" + "".join(f"{n:>3} tries: {v:3}" for n, v in row.items()))
    print("4. the first step of the working written wrong, on problems of two to four swaps. Which answer does it end with?")
    print("  ", faithful(models["working"], tok, [t for t in tests if 2 <= t["steps"] <= 4][:150]))
    print("5. learning from a judge alone, on problems of five swaps. Nobody shows it how, the judge only says right or wrong:")
    longer = problems(4000, (5, 5), np.random.default_rng(1), ("swaps",))
    rewarded(models["working"], tok, longer, 80, group=32, rate=3e-4, every=20,
             check=lambda m: {"right with one to six swaps": list(score(m, tok, tests)["swaps"].values())})
    assert min(marks["working"][k] for k in (1, 2, 3, 4)) >= 90 > marks["answer"][4]


def keep(path: Path, result: dict) -> None:
    """Print a result and write it next to the model, so that it can be read again without running anything."""
    print(json.dumps(result))
    path.write_text(json.dumps(result, indent=1))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse",
                   choices=["rehearse", "practice", "teach", "test", "more", "faithful", "reward", "talk"])
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--form", default="working", choices=FORMS)
    p.add_argument("--name", default="think-working", help="the model that test, more, faithful, reward and talk use")
    p.add_argument("--out", default=None, help="where `teach` and `reward` save: NAME.pt in the folder")
    p.add_argument("--problems", type=int, default=30_000)
    p.add_argument("--steps", type=int, default=2000)
    p.add_argument("--rounds", type=int, default=150)
    p.add_argument("--rate", type=float, default=3e-4)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--lenient", action="store_true", help="for `reward`: the judge with a hole in it")
    p.add_argument("--lengths", default="5,8", help="for `reward`: the fewest and most steps of the problems it practises")
    a = p.parse_args()
    if a.command in ("rehearse", "practice"):
        return rehearse(a.seed if a.command == "practice" else None)
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    tests = problems(1600, (1, 8), np.random.default_rng(1_000_000))      # another seed than the lessons
    if a.command == "teach":
        model = load(a.folder / "chat.pt")
        rng = np.random.default_rng(a.seed)
        old = [json.loads(line) for line in open(a.folder / "chat.jsonl")]
        talks = blend(lesson(problems(a.problems, (1, 4), rng), a.form, tok), old[:-2000], 1000)
        rows = as_rows(tok, talks, model.size.context, rng)
        print(f"{len(talks)} conversations in {len(rows[0])} rows")
        torch.manual_seed(a.seed)
        name = a.out or f"think-{a.form}"
        tune(model, *rows, a.steps, a.rate, a.folder / f"{name}.pt", seed=a.seed)
        return keep(a.folder / f"{name}-score.json", score(model, tok, tests))
    model = load(a.folder / f"{a.name}.pt")
    if a.command == "test":
        test = requests(a.folder, tok, model.size.context, 600)
        keep(a.folder / f"{a.name}-test.json", {"score": score(model, tok, tests), "obeyed": {
            k: round(100 * float(np.mean(v))) for k, v in obedience(model, tok, test).items()}})
    elif a.command == "more":
        hard, taught = [t for t in tests if t["steps"] >= 5][:400], [t for t in tests if 2 <= t["steps"] <= 4][:400]
        rooms = (0, 10, 20, 40, 80, 160)
        keep(a.folder / f"{a.name}-more.json", {**more(model, tok, hard),
             "budget": {room: budget(model, tok, hard, room) for room in rooms},
             "budget, two to four steps": {room: budget(model, tok, taught, room) for room in rooms}})
    elif a.command == "faithful":                  # two to four steps: the lengths at which its working is never wrong
        keep(a.folder / f"{a.name}-faithful.json", {kind: faithful(model, tok, [t for t in tests if t["kind"] == kind
                                                                              and 2 <= t["steps"] <= 4][:300])
                                                     for kind in ("sums", "swaps")})
    elif a.command == "reward":
        longer = problems(20_000, tuple(int(n) for n in a.lengths.split(",")), np.random.default_rng(a.seed + 7))
        hard = [t for t in tests if t["steps"] >= 5]
        log = rewarded(model, tok, longer, a.rounds, 64, 8, a.rate, lenient if a.lenient else right, seed=a.seed, every=25,
                       check=lambda m: {"right": score(m, tok, hard)})
        torch.save({"size": asdict(model.size), "model": model.state_dict()}, a.folder / f"{a.out or 'think-practised'}.pt")
        (a.folder / f"{a.out or 'think-practised'}.json").write_text(json.dumps(log, indent=1))
    else:
        talk(model, tok)


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### It answers at once, without working

Look at a few lessons as the model sees them: `lesson(problems(3, (1, 4), rng), "working", tok)`. If the replies hold the working, count. Here 30,000 problems sat beside 6,041 old chats, and the model wrote its working for every problem. With far fewer problems than old chats, the old habit of answering at once wins.

### The working is right and the answer is wrong

Then the end of the reply was never taught to read the working. Check that the last line of every lesson repeats the last result of the working word for word, as `end` does here. A model learns to copy from the line above much more easily than to compute.

### Past the length it was taught, it falls apart

That is not a bug of your run. It is the main result of Step 6, and it happened in every seed. Teach longer problems, or let a judge teach them (Step 10), and test on lengths beyond both and on the ones below: the judge of the rehearsal spoiled lengths that had been right every time.

### Learning from the judge makes it worse

Look at the log. If "reply tokens" climbs towards the limit and "judged right" falls, the rate is too high (Break it 2). If "reply tokens" falls to a handful, the model has stopped writing its working, as in the first run of Step 10: choose problems on which the working is clearly better than a guess, and lower the rate. If "groups that teach" is 0, every try of every problem was judged alike, and nothing can be learned: choose problems that the model gets right sometimes, here five swaps at about two in five. If "judged right" is far above the strict test, the judge has a hole (Break it 1).

### It forgot how to tell stories

`python thinking.py test` runs the requests of Stage 6 next to the problems. If the share obeyed falls, mix in more of the old chats, as in Stage 9.

## Where it shows up

- **Reasoning models.** Since 2024 the leading models write a long passage of working before they answer, and are trained for it by a judge that checks the answers, in mathematics and programming above all, much as in Step 10. DeepSeek-R1's report describes the method in the open ([Reasoning Models](/ai/frontier/reasoning-models/)).
- **A budget for thinking.** Many services let you choose how long a model may think, in tokens or in a few levels of effort. Step 8 turns that dial on a small model.
- **Votes and checkers in evaluation.** Benchmarks report the score of one try, of a vote among many, and of "right at least once in k", called pass@k. Step 7 measured all three, and shows why the last is a ceiling and not a score.
- **Reading the working for safety.** Watching a model's working for signs that it is about to cheat is now a safety technique. It is only as good as the working is faithful, which is what Step 9 measures.

## The papers

{% include paper.html id="wei-2022" %}

{% include paper.html id="wang-2022" %}

{% include paper.html id="lanham-2023" %}

{% include paper.html id="guo-2025" %}

## Limits

- **Two kinds of made-up problem.** Both are followed step by step and checked by a program. Real problems are rarely like that, and their working has no single right form.
- **One size.** A model of 5.4 million weights. What the papers found to change with size, the faithfulness of the working among them, cannot be seen at one size.
- **Small test sets.** 100 problems for each kind and length, so one problem is a point, and two models five points apart may not differ at all.
- **Learning from a judge, one seed.** The rehearsal ended 8 points apart over three seeds of the judge, and taught nothing to practice models whose working was no better than a guess. The real runs of Step 10 are one seed each.
- **A method without its rails.** No limit on the size of a step and no pull back towards the starting model. The methods used on large models have both, for the reason Break it 2 shows.
- **One kind of planted error.** Step 9 changes one step, early, in one way. Errors made by the model itself, or placed late in the working, were not tested.

## Check yourself

<details class="check">
<summary>Why does this stage need the dots, when it is the working that it wants to test?</summary>
<p>Writing the working gives the model more tokens before the answer, and every token is another pass through all six blocks. A gain from the working could be that extra computation alone. The dots give the model the same number of extra passes with nothing in them. If the dots help as much, the words of the working do not matter. They did not help as much.</p>
</details>

<details class="check">
<summary>The model that writes its working is right every time up to four steps and fails at five. Why does writing the working not carry it on?</summary>
<p>It learned to write working of the lengths it was shown. Given five steps, it writes four and answers from the fourth result. The skill of following one step is there. What it never learned is to keep going until the story ends, because every lesson ended after at most four steps.</p>
</details>

<details class="check">
<summary>A vote among nine tries is no better than one try, but "right at least once in nine" is 27%, against 13% for one try. What does that tell you?</summary>
<p>The right answer is often among the tries, but it is not the most common one, so a vote cannot find it. A judge that knows the answer can. That is exactly what learning from a judge uses: there are right tries to reinforce. A model that is never right in nine tries gives a judge nothing to work with.</p>
</details>

<details class="check">
<summary>Your judge says 97% right and your strict test says 56%. What happened, and what do you do?</summary>
<p>The judge has a hole. It accepts the right name anywhere in the reply, and the working of a swap problem names the children who swap, so it was content with 92% of the tries before the first round. That alone does not show that the model found the hole: these are the numbers of Break it 1, where it did not. Given more rounds, a model can learn what the judge pays for instead of what you wanted, as in Step 10. That is reward hacking. Find the hole by reading replies that the judge accepted and the strict test did not, close it, and always report the strict test beside the judge.</p>
</details>

<details class="check">
<summary>With an error planted in its first step, the model followed the error every time. Is that good or bad?</summary>
<p>Both. Good for reading the working: the answer depends on it, so the working is the real reason for the answer. Bad for getting the answer right: the model never checks its working against the story, so one wrong step makes a wrong answer.</p>
</details>
