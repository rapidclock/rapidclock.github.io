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

After forty pages of mechanism, the reader needs orientation: what is true of the field today, which of the things they learned are settled, and where to look next.

## The mental model

Three layers, changing at different speeds:

- **Slow (the ideas).** Gradient descent, backpropagation, embeddings, attention, next-token prediction, scale. Sections 1 to 5. Unchanged since 2017 in essence.
- **Medium (the recipe).** Pretrain, instruction-tune, add reasoning, tools and retrieval; serve with caches and quantization. Section 6 and [The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/) to [Efficient Inference](/ai/frontier/efficient-inference/). Changes over a few years.
- **Fast (the scoreboard).** Which model leads which benchmark, at what price. Changes monthly. Never build an architecture decision on it.

## Where things stand

<!-- callout-dated -->

**As of December 2026.** Sources and confidence are in `90-research-notes-2026.md`; re-verify before publishing.

**Who.** Frontier closed models come from OpenAI (GPT-6 family), Anthropic (Claude 5 family: Fable, Opus, Sonnet, Haiku), Google (Gemini 4 family), with Meta (Muse) and xAI (Grok) also shipping. Leading open-weight models come largely from Chinese labs (DeepSeek, Alibaba's Qwen, Moonshot's Kimi, Zhipu's GLM) and from Mistral. Public trackers recorded the top benchmark position changing hands about ten times in eighteen months; no lab holds a durable lead.

**Tiers.** Every family ships a large, a mid and a small fast model, at prices spanning more than a factor of ten. Open-weight models trail the closed frontier by months on most public benchmarks, not years.

**What they do.** Text, image, audio and video input; a million tokens of context; selectable reasoning effort; tool use and computer use as standard. The headline capability is autonomy: on METR's measurements, the strongest agents complete, half the time, software tasks that take a human expert around 40 hours, with that horizon doubling roughly every three to four months and with very wide error bars. Vendors describe multi-day sessions coordinating many sub-agents.

**How they are used.** Coding is the largest professional use. The unit of work has moved from a chat reply to a delegated task; the engineering effort has moved from prompts to harnesses: context management, tools, permissions, evaluation.

**What is restricted.** The most capable models ship with safeguards that limit assistance in the highest-risk areas (advanced cybersecurity and biology), with separate access for verified researchers.

<!-- /callout-dated -->

## What is settled and what is not

Settled enough to rely on:

- Scale and data matter more than architectural cleverness (the bitter lesson, [GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/)).
- Next-token pretraining yields general capabilities; post-training shapes behaviour ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)).
- Reasoning at inference time trades compute for accuracy ([Reasoning Models](/ai/frontier/reasoning-models/)).
- Models are useful well before they are reliable; verification is the engineer's job ([Tools and Agents](/ai/llms/tools-and-agents/), [Evaluating LLMs](/ai/llms/evaluating-llms/)).

Open, with serious people on both sides:

- **Reliability.** Why agents succeed at a 40-hour task half the time and fail a 10-minute one occasionally, and how to get dependable behaviour.
- **Learning after deployment** ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/)).
- **Measurement.** Benchmarks saturate or get gamed faster than they are built ([Evaluating LLMs](/ai/llms/evaluating-llms/)).
- **Understanding and control.** Whether interpretability and oversight can keep pace with capability, especially as reasoning moves into hidden vectors ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/), [Beyond the Transformer](/ai/frontier/beyond-the-transformer/)).
- **How far the current recipe goes.** Whether scaling plus the additions in this section reach general human-level competence, or whether a missing idea (world models, continual learning) is required.
- **Economics and energy.** Whether the compute build-out is sustained by the value produced.

## How to keep up without drowning

- Read primary sources: papers and the labs' model or system cards. A system card's limitations section is usually more informative than the launch post.
- Follow two or three independent evaluators (METR, Epoch AI, Artificial Analysis) instead of leaderboards run by vendors.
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
| Follow research | Read one paper a week from this track's reading list, in the order given there, then the proceedings highlights of NeurIPS, ICML and ICLR. |

## The papers, as a timeline

Render `{% include paper-timeline.html track="ai" %}`: every paper cited on the track from 1948 to 2025 on one line, grouped by era (foundations, classical ML, deep learning, transformers, LLMs, frontier), each linking to the page that explains it. Follow with a link to the full reading list page (`/ai/reading-list/`, built with `paper-list.html`).

## Check yourself

<details class="check">
<summary>Name one thing about LLMs that has not changed since 2017 and one that changes monthly.</summary>
<p>The core architecture and training objective; which model tops which benchmark.</p>
</details>

<details class="check">
<summary>An agent has a "40-hour time horizon". What does that claim, precisely?</summary>
<p>That it completes about half of a set of tasks that take human experts around 40 hours. It is not a claim of reliability.</p>
</details>

<details class="check">
<summary>A vendor announces a new architecture that "replaces transformers". What three questions do you ask?</summary>
<p>Which limitation it addresses; what the evidence is at scale and on which tasks; who measured it independently.</p>
</details>

<details class="check">
<summary>What is the most useful asset for deciding whether to adopt a new model?</summary>
<p>Your own evaluation set built from your own task.</p>
</details>
