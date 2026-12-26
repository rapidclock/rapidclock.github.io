---
title: "Stage 4: Pre-training"
description: "Train the model on the stories with the loop that real laboratories use, at laptop size: a rate found by experiment, warm-up and decay, 16-bit arithmetic, save points you can trust, and a way to tell a finished model from a flat curve."
level: Advanced
time: 45 min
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

You start the run and watch the loss. This is the rehearsal, a model of 115,584 weights on made-up stories:

```text
106,857 training tokens, vocabulary 409, 115,584 weights. A model that knows nothing scores 6.01.
  step 100  train 1.7132  seconds 4  held-out 0.586  consistent 0%
  step 200  train 0.5817  seconds 9  held-out 0.565  consistent 7%
  step 300  train 0.5562  seconds 15  held-out 0.548  consistent 10%
  step 400  train 0.5395  seconds 21  held-out 0.542  consistent 7%
```

From 6.01 to 0.59 in a hundred steps, and then it crawls: 0.565, 0.548, 0.542. The curve has gone flat. Here is what the model writes:

> One day, Max took a yellow ball to the beach. But the hat got lost in the forest. Lily was sad. A cat found the red cake. Lily gave the bear a big hug.

Every sentence is good English. Max becomes Lily, the ball becomes a hat and then a cake, a cat finds it and a bear is thanked. In these stories the thing that is found should be the thing that was lost, and the model manages that in 7% of them.

Is it finished? Is this all that a model of this size can do, and you need a bigger one? Would more steps help, or a higher rate, or a lower one? On the real model each guess costs an hour.

**How do you run a training so that you know what its numbers mean, and can afford to be wrong?**

## Building the idea

### Step 1: Know the scale before you read it

A loss of 0.542 means nothing until you know what the numbers near it stand for.

**A reference point.** A uniform guess gives every token the same chance and scores the logarithm of the vocabulary, as in [Stage 3](/ai/capstone/the-model/). Here that is ln(409) = 6.01.

**The bottom** can be worked out for the rehearsal stories, because we wrote the grammar that makes them. A story is fixed by eight choices: 6 names, 6 animals, 6 things, 4 colours, 4 places, 3 openings, 2 middles, 2 endings. A model that knew the grammar perfectly would still have to guess those choices, and nothing else. In [nats](/ai/math/entropy-and-cross-entropy/) that is ln 6 + ln 6 + ln 6 + ln 4 + ln 4 + ln 12 = 10.6, a little less because a third of the stories never mention the place: 10.2. A story is 38.2 tokens on average, so **the best possible loss is 0.27 per token**.

**The middle.** Now picture a model that has the grammar and no memory. It writes a correct sentence and has forgotten it by the next. Such a model must guess the name again each of the three times it is said, the thing three times, the animal twice, the colour twice. That is 20.8 nats per story, or **0.54 per token**.

The run of the opening stopped at 0.542. It has learned how a story goes. It has not learned that a story is about someone.

The same pencil gives the worth of each detail, which you will need in Step 4:

| The model keeps | Guesses it saves | Loss per token falls by |
| --- | --- | --- |
| the thing, from "had a ball" to "found the ball" | 2 of 3, each ln 6 | 0.094 |
| the name | 2 of 3, each ln 6 | 0.094 |
| the animal | 1 of 2, ln 6 | 0.047 |
| the colour | 1 of 2, ln 4 | 0.036 |
| the place, said twice in one story of six | ln 4 in a sixth of the stories | 0.006 |

Real text has no grammar you can count. You still have the top, and other people's results on the same corpus as a rough bottom. And the idea carries over: a loss is a sum of things the model has and has not learned yet.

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

The honest note on this table: in the rehearsal, taking away the warm-up or the clipping changed nothing that we could measure, and decaying the norms too moved the final loss from 0.542 to 0.566, which is less than two runs differ when only their batches are drawn differently (see "Break it on purpose"). A model this small on text this simple forgives everything. The habits are there for the real run.

On the real model we ran the first 300 steps four times, on the same batches:

| The first 300 steps | Held-out loss after them | Steps with a gradient longer than 1 | Longest gradient |
| --- | --- | --- | --- |
| as `train.py` does them | 2.876 | 86 | 34.8 |
| no warm-up | 2.837 | 28 | 5.4 |
| no clipping | 2.884 | 91 | 5.4 |
| ten times the rate, 0.01 | 2.926 | 53 | 62.4 |

