---
title: "The State of the Field, December 2026"
description: "A dated snapshot: who builds frontier models, what they can do, how they are used, what is unsolved, and how to keep learning after this track."
kind: survey
as_of: 2026-12
level: Intermediate
time: 15 min
prereqs:
  - /ai/llms/tools-and-agents/
  - /ai/llms/evaluating-llms/
---

## Why it matters

You have spent many pages on mechanism. Before you leave you need a map: what is true of the field today, which of the things you learned will still be true in five years, and where to go next.

The hard part of keeping up is not the volume of news. It is knowing which news changes anything. This page gives you a way to sort it.

## The mental model

Sort everything you read into three layers that change at different speeds. The test is one question: *would this sentence still be true in two years?*

| Layer | What is in it | Changes | What to do with it |
| --- | --- | --- | --- |
| **The ideas** | Gradient descent, backpropagation, embeddings, attention, next-token prediction, scale. The sections up to [Transformers](/ai/transformers/). | Barely since 2017. | Learn it once, properly. It is what makes the rest readable. |
| **The recipe** | Pretrain, tune into an assistant, add reasoning, tools and retrieval, serve with caches and quantization. The section [Large Language Models](/ai/llms/) and the pages from [The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/) to [Efficient Inference](/ai/frontier/efficient-inference/). | Over a few years. | Revisit yearly. Design systems around it. |
| **The scoreboard** | Which model leads which benchmark, at what price. | Monthly. | Look it up when you need it. Never build an architecture decision on it. |

Most headlines are scoreboard. Most of what makes you good at this work is ideas and recipe. A new model that tops a leaderboard changes which API you call. It rarely changes how you should build.

## Where things stand

<div class="callout callout-dated" markdown="1">
**As of December 2026.**

**Who.** Frontier closed models come from OpenAI (GPT-6 family), Anthropic (Claude 5 family: Fable, Opus, Sonnet, Haiku), Google (Gemini 4 family), with Meta (Muse) and xAI (Grok) also shipping. Leading open-weight models come largely from Chinese labs (Moonshot's Kimi, Ant Group's Ling, DeepSeek, Alibaba's Qwen, Z.ai's GLM) and from Mistral. Among small ones, Google's Gemma and Meta's Muse Glimmer are strong too. The top position on public benchmarks changes hands every few months, and no lab has held a durable lead.

**Tiers.** Every family ships a large, a mid and a small fast model, at prices spanning more than a factor of ten. Open-weight models trail the closed frontier by months on most public benchmarks, not years.

{% include viz.html type="time-horizon" %}

**What they do.** Text and image input, a million tokens of context, selectable reasoning effort, tool use and computer use are standard. Audio and video input are not: some families take them, others don't, so check. The headline capability is autonomy. On METR's November 2026 measurements, the strongest agents complete, half the time, software tasks that take a human expert about 40 hours, and that horizon has been doubling about every three and a half months. The error bars are very wide: the 95% interval for the top model runs from 13 hours to more than 2,000. Vendors describe multi-day sessions coordinating many sub-agents.

**How they are used.** Coding is the largest professional use. The unit of work has moved from a chat reply to a delegated task, and the engineering effort has moved with it, from writing prompts to building the harness around the model: context management, tools, permissions, evaluation.

**What is restricted.** The most capable models ship with safeguards that limit assistance in the highest-risk areas (advanced cybersecurity and biology), with separate access for verified researchers.
</div>

## What is settled and what is not

Settled enough to rely on:

- Scale and data matter more than architectural cleverness. This is the "bitter lesson" of [GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/), and [Beyond the Transformer](/ai/frontier/beyond-the-transformer/) shows it still holding.
- Next-token pretraining yields general capabilities; post-training shapes behaviour ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)).
- Reasoning at inference time trades compute for accuracy ([Reasoning Models](/ai/frontier/reasoning-models/)).
- Models are useful well before they are reliable, so verification is the engineer's job ([Tools and Agents](/ai/llms/tools-and-agents/), [Evaluating LLMs](/ai/llms/evaluating-llms/)).

