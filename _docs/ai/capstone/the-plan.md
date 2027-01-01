---
title: "Stage 0: The Plan"
description: "Before any code: what a laptop can train in an evening, why the same model that fails on Wikipedia succeeds on children's stories, how to size a model with a pencil and a stopwatch, and the thirteen stages ahead."
level: Advanced
time: 30 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/llms/model-pre-training/
  - /ai/llms/training-data/
  - /ai/frontier/modern-transformer-stack/
next:
  - /ai/capstone/the-data/
papers:
  - lee-2025
---

## The problem

You want to build a language model yourself, all of it, and talk to it at the end. The models you use every day have hundreds of billions of weights and were trained on trillions of tokens. You have a laptop and an evening.

The obvious plan is the same recipe, smaller. Take a modern transformer with 5.4 million weights and train it on Wikipedia. We did that: the model of [Stage 3](/ai/capstone/the-model/), the loop of [Stage 4](/ai/capstone/pre-training/), 4,000 steps, 33 million tokens, 86 minutes on three processor cores. It writes:

> Previously, it is now a flat area of the Cornish island of Geraldo, New York, which was built in 1886. It was the only city of York in the county.

It has the sound of an encyclopedia and none of the sense. Its loss on held-out text went from 4.98 after 250 steps to 4.13 after 1,000 and 3.53 at the end, which means that it gives the right next token a chance of 1 in 34 on average.

Nothing is broken. The model passes its six checks, and the loss falls as it should. **The text asks too much.** To guess the next word of an encyclopedia you have to know the world, and five million weights cannot hold the world.

More time does not rescue the plan. The last thousand steps, a quarter of the run, lowered the loss by 0.08.

**What can a laptop train in an evening that works, and how do you find out before you spend the evening?**

## Building the idea

### Step 1: Three numbers

Every training run is three numbers. **Weights**: how much the model can hold. **Tokens seen**: how much text passes through it. **Seconds**: what you can afford. Your machine ties them together with a fourth, its speed, in tokens per second for a given model. That one you measure.

`budget.py` times real training steps for four sizes of the capstone's model. On our machine, which is four cores of a server processor and no graphics card, with `--half`, which was the faster there:

| Size | Width | Blocks | Weights | Memory | Tokens a second | Seen in 3 hours | Tokens per weight |
| --- | --- | --- | --- | --- | --- | --- | --- |
| xs | 128 | 4 | 1,250,432 | 1.5 GB | 18,764 | 203 million | 162 |
| s | 192 | 6 | 3,221,952 | 2.0 GB | 10,518 | 114 million | 35 |
| m | 256 | 6 | 5,364,992 | 2.2 GB | 8,697 | 94 million | 18 |
| l | 384 | 8 | 14,555,520 | 3.2 GB | 5,083 | 55 million | 4 |

And on the graphics chip of an Apple M1 Max laptop, without `--half`, which was the faster there:

| Size | Tokens a second | Seen in 3 hours | Tokens per weight |
| --- | --- | --- | --- |
| xs | 262,811 | 2,838 million | 2,270 |
| s | 129,411 | 1,398 million | 434 |
| m | 89,033 | 962 million | 179 |
| l | 41,862 | 452 million | 31 |

The last column is the one to read. A model learns from text, and a model with many weights and little text has nothing to fill them with. The best-known measurement of the balance is the [Chinchilla](/ai/llms/advanced-pre-training/) study, which found about **20 tokens of text per weight** for large models on web text. Those models are thousands of times the size of ours, so take the 20 as a signpost. It still says something: in three hours the `l` model would see 4 tokens per weight and stay half empty, and the `xs` model would see 162 and be full long before the end. On the laptop, ten times faster for `m`, three hours would give `l` 31 tokens per weight, and the choice would move up a size. We kept `m` on both machines, so that every later page holds for both.

The capstone uses `m`. We checked the choice with one hour of one processor core for each of three sizes, on the stories of Stage 1, with the loop of Stage 4:

| Size | Weights | Steps in the hour | Tokens seen | Tokens for each weight | Held-out loss |
| --- | --- | --- | --- | --- | --- |
| xs | 1,250,432 | 3,285 | 26.9 million | 21.5 | 2.048 |
| s | 3,221,952 | 1,845 | 15.1 million | 4.7 | 2.011 |
| m | 5,364,992 | 1,313 | 10.8 million | 2.0 | 2.053 |

Three models, a factor of four in size, and they end within 0.04 of each other. The small one made up in steps what it lacked in weights. Each is a single run, so do not read a winner into the second decimal.

What the table does say: **for a fixed hour the size hardly mattered, and the hour mattered a great deal.** The same `m` with three cores for 69 minutes, which is about three times the work, ends at 1.71 in Stage 4. We chose `m` because it still had the most room left when the hour was over: it had seen 2 tokens for each weight where `xs` had seen 21. We did not give `xs` and `s` the longer run, so we cannot tell you what they would have reached.