Nothing broke here either. Without the warm-up the model is even a little ahead, because it trained at the full rate from the first step: a climb over 200 steps gives away the rate of 100. Without clipping the run ends where the normal one does. On this model and this optimiser both habits are insurance, and in 300 steps we did not see the accident.

We did see what clipping is for. In the normal run the gradient at step 33 had a length of 34.8, forty times the usual 0.87, and was cut to 1. One run each, and 300 steps of 4,000: a spike late in a long run is exactly what these short runs cannot show.

### Step 3: Find the rate before the long run

The learning rate is the one setting that can waste the whole evening, and it can be found in three minutes. `python train.py find-rate` runs 150 steps while the rate climbs from 0.00001 to 0.1, and prints the loss as it goes.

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

After that the sweep does not end the way textbooks draw it. The loss falls again, down to 4.40 at a rate of 0.1, and nothing blows up. Do not read that as an invitation. A sweep keeps its weights, so every late rate profits from what the earlier ones learned. Clipping bounds every step, and ten steps at one rate are a short time to do damage. The last row of the table in Step 2 is the fairer test of a rate of 0.01: it ends at 2.93 after 300 steps, where 0.001 ends at 2.88. So a rate ten times too high costs a little on this model and breaks nothing early. We did not run it for 4,000 steps.

Pick a rate in the steep part, a factor of two or three below the lowest point. At the lowest point the loss has stopped falling, which means the rate is already too high. The default of `train.py` is 0.001.

In the rehearsal a rate ten times too high does not blow up. It costs time: after 100 steps the held-out loss is 1.26 where the right rate has 0.59, and it ends at 0.576.

### Step 4: Flat is not finished

Back to the question of the opening. We ran the rehearsal three ways.

| Run | Loss after 400 steps | Consistent stories | Loss at step 3,200 | Consistent |
| --- | --- | --- | --- | --- |
| 400 steps | 0.542 | 7% | | |
| 400 steps, then carried on at the rate it ended with | 0.542 | 7% | 0.359 | 100% |
| 3,200 steps, planned from the start | 0.559 | 20% | 0.353 | 100% |

The model was not too small, and it was not finished. It had not got there yet.

The way there is a staircase. For the second run we wrote 120 stories at every save point and counted, detail by detail, in how many of them it stays the same from its first mention to its last. We also measured the loss on whole held-out stories, each read from its first word, so that it can be compared with the pencil of Step 1.

| Steps | The model keeps | Loss on whole stories | By pencil |
| --- | --- | --- | --- |
| 400 | nothing reliably. The animal in 63% of stories | 0.517 | 0.544 for nothing, 0.497 with the animal |
| 800 to 1,600 | the thing and the animal | 0.408, 0.407, 0.409 | 0.403 |
| 2,000 to 2,800 | and the name | 0.317, 0.315, 0.313 | 0.309 |
| 3,000 to 3,200 | and the colour | 0.279 | 0.273 |

**Each plateau is a model that has learned everything of one kind and not yet found the next.** The loss sits within 0.01 of what the pencil says for the details it keeps. For 800 steps the curve did not move by more than 0.004, and then the name arrived within 300 steps and the loss fell by 0.09.

Two more things in these runs are worth the time it took to find them.

**The order is not fixed.** The run planned for 3,200 steps learned the same details in another order: the thing by step 600, the colour by 800, the name by 900, the animal by 1,200. It kept a high learning rate for longer and had everything but the place by step 1,200, where the other run needed 3,000. **The length of the schedule is part of the experiment.** Ending a run early and carrying on at its last low rate is not the same as planning a long run.

**The last step is invisible in the loss.** From step 1,200 the long run sits at 0.277 for 1,700 steps. Then, between steps 2,900 and 3,200, the place falls into line: stories in which somebody takes a kite to the park and loses it in the forest stop appearing. That is worth 0.006, about as much as the curve wobbles on its plateau. Only the count of stories shows it. The run ends at 0.271, and the pencil says 0.267 for a model that knows everything.

The loop itself prints higher numbers, 0.353 at the end. Its windows begin anywhere in the text, and the first tokens of a window are guessed without the start of their story. Same model, two instruments, 0.353 and 0.271. Before you compare two losses, check that they were measured the same way.