Open, with serious people on both sides:

- **Reliability.** Why agents succeed at a 40-hour task half the time and fail a 10-minute one occasionally, and how to get dependable behaviour.
- **Learning after deployment** ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/)).
- **Measurement.** Benchmarks saturate or get gamed faster than they are built ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- **Understanding and control.** Whether interpretability and oversight can keep pace with capability, especially as reasoning moves into hidden vectors ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/), [Beyond the Transformer](/ai/frontier/beyond-the-transformer/)).
- **How far the current recipe goes.** Whether scaling plus the additions in this section reach general human-level competence, or whether a missing idea (world models, continual learning) is required.
- **Economics and energy.** Whether the compute build-out is sustained by the value produced.

## How to keep up without drowning

- Read primary sources: papers and the labs' model or system cards. A system card's limitations section is usually more informative than the launch post.
- Follow two or three independent evaluators (METR, [Epoch AI](https://epoch.ai/), Artificial Analysis) instead of leaderboards run by vendors.
- For any claimed breakthrough ask: which limit from [The Transformer](/ai/transformers/transformer-architecture/) does it address, what is the evidence, and who measured it?
- Keep your own evaluation set ([Evaluating LLMs](/ai/llms/evaluating-llms/)) and re-run it when a new model appears. That answers "should we switch?" in an afternoon.

## Where to go for mastery

A short, opinionated list. Each item is a next step for one branch of the graph.

| If you want to | Do this |
| --- | --- |
| Train real models | Reimplement the tiny GPT in PyTorch, then train nanoGPT on a real dataset. Read the PyTorch autograd notes. |
| Go deeper on theory | *Deep Learning* (Goodfellow, Bengio, Courville) for foundations; *Understanding Deep Learning* (Prince) for a modern treatment; *Pattern Recognition and Machine Learning* (Bishop) for the probabilistic view. |
| Go deeper on classical AI | *Artificial Intelligence: A Modern Approach* (Russell and Norvig), the chapters on search, constraints and games. |
| Build applications | Build one retrieval system and one agent end to end with an evaluation suite, using a provider SDK directly before any framework. |
| Understand models from the inside | Work through the transformer-circuits papers in order; reproduce a sparse autoencoder on a small model. |
| Follow research | Start with the five papers that the [reading list](/ai/reading-list/) recommends. Then read one a week from the topic you care about, newest last, and then the proceedings highlights of NeurIPS, ICML and ICLR. |

## The papers, as a timeline

Every paper cited on this track, oldest first. The [reading list](/ai/reading-list/) has each one with a line on why it matters and the page that explains it.

{% include paper-timeline.html track="ai" %}

## Check yourself

<details class="check">
<summary>Name one thing about LLMs that has not changed since 2017 and one that changes monthly.</summary>
<p>Unchanged: the core architecture and the training objective, attention and next-token prediction. Monthly: which model tops which benchmark, and at what price.</p>
</details>

<details class="check">
<summary>An agent has a "40-hour time horizon". What does that claim, precisely?</summary>
<p>That it succeeds on about half of a set of tasks that take human experts around 40 hours. It says nothing about the other half, and it is not a claim that the agent is reliable on shorter tasks. It still sometimes fails a ten-minute one.</p>
</details>

<details class="check">
<summary>A vendor announces a new architecture that "replaces transformers". What three questions do you ask?</summary>
<p>Which limit of the transformer does it address? What is the evidence at scale, and on which tasks? Who measured it, the vendor or someone independent?</p>
</details>

<details class="check">
<summary>What is the most useful asset for deciding whether to adopt a new model?</summary>
<p>Your own evaluation set, built from your own task. A public benchmark tells you how a model does on someone else's problem. Yours takes an afternoon to re-run and answers the question you actually have.</p>
</details>