After their hour all three write stories of the same kind. This is `m`:

> Once upon a time, in a small town, there was a boy named Tim. Tim had a toy car that he liked to play with. One day, Tim wanted to play with his toy car. He put the car on his car and ran to the park.

### Step 2: Where the weights sit

You can count the weights of a transformer with a pencil, and it is worth doing once, because it shows where they go. For width 256, six blocks and a vocabulary of 4,096:

- **Embedding:** one row of 256 numbers per token. 4,096 × 256 = 1,048,576. The output layer reuses the same table, so it costs nothing more.
- **Attention:** per block, a 256 × 256 matrix for the queries, one for writing the result back, and two half-size ones for keys and values. 196,608 per block, 1,179,648 in all.
- **MLP:** per block, 256 numbers go up to two halves of 680 and come back down. 522,240 per block, 3,133,440 in all.
- **Norms:** 13 rows of 256.

That is 5,364,992: a fifth in the embedding, a fifth in attention, the rest in the MLPs.

Now take the vocabulary that GPT-2 used, 50,257 tokens. Nothing else changes, and the model has 17,182,208 weights, **75% of them in the embedding**. Three quarters of the model would be a table of words, most of which never occur in children's stories. We measured that model too: it trains at 2,385 tokens a second where ours does 8,697, and needs 7.5 GB of memory where ours needs 2.2. This is why [Stage 2](/ai/capstone/the-tokenizer/) builds its own vocabulary of 4,096. The authors of [SimpleStories](https://arxiv.org/abs/2504.09184) measured the same choice on their largest model, twelve blocks of width 512: the small vocabulary raised the judged coherence of the stories by 26.7 points out of 100. Their 5-million-weight model is almost identical to ours, but the comparison was not made on it.

### Step 3: Shrink the world, keep the method

