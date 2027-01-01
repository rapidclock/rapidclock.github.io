---
title: "Beyond the Transformer"
description: "Five lines of research are trying to improve on the transformer or replace it. For each: the limit it attacks, the idea in one picture, the trade-off its mechanism forces, and how far it has got."
kind: survey
as_of: 2026-12
level: Advanced
time: 20 min
prereqs:
  - /ai/frontier/modern-transformer-stack/
  - /ai/frontier/reasoning-models/
next:
  - /ai/frontier/state-of-the-field/
papers:
  - assran-2023
  - dehghani-2018
  - geiping-2025
  - gu-2023
  - lecun-2022
  - nie-2025
  - saunshi-2025
---

## Why it matters

Every weakness of the transformer is somebody's research programme. Roughly once a quarter a headline says one of them has replaced it.

You do not need to follow each paper. You need a way to place a new claim in seconds: which limit is it attacking, what does it give up in exchange, and has anyone shown it working at scale? This page gives you that for the five serious lines of attack. The pattern so far is consistent. The ideas that work get absorbed into the transformer as components. None has replaced it.

## The mental model

Start from what the standard design does and ask what is fixed about it. Each fixed thing is a limit, and each limit has one line of attack.

| What is fixed | Why it hurts | Line of attack |
| --- | --- | --- |
| Depth. Every token gets the same number of layers. | Easy and hard steps get the same amount of thought. | Looped transformers |
| Looking back at everything. Attention re-reads the whole context. | Cost grows with the square of the length. | State-space models |
| Left to right. One token at a time, never revised. | Slow, and an early mistake cannot be undone. | Diffusion language models |
| The target. Predict the next token or pixel. | Effort goes on surface detail, not on how the world behaves. | World models, JEPA |
| The weights. Frozen when training ends. | Nothing learned on the job is kept. | Continual learning |

For each, the trade-off follows from the mechanism. If you understand the mechanism you can predict the weakness before reading the results.

## Looping: more thought from the same weights

A 24-layer transformer gives every token exactly 24 steps of computation. Completing "2 + 2 =" and choosing the next step of a proof get the same budget. [Reasoning Models](/ai/frontier/reasoning-models/) work round this by writing notes, which is slow and passes everything through words.

A **looped** transformer runs the same group of layers more than once, feeding its output back in as input. Think of a `for` loop in place of copy-pasted code. Depth becomes a setting you choose at run time, and the model gets more computation without storing more weights.

The mechanism predicts exactly what it can and cannot help. More passes are more *computation*. They are not more *knowledge*, because knowledge lives in weights and there are no more of those. So expect large gains on multi-step reasoning and small ones on recalling facts. That is what is measured: {% include paper.html id="saunshi-2025" compact=true %} found that a small block looped many times comes close to a model many times deeper on reasoning problems. On questions that need memorised facts, looping closed only about half of the gap.

The costs also follow. Each pass takes time, so latency rises. And reasoning carried in hidden vectors cannot be read the way written reasoning can, which matters for oversight ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/)).

## State-space models: a running summary

Attention is like answering every question with the whole book open, re-reading all of it each time. That gives perfect recall, and a cost that grows with the square of the book's length.

A **state-space model** reads the book once, keeping notes on a single index card. Each new token updates the card: some things are written down, some erased. The card never grows. This is the recurrent network ([Recurrent Networks](/ai/neural-networks/recurrent-networks/)) rebuilt with two fixes: it can be trained in parallel, and what it keeps or erases depends on the token it is reading, so it can skip filler and hold on to what matters.

The trade-off is the index card. Cost grows only linearly with length and memory per step is constant, which is excellent for very long streams such as DNA, audio and sensor logs. But anything not on the card is gone. "What was the exact account number on page 3?" is trivial for attention, which looks back, and hard for a summary that did not know the number would matter.

So the practical outcome is **hybrids**: many cheap state-space layers with a few attention layers for exact look-ups. A close relative fills the cheap layers in the largest open models today: **linear attention**, which also keeps a summary of fixed size and updates it with each token. In Kimi K3 and in Qwen's models about three layers in four are of this kind, and every fourth looks back at the real text. No frontier language model is a pure state-space model.

## Diffusion language models: write everywhere at once

An autoregressive model is a typist who never uses backspace: one token after another, each final. A **diffusion language model** works like someone filling in a crossword. Every position starts blank. In each round the model looks at the whole draft, in both directions, and fills in the positions it is most confident about. A few rounds later the text is complete. It is the masked-word training of BERT ([GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/)) turned into a generator, and a cousin of image diffusion ([Diffusion](/ai/images/diffusion-models/)).

The gain is speed. A round fills many positions, so a 256-token answer takes perhaps 12 to 16 model passes instead of 256.

The weakness is just as mechanical. Positions filled in the *same* round are chosen without seeing each other. Suppose the text so far is "She flew to" followed by two blanks, and both "New York" and "Los Angeles" fit. Fill both blanks at once and you can get "New Angeles". Each word was a good guess and together they are wrong. More rounds fix it, and more rounds cost the speed you came for. Text of unknown length is also awkward, so today's models write block after block. And the KV cache helps less ([The Modern Transformer Stack](/ai/frontier/modern-transformer-stack/)): it holds the prompt and the finished blocks, while the block being written is computed anew in each round.

## World models and JEPA: predict what matters

Film a ball thrown past a tree. A model trained to predict the next frame must get every leaf right, and the leaves are unpredictable and irrelevant. What you care about is where the ball lands.

