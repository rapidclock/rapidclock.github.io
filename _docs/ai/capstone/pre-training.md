---
title: "Stage 4: Pre-training"
description: "Train the model on the stories with the loop that real laboratories use, at laptop size: a rate found by experiment, warm-up and decay, 16-bit arithmetic, save points you can trust, and a way to tell a finished model from a flat curve."
level: Advanced
time: 50 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/neural-networks/training-in-practice/
  - /ai/llms/model-pre-training/
  - /ai/llms/advanced-pre-training/
  - /ai/capstone/the-model/
next:
  - /ai/capstone/chat/
papers:
  - kingma-2014
  - hoffmann-2022
---

## The problem

You have a decoder, a tokenizer and a training set. The model is learning to write sentences. How will you know whether it learned to keep track of a story?

Coming from [the pre-training labs](/ai/llms/#follow-the-pre-training-experiments)? This is a new project. [Stage 0](/ai/capstone/the-plan/) estimates cost. Stages [1](/ai/capstone/the-data/), [2](/ai/capstone/the-tokenizer/) and [3](/ai/capstone/the-model/) prepare the stories, turn them into numbers and check the model. You can run the rehearsal with [four files](#build-it-by-hand) before downloading a corpus.

The rehearsal has 115,584 weights. Here is one CPU run on generated stories.

```text
Rehearsal on cpu: steps=400 depth=2 dim=64 peak=0.01 batch=32 pile=1 targets/update=1536 save_every=100
107,153 training tokens, vocabulary 409, 115,584 weights. A uniform guess scores 6.01.
  step 100  train 1.7886  seconds 5  held-out 0.588  consistent 10%
  step 200  train 0.5803  seconds 12  held-out 0.561  consistent 3%
  step 300  train 0.5469  seconds 17  held-out 0.534  consistent 3%
  step 400  train 0.5287  seconds 22  held-out 0.529  consistent 7%
```

The first hundred updates brought validation loss down from a uniform reference of 6.01 to 0.588. From 300 to 400 it fell by only 0.005. Read a sample before deciding whether to stop.

> Once upon a time, Lily had a red ball. But the ball got lost in the forest. Max was sad. A duck found the blue ball. Ben gave the duck a big hug.

Lily becomes Max and then Ben. The red ball comes back blue. The duck stays the same. The `consistent` column asks one specific question. Did the opening and the discovery agree on **both colour and object**? Only two of thirty samples passed at step 400, shown as 7% after rounding. The check ignores name changes. A 100% result could still conceal the first mistake.

**Do the remaining mistakes call for more steps, a different learning rate, more capacity or a better test?**

## Building the idea

### Step 1: Know the scale before you read it

A loss of 0.529 means nothing until you know what the numbers near it stand for.

**A reference point.** A uniform guess gives every token the same chance and scores the logarithm of the vocabulary, as in [Stage 3](/ai/capstone/the-model/). Here that is ln(409) = 6.01.

**A model that knows the grammar.** In `made_up` there are six choices each for name, animal and thing, four each for colour and place, and 3 × 2 × 2 choices for opening, middle and ending. Treat the choices as independent and uniform. The place appears in one opening out of three and one middle out of two. Neither mentions it with probability `(2/3) × (1/2) = 1/3`. We therefore pay for the place in only two thirds of stories.

```text
choices always visible     3 ln(6) + ln(4) + ln(12)
place visible sometimes    (2/3) ln(4)
total                       ≈ 10.17 nats per story
per token                   10.17 / 38.27 ≈ 0.266 nats
```

The divisor is the training average, 107,153 tokens including end markers over 2,800 stories. A model that knows the grammar can reuse every fact after its first mention. The estimate assumes whole stories from the original generator. Removing duplicates, drawing a finite sample and starting windows mid-story all affect the comparison. Treat this as a reference.

**A forgetful model.** Pay for the name and the thing three times each, the animal and colour twice each and the place every time it appears. That adds `5 ln(6) + ln(4) + ln(4)/6` to the original cost. The extra sixth is the chance of mentioning the place twice. The result is about 20.75 nats per story or 0.542 per token.

The opening run finished near this second estimate. Does that mean it forgets every fact? Averages cannot tell us which ones it keeps. We need a separate check for each.

Use the same calculation to predict what each remembered detail could save in Step 4.

| The model keeps | Guesses it saves | Loss per token falls by |
| --- | --- | --- |
| the thing, from "had a ball" to "found the ball" | 2 of 3, each ln 6 | 0.094 |
| the name | 2 of 3, each ln 6 | 0.094 |
| the animal | 1 of 2, ln 6 | 0.047 |
| the colour | 1 of 2, ln 4 | 0.036 |
| the place, said twice in one story of six | ln 4 in a sixth of the stories | 0.006 |

For real text we rarely know the generating process. Use the uniform reference and a simpler predictor on the same examples, like the [byte tables in Lab 6](/ai/llms/model-pre-training/#lab-6-can-a-transformer-beat-a-table). Neither number is a bound on what your model can score.

### Step 2: The loop

One step of training is what it was in [Model Pre-training](/ai/llms/model-pre-training/): take a batch of text, let the model predict every next token, measure how wrong it was, and move each weight a little against its gradient. Around that core sit six habits. Each is a few lines of `train.py`, and each answers a way that long runs go wrong.

| Habit | What it is | What goes wrong without it |
| --- | --- | --- |
| Random windows | a batch is 32 stretches of 256 tokens cut from anywhere in the corpus | sorted or repeated batches pull the model back and forth |
| AdamW, with decay on matrices only | the optimiser of [Training in Practice](/ai/neural-networks/training-in-practice/), which also shrinks large weights a little each step | a scale of a norm that is pulled to zero switches its layer off |
| Warm-up, then cosine decay | the rate climbs for 200 steps, then glides down to a tenth | early steps with a full rate and an untrained optimiser can throw the weights far away. See the note under this table |
| Clipping | a gradient longer than 1.0 is shortened to 1.0 | one bad batch can throw the weights far away |
| 16-bit arithmetic | most of the forward pass in half the bits (`--half`) | on our processor: 5,574 tokens a second without, 8,844 with |
| Save points | everything needed to continue, every 250 steps | Step 6 |

The table describes the larger run. The rehearsal uses 32 rows of **48** tokens, 40 warmup steps, full precision and a save every 100 steps in a 400-step run. That makes 1,536 scored targets per step. The larger run uses `32 × 256 = 8,192`.

**What happens if you remove a habit?** On the same CPU seed, removing rehearsal warmup changed the final validation loss from 0.529 to 0.567. Removing clipping gave 0.501. Decaying the normalisation scales gave 0.560. A single trial can make a safeguard look expensive. Repeat across initialisations, data orders and rates before removing it. The [optimisation experiment](/ai/llms/training-dynamics/#training-it-in-practice) shows how much the effect of warmup can change with the rate.

The earlier TinyStories pilot used the larger model. It compared the first 300 steps four ways on matched batches.

| The first 300 steps | Held-out loss after them | Steps with a gradient longer than 1 | Longest gradient |
| --- | --- | --- | --- |
| as `train.py` does them | 2.876 | 86 | 34.8 |
| no warm-up | 2.837 | 28 | 5.4 |
| no clipping | 2.884 | 91 | 5.4 |
| ten times the rate, 0.01 | 2.926 | 53 | 62.4 |

All four large-model pilots stayed finite. Without the warm-up the model is even a little ahead, because it trained at the full rate from the first step: a climb over 200 steps gives away the rate of 100. Without clipping the run ends where the normal one does. On this model and this optimiser both habits are insurance, and in 300 steps we did not see the accident.

We did see what clipping is for. In the normal run the gradient at step 33 had a length of 34.8, forty times the usual 0.87, and was cut to 1. One run each, and 300 steps of 4,000: a spike late in a long run is exactly what these short runs cannot show.

### Step 3: Find the rate before the long run

A short range test can narrow the search for a learning rate. `python train.py find-rate` runs 150 steps while the rate climbs from 0.00001 to 0.1. Each step multiplies the previous rate by the same factor, about 1.064. Every ten steps it prints a smoothed training loss. Each new value gets 20% of the weight and the old average keeps 80%. This helps you see a trend through noisy batches but delays the visible response. The sweep is disposable. The real run starts again from fresh weights unless you already have a saved model in the folder.

On the real stories:

```text
69,922,608 training tokens, 5,364,992 weights, on cpu
  rate 0.00002  loss 8.182
  rate 0.00003  loss 7.869
  rate 0.00006  loss 7.657
  rate 0.00011  loss 7.422
  rate 0.00021  loss 6.934
  rate 0.00038  loss 6.271
  rate 0.00071  loss 5.497
  rate 0.00132  loss 4.857
  rate 0.00245  loss 4.580
  rate 0.00455  loss 5.080
  rate 0.00844  loss 5.105
  rate 0.01565  loss 4.753
  rate 0.02905  loss 4.761
  rate 0.05389  loss 4.538
  rate 0.10000  loss 4.399
```

It starts near 8.3, which is the loss of a model that finds all 4,096 tokens equally likely. Up to a rate of 0.0001 it falls slowly. It falls fastest between 0.0002 and 0.0013, and reaches a low point of 4.58 at 0.0025. Then it turns up, to 5.08 and 5.11.

After that the sweep does not end the way textbooks draw it. The loss falls again, down to 4.40 at a rate of 0.1, and nothing blows up. Do not read that as an invitation. A sweep keeps its weights, so every late rate profits from what the earlier ones learned. Clipping limits the gradient norm before AdamW transforms it. Only a few updates are taken near each rate. The last row of the table in Step 2 is the fairer test of a rate of 0.01: it ends at 2.93 after 300 steps, where 0.001 ends at 2.88. So a rate ten times too high costs a little on this model and breaks nothing early. We did not run it for 4,000 steps.

Choose a candidate in the first steep stretch. The default peak for `python train.py train` is 0.001. The smaller rehearsal uses 0.01. Compare it with 0.0005 and 0.002 from the same initial weights on the same batches. The minimum of a smoothed, changing-rate trace cannot identify the best fixed rate.

Raise only the rehearsal peak from 0.01 to 0.1. At step 100 the validation loss was 1.716 instead of 0.588. It recovered to 0.586 at step 400. A run can waste most of its budget without producing a single invalid number.

### Step 4: Flat is not finished

Keep the model seed and ordered training windows fixed. Plan 400 updates with a cosine decay. Either stop there or keep the same weights, AdamW memories and final low rate for another 2,800 steps. In a third run, plan all 3,200 from the beginning. The third model takes larger steps for longer. These are three schedules, with one shared 400-step prefix in the first two.

| Schedule | Window loss at 400 | Consistent at 400 | Window loss at 3,200 | Consistent at 3,200 |
| --- | --- | --- | --- | --- |
| Stop at 400 | 0.529 | 7% | — | — |
| Continue at the last rate | 0.529 | 7% | 0.364 | 100% |
| Plan 3,200 from the start | 0.542 | 13% | 0.420 | 100% |

**What would you ship?** Both long runs kept the colour and object in all 30 sampled stories. Now read the last sample from the third run.

> One day, Ben took a yellow boat to the garden. Then the boat was gone. Sara was sad. A dog found the yellow boat. Lily gave the dog a big hug.

Ben, Sara and Lily pass this particular test. To find the error, check every mention of each detail. The chart below uses 120 generated samples per checkpoint. It compares the name across the opening, the sad sentence and the ending. The object check also includes the sentence about losing it. The place check only uses stories with a place in both the opening and the middle. That smaller denominator makes its percentage more variable.

| At step 3,200 | Animal | Object | Name | Colour | Place |
| --- | --- | --- | --- | --- | --- |
| Continue at the last rate | 100% | 100% | 100% | 100% | 100% |
| Plan 3,200 from the start | 100% | 100% | 7% | 100% | 35% |

A product that needs names to stay the same would favour the continuation in this trial. Repeat on new seeds before choosing a general recipe. A narrow consistency score would have hidden the most important difference.

**Look inside the apparent plateau.** Follow the second run and score the 200 validation stories from their beginnings, with the end marker supplied as the start of a new story. Compare with the pencil estimates from Step 1. The chart credits a detail when at least 90% of applicable samples keep it.

| Checkpoint | Details crossing that threshold so far | Whole-story loss | Pencil estimate |
| --- | --- | --- | --- |
| 400 | Animal | 0.499 | 0.495 |
| 900 | Add name | 0.411 | 0.402 |
| 1,300 | Add object | 0.312 | 0.308 |
| 2,100 | Same three | 0.309 | 0.308 |
| 3,200 | Add place and colour | 0.271 | 0.266 |

From 1,300 to 2,100 the loss improved by only 0.003. The place score moved from 57% to 80%. By 2,600 both place and colour had passed 90%. The third run crossed 90% on the object by step 600 and never reached that threshold on names. The order of learning changed even with the same training examples.

**Why does the terminal say 0.364 when the graph says 0.271?** The terminal estimates loss on fixed random windows. A window starting at “found the” can hide the object's first mention. Whole-story scoring supplies the entire earlier story. It also covers each document once. The same weights face different questions. Compare like with like before crediting a schedule change.

The authors of [TinyStories](https://arxiv.org/abs/2305.07759) saw stages of this kind in their models: grammar first, then consistency, then creativity.

### Step 5: Read what it writes

Two scores happened to round to 7%. At step 400 of the short run, `consistent` in `data.py` checked **colour and object together** in 30 samples. At step 3,200 of the planned long run, the chart checked **names** in 120 samples. Always write down the rule, the sample count and the checkpoint next to a percentage. Otherwise the identical numbers might persuade you that nothing changed.

For real stories no such test comes for free, and [Stage 6](/ai/capstone/testing/) builds several. During training the cheap version is to **read**. At every save point the loop writes one story from nothing, always with the same random seed, so that the only thing that changes between two samples is the model.

Here is the real run at three of its save points. Each sample is cut off after 120 tokens.

**Step 250, held-out loss 3.02.**

> One day, a little girl named Tom went for a walk in the park. He wanted to give up the park to the park. The bunny was very happy and ran away.
>
> "I have to be big, race!" said. The dog said, "I have to give your home in the garden." So, they all looked at the bug and ate. The moral of the story is to see you, they have fun!

Sentences, quotation marks and even a moral. Nothing holds them together: Tom is a girl and a "he", and a bunny, a dog and a bug walk in from nowhere.

**Step 1,000, held-out loss 2.18.**

> Once upon a time, there was a little girl named Lucy. She lived in a small house with her mom and dad. One day, Lucy saw a big tree in the tree. She wanted to climb it. She had an idea.
>
> Lily went to the tree and tried to climb the tree. She asked her mom to help her. Her mom said, "Yes, Lucy, I will help you!"
>
> The tree looked at Lucy and said, "Yes, we can climb the tree." They started to climb the tree. They went high and low, and soon they were

One wish, to climb the tree, now runs through the whole text. The girl is Lucy, then Lily, then Lucy again. There is "a big tree in the tree", and in the end the tree answers.

**Step 4,000, held-out loss 1.71.**

> Once upon a time, there was a little girl named Lily. She was three years old and loved to play outside. One day, Lily was playing in the garden when she saw something unusual. It was a jewelry! She was so excited and wanted to take it home.
>
> Lily tried to pick up the jewelry, but it was too big for her. She asked her mom, "Can I have this jewel?" Her mom said, "No, Lily, this jewel is for you. You can have it."
>
> Lily was sad, but she still wanted the jewelry

One name and one object from the first line to the last, a question and an answer. And a mother who says "No" and "You can have it" in the same breath, after which Lily is sad. The words are right and the scene is not.

The 750 steps between the first two samples took the loss down by 0.85, and anybody can see what they bought. The 3,000 steps between the last two took it down by 0.47, and a single sample hardly shows the difference. That is why [Stage 6](/ai/capstone/testing/) counts over hundreds of stories.

### Step 6: A run that survives the night

A long run on a laptop will be interrupted. The lid closes, the battery ends, you need the machine. Three things make that harmless.

**Save the state needed for this loop.** A save point holds the weights, the optimiser's running averages, the step number and the log. Restoring the weights alone would continue with an optimiser that has forgotten how large recent gradients were.

**The file is written under another name and then renamed.** On a local filesystem with atomic replacement, a process crash while writing the temporary file leaves the previous save point intact. Keep a second generation for storage failures. Resume with the same data, tokenizer, batch layout and planned schedule. Changing the total step count changes the learning rate even at the same step.

**The batch is a function of the step.** Batch number 2,417 is drawn from a random generator seeded with `(0, 2417)`, whenever it is asked for. A continued run therefore sees exactly the batches it would have seen.

With the default settings the rehearsal interrupts itself after 250 completed updates. The last completed save is at 200. The next launch repeats the fifty updates whose results were lost.

```text
the same run again, interrupted at step 250:
  step 100  train 1.7886  seconds 3  held-out 0.588  consistent 10%
  step 200  train 0.5803  seconds 10  held-out 0.561  consistent 3%
  interrupted
  continuing from step 200
  step 300  train 0.5469  seconds 4  held-out 0.534  consistent 3%
  step 400  train 0.5287  seconds 10  held-out 0.529  consistent 7%
the interrupted run ends where the straight one did: True
```

The program compares the final rounded validation losses with a tolerance of 0.002. For the default 400-step recipe it also checks that the uninterrupted run scored below 1 nat. A custom recipe can replay correctly and still predict poorly. Here the printed losses agree throughout. This is a quick recovery check. Two different models could have the same loss. [Lab 3](/ai/llms/model-pre-training/#read-the-evidence) goes further by comparing the sample IDs and every final parameter. If you add dropout, a new sampler or a stateful schedule, save and restore those sources of variation too.

### Step 7: The real run

```text
python train.py train --half
```

These are recorded measurements from the larger TinyStories run, separate from the refreshed rehearsal. The original window sampler omitted the final legal starting position. The corrected sampler below includes it. That change can alter seeded draws throughout training, so expect different losses even on the original machine.

The original run drew from 69.9 million training tokens, 5,364,992 weights, 4,000 steps of 32 rows of 256 tokens. That makes 32.8 million tokens seen, in 69 minutes on three processor cores, about 7,900 tokens a second with the tests at the save points included.

| Step | Tokens seen | Training loss | Held-out loss |
| --- | --- | --- | --- |
| 250 | 2.0 million | 4.535 | 3.024 |
| 500 | 4.1 million | 2.725 | 2.522 |
| 1,000 | 8.2 million | 2.236 | 2.178 |
| 1,500 | 12.3 million | 2.043 | 2.013 |
| 2,000 | 16.4 million | 1.927 | 1.907 |
| 2,500 | 20.5 million | 1.841 | 1.831 |
| 3,000 | 24.6 million | 1.764 | 1.774 |
| 3,500 | 28.7 million | 1.720 | 1.734 |
| 4,000 | 32.8 million | 1.704 | 1.711 |

**It was interrupted.** At step 2,750 our machine was stopped, without warning, in the middle of the evening. Half an hour later the same command printed `continuing from step 2750` and went on. Step 6 was not a drill.

**The two loss columns agree.** The training loss is the average over the last 250 steps and the held-out loss is taken at the end of them, so the first row compares a model that was still at 8.3 with one at 3.0. From step 1,000 the two columns differ by 0.06 at most, and at the end by 0.008. That small gap is evidence about average performance. It cannot rule out memorising a particular story. The run drew 32.8 million positions from 69.9 million using random windows. For a position well away from the ends, the expected count is about 0.47. A Poisson approximation puts about 63% of positions at zero appearances, 29% at one and 8% at two or more. Neighbouring positions travel together, and repeated passages can appear at different positions. This run omitted [dropout](/ai/neural-networks/training-in-practice/). To test that choice, repeat with dropout at the same budget and compare fresh stories as well as repeated ones.

**Check for copying separately.** Insert a few invented, harmless sentences with random endings into a rehearsal copy at different repeat counts. Keep matched sentences out. Give the model each opening and measure the loss on the ending and how often it completes it exactly. Compare against the held-out controls. A jump with repetition deserves investigation even if the overall curve hardly moves. A clean result on invented strings cannot guarantee privacy for other text.

**It had not finished.** The last 250 steps still lowered the held-out loss by 0.009, at a tenth of the full rate. A longer schedule might buy more. We did not run one.

**What 1.71 means.** The geometric mean probability of the right next token is about 1 in 5.5, since e to the power of 1.71 is 5.5. A token of this vocabulary is 3.96 letters long on held-out stories, so the loss is 0.43 for each letter, or 0.62 [bits](/ai/math/entropy-and-cross-entropy/). Use the number for each letter whenever two models have different tokenizers: a model with longer tokens has a harder guess at every step and fewer steps to make.

For scale, from counting alone: a table of how common each token is scores 5.84 on this corpus, and a table of which token follows which scores 3.45. The model passed the second before step 250.

**The same model on Wikipedia.** The same 5.4 million weights, the same 4,000 steps, the same loop, on the English Wikipedia text of [the plan](/ai/capstone/the-plan/), with a vocabulary of 4,096 tokens made from that text:

| Held-out loss | After 250 steps | After 1,000 | After 4,000 | For each letter, at the end |
| --- | --- | --- | --- | --- |
| Wikipedia | 4.98 | 4.13 | 3.53 | 1.06 |
| The stories | 3.02 | 2.18 | 1.71 | 0.43 |

After 250 steps the story model is already below where the Wikipedia model ends. The losses for each token are not quite comparable, because the two vocabularies differ: a Wikipedia token is 3.33 letters long and a story token 3.96. For each letter the gap is wider still, a factor of 2.5.

What the comparison shows is that the text decides, with the model, the loop and the time held fixed. What it cannot show is that the story model is "better". It was given an easier question.

## What people get wrong

- **"The loss has stopped falling, so training is done."** A flat average can hide a slowly improving skill. Test that skill directly and compare continuation schedules.
- **"Lower loss, better stories."** Mostly, and the exceptions matter. At 0.529 the sample changed both the name and the colour. Decide what a good output is, and measure that too.
- **"A bigger model would fix it."** Check first whether the small one has stopped learning. Here it had not, and a bigger model would have been slower to tell you.
- **"Resuming is loading the weights."** And the optimiser, the step and the position in the data. Miss one and the continued run is a different run.
- **"The training loss tells me how good the model is."** It tells you how well the model does on text it has seen. Only the held-out loss, on stories set aside in Stage 1, speaks about new text.

## Try it yourself

{% include viz.html type="training-run" %}

Explore the three recorded schedules from Step 4. Each point is a measurement with one generated story and a breakdown of the details retained across samples. The plotted loss uses whole stories. The panel also reports the random-window loss. The chart samples the short run every 50 steps. The terminal reports every 100. Each validation measurement uses the current weights. Only the training loss averages over the steps since the previous report.

1. Press **Train** on "400 steps" and step through. Read each story. At which step would you have called it finished?
2. Choose **400 steps, then on at the last rate**. Each time the curve drops, which bar on the right has filled? Compare the drop with the table of Step 1.
3. The dashed green stairs are the pencil's loss for the details the model keeps. Find a save point where the measured loss is below the stairs. Which bar is half full there?
4. Choose **3,200 steps, planned from the start**. Which details never reach 90%? At 3,200 steps compare the name bar with the perfect colour-and-object score.

<details class="check">
<summary>Check your reading of the chart</summary>
<p>If the goal is a consistent story, step 400 is too early. Only the animal reliably survives. The continuation picks up the name, then the object. At step 2,300, the colour bar is at 46%. Whole-story loss is already 0.297, below the 0.308 estimate. The model gets some benefit from partial information while the pencil calculation gives it no credit until 90%. That cutoff is our choice.</p>
<p>In the run planned for 3,200 steps, neither name nor place reaches 90%. If a child’s name matters to readers, make that a separate acceptance test before choosing the schedule.</p>
</details>

## Getting the data ready

- **One long row.** Stage 2 stored the corpus as one row of tokens, each story followed by `<|end|>`. A window of 256 tokens starts anywhere and usually runs across a story's end into the next.
- **Why not one story per row?** Stories differ in length, and rows of a batch must not. Padding the short ones to 256 would spend a third of every batch on nothing.
- **The price** is that a window often begins in the middle of a story, and its first tokens are predicted without knowing who the story is about. The model also learns something useful from it: after `<|end|>` a new story begins.
- **Boundaries are visible.** [Lab 3](/ai/llms/model-pre-training/#predict-the-first-check-by-hand) blocked cross-document attention and skipped boundary predictions. Here we permit both inside a window. The marker tells the model when to start another story. A marker alone cannot stop attention to the previous story.
- **Validation windows are fixed within each comparison.** The rehearsal draws `4 × 32 = 128` windows, the large training loop `20 × 32 = 640` and the separate `loss` command `50 × 32 = 1,600`. Each reuses the same seeds. Overlaps are possible. Unlike Lab 6, this estimates the cost of a random window, so a token can contribute more than once.

## Build it by hand

In the [environment you used for the labs](/ai/llms/model-pre-training/#set-up-one-folder-for-the-labs), make a separate folder for the story project. Save <a href="/assets/labs/llm/data.py" download>data.py</a>, <a href="/assets/labs/llm/tokenizer.py" download>tokenizer.py</a>, <a href="/assets/labs/llm/model.py" download>model.py</a> and <a href="/assets/labs/llm/train.py" download>train.py</a> together. Use a terminal in that folder with NumPy and PyTorch installed. Run `python model.py` first, then `python train.py`. These commands generate their own examples locally. The rehearsal creates its checkpoint in a temporary directory and cleans up afterwards.

The capstone selects CUDA, then Apple MPS, then CPU in `model.py`. It does not take the earlier `--device` option. Start in full precision. For the larger run, first finish Stages 1 and 2. You need `stories/tokenizer.json`, `stories/train.bin` and `stories/val.bin`. Only the large run writes `stories/base.pt` for the next stage.

### Build 1: Batches

```python
import argparse
import json
import math
import time
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import torch
import torch.nn.functional as F

from data import consistent, made_up
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer, numbers


def windows(data: np.ndarray, batch: int, context: int, seed: tuple) -> tuple[torch.Tensor, torch.Tensor]:
    """Random stretches of the token row. The target is the same stretch, one token later."""
    if len(data) <= context:
        raise ValueError(f"Need at least {context + 1} tokens for one input and its targets")
    starts = np.random.default_rng(seed).integers(0, len(data) - context, batch)
    rows = np.stack([data[i:i + context + 1] for i in starts]).astype(np.int64)
    return torch.from_numpy(rows[:, :-1]).to(DEVICE), torch.from_numpy(rows[:, 1:]).to(DEVICE)
```

Try a five-token file `[A, B, C, D, E]` with context three. Legal starts are 0 and 1. At 1 the inputs are `B C D` and the targets `C D E`. At 2 we would need a sixth token. NumPy excludes its upper bound, so pass `len(data) − context = 2`. Subtracting one again would silently discard the last valid window. With exactly four tokens there is only one legal start. The seed chooses among legal starts and depends on the numbered batch.

### Build 2: The loss, on and off the training text

```python
def loss_of(model: TinyLLM, batch: tuple, half: bool = False) -> torch.Tensor:
    tokens, targets, *prefix = batch                      # targets of -100 are not graded
    with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):
        scores = model(tokens, *prefix)
    scores = scores[:, -targets.shape[1]:]                # a prefix (a picture) has no targets
    return F.cross_entropy(scores.float().flatten(0, 1), targets.flatten(), ignore_index=-100)


@torch.no_grad()
def held_out(model: TinyLLM, data: np.ndarray, context: int, batches: int = 20, batch: int = 32, half: bool = False) -> float:
    """The loss on text the model never trained on. Always the same windows, so two measurements can be compared."""
    model.eval()
    total = sum(loss_of(model, windows(data, batch, context, (1234, i)), half).item() for i in range(batches))
    model.train()
    return total / batches
```

The `--half` flag requests **BF16** autocasting for eligible operations. PyTorch chooses the operation-specific types. The output scores go back to float32 before cross-entropy. This is different from converting all model weights to FP16. Check backend support and compare quality and speed on the same batches. The rehearsal uses full precision.

The loss skips targets of −100, useful in Stage 5. The optional prefix is for images in Stage 8. Every pre-training window here has the same number of scored positions, so the mean of batch means weights every position equally. If the mask or length changes, sum the costs and divide by the actual scored count as in [Lab 3](/ai/llms/model-pre-training/#follow-one-update).

### Build 3: The rate, step by step

```python
def schedule(step: int, steps: int, peak: float, warm: int) -> float:
    """Climb in a straight line for `warm` steps, then follow a cosine down to a tenth of the peak."""
    if step < warm:
        return peak * (step + 1) / warm
    return peak * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * (step - warm) / max(1, steps - warm))))


def optimiser(model: torch.nn.Module, rate: float, decay: float = 0.1) -> torch.optim.Optimizer:
    """AdamW. Matrices are pulled towards zero a little at every step; scales of the norms are not."""
    learn = [p for p in model.parameters() if p.requires_grad]
    groups = [{"params": [p for p in learn if p.ndim > 1], "weight_decay": decay},
              {"params": [p for p in learn if p.ndim < 2], "weight_decay": 0.0}]
    return torch.optim.AdamW(groups, lr=rate, betas=(0.9, 0.95))
```

Matrices have two dimensions and get weight decay. The scales of the norms have one and are left alone: a scale near zero would switch its layer off.

### Build 4: The loop

```python
def fit(model, batches, steps: int, rate: float, point: Path | None = None, check=None, every: int = 250,
        half: bool = False, pile: int = 1, warm: int | None = None, extra: dict | None = None) -> list[dict]:
    """The training loop that every later stage reuses.

    batches(step) gives one batch. check(model) gives a dictionary to print and log, for example the held-out loss.
    pile > 1 adds up the gradients of several batches before each step: a larger batch without the memory.
    """
    opt, first, log, recent, start = optimiser(model, rate), 0, [], [], time.time()
    warm = min(200, steps // 10) if warm is None else warm
    if point and point.exists():
        kept = torch.load(point, map_location=DEVICE, weights_only=True)
        model.load_state_dict(kept["model"])
        opt.load_state_dict(kept["opt"])
        first, log = kept["step"], kept["log"]
        print(f"  continuing from step {first}")
    model.train()
    for step in range(first, steps):
        for group in opt.param_groups:
            group["lr"] = schedule(step, steps, rate, warm)
        losses = []
        for part in range(pile):
            loss = loss_of(model, batches(step * pile + part), half)
            losses.append(loss.detach())
            (loss / pile).backward()
        mean_loss = torch.stack(losses).mean().item()
        if not math.isfinite(mean_loss):
            raise SystemExit(f"non-finite loss at step {step}: inspect the batches and rate")
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        opt.step()
        opt.zero_grad(set_to_none=True)
        recent.append(mean_loss)
        if (step + 1) % every == 0 or step + 1 == steps:
            row = {"step": step + 1, "train": round(float(np.mean(recent)), 4), "seconds": round(time.time() - start),
                   **(check(model) if check else {})}
            log.append(row)
            recent = []
            print("  " + "  ".join(f"{k} {v}" for k, v in row.items() if k != "sample"), flush=True)
            if point:                                     # written under another name first: a crash never leaves half a file
                torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "step": step + 1, "log": log,
                            **(extra or {})}, point.with_suffix(".part"))
                point.with_suffix(".part").replace(point)
    return log
```

`--batch 8 --pile 4` processes four small batches at unchanged weights. Each contributes one quarter of the gradient, then we clip and update once. Logging uses the mean across all four as well. Only one small batch's activations are needed at a time. Equal weighting assumes equal counts of scored targets, guaranteed by the full pre-training windows here. For unequal counts, multiply each mean by its share of the total and skip groups with no valid answers. `check` supplies extra measurements at each save.

Two choices differ from the earlier AdamW lab. The second memory uses 0.95 instead of 0.999, so it halves the influence of old squares in about 14 updates instead of 693. Decay is 0.1 on matrices and zero on the one-dimensional scales. Both affect what a learning rate means. Do a new pilot.

### Build 5: Open a save point, and write

```python
def load(point: Path) -> TinyLLM:
    """Load a trusted checkpoint with the restricted weights-only loader."""
    kept = torch.load(point, map_location=DEVICE, weights_only=True)
    model = TinyLLM(Size(**kept["size"])).to(DEVICE)
    model.load_state_dict(kept["model"])
    return model.eval()


def write(model: TinyLLM, tok: Tokenizer, text: str, limit: int = 200, **how) -> str:
    """Continue one text until <|end|> or the limit."""
    ids = tok.encode(text) or [tok.special["<|end|>"]]    # an empty prompt starts a new story
    out = [o[0] for o in model.generate([ids], limit, tok.special["<|end|>"], **how)]
    return text + tok.decode([i for i in out if i != tok.special["<|end|>"]])
```

`weights_only=True` restricts the objects PyTorch can reconstruct. This checkpoint includes tensors, dictionaries and simple metadata. Load only trusted files and verify the source and version. The flag cannot make an arbitrary download safe. See [Stage 7](/ai/capstone/safeguards/).

### Build 6: The rate finder

```python
def find_rate(model: TinyLLM, data: np.ndarray, batch: int, half: bool, steps: int = 150) -> None:
    """Raise the rate from 0.00001 to 0.1 in equal ratios and watch the loss."""
    opt, smooth = optimiser(model, 1e-5), None
    for step in range(steps):
        rate = 1e-5 * (1e-1 / 1e-5) ** (step / (steps - 1))
        for group in opt.param_groups:
            group["lr"] = rate
        loss = loss_of(model, windows(data, batch, model.size.context, (0, step)), half)
        value = loss.item()
        if not math.isfinite(value):
            print("  non-finite loss: stop")
            break
        opt.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        opt.step()
        smooth = value if smooth is None else 0.8 * smooth + 0.2 * value
        if step % 10 == 9:
            print(f"  rate {rate:.5f}  loss {smooth:.3f}", flush=True)
        if smooth > 12:
            print("  the loss has blown up: stop")
            break
```

### Build 7: Rehearse, and pull the plug

Try a short run to check your settings before committing to a long one.

```bash
python train.py rehearse --steps 8 --depth 4 --rate 0.1 --batch 8 --pile 4
```

Read the first line. You should see four blocks, width 64, peak rate 0.1, eight windows per microbatch and four microbatches per update. That gives `8 × 4 × 48 = 1,536` targets per update. Warmup lasts 40 updates, so this eight-step check only reaches `0.1 × 8 / 40 = 0.02`. Use it to test the wiring. To measure the effect of a single setting, leave all the others fixed.

The sampler counts microbatches from zero. Five completed updates at `--pile 4` mean 20 microbatches. Stop just before microbatch 20. The last save is at update four, so the restart should repeat microbatches 16–19. Each save reports the same validation windows regardless of training batch size. The rehearsal saves every quarter of the run rounded down, at most 100 updates apart, and always at the end.

Use `--dim` for width. Four heads each need an even number of coordinates for rotary positions, so choose a positive multiple of eight. The rehearsal rejects `--half`, `--folder`, `--temperature` and prompt text. It uses full precision, temporary checkpoints and fixed sampling for both paths.

Generate 4,000 candidates, keep one copy of each distinct string in first-seen order and take 2,800 for training and the next 200 for validation. Learn merges from the 2,800 alone. The vocabulary request is an upper limit. With this small grammar, training stops at 409 entries. Both splits follow the same templates. The test here concerns new combinations of familiar parts. It tells us little about a different genre.

```python
def rehearsal_data():
    unique = list(dict.fromkeys(made_up(4000, np.random.default_rng(0))))
    train, valid = unique[:2800], unique[2800:3000]
    assert len(valid) == 200 and not set(train).intersection(valid)
    tok = Tokenizer.train(train, 512)
    return tok, train, valid


def rehearse(steps: int = 400, *, batch: int = 32, pile: int = 1, rate: float = 0.01,
             dim: int = 64, depth: int = 2) -> None:
    tok, train, valid = rehearsal_data()
    data, val = numbers(tok, train), numbers(tok, valid)
    size = Size(vocab=tok.size, dim=dim, depth=depth, heads=4, kv_heads=2, context=48)
    every = min(100, steps // 4)
    print(f"Rehearsal on {DEVICE}: steps={steps} depth={depth} dim={dim} peak={rate:g} "
          f"batch={batch} pile={pile} targets/update={batch * pile * size.context} save_every={every}")

    class PlannedStop(Exception):
        pass

    def run(keep: Path | None, stop_at: int | None = None) -> tuple[TinyLLM, list[dict]]:
        torch.manual_seed(0)
        model = TinyLLM(size).to(DEVICE)

        def batches(part: int):
            # Stop before the first microbatch of the next update.
            if stop_at is not None and part == stop_at * pile:
                raise PlannedStop
            return windows(data, batch, size.context, (0, part))

        def check(m: TinyLLM) -> dict:
            written = [write(m, tok, "", 48, seed=i) for i in range(30)]
            return {"held-out": round(held_out(m, val, size.context, 4, 32), 3), "consistent": f"{consistent(written):.0f}%"}
        log = fit(model, batches, steps, rate, keep, check, every=every, pile=pile,
                  warm=40, extra={"size": asdict(size)})
        return model, log

    print(f"{len(data):,} training tokens, vocabulary {tok.size}, {sum(p.numel() for p in TinyLLM(size).parameters()):,} "
          f"weights. A uniform guess scores {math.log(tok.size):.2f}.")
    model, straight = run(None)
    print(f"the same run again, interrupted at step {steps * 5 // 8}:")
    with TemporaryDirectory() as folder:
        point = Path(folder) / "rehearsal.pt"
        try:
            run(point, stop_at=steps * 5 // 8)
        except PlannedStop:
            print("  interrupted")
        _, continued = run(point)
    same = abs(straight[-1]["held-out"] - continued[-1]["held-out"]) < 0.002
    print(f"the interrupted run ends where the straight one did: {same}")
    print("a story from nothing:", write(model, tok, "", 48, seed=0))
    assert same, "Restart changed the validation loss"
    if (steps, batch, pile, rate, dim, depth) == (400, 32, 1, 0.01, 64, 2):
        assert straight[-1]["held-out"] < 1.0, "Check the reference run"
```

### Check it

1. Run `python train.py`. Look for the 2,800-story training count of 107,153 tokens, the restart at step 200 and agreement of final validation loss. Floating-point operations can run in different orders on different builds. Reproduce on one setup before comparing devices.
2. For the larger run, try `python train.py find-rate`, then `python train.py train`. Add `--half` to both only if the device supports BF16 and a timing check justifies it. After the first save, interrupt and repeat the same command to resume. For a new experiment choose a separate prepared folder with `--folder` so an existing `base.pt` cannot silently resume the old one.
3. After the larger run, try `python train.py sample "Once upon a time"` and `python train.py loss`. A rehearsal alone does not leave a base model on disk.

**Break it on purpose.** Make one edit at a time in a copy of `train.py`. Restore the original between trials. These are measurements from one CPU setup.

1. In `rehearse` change the microbatch seed `(0, part)` to `(1, part)` in both paths by editing their shared `batches` function. The final validation score moved from 0.529 to 0.541 even though the model seed stayed fixed. A reproducible run can still be sensitive to data order.
2. Remove `opt.load_state_dict(kept["opt"])` in `fit`. The uninterrupted run ended at 0.529 and the resumed one at 0.519. The recovery check failed. A better loss cannot prove that you resumed the intended experiment.
3. In `optimiser` give the second group `"weight_decay": decay` too. The final validation score was 0.560. Repeat on the second data order before blaming decay.
4. Run `python train.py rehearse --rate 0.1` to raise just the peak rate. Look at the loss after 100 steps as well as the final loss. How many updates did the higher rate need to match the original step-100 result?

### Take it further

1. Run `python train.py rehearse --steps 3200`. Find the first save where at least 90% of samples agree on colour and object. Repeat with `--depth 4`. Does consistency come sooner, and does it last? Check the printed parameter counts. Four blocks also cost more per update. The TinyStories authors found that depth helps a model keep to the plot.
2. Work out the best possible loss for windows that start at a random place, for the rehearsal stories. It is higher than 0.27. How close does the model come to it?
3. Train two sizes from [Stage 0](/ai/capstone/the-plan/) for the same number of minutes and compare their held-out loss. Then for the same number of steps.
4. Replace the cosine by a constant rate after the warm-up. Where does it win, and where does it lose?
5. Keep a second copy of the weights that is a running average of the last few hundred steps, and write the samples from that copy. The project of [Image Models](/ai/images/build-an-image-generator/) did this.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
fit(model, steps, peak rate):
    if a save point exists: restore weights, optimiser, step, log
    for step from where we stopped:
        rate  = climb for 200 steps, then cosine down to a tenth of the peak
        batch = 32 windows of 256 tokens, drawn with seed (0, step)
        loss  = cross-entropy(model(batch), batch shifted by one)
        gradient, shortened to length 1 if it is longer
        AdamW step: matrices decay, scales do not
        every 250 steps:
            measure on fixed held-out windows, write a story
            save everything under another name, then rename

find-rate:  150 steps, rate rising from 0.00001 to 0.1, watch the loss
rehearse:   one run straight through; the same run interrupted and
            continued; both must end at the same loss
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Stage 4 of the capstone: pre-training. The loop, the rate finder, save points, and a look at what the model writes.

    python train.py                   rehearsal: a tiny model on made-up stories, interrupted and continued on purpose
    python train.py find-rate         150 steps with a rising learning rate: where does the loss fall fastest, where does it blow up?
    python train.py train             pre-train on train.bin. Stop it whenever you like; the same command continues.
    python train.py sample "Once"     continue a text
    python train.py loss              the loss on val.bin
"""
import argparse
import json
import math
import time
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import torch
import torch.nn.functional as F

from data import consistent, made_up
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer, numbers


def windows(data: np.ndarray, batch: int, context: int, seed: tuple) -> tuple[torch.Tensor, torch.Tensor]:
    """Random stretches of the token row. The target is the same stretch, one token later."""
    if len(data) <= context:
        raise ValueError(f"Need at least {context + 1} tokens for one input and its targets")
    starts = np.random.default_rng(seed).integers(0, len(data) - context, batch)
    rows = np.stack([data[i:i + context + 1] for i in starts]).astype(np.int64)
    return torch.from_numpy(rows[:, :-1]).to(DEVICE), torch.from_numpy(rows[:, 1:]).to(DEVICE)


def loss_of(model: TinyLLM, batch: tuple, half: bool = False) -> torch.Tensor:
    tokens, targets, *prefix = batch                      # targets of -100 are not graded
    with torch.autocast(DEVICE, dtype=torch.bfloat16, enabled=half):
        scores = model(tokens, *prefix)
    scores = scores[:, -targets.shape[1]:]                # a prefix (a picture) has no targets
    return F.cross_entropy(scores.float().flatten(0, 1), targets.flatten(), ignore_index=-100)


@torch.no_grad()
def held_out(model: TinyLLM, data: np.ndarray, context: int, batches: int = 20, batch: int = 32, half: bool = False) -> float:
    """The loss on text the model never trained on. Always the same windows, so two measurements can be compared."""
    model.eval()
    total = sum(loss_of(model, windows(data, batch, context, (1234, i)), half).item() for i in range(batches))
    model.train()
    return total / batches


def schedule(step: int, steps: int, peak: float, warm: int) -> float:
    """Climb in a straight line for `warm` steps, then follow a cosine down to a tenth of the peak."""
    if step < warm:
        return peak * (step + 1) / warm
    return peak * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * (step - warm) / max(1, steps - warm))))


def optimiser(model: torch.nn.Module, rate: float, decay: float = 0.1) -> torch.optim.Optimizer:
    """AdamW. Matrices are pulled towards zero a little at every step; scales of the norms are not."""
    learn = [p for p in model.parameters() if p.requires_grad]
    groups = [{"params": [p for p in learn if p.ndim > 1], "weight_decay": decay},
              {"params": [p for p in learn if p.ndim < 2], "weight_decay": 0.0}]
    return torch.optim.AdamW(groups, lr=rate, betas=(0.9, 0.95))


def fit(model, batches, steps: int, rate: float, point: Path | None = None, check=None, every: int = 250,
        half: bool = False, pile: int = 1, warm: int | None = None, extra: dict | None = None) -> list[dict]:
    """The training loop that every later stage reuses.

    batches(step) gives one batch. check(model) gives a dictionary to print and log, for example the held-out loss.
    pile > 1 adds up the gradients of several batches before each step: a larger batch without the memory.
    """
    opt, first, log, recent, start = optimiser(model, rate), 0, [], [], time.time()
    warm = min(200, steps // 10) if warm is None else warm
    if point and point.exists():
        kept = torch.load(point, map_location=DEVICE, weights_only=True)
        model.load_state_dict(kept["model"])
        opt.load_state_dict(kept["opt"])
        first, log = kept["step"], kept["log"]
        print(f"  continuing from step {first}")
    model.train()
    for step in range(first, steps):
        for group in opt.param_groups:
            group["lr"] = schedule(step, steps, rate, warm)
        losses = []
        for part in range(pile):
            loss = loss_of(model, batches(step * pile + part), half)
            losses.append(loss.detach())
            (loss / pile).backward()
        mean_loss = torch.stack(losses).mean().item()
        if not math.isfinite(mean_loss):
            raise SystemExit(f"non-finite loss at step {step}: inspect the batches and rate")
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        opt.step()
        opt.zero_grad(set_to_none=True)
        recent.append(mean_loss)
        if (step + 1) % every == 0 or step + 1 == steps:
            row = {"step": step + 1, "train": round(float(np.mean(recent)), 4), "seconds": round(time.time() - start),
                   **(check(model) if check else {})}
            log.append(row)
            recent = []
            print("  " + "  ".join(f"{k} {v}" for k, v in row.items() if k != "sample"), flush=True)
            if point:                                     # written under another name first: a crash never leaves half a file
                torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "step": step + 1, "log": log,
                            **(extra or {})}, point.with_suffix(".part"))
                point.with_suffix(".part").replace(point)
    return log


def load(point: Path) -> TinyLLM:
    """Load a trusted checkpoint with the restricted weights-only loader."""
    kept = torch.load(point, map_location=DEVICE, weights_only=True)
    model = TinyLLM(Size(**kept["size"])).to(DEVICE)
    model.load_state_dict(kept["model"])
    return model.eval()


def write(model: TinyLLM, tok: Tokenizer, text: str, limit: int = 200, **how) -> str:
    """Continue one text until <|end|> or the limit."""
    ids = tok.encode(text) or [tok.special["<|end|>"]]    # an empty prompt starts a new story
    out = [o[0] for o in model.generate([ids], limit, tok.special["<|end|>"], **how)]
    return text + tok.decode([i for i in out if i != tok.special["<|end|>"]])


def find_rate(model: TinyLLM, data: np.ndarray, batch: int, half: bool, steps: int = 150) -> None:
    """Raise the rate from 0.00001 to 0.1 in equal ratios and watch the loss."""
    opt, smooth = optimiser(model, 1e-5), None
    for step in range(steps):
        rate = 1e-5 * (1e-1 / 1e-5) ** (step / (steps - 1))
        for group in opt.param_groups:
            group["lr"] = rate
        loss = loss_of(model, windows(data, batch, model.size.context, (0, step)), half)
        value = loss.item()
        if not math.isfinite(value):
            print("  non-finite loss: stop")
            break
        opt.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
        opt.step()
        smooth = value if smooth is None else 0.8 * smooth + 0.2 * value
        if step % 10 == 9:
            print(f"  rate {rate:.5f}  loss {smooth:.3f}", flush=True)
        if smooth > 12:
            print("  the loss has blown up: stop")
            break


def rehearsal_data():
    unique = list(dict.fromkeys(made_up(4000, np.random.default_rng(0))))
    train, valid = unique[:2800], unique[2800:3000]
    assert len(valid) == 200 and not set(train).intersection(valid)
    tok = Tokenizer.train(train, 512)
    return tok, train, valid


def rehearse(steps: int = 400, *, batch: int = 32, pile: int = 1, rate: float = 0.01,
             dim: int = 64, depth: int = 2) -> None:
    tok, train, valid = rehearsal_data()
    data, val = numbers(tok, train), numbers(tok, valid)
    size = Size(vocab=tok.size, dim=dim, depth=depth, heads=4, kv_heads=2, context=48)
    every = min(100, steps // 4)
    print(f"Rehearsal on {DEVICE}: steps={steps} depth={depth} dim={dim} peak={rate:g} "
          f"batch={batch} pile={pile} targets/update={batch * pile * size.context} save_every={every}")

    class PlannedStop(Exception):
        pass

    def run(keep: Path | None, stop_at: int | None = None) -> tuple[TinyLLM, list[dict]]:
        torch.manual_seed(0)
        model = TinyLLM(size).to(DEVICE)

        def batches(part: int):
            # Stop before the first microbatch of the next update.
            if stop_at is not None and part == stop_at * pile:
                raise PlannedStop
            return windows(data, batch, size.context, (0, part))

        def check(m: TinyLLM) -> dict:
            written = [write(m, tok, "", 48, seed=i) for i in range(30)]
            return {"held-out": round(held_out(m, val, size.context, 4, 32), 3), "consistent": f"{consistent(written):.0f}%"}
        log = fit(model, batches, steps, rate, keep, check, every=every, pile=pile,
                  warm=40, extra={"size": asdict(size)})
        return model, log

    print(f"{len(data):,} training tokens, vocabulary {tok.size}, {sum(p.numel() for p in TinyLLM(size).parameters()):,} "
          f"weights. A uniform guess scores {math.log(tok.size):.2f}.")
    model, straight = run(None)
    print(f"the same run again, interrupted at step {steps * 5 // 8}:")
    with TemporaryDirectory() as folder:
        point = Path(folder) / "rehearsal.pt"
        try:
            run(point, stop_at=steps * 5 // 8)
        except PlannedStop:
            print("  interrupted")
        _, continued = run(point)
    same = abs(straight[-1]["held-out"] - continued[-1]["held-out"]) < 0.002
    print(f"the interrupted run ends where the straight one did: {same}")
    print("a story from nothing:", write(model, tok, "", 48, seed=0))
    assert same, "Restart changed the validation loss"
    if (steps, batch, pile, rate, dim, depth) == (400, 32, 1, 0.01, 64, 2):
        assert straight[-1]["held-out"] < 1.0, "Check the reference run"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "find-rate", "train", "sample", "loss"])
    p.add_argument("text", nargs="?", default="")
    p.add_argument("--folder", type=Path, help="data folder for the larger run")
    p.add_argument("--steps", type=int, help="updates (rehearsal 400, train 4000)")
    p.add_argument("--batch", type=int, default=32)
    p.add_argument("--rate", type=float, help="peak rate (rehearsal 0.01, train 0.001)")
    p.add_argument("--pile", type=int, default=1, help="batches whose gradients are added up before one step")
    p.add_argument("--half", action="store_true", help="request BF16 autocast for the larger run on supported hardware")
    p.add_argument("--dim", type=int, help="model width (rehearsal 64, larger model 256)")
    p.add_argument("--depth", type=int, help="blocks (rehearsal 2, larger model 6)")
    p.add_argument("--temperature", type=float, help="sample command only")
    a = p.parse_args()
    small = a.command == "rehearse"
    if a.steps is None:
        a.steps = 400 if small else 4000
    if a.rate is None:
        a.rate = 0.01 if small else 0.001
    if a.dim is None:
        a.dim = 64 if small else 256
    if a.depth is None:
        a.depth = 2 if small else 6
    if min(a.batch, a.pile, a.steps, a.depth) < 1:
        p.error("Use positive batch, pile, step and depth counts")
    if not math.isfinite(a.rate) or a.rate <= 0:
        p.error("Use a positive finite peak rate")
    multiple = 8 if small else 16   # four or eight heads, each with pairs of rotary coordinates
    if a.dim < 1 or a.dim % multiple:
        p.error(f"Use a positive --dim divisible by {multiple}")
    if small:
        if a.half or a.folder is not None or a.temperature is not None or a.text:
            p.error("Rehearsal uses full precision, temporary files and fixed sampling. "
                    "Omit --half, --folder, --temperature and prompt text.")
        if a.steps < 4:
            p.error("Use at least four rehearsal steps for the restart check")
        return rehearse(a.steps, batch=a.batch, pile=a.pile, rate=a.rate, dim=a.dim, depth=a.depth)
    if a.folder is None:
        a.folder = Path("stories")
    if a.temperature is None:
        a.temperature = 0.8
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    point = a.folder / "base.pt"
    if a.command in ("sample", "loss"):
        model = load(point)
        if a.command == "sample":
            print(write(model, tok, a.text, temperature=a.temperature))
        else:
            val = np.memmap(a.folder / "val.bin", np.uint16, "r")
            loss = held_out(model, val, model.size.context, 50, half=a.half)
            print(f"held-out loss {loss:.3f}: on average the model gives the right token a chance of 1 in {math.exp(loss):.1f}")
        return
    torch.manual_seed(0)
    size = Size(vocab=tok.size, dim=a.dim, depth=a.depth)
    model = TinyLLM(size).to(DEVICE)
    data, val = (np.memmap(a.folder / f"{name}.bin", np.uint16, "r") for name in ("train", "val"))
    print(f"{len(data):,} training tokens, {sum(p.numel() for p in model.parameters()):,} weights, on {DEVICE}")
    if a.command == "find-rate":
        return find_rate(model, data, a.batch, a.half)

    def check(m: TinyLLM) -> dict:
        return {"held-out": round(held_out(m, val, size.context, half=a.half), 4), "sample": write(m, tok, "", 120, seed=0)}

    log = fit(model, lambda step: windows(data, a.batch, size.context, (0, step)), a.steps, a.rate, point, check,
              half=a.half, pile=a.pile, extra={"size": asdict(size)})
    (a.folder / "log.json").write_text(json.dumps(log, indent=1))
    print(log[-1]["sample"])


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### The loss does not move from 8.3

That is ln(4,096): the model knows nothing and is learning nothing. The rate is far too low, or the gradient never reaches the weights. Run `python model.py` first. Its sixth check trains on one batch, and if that works the model can learn.

### The loss falls and then jumps to `nan`

A non-finite mean or gradient norm stops the main loop before the update. Save the batch indices and last healthy checkpoint. Check targets, masks and the number of valid answers first. Replay in full precision, then at a smaller rate. A failure seen only with `--half` warrants checking numerical range and rounding. [Trace a failed run](/ai/llms/training-dynamics/#training-it-in-practice) to separate those explanations.

### The loss is flat

Step 4. Before you change anything, ask what the model has not learned yet, and whether your curve could show it. Then let it run for twice as long once, with the schedule planned for that length.

### Every step is slow

Measure before you change anything. `python budget.py measure --sizes m --half` takes half a minute. These are five settings of one training step, 32 rows of 256 tokens, measured in one sitting with nothing else running:

| Threads of PyTorch | Cores they may use | Arithmetic | Tokens a second |
| --- | --- | --- | --- |
| 3 | 3 | 16-bit, `--half` | 10,342 |
| 3 | 3 | 32-bit | 7,024 |
| 4 | 3 | 16-bit | 6,561 |
| 4 | 4 | 16-bit | 13,430 |
| 1 | 1 | 16-bit | 4,006 |

- **`--half` was worth half as much again**, 10,342 against 7,024, and the step needed 2.2 GB instead of 3.0. That is this processor. On another one it can be slower, which is why Stage 0 has you measure both.
- **More threads than cores is the expensive mistake.** In the third row PyTorch runs four threads and is allowed three cores. It loses 37% against the first row, with the same three cores. This happens by itself when another program holds a core, or in a container that shows more cores than it gives. PyTorch takes its number of threads from the machine. Set it yourself with `OMP_NUM_THREADS=3` before the command, and leave one core to the rest of the computer.
- **Cores do not add up.** Four cores are 3.4 times one, not 4.

Two warnings about these numbers. The real run of Step 7 got about 7,900 tokens a second from three cores, less than the first row, because the fourth core was busy with other work and all four share one memory. And this table was measured on a rented machine that was faster than the one behind the table of [Stage 0](/ai/capstone/the-plan/): the same setting gave 8,697 there and 13,430 here. Compare rows inside one table, and never your machine with ours.

### It runs out of memory

For a fresh run halve `--batch` and double `--pile`. This preserves targets per update. It changes which seeds group the windows, so record it as a different run. If the optimiser state alone fills memory, smaller batches cannot help.

## Where it shows up

- **Many pre-training runs** have these parts. A frontier run adds many machines and months, and its recipe still reads: AdamW, warm-up, a decaying rate, clipping, mixed precision, checkpoints. [Advanced Pre-training](/ai/llms/advanced-pre-training/) reads one such recipe.
- **Plateaus and sudden drops** are studied in their own right. Models that seem stuck for a long time and then generalise are one of the topics of [Interpretability and Safety](/ai/frontier/interpretability-and-safety/).
- **Range tests** for the learning rate are built into several training libraries under the name "learning rate finder".

## The papers

The optimiser, and the paper that asked how to divide a fixed budget between the size of a model and the amount of text.

{% include paper.html id="kingma-2014" %}

{% include paper.html id="hoffmann-2022" %}

## Limits

- **Limited evidence.** With the same initial weights, two rehearsal data orders gave 0.529 and 0.541. Repeat close comparisons across seeds and orders. The large-run numbers are historical measurements.
- **The pencil works only for the rehearsal.** For real stories you cannot compute the best possible loss, and there are thousands of details, so their steps blur into a slope. The stages are still there.
- **The order of learning** differed between two runs of the same model. Do not read a law into either.
- **Two machines, and not a third.** `--half` and the speeds of this page were measured on a server processor. On the graphics chip of an Apple M1 Max the same run, in 32 bits, took 7 minutes where the server took 69, and ended at a held-out loss of 1.708 against 1.711. There `--half` made training slower, not faster, and on that laptop's processor fifty times slower. Check BF16 support on your device and time both settings.
- **Less than one pass.** The real run sees 32.8 million tokens of a text of 69.9 million, drawn at random: 63% of the text is never shown and 8% more than once. These are approximate expected shares. Similar average losses can conceal copying. Measure the effect of repeating the same text separately.

## Check yourself

<details class="check">
<summary>Your loss has been flat at 2.1 for an hour. Name three different things that could be true, and one experiment for each.</summary>
<p>The model is as good as its size allows: train a larger one for the same time. The rate has decayed too far to learn the next thing: carry on at a higher rate, or plan a longer schedule. It is on a plateau and about to drop: wait, and watch a measure of what it has not learned yet, as the rehearsal watches consistency.</p>
</details>

<details class="check">
<summary>Why does the rate finder say to pick a rate below the one with the lowest loss?</summary>
<p>A point on the curve includes the effects of earlier steps and smoothing. A large rate may look good just before it destabilises the run. Start in the earlier region of sustained improvement and compare nearby fixed candidates on identical batches.</p>
</details>

<details class="check">
<summary>A colleague resumes a run by loading the weights and starting the schedule from step 0. What happens?</summary>
<p>Warmup starts over and the optimiser has lost its gradient history. A restart near the end of decay could soon take much larger steps than planned. It might improve or degrade the loss. To test recovery, compare the next batch, rate, update and weights against an uninterrupted run.</p>
</details>

<details class="check">
<summary>The continuation finishes at 0.364 in the terminal and 0.271 on the chart. Did one evaluation load the wrong weights?</summary>
<p>Both use the same weights. Random windows can hide the first mention of a fact and sample some passages repeatedly. Whole stories preserve the prefix and score each story once. For a direct comparison use the same inputs and the same scoring positions.</p>

</details>