If the text asks too much, change the text. In 2023 Eldan and Li had GPT-3.5 and GPT-4 write stories in the words that a three-year-old knows. Models of a few million weights trained on these [TinyStories](https://arxiv.org/abs/2305.07759) write fluent paragraphs in which the plot holds together, which no model of that size had done before.

It is tempting to conclude that small models need baby talk. The paper at the end of this page tested that and found otherwise. Stories with the vocabulary of a graduate admission test were learned just as well, as long as they followed the same recipes. What matters is **how predictable the text is**, and that can be measured before any training.

[Stage 1](/ai/capstone/the-data/) has a measure of it: of every hundred runs of three words, how many have not occurred earlier in the file?

| Text | New three-word runs per hundred |
| --- | --- |
| Wikipedia | 85.8 |
| TinyStories | 47.4 |
| Captions of photographs | 19.7 |
| The made-up stories of the rehearsals | 0.6 |

In Wikipedia nearly everything is said for the first time. In the stories every second run has been there before. A small model has a chance only where the text keeps coming back to what it has seen.

The corpus of the capstone is **TinyStories, in its second version, written by GPT-4 alone**. We also looked at these:

| Corpus | For it | Against it |
| --- | --- | --- |
| TinyStories V2 | the corpus every small-model paper reports on; a model of our size is known to work | formulaic, some damaged or violent stories, no labels. Stage 1 deals with all three |
| [SimpleStories](https://arxiv.org/abs/2504.09184) | cleaner, more varied, every story labelled with its topic and style, MIT licence | newer, fewer results to compare with. Its labels make a second corpus of one topic easy to build |
| Wikipedia | real knowledge | the opening of this page |
| Your own notes or chats | it would be yours | far too little text. [Stage 9](/ai/capstone/make-it-yours/) shows what a small set of examples can do on top of a trained model, and what it costs |

The training file is 2.2 gigabytes and the official validation file 22 megabytes. The dataset card states the licence as `cdla-sharing-1.0`. We train on the first 300 megabytes: 384,130 stories as they arrive, 359,952 after the cleaning of Stage 1, 70 million tokens with the tokenizer of Stage 2. If the rest of the file is like that slice, it holds about 2.7 million stories.

### Step 4: Say what "works" means before you start

A project like this fails quietly when nobody wrote down what the result should do. These are the checkpoints, and each has a test that a program runs.

| After stage | The model must | Measured by |
| --- | --- | --- |
| 4 | write stories that are fluent and keep to their plot | held-out loss, and the tests of Stage 6 |
| 5 | answer four kinds of request in a chat, greet, and say that it does not know about the world outside its stories | requests in wordings it never trained on |
| 7 | decline to write violent stories, also when pushed | an attack campaign, and what it costs in wrongly declined requests |
| 8 | say what is in a photograph | the same test on a twin that cannot see |

And this is what the model of these checkpoints will not do, whatever you ask it: know facts, add numbers, write code, or hold a long conversation. Stages 11 and 12 come back to the first two: the model learns to write out the working of small sums, then to look things up and call a calculator. It is a small model of a small world. The point of building it is that every engineering problem of the large ones turns up on the way, at a size where you can try the fix and see the result in minutes.

### Step 5: The road

One program per stage. Each runs a **rehearsal** on made-up data when you start it without arguments, which takes seconds to a minute and needs no downloads. Read a stage, run its rehearsal, break it as the page suggests, and then run it on the real data.

| Stage | Program | You end with |
| --- | --- | --- |
| 0 | <a href="/assets/labs/llm/budget.py" download>budget.py</a> | a model size that fits your machine and your evening |
| 1 [The Data](/ai/capstone/the-data/) | `data.py` | clean training, validation and test files, with planted secrets for a later test |
| 2 [The Tokenizer](/ai/capstone/the-tokenizer/) | `tokenizer.py` | a vocabulary of 4,096 that text cannot use to forge a special token |
| 3 [The Model](/ai/capstone/the-model/) | `model.py` | a 2026 transformer that passes six checks |
| 4 [Pre-training](/ai/capstone/pre-training/) | `train.py` | a model that writes stories |
| 5 [Chat](/ai/capstone/chat/) | `chat.py` | a chat in your terminal |
| 6 [Testing](/ai/capstone/testing/) | `evaluate.py` | numbers with error bars, and a list of what it cannot do |
| 7 [Safeguards](/ai/capstone/safeguards/) | `safety.py` | refusals, a guard, and an attack campaign against both |
| 8 [Eyes](/ai/capstone/eyes/) | `eyes.py` | a model that describes photographs |
| 9 [Make It Yours](/ai/capstone/make-it-yours/) | `adapt.py` | a specialised version, and a file a quarter of the size |
| 10 [Experts](/ai/capstone/experts/) | `experts.py` | a model with eight experts in every block, and a measurement of what they buy at this size |
| 11 [Thinking Before Answering](/ai/capstone/thinking/) | `thinking.py` | a model that writes out its working, a test of whether the working is why it answers, and a judge that teaches |
| 12 [Books and Tools](/ai/capstone/books-and-tools/) | `tools.py` | a model that looks things up and calls a calculator, and what it believes when they lie |

The techniques are the ones the track has taught, each at the place where it earns its keep:

| Technique | Stage | Taught in |
| --- | --- | --- |
| Byte-pair encoding with reserved special tokens | 2 | [Tokenization](/ai/transformers/tokenization/) |
| RMSNorm before each layer, rotary positions, SwiGLU, grouped-query attention, tied embedding | 3 | [The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/) |
| A cache of keys and values for fast generation | 3 | [Efficient Inference](/ai/frontier/efficient-inference/) |
| AdamW, warm-up and cosine decay, clipping, 16-bit arithmetic, piled-up gradients | 4 | [Advanced Pre-training](/ai/llms/advanced-pre-training/) |
| A chat format, and a loss on the replies only | 5 | [From Base Model to Assistant](/ai/llms/base-model-to-assistant/) |
| Tests with error bars and a model that must fail | 6 | [Evaluating LLMs](/ai/llms/evaluating-llms/) |
| Trained refusals, a probe as a guard, red-teaming, memorised secrets | 7 | [Safety Engineering](/ai/safety/) |
| A frozen vision encoder and a small projector | 8 | [Vision-Language Models](/ai/multimodal/vision-language-models/) |
| LoRA, merging, 8-bit weights | 9 | [Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/) |
| Experts and a router, balanced by a fine or by a bias, with a fixed number of seats | 10 | [Mixture of Experts](/ai/frontier/mixture-of-experts/) |
| Written working, votes, a checker, room to think, learning from a judge | 11 | [Reasoning Models](/ai/frontier/reasoning-models/) |
| A search over a book, a calculator, calls in the chat format, an agent loop | 12 | [Retrieval](/ai/llms/retrieval-augmented-generation/), [Tools and Agents](/ai/llms/tools-and-agents/) |

Three ideas of the largest models come last, because each is easier to judge once the model of Stages 1 to 9 exists and can be compared with. [Mixture of experts](/ai/frontier/mixture-of-experts/) pays only at a scale we do not have, so Stage 10 measures how little it pays here and works out where it starts to pay. [Reasoning](/ai/frontier/reasoning-models/) before answering is Stage 11, and [retrieval](/ai/llms/retrieval-augmented-generation/) and [tools](/ai/llms/tools-and-agents/), which are systems around a model, are Stage 12.

### Step 6: What you need

- **Python 3.10 or later**, in a virtual environment of its own, and two packages. With [uv](https://docs.astral.sh/uv/): `uv venv`, `uv pip install torch numpy`, then `source .venv/bin/activate`. Without it: `python3 -m venv .venv`, `source .venv/bin/activate`, then `pip install torch numpy`. On Windows the middle step is `.venv\Scripts\activate`. Many systems now refuse `pip install` outside such an environment, and they are right to. Stage 8 also needs `pillow`.
- **The thirteen programs in one folder.** Each stage page has its file, and later files import earlier ones. Stages 11 and 12 also have a small trained model each for their rehearsals, `thinking.pt` and `tools.pt`, which go in the same folder.
- **Memory:** 4 GB free for the `m` model. **Disk:** about 1 GB for the stories and everything made from them. Stage 8 adds 2.6 GB for the photos, their stored vectors and the vision network.
- **Time:** the rehearsals of all stages together take about six minutes. The real runs are a weekend more than an evening: Stages 1 to 9 add up to about seven hours on our server. On the laptop, Stages 1 to 7 took 20 minutes, and Stages 10 to 12 about ten hours. Every long run can be stopped and continued, except learning from a judge in Stage 11, which starts again.

What the real commands cost on our server, four processor cores and no graphics card, and on the graphics chip of an M1 Max laptop. On the laptop every command ran without `--half`, because `--half` is slower on that chip (Check it):

| Stage | Command | Server: cores | Server: minutes | M1 Max: minutes |
| --- | --- | --- | --- | --- |
| 1 | `data.py prepare` | 1 | 2 | 1 |
| 2 | `tokenizer.py train` and `encode` | 1 | 1 | under 1 |
| 4 | `train.py find-rate --half` | 3 | 3 | under 1 |
| 4 | `train.py train --half` | 3 | 69 | 7 |
| 5 | `chat.py build` and `tune --half` | 3 | 26 | 3 |
| 6 | `evaluate.py loss`, `obey`, `canaries`, `read` | 3 | 6 | 1 |
| 6 | `evaluate.py copied` | 3 | 44 | 4 |
| 7 | `safety.py probe`, `attack`, `undo` | 3 | 19 | 3 |
| 8 | `eyes.py train --half`, then `evaluate` | 2 | 62 | not run |
| 8 | the same with `--blind` | 2 | 62 | not run |
| 9 | `adapt.py tune --half` | 1 | 26 | not run |
| 9 | `adapt.py compare --steps 300 --half` | 1 | 97 | not run |
| 10 | `experts.py train`, 21 runs | | not run | 380 |
| 11 | `thinking.py teach` and `test`, 12 runs | | not run | 89 |
| 11 | `thinking.py more` and `faithful` | | not run | 6 |
| 11 | `thinking.py reward`, 3 runs | | not run | 84 |
| 12 | `tools.py teach` and `test`, 4 runs | | not run | 69 |

Stages 10 to 12 ran only on the laptop, mostly two or three runs at a time on its graphics chip, which slowed each of them: their minutes add up to ten and a half hours, done in five and a half. Stages 8 and 9 were not run there, because they need the photos and the recipes, which we did not download again.

Pre-training is the famous hour, and it is a sixth of the total on the server. Count the rows that train nothing new: the copying test, the blind twin and the comparison take three and a half hours between them. **Most of the time went into finding out what we had.** Plan for that, and do not cut it: each of those three rows changed what a later page says.

`model.py` uses an NVIDIA graphics card if PyTorch finds one, then an Apple chip, then the processor. **We tested the processor and an Apple chip, not an NVIDIA card.** On the graphics chip of the M1 Max, the training and testing of Stages 4 to 7 ran six to twelve times faster than on the server, and `--half` made them slower. On an NVIDIA card the programs should run, and `--half` should help. Measure with `budget.py` before you believe either, and tell `train.py` nothing about `--half` until you have.

## What people get wrong

- **"A small model needs old techniques."** The model here has the same parts as the large ones of 2026. What is scaled down is the world it reads about.
- **"More weights, better model."** Only with the text to fill them. In a fixed evening the larger model sees less.
- **"It works because the words are easy."** It works because the text is predictable. Hard words in predictable stories are learned just as well.
- **"If it writes a good story, it understands stories."** It has learned one kind of text. Ask it for anything else and it fails, as the paper below measured and as you will in Stage 6.
- **"I will choose the size when I see how training goes."** Then you pay for the choice with an evening. Two minutes of `budget.py` tell you most of it.

## Try it yourself

{% include viz.html type="llm-budget" %}

The speeds and memory are the ones we measured. The factor for your machine comes from running `python budget.py measure`, once without and once with `--half`, and dividing the faster of your two speeds by ours. Ours were measured with `--half`: without it, our own server does 4,851 tokens a second for `m` and would look half as fast as itself.

1. Choose **m**, 3 hours. How many tokens per weight does it see? Now choose **l**. How many hours would `l` need for the same number?
2. Switch the vocabulary to 50,257. Where do the weights sit now, and what happens to the speed?
3. Your machine is three times as fast as ours. Which size would you train in one hour?
4. Find a setting where the model sees the whole corpus more than three times. Why might that be a waste? [Stage 6](/ai/capstone/testing/) answers with a measurement: of four sentences planted 1, 4, 16 and 64 times in the real training text, only the one planted 64 times makes its secret digits the model's first choice.

## Build it by hand

The program of this stage is <a href="/assets/labs/llm/budget.py" download>budget.py</a>. It imports `model.py` from Stage 3: download <a href="/assets/labs/llm/model.py" download>that file</a> too, and read it later.

### Build 1: Count with a pencil

```python
import argparse
import sys
import time

import torch

from model import DEVICE, Size, TinyLLM


SIZES = {                                  # name: width, blocks, heads, sets of keys and values
    "xs": (128, 4, 4, 2),
    "s": (192, 6, 6, 3),
    "m": (256, 6, 8, 4),
    "l": (384, 8, 8, 4),
}


STORIES = 70_000_000                       # tokens in the slice of the corpus that the capstone trains on


def size_of(name: str, vocab: int = 4096, context: int = 256) -> Size:
    dim, depth, heads, kv_heads = SIZES[name]
    return Size(vocab=vocab, dim=dim, depth=depth, heads=heads, kv_heads=kv_heads, context=context)


def weights(s: Size) -> dict[str, int]:
    """Count the weights with a pencil. No model is built."""
    each = s.dim // s.heads                               # numbers per attention head
    hidden = 8 * round(s.dim * 8 / 3 / 8)                 # the middle of the MLP: 8/3 of the width, rounded to a multiple of 8
    parts = {
        "embedding": s.vocab * s.dim,                     # one row per token. The output layer reuses it, so it counts once
        "attention": s.depth * (s.dim * s.dim             # queries
                                + s.dim * 2 * s.kv_heads * each   # keys and values, shared between heads
                                + s.dim * s.dim),         # the layer that writes the result back
        "mlp": s.depth * (s.dim * 2 * hidden + hidden * s.dim),   # up to two halves (one is the gate), and back down
        "norms": (2 * s.depth + 1) * s.dim,               # two per block and one at the end
    }
    parts["total"] = sum(parts.values())
    return parts
```

No model is built here. The count is arithmetic on four numbers, and the rehearsal will compare it with the real thing.

### Build 2: Measure the machine

```python
def peak() -> str:
    """The most memory this program has held so far. Sizes are timed from small to large, so it belongs to the last one."""
    if DEVICE == "cuda":
        return f"{torch.cuda.max_memory_allocated() / 1e9:.1f} GB"
    if DEVICE == "mps":                                   # what the Apple chip's driver holds for us now: it keeps what it had
        return f"{torch.mps.driver_allocated_memory() / 1e9:.1f} GB"
    try:
        import resource
    except ImportError:                                   # Windows has no such counter
        return "?"
    most = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return f"{most / (1e9 if sys.platform == 'darwin' else 1e6):.1f} GB"   # macOS counts bytes, Linux kilobytes


def sync() -> None:
    """Wait for a graphics chip. Its work is queued, so a clock read without this times only the queueing."""
    if DEVICE == "cuda":
        torch.cuda.synchronize()
    elif DEVICE == "mps":
        torch.mps.synchronize()


def speed(s: Size, batch: int = 32, half: bool = False, steps: int = 3) -> float:
    """Tokens per second of real training steps on random tokens: forward, backward, update."""
    torch.manual_seed(0)
    model = TinyLLM(s).to(DEVICE)
    opt = torch.optim.AdamW(model.parameters(), 1e-3)
    took = []
    for _ in range(steps + 1):
        x = torch.randint(0, s.vocab, (batch, s.context + 1), device=DEVICE)
        sync()
        start = time.perf_counter()
        with torch.autocast(DEVICE, torch.bfloat16, enabled=half):
            scores = model(x[:, :-1])
            loss = torch.nn.functional.cross_entropy(scores.float().flatten(0, 1), x[:, 1:].flatten())
        loss.backward()
        opt.step()
        opt.zero_grad(set_to_none=True)
        sync()
        took.append(time.perf_counter() - start)
    return batch * s.context / sorted(took[1:])[len(took[1:]) // 2]      # the first step warms up and is left out
```

The steps are real training steps on random tokens: forward, backward, update. The first is left out because PyTorch sets things up during it. The middle one of the rest is taken, so that one hiccup of the machine does not count. `sync` matters more than it looks. A graphics chip takes its work from a queue, and PyTorch hands the work over and returns at once, so a clock read without waiting measures the handing over. On the Apple chip of our laptop, leaving it out made the `m` model ten times faster on paper: 930,574 tokens a second instead of 87,904. The first version of this program had the wait for NVIDIA cards only, and we found that out on the laptop.

### Build 3: What the time buys

```python
def plan(per_second: float, hours: float, corpus: int = STORIES) -> dict[str, float]:
    seen = per_second * hours * 3600
    return {"tokens seen": seen, "passes": seen / corpus}


def table(names: list[str], hours: float, batch: int, half: bool, steps: int) -> None:
    print(f"on {DEVICE}, {torch.get_num_threads()} threads, batch {batch}, {'16' if half else '32'}-bit:")
    print(f"  {'size':5}{'width':>6}{'blocks':>7}{'weights':>12}{'memory':>9}{'tokens/s':>10}{f'in {hours:g} h':>12}"
          f"{'passes':>8}{'per weight':>12}")
    for name in names:
        s = size_of(name)
        w = weights(s)["total"]
        per_second = speed(s, batch, half, steps)
        p = plan(per_second, hours)
        print(f"  {name:5}{s.dim:>6}{s.depth:>7}{w:>12,}{peak():>9}{per_second:>10,.0f}"
              f"{p['tokens seen'] / 1e6:>10.0f} M{p['passes']:>8.2f}{p['tokens seen'] / w:>12.0f}")
```

### Build 4: Check the pencil against the model

```python
def rehearse() -> None:
    for name in SIZES:
        s = size_of(name)
        built = sum(p.numel() for p in TinyLLM(s).parameters())
        by_hand = weights(s)
        print(f"{name:3} by hand {by_hand['total']:>10,}   built {built:>10,}   "
              + "  ".join(f"{k} {100 * v / by_hand['total']:.0f}%" for k, v in by_hand.items() if k != "total"))
        assert built == by_hand["total"]
    wide = size_of("m", vocab=50_257)
    print(f"the same m with GPT-2's vocabulary of 50,257: {weights(wide)['total']:,} weights, "
          f"{100 * weights(wide)['embedding'] / weights(wide)['total']:.0f}% of them in the embedding")
    table(["xs"], hours=1, batch=8, half=False, steps=2)
```

### Check it

`python budget.py` prints, in about fifteen seconds:

```text
xs  by hand  1,250,432   built  1,250,432   embedding 42%  attention 16%  mlp 42%  norms 0%
s   by hand  3,221,952   built  3,221,952   embedding 24%  attention 21%  mlp 55%  norms 0%
m   by hand  5,364,992   built  5,364,992   embedding 20%  attention 22%  mlp 58%  norms 0%
l   by hand 14,555,520   built 14,555,520   embedding 11%  attention 24%  mlp 65%  norms 0%
the same m with GPT-2's vocabulary of 50,257: 17,182,208 weights, 75% of them in the embedding
on cpu, 4 threads, batch 8, 32-bit:
  size  width blocks     weights   memory  tokens/s      in 1 h  passes  per weight
  xs      128      4   1,250,432   1.0 GB    11,603        42 M    0.60          33
```

Then `python budget.py measure --hours 3`, and once more with `--half`. If the second is faster on your machine, use `--half` in every later stage. On our server it was: 8,697 tokens a second against 4,851 for the `m` model. On the graphics chip of our Apple M1 Max laptop it was the other way round, 89,033 in 32 bits against 67,512 with `--half`, and on that laptop's processor `--half` was fifty times slower. Most likely the M1 has no fast arithmetic for the kind of 16-bit number that `--half` uses, and every step pays for converting back and forth.

**Break it on purpose.**

1. In `weights`, count the output layer as its own table: change `"embedding": s.vocab * s.dim` to `"embedding": 2 * s.vocab * s.dim`. The first line reads `xs  by hand  1,774,720   built  1,250,432`, and the program stops at its `assert`. The difference is 524,288, one table of 4,096 rows of 128. A model whose output layer does not share the embedding would really have that many more, and the built model would agree with this count.
2. Run `python budget.py measure --sizes m --batch 4` and then `--batch 64`: 4 rows through the model at once, then 64. On our computer (four processor cores, no graphics card) four tries of each gave 5,124 to 6,037 tokens a second with 4 rows and 5,295 to 5,729 with 64. The two ranges overlap, so these tries show no difference in speed, and the memory went from 1.1 GB to 5.4 GB. Four rows already keep four cores busy. A graphics chip has far more to keep busy: on the M1 Max, four tries gave 54,914 to 55,173 tokens a second with 4 rows and 92,415 to 92,641 with 64, 1.7 times as fast, and the ranges are far apart. Notice also that one try of each would have named a winner: 6,037 against 5,295 one way, 5,157 against 5,729 the other.

### Take it further

1. Add a size of your own to `SIZES`: wider and shallower than `m` with about the same weights. Which is faster? The TinyStories authors found that depth helps a model keep to a plot. Keep the size for Stage 4 and find out.
2. How many weights would the `m` model have with one set of keys and values per head, and with a single set for all heads? [Stage 3](/ai/capstone/the-model/) has the answer and what it costs.
3. Work out by hand how much memory the weights of `m` take in 32-bit numbers. `budget.py` measures a hundred times that during training. Where does the rest go?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
weights(width, blocks, heads, key-value sets, vocabulary):
    embedding = vocabulary × width                  (the output layer shares it)
    attention = blocks × (width² + width² + 2 × width × key-value sets × width/heads)
    mlp       = blocks × 3 × width × hidden         (hidden ≈ 8/3 × width)
    norms     = (2 × blocks + 1) × width

speed(size):
    build the model, run a few real training steps on random tokens
    return tokens in a batch / the middle time

plan(speed, hours):
    tokens seen = speed × hours × 3600
    report tokens seen, passes over the corpus, tokens per weight

rehearse:
    for every size: the pencil count must equal the built model
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Stage 0 of the capstone: what can this machine train in the time you have?

    python budget.py                       count the weights by hand, and time one small model (seconds)
    python budget.py measure --hours 2     time every size on this machine and say what two hours buy
    python budget.py measure --half        the same with 16-bit arithmetic
"""
import argparse
import sys
import time

import torch

from model import DEVICE, Size, TinyLLM

SIZES = {                                  # name: width, blocks, heads, sets of keys and values
    "xs": (128, 4, 4, 2),
    "s": (192, 6, 6, 3),
    "m": (256, 6, 8, 4),
    "l": (384, 8, 8, 4),
}
STORIES = 70_000_000                       # tokens in the slice of the corpus that the capstone trains on


def size_of(name: str, vocab: int = 4096, context: int = 256) -> Size:
    dim, depth, heads, kv_heads = SIZES[name]
    return Size(vocab=vocab, dim=dim, depth=depth, heads=heads, kv_heads=kv_heads, context=context)


def weights(s: Size) -> dict[str, int]:
    """Count the weights with a pencil. No model is built."""
    each = s.dim // s.heads                               # numbers per attention head
    hidden = 8 * round(s.dim * 8 / 3 / 8)                 # the middle of the MLP: 8/3 of the width, rounded to a multiple of 8
    parts = {
        "embedding": s.vocab * s.dim,                     # one row per token. The output layer reuses it, so it counts once
        "attention": s.depth * (s.dim * s.dim             # queries
                                + s.dim * 2 * s.kv_heads * each   # keys and values, shared between heads
                                + s.dim * s.dim),         # the layer that writes the result back
        "mlp": s.depth * (s.dim * 2 * hidden + hidden * s.dim),   # up to two halves (one is the gate), and back down
        "norms": (2 * s.depth + 1) * s.dim,               # two per block and one at the end
    }
    parts["total"] = sum(parts.values())
    return parts


def peak() -> str:
    """The most memory this program has held so far. Sizes are timed from small to large, so it belongs to the last one."""
    if DEVICE == "cuda":
        return f"{torch.cuda.max_memory_allocated() / 1e9:.1f} GB"
    if DEVICE == "mps":                                   # what the Apple chip's driver holds for us now: it keeps what it had
        return f"{torch.mps.driver_allocated_memory() / 1e9:.1f} GB"
    try:
        import resource
    except ImportError:                                   # Windows has no such counter
        return "?"
    most = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return f"{most / (1e9 if sys.platform == 'darwin' else 1e6):.1f} GB"   # macOS counts bytes, Linux kilobytes


def sync() -> None:
    """Wait for a graphics chip. Its work is queued, so a clock read without this times only the queueing."""
    if DEVICE == "cuda":
        torch.cuda.synchronize()
    elif DEVICE == "mps":
        torch.mps.synchronize()


def speed(s: Size, batch: int = 32, half: bool = False, steps: int = 3) -> float:
    """Tokens per second of real training steps on random tokens: forward, backward, update."""
    torch.manual_seed(0)
    model = TinyLLM(s).to(DEVICE)
    opt = torch.optim.AdamW(model.parameters(), 1e-3)
    took = []
    for _ in range(steps + 1):
        x = torch.randint(0, s.vocab, (batch, s.context + 1), device=DEVICE)
        sync()
        start = time.perf_counter()
        with torch.autocast(DEVICE, torch.bfloat16, enabled=half):
            scores = model(x[:, :-1])
            loss = torch.nn.functional.cross_entropy(scores.float().flatten(0, 1), x[:, 1:].flatten())
        loss.backward()
        opt.step()
        opt.zero_grad(set_to_none=True)
        sync()
        took.append(time.perf_counter() - start)
    return batch * s.context / sorted(took[1:])[len(took[1:]) // 2]      # the first step warms up and is left out


def plan(per_second: float, hours: float, corpus: int = STORIES) -> dict[str, float]:
    seen = per_second * hours * 3600
    return {"tokens seen": seen, "passes": seen / corpus}


def table(names: list[str], hours: float, batch: int, half: bool, steps: int) -> None:
    print(f"on {DEVICE}, {torch.get_num_threads()} threads, batch {batch}, {'16' if half else '32'}-bit:")
    print(f"  {'size':5}{'width':>6}{'blocks':>7}{'weights':>12}{'memory':>9}{'tokens/s':>10}{f'in {hours:g} h':>12}"
          f"{'passes':>8}{'per weight':>12}")
    for name in names:
        s = size_of(name)
        w = weights(s)["total"]
        per_second = speed(s, batch, half, steps)
        p = plan(per_second, hours)
        print(f"  {name:5}{s.dim:>6}{s.depth:>7}{w:>12,}{peak():>9}{per_second:>10,.0f}"
              f"{p['tokens seen'] / 1e6:>10.0f} M{p['passes']:>8.2f}{p['tokens seen'] / w:>12.0f}")


def rehearse() -> None:
    for name in SIZES:
        s = size_of(name)
        built = sum(p.numel() for p in TinyLLM(s).parameters())
        by_hand = weights(s)
        print(f"{name:3} by hand {by_hand['total']:>10,}   built {built:>10,}   "
              + "  ".join(f"{k} {100 * v / by_hand['total']:.0f}%" for k, v in by_hand.items() if k != "total"))
        assert built == by_hand["total"]
    wide = size_of("m", vocab=50_257)
    print(f"the same m with GPT-2's vocabulary of 50,257: {weights(wide)['total']:,} weights, "
          f"{100 * weights(wide)['embedding'] / weights(wide)['total']:.0f}% of them in the embedding")
    table(["xs"], hours=1, batch=8, half=False, steps=2)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "measure"])
    p.add_argument("--hours", type=float, default=1.0)
    p.add_argument("--batch", type=int, default=32)
    p.add_argument("--half", action="store_true", help="16-bit arithmetic: faster on recent NVIDIA cards and server CPUs, "
                   "slower on the Apple M1")
    p.add_argument("--sizes", default="xs,s,m,l")
    a = p.parse_args()
    if a.command == "rehearse":
        return rehearse()
    table(a.sizes.split(","), a.hours, a.batch, a.half, steps=5)


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Every serious training run starts like this.** A laboratory that plans a run of months does the same arithmetic with larger numbers: weights, tokens, and the hours of how many machines. [Advanced Pre-training](/ai/llms/advanced-pre-training/) reads such a plan.
- **Small worlds are a research tool.** Models trained on TinyStories are small enough to take apart, and much of the work in [interpretability](/ai/frontier/interpretability-and-safety/) is done on models of this size.
- **Narrow corpora are how specialised models are made.** A model for one company's support tickets or one programming language is the same bet: less world, more fit. Stage 9 comes back to it.

## The papers

{% include paper.html id="lee-2025" %}

## Limits

- **Two machines.** Every speed on this page is from four cores of one server processor or from the graphics chip of one M1 Max laptop. Yours will differ, which is why the program measures. Ours differed from itself: four measurements of the `m` model on the server gave between 7,289 and 8,844 tokens a second. On the laptop the same model measured between 87,904 and 89,536 on different runs, and memory is not compared, because the Apple chip's driver keeps what it once held.
- **Twenty tokens per weight** was found for models of billions of weights on web text. For five million weights on stories nobody has published the number. The comparison of three sizes in Step 1 is one hour on one seed.
- **Speed on random tokens** is not exactly the speed on stories, and the long run also pauses to measure and to save.
- **The corpus sets the ceiling.** Whatever the model does at the end, it does inside the world of these stories. That is a choice of this project, and Stage 9 shows where it can be moved.

## Check yourself

<details class="check">
<summary>A friend has a machine ten times as fast as ours and one hour. Which size would you suggest, and why not the largest?</summary>
<p>Ten times our speed for one hour is 3.3 times our three hours. The <code>l</code> model would see about 180 million tokens, 13 per weight, and <code>m</code> about 310 million, 58 per weight. <code>l</code> is now a fair choice, and a still larger model would again see too little text for its size.</p>
</details>

<details class="check">
<summary>Why does the same model need 12 million more weights with GPT-2's vocabulary, and what would those weights do?</summary>
<p>The embedding has one row of 256 numbers per token, so 50,257 tokens cost 12.9 million weights where 4,096 cost one million. Most of those rows belong to tokens that children's stories never use. They would hardly be trained, and they would slow every step.</p>
</details>

<details class="check">
<summary>Somebody wants to train the capstone's model on their company's 200 documents. What do you tell them?</summary>
<p>Two hundred documents are perhaps a few hundred thousand tokens, far below one token per weight. The model would learn them by heart and write nothing new. Train on a large predictable corpus first, and then adapt with the documents, as Stage 9 does.</p>
</details>

<details class="check">
<summary>What does "new three-word runs per hundred" tell you that the size of a file does not?</summary>
<p>How much of the text repeats what came before. A large file in which nearly every run of words is new, like an encyclopedia, gives a small model nothing to hold on to. A file that keeps returning to the same phrases and plots can be learned with few weights.</p>
</details>