The authors of [TinyStories](https://arxiv.org/abs/2305.07759) saw stages of this kind in their models: grammar first, then consistency, then creativity.

### Step 5: Read what it writes

The 7% in the tables did more work than the loss. It exists because we knew what a good story must do and wrote a test for it: `consistent` in `data.py`.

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

The rehearsal proves it by pulling the plug on itself:

```text
the same run again, interrupted at step 250:
  step 100  train 1.7132  seconds 5  held-out 0.586  consistent 0%
  step 200  train 0.5817  seconds 11  held-out 0.565  consistent 7%
  interrupted
  continuing from step 200
  step 300  train 0.5562  seconds 5  held-out 0.548  consistent 10%
  step 400  train 0.5395  seconds 11  held-out 0.542  consistent 7%
the interrupted run ends where the straight one did: True
```

The same numbers to four decimals. With batches drawn from the clock, the same test says `False`.

### Step 7: The real run

```text
python train.py train --half
```

The numbers of our run: 69.9 million training tokens, 5,364,992 weights, 4,000 steps of 32 rows of 256 tokens. That makes 32.8 million tokens seen, in 69 minutes on three processor cores, about 7,900 tokens a second with the tests at the save points included.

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

- **"The loss has stopped falling, so training is done."** In the rehearsal it was flat for 800 steps and then fell by a fifth. Flat means that one kind of thing is learned.
- **"Lower loss, better stories."** Mostly, and the exceptions matter. At 0.542 the stories read well and were wrong. Decide what a good output is, and measure that too.
- **"A bigger model would fix it."** Check first whether the small one has stopped learning. Here it had not, and a bigger model would have been slower to tell you.
- **"Resuming is loading the weights."** And the optimiser, the step and the position in the data. Miss one and the continued run is a different run.
- **"The training loss tells me how good the model is."** It tells you how well the model does on text it has seen. Only the held-out loss, on stories set aside in Stage 1, speaks about new text.

## Try it yourself

{% include viz.html type="training-run" %}

Three recorded runs of the rehearsal model. Every point is a save point, with the story the model wrote at that moment and, on the right, the details it keeps through a story. The loss is the one on whole stories.

1. Press **Train** on "400 steps" and step through. Read each story. At which step would you have called it finished?
2. Choose **400 steps, then on at the last rate**. Each time the curve drops, which bar on the right has filled? Compare the drop with the table of Step 1.
3. The dashed green stairs are the pencil's loss for the details the model keeps. Find a save point where the measured loss is below the stairs. Which bar is half full there?
4. Choose **3,200 steps, planned from the start**. In which order does this run learn the details? At which step does the place arrive, and what does the curve do?

## Getting the data ready

- **One long row.** Stage 2 stored the corpus as one row of tokens, each story followed by `<|end|>`. A window of 256 tokens starts anywhere and usually runs across a story's end into the next.
- **Why not one story per row?** Stories differ in length, and rows of a batch must not. Padding the short ones to 256 would spend a third of every batch on nothing.
- **The price** is that a window often begins in the middle of a story, and its first tokens are predicted without knowing who the story is about. The model also learns something useful from it: after `<|end|>` a new story begins.
- **Held-out windows are fixed.** `held_out` always measures on the same 640 windows of the validation file. Two measurements differ only because the model differs.

## Build it by hand

The program is `train.py`: <a href="/assets/labs/llm/train.py" download>train.py</a>. It imports the three stages before it.

### Build 1: Batches

```python
def windows(data: np.ndarray, batch: int, context: int, seed: tuple) -> tuple[torch.Tensor, torch.Tensor]:
    """Random stretches of the token row. The target is the same stretch, one token later."""
    starts = np.random.default_rng(seed).integers(0, len(data) - context - 1, batch)
    rows = np.stack([data[i:i + context + 1] for i in starts]).astype(np.int64)
    return torch.from_numpy(rows[:, :-1]).to(DEVICE), torch.from_numpy(rows[:, 1:]).to(DEVICE)
```

The seed is whatever the caller passes, and the loop passes the step number.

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

`autocast` runs the forward pass in 16-bit numbers where that is safe. The scores are turned back into 32-bit before the loss, because the logarithm of a small probability needs the precision. Targets of −100 are skipped, which Stage 5 uses. A `prefix` is a picture, in Stage 8.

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
        for part in range(pile):
            loss = loss_of(model, batches(step * pile + part), half)
            (loss / pile).backward()
        if not math.isfinite(loss.item()):
            raise SystemExit(f"the loss is {loss.item()} at step {step}: lower the learning rate")
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        opt.zero_grad(set_to_none=True)
        recent.append(loss.item())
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

`pile` adds up the gradients of several small batches before one step. A batch of 8 piled four times moves the weights like a batch of 32 and needs the memory of 8. `check` is any function of the model. Whatever it returns is printed and logged.

### Build 5: Open a save point, and write

```python
def load(point: Path) -> TinyLLM:
    """Open a save point. weights_only refuses anything but plain numbers, so the file cannot run code."""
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

`weights_only=True` makes PyTorch refuse anything in the file that is not plain numbers. A model file from a stranger can otherwise run code on your machine when you open it, and [Stage 7](/ai/capstone/safeguards/) shows that happening.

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
        opt.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        smooth = loss.item() if smooth is None else 0.8 * smooth + 0.2 * loss.item()
        if step % 10 == 9:
            print(f"  rate {rate:.5f}  loss {smooth:.3f}", flush=True)
        if not math.isfinite(loss.item()) or smooth > 12:
            print("  the loss has blown up: stop")
            break
```

### Build 7: Rehearse, and pull the plug

This rehearsal tests recovery. Its tokenizer sees all 3,000 generated stories, including the 200 withheld from weight updates. Treat the printed loss as a check on the loop. For a clean estimate on new text, split and remove overlaps first, train the tokenizer on the training side alone and freeze it. Expect the vocabulary and reference losses to change.

```python
def rehearse(steps: int = 400) -> None:
    stories = made_up(3000, np.random.default_rng(0))
    tok = Tokenizer.train(stories, 512)
    data, val = numbers(tok, stories[:2800]), numbers(tok, stories[2800:])
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=48)
    point = Path("rehearsal.pt")
    point.unlink(missing_ok=True)

    def run(keep: Path | None, stop_at: int | None = None) -> tuple[TinyLLM, list[dict]]:
        torch.manual_seed(0)
        model = TinyLLM(size).to(DEVICE)

        def batches(step: int):
            if step == stop_at:
                raise KeyboardInterrupt                   # somebody closes the laptop
            return windows(data, 32, size.context, (0, step))

        def check(m: TinyLLM) -> dict:
            written = [write(m, tok, "", 48, seed=i) for i in range(30)]
            return {"held-out": round(held_out(m, val, size.context, 4, 32), 3), "consistent": f"{consistent(written):.0f}%"}
        log = fit(model, batches, steps, 1e-2, keep, check, every=steps // 4, warm=40, extra={"size": asdict(size)})
        return model, log

    print(f"{len(data):,} training tokens, vocabulary {tok.size}, {sum(p.numel() for p in TinyLLM(size).parameters()):,} "
          f"weights. A model that knows nothing scores {math.log(tok.size):.2f}.")
    model, straight = run(None)
    print(f"the same run again, interrupted at step {steps * 5 // 8}:")
    try:
        run(point, stop_at=steps * 5 // 8)
    except KeyboardInterrupt:
        print("  interrupted")
    _, continued = run(point)
    point.unlink()
    same = abs(straight[-1]["held-out"] - continued[-1]["held-out"]) < 0.002
    print(f"the interrupted run ends where the straight one did: {same}")
    print("a story from nothing:", write(model, tok, "", 48, seed=0))
    assert same and straight[-1]["held-out"] < 1.0
```

### Check it

1. `python train.py` prints the two runs of the opening and Step 6, and one story. It takes about a minute. Our losses were the same with PyTorch on one thread and on four. The story was not: the same seed wrote the yellow ball of the opening on one thread, and a green boat and a yellow hat on four. A sum of floating-point numbers depends on the order of adding, the order depends on the number of threads, and training magnifies the last digit. Two runs on one machine with the same setting agreed word for word.
2. `python train.py find-rate --half`, then `python train.py train --half`. Leave `--half` out on an Apple M1, where it made training slower ([Stage 0](/ai/capstone/the-plan/)), and on an older graphics card. Stop it with Ctrl-C whenever you like, and give the same command to continue.
3. `python train.py sample "Once upon a time"` and `python train.py loss`.

**Break it on purpose.** All on the rehearsal, a minute each.

1. In `rehearse`, draw the batches from the clock: replace `(0, step)` by `(time.time_ns() % 1000, step)`. The last line becomes `the interrupted run ends where the straight one did: False`, and the program stops. Look at the two final losses as well. Ours were 0.451 and 0.565: the same model, the same settings, other batches. Remember that spread whenever two runs are compared.
2. In `fit`, delete the line `opt.load_state_dict(kept["opt"])`. The continued run reports 0.5628 at step 300 where the straight run has 0.5562. A small stumble here. On a large model it is a visible kink in the curve, each time you resume.
3. In `optimiser`, give the second group `"weight_decay": decay` as well. The run ends at 0.566 and not at 0.542. Is that the decay? After break-it 1 you know that you cannot tell from one run.
4. In `rehearse`, raise the rate from `1e-2` to `1e-1`. After 100 steps the held-out loss is 1.261.

### Take it further

1. Run `python train.py rehearse --steps 3200` and find the step at which the stories become consistent. Then give the rehearsal model 4 blocks instead of 2. Does consistency come sooner? The TinyStories authors found that depth helps a model keep to the plot.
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

import numpy as np
import torch
import torch.nn.functional as F

from data import consistent, made_up
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer, numbers


def windows(data: np.ndarray, batch: int, context: int, seed: tuple) -> tuple[torch.Tensor, torch.Tensor]:
    """Random stretches of the token row. The target is the same stretch, one token later."""
    starts = np.random.default_rng(seed).integers(0, len(data) - context - 1, batch)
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
        for part in range(pile):
            loss = loss_of(model, batches(step * pile + part), half)
            (loss / pile).backward()
        if not math.isfinite(loss.item()):
            raise SystemExit(f"the loss is {loss.item()} at step {step}: lower the learning rate")
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        opt.zero_grad(set_to_none=True)
        recent.append(loss.item())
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
    """Open a save point. weights_only refuses anything but plain numbers, so the file cannot run code."""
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
        opt.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        smooth = loss.item() if smooth is None else 0.8 * smooth + 0.2 * loss.item()
        if step % 10 == 9:
            print(f"  rate {rate:.5f}  loss {smooth:.3f}", flush=True)
        if not math.isfinite(loss.item()) or smooth > 12:
            print("  the loss has blown up: stop")
            break


def rehearse(steps: int = 400) -> None:
    stories = made_up(3000, np.random.default_rng(0))
    tok = Tokenizer.train(stories, 512)
    data, val = numbers(tok, stories[:2800]), numbers(tok, stories[2800:])
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=48)
    point = Path("rehearsal.pt")
    point.unlink(missing_ok=True)

    def run(keep: Path | None, stop_at: int | None = None) -> tuple[TinyLLM, list[dict]]:
        torch.manual_seed(0)
        model = TinyLLM(size).to(DEVICE)

        def batches(step: int):
            if step == stop_at:
                raise KeyboardInterrupt                   # somebody closes the laptop
            return windows(data, 32, size.context, (0, step))

        def check(m: TinyLLM) -> dict:
            written = [write(m, tok, "", 48, seed=i) for i in range(30)]
            return {"held-out": round(held_out(m, val, size.context, 4, 32), 3), "consistent": f"{consistent(written):.0f}%"}
        log = fit(model, batches, steps, 1e-2, keep, check, every=steps // 4, warm=40, extra={"size": asdict(size)})
        return model, log

    print(f"{len(data):,} training tokens, vocabulary {tok.size}, {sum(p.numel() for p in TinyLLM(size).parameters()):,} "
          f"weights. A model that knows nothing scores {math.log(tok.size):.2f}.")
    model, straight = run(None)
    print(f"the same run again, interrupted at step {steps * 5 // 8}:")
    try:
        run(point, stop_at=steps * 5 // 8)
    except KeyboardInterrupt:
        print("  interrupted")
    _, continued = run(point)
    point.unlink()
    same = abs(straight[-1]["held-out"] - continued[-1]["held-out"]) < 0.002
    print(f"the interrupted run ends where the straight one did: {same}")
    print("a story from nothing:", write(model, tok, "", 48, seed=0))
    assert same and straight[-1]["held-out"] < 1.0


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "find-rate", "train", "sample", "loss"])
    p.add_argument("text", nargs="?", default="")
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--steps", type=int, default=4000)
    p.add_argument("--batch", type=int, default=32)
    p.add_argument("--rate", type=float, default=1e-3)
    p.add_argument("--pile", type=int, default=1, help="batches whose gradients are added up before one step")
    p.add_argument("--half", action="store_true", help="16-bit arithmetic: faster on recent NVIDIA cards and server CPUs")
    p.add_argument("--dim", type=int, default=256)
    p.add_argument("--depth", type=int, default=6)
    p.add_argument("--temperature", type=float, default=0.8)
    a = p.parse_args()
    if a.command == "rehearse":
        return rehearse(400 if a.steps == 4000 else a.steps)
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