That is Yann LeCun's argument against training on raw prediction, of pixels or of tokens. A **joint-embedding predictive architecture**, JEPA, hides part of the input and predicts the *embedding* of the hidden part, never the raw data. The model is free to drop detail it cannot predict and keep what it can: objects, motion, cause and effect. Trained on video, such models learn representations that help with anticipating what happens next and planning a robot's movements.

Generative **world models** take the other route and do predict future frames, given an action, which yields a simulator you can step through.

Both are best seen as a complement to language models: a perception and planning layer for systems that act in the physical world. Neither competes with language models on language or reasoning.

## Continual learning: the missing ability

Picture a new colleague with an excellent education and no memory of yesterday. Every morning they start again from their notes. That is a deployed language model. Its weights do not change, and what it worked out in one conversation is gone when the context is cleared.

Everything used today is a form of note-taking outside the weights: long contexts, retrieval ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)), and memory files that an agent writes and re-reads ([Tools and Agents](/ai/llms/tools-and-agents/)).

Why not simply keep training on what the model sees? Three reasons. New learning overwrites old, a failure called **catastrophic forgetting**. A model that changes with every user is hard to test, audit and keep safe. And one user's data would leak into answers for another. Research directions include small plug-in modules per user or task ([Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)), brief training on the context at the moment of use, and memory layers designed to be written to sparingly.

This is widely seen as the largest gap between current systems and a competent person, and no approach has won.

## Where things stand

<div class="callout callout-dated" markdown="1">
**As of December 2026:**

| Line | Status |
| --- | --- |
| Looped transformers | Research models since 2025. The first notable open-weight model built this way, Nanbeige 4.2 (mid-2026), runs a 22-layer stack twice, and its report found that further passes added little. OpenAI's GPT-6 Astra (September 2026) loops too, according to press reports. OpenAI has not published the design. Its chief scientist said that the depth is at most about twice that of GPT-4. Its system card reports "a substantial decrease" in how well the written reasoning can be monitored, without naming a cause. |
| State-space models | On their own: research, and niche domains with very long sequences. As hybrids: in the mainstream. Qwen3.8, Qwen4 and Kimi K3 use linear attention in about three layers of four, and NVIDIA's Nemotron 3 uses Mamba layers. |
| Diffusion language models | Commercial where speed matters. Inception's Mercury 3 (October 2026) and Google's open DiffusionGemma (June 2026) report about 1,000 tokens per second. Google recommends its ordinary Gemma for the best quality. The strongest general models remain autoregressive. |
| JEPA and world models | Active in video and robotics. Complements, not replacements. |
| Continual learning | Open problem. Products rely on context, retrieval and memory files. |

Speed and benchmark figures here are the vendors' own.
</div>

The pattern to remember: a looped block inside a transformer, state-space layers beside attention, a diffusion decoder on a multimodal model. The autoregressive transformer is still the frame the new parts are fitted into.

## Try it yourself

{% include viz.html type="generation-modes" %}

The same twelve-word sentence produced three ways. The content is scripted to show the shape of each method. No model runs.

1. Compare the pass counters of "One at a time" and "All at once, refined". The first grows with the length of the output. The second does not.
2. In "All at once, refined", watch position 7. An early guess is revised once the words around it are known, which left-to-right generation cannot do.
3. In "Looping", move the passes slider from 1 to 5. The stored layers stay at 3 while the effective depth grows, and the guess sharpens.

## Papers

One paper for each line of attack, and the 2018 paper that first looped a transformer. Two more are cited above: the looped-reasoning result, and I-JEPA ({% include paper.html id="assran-2023" compact=true %}), the first working JEPA.

{% include paper.html id="dehghani-2018" %}

{% include paper.html id="geiping-2025" %}

{% include paper.html id="gu-2023" %}

{% include paper.html id="nie-2025" %}

{% include paper.html id="lecun-2022" %}

## Check yourself

<details class="check">
<summary>A looped model improves a lot on reasoning benchmarks and only a little on factual recall. Why is that the expected result?</summary>
<p>Extra passes add computation over the same weights. Facts are stored in weights, and looping adds none. So problems that need more steps benefit most, and questions that need more stored knowledge benefit little.</p>
</details>

<details class="check">
<summary>A state-space model reads a 500-page contract and is then asked for the exact figure in clause 14. Why is that harder for it than for a transformer?</summary>
<p>It carries a fixed-size running state and cannot look back. Unless the figure was kept in the state when clause 14 was read, it is gone. Attention can go back to those tokens directly.</p>
</details>

<details class="check">
<summary>A diffusion language model writes "New Angeles". What happened, and what is the cost of fixing it?</summary>
<p>Two positions were filled in the same round, each a reasonable guess made without seeing the other. Filling fewer positions per round, or adding rounds that revise, fixes it, at the price of more model passes and so less of the speed advantage.</p>
</details>

<details class="check">
<summary>Why does JEPA predict an embedding and not pixels?</summary>
<p>Predicting pixels forces the model to spend capacity on detail that is unpredictable and irrelevant, such as leaves moving. Predicting in embedding space lets it ignore that and keep what is predictable: objects and how they move.</p>
</details>

<details class="check">
<summary>A headline says a new architecture "kills the transformer". What three questions do you ask?</summary>
<p>Which fixed property of the transformer does it relax? What does its mechanism give up in exchange? And has it been shown at the scale and on the tasks where transformers lead, or only on small models or special domains?</p>
</details>