The loop stops with "lower the learning rate". Do that, by a factor of three. If it happens only with `--half`, a number overflowed in 16 bits: run without it and compare.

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

Halve `--batch` and double `--pile`. The steps are the same steps, and take a little longer.

## Where it shows up

- **Every pre-training run** has these parts. A frontier run adds many machines and months, and its recipe still reads: AdamW, warm-up, a decaying rate, clipping, mixed precision, checkpoints. [Advanced Pre-training](/ai/llms/advanced-pre-training/) reads one such recipe.
- **Plateaus and sudden drops** are studied in their own right. Models that seem stuck for a long time and then generalise are one of the topics of [Interpretability and Safety](/ai/frontier/interpretability-and-safety/).
- **Range tests** for the learning rate are built into several training libraries under the name "learning rate finder".

## The papers

The optimiser, and the paper that asked how to divide a fixed budget between the size of a model and the amount of text.

{% include paper.html id="kingma-2014" %}

{% include paper.html id="hoffmann-2022" %}

## Limits

- **One run of each.** Every comparison on this page is between single runs. Two 400-step rehearsals that differed only in their batches ended at 0.451 and 0.565, so small differences between rows of our tables mean nothing. The staircase is another matter: it shows in every run we made.
- **The pencil works only for the rehearsal.** For real stories you cannot compute the best possible loss, and there are thousands of details, so their steps blur into a slope. The stages are still there.
- **The order of learning** differed between two runs of the same model. Do not read a law into either.
- **Two machines, and not a third.** `--half` and the speeds of this page were measured on a server processor. On the graphics chip of an Apple M1 Max the same run, in 32 bits, took 7 minutes where the server took 69, and ended at a held-out loss of 1.708 against 1.711. There `--half` made training slower, not faster, and on that laptop's processor fifty times slower. On an NVIDIA card it should help; we could not test one.
- **Less than one pass.** The real run sees 32.8 million tokens of a text of 69.9 million, drawn at random: 63% of the text is never shown and 8% more than once. Its training loss and its held-out loss agree for that reason, and nothing on this page says what happens when a model goes over the same text five or fifty times. There the two columns part, and that is where dropout, weight decay and stopping early earn their place.

## Check yourself

<details class="check">
<summary>Your loss has been flat at 2.1 for an hour. Name three different things that could be true, and one experiment for each.</summary>
<p>The model is as good as its size allows: train a larger one for the same time. The rate has decayed too far to learn the next thing: carry on at a higher rate, or plan a longer schedule. It is on a plateau and about to drop: wait, and watch a measure of what it has not learned yet, as the rehearsal watches consistency.</p>
</details>

<details class="check">
<summary>Why does the rate finder say to pick a rate below the one with the lowest loss?</summary>
<p>The finder raises the rate while it trains. The loss keeps falling as long as the rate still helps. At the lowest point it has stopped falling, so the rate has just become too large. The useful rates are those where it was falling fastest, a little earlier.</p>
</details>

<details class="check">
<summary>A colleague resumes a run by loading the weights and starting the schedule from step 0. What happens?</summary>
<p>The rate climbs through the warm-up again and then sits near its peak, far above where the interrupted run had it. A well-trained model is shaken up by steps that large and loses some of what it had learned. The optimiser's averages are empty as well, so its first steps are badly scaled.</p>
</details>

<details class="check">
<summary>The pencil says 0.27 for a perfect model. The loop prints 0.353 at the end of the long run. How much of the difference is the model's fault?</summary>
<p>Very little. Measured on whole stories the same model scores 0.271, against 0.267 by pencil. The loop's windows begin in the middle of stories, and the first tokens of a window must be guessed without knowing the name, the thing or the colour. That costs about 0.08 and says nothing about the model.</p>
</details>
