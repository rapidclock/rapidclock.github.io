---
title: "Beyond the Transformer"
description: "The autoregressive transformer has been the answer for seven years. Five lines of research are trying to improve on it or replace it. For each: the idea, the evidence, and how seriously to take it."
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

Every limit listed on [The Transformer](/ai/transformers/transformer-architecture/), quadratic attention, fixed computation per token, one-token-at-a-time generation, no learning after deployment, is someone's research programme. Knowing the candidates lets you read the next "transformers are dead" headline with judgement. So far each alternative has ended up as a component added to the transformer, not a replacement for it.

## The mental model

Sort every proposal by which limit it attacks:

| Limit of the standard design | Line of attack |
| --- | --- |
| Fixed depth: a fixed amount of computation per token | Looped transformers, latent reasoning |
| Attention cost grows with the square of length | State-space models, hybrids |
| Tokens are generated one at a time, left to right | Diffusion language models |
| Predicts surface tokens, not the state of the world | World models, JEPA |
| Weights are frozen after training | Continual learning, memory |

## Looping: more thought, same weights

A **looped** (or recurrent-depth) transformer runs the same group of layers several times for each token, feeding the output back in as input. Depth becomes a run-time setting. The model can "think longer" inside its hidden vectors without writing reasoning tokens (compare [Reasoning Models](/ai/frontier/reasoning-models/)), and gets more computation from the same stored weights.

The idea dates from the Universal Transformer ({% include paper.html id="dehghani-2018" compact=true %}). Evidence: small research models (Huginn, 2025; Ouro, 2025) showed a looped model matching dense models two to three times its size on reasoning tasks, and {% include paper.html id="saunshi-2025" compact=true %} showed why: many reasoning problems need depth, not more stored parameters. In 2026 the idea reached released models: several open models loop a middle block two to four times, with reported gains on coding and reasoning benchmarks and none on factual recall, which is what the mechanism predicts: more passes add computation, not knowledge. Loop counts beyond what the model was trained with stop helping.

Costs: latency rises with each pass; training is less stable; and reasoning done in hidden vectors cannot be read by people the way written reasoning can, which matters for oversight ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/)).

## State-space models: a running summary in place of looking back

Attention re-reads the whole context for every token. A **state-space model** (Mamba, 2023) keeps a fixed-size state and updates it as each token arrives, with learned, input-dependent rules for what to keep and what to drop. It is the RNN idea ([Recurrent Networks](/ai/neural-networks/recurrent-networks/)) rebuilt so that it trains in parallel and remembers selectively. Cost grows linearly with length and memory per token is constant.

Evidence: competitive with transformers at small and medium scale, strong on very long sequences such as DNA and audio. Weaker at precise recall of something specific from far back, which attention does trivially. The practical outcome so far is **hybrids** that interleave a few attention layers with many cheaper ones. No frontier LLM is a pure state-space model.

## Diffusion language models: write everywhere at once

Autoregressive models commit to one token at a time. A **diffusion language model** starts with every position masked and fills them in over a small number of rounds, most confident positions first, each round seeing the whole draft in both directions (the BERT objective from [GPT-1, GPT-2, GPT-3](/ai/llms/gpt-1-2-3/), turned into a generator; compare image diffusion, [Multimodal Models](/ai/frontier/multimodal-models/)).

Evidence: LLaDA (2025) showed an 8-billion-parameter masked-diffusion model comparable to an autoregressive model of similar size. Commercial systems (Inception's Mercury line, Google's Gemini Diffusion, shown in 2025) report output speeds around ten times those of similar autoregressive models, and suit editing and infilling. Weaknesses: tokens produced in the same round are chosen nearly independently, which can hurt coherence; variable-length output is awkward; the KV cache does not carry over. The strongest general-purpose models remain autoregressive.

## World models and JEPA: predict meaning, not pixels

Yann LeCun's argument: predicting the next token (or pixel) spends effort on unpredictable detail, and text alone does not teach how the physical world behaves. A **joint-embedding predictive architecture** (JEPA) predicts the *embedding* of a hidden part of the input from the visible part, never reconstructing raw data. Trained on video, such models learn representations useful for anticipating what happens next and for planning robot actions from modest amounts of interaction data. Generative **world models** take the other route: predict future frames given actions, producing interactive simulated environments.

Evidence: I-JEPA ({% include paper.html id="assran-2023" compact=true %}) showed the approach works on images, and video versions give steady results in video understanding and robot manipulation (V-JEPA 2, 2025, and successors). These are complements to language models in practice: a perception and planning layer for embodied systems. Nothing here matches LLMs on language or reasoning tasks.

## Continual learning: the missing ability

A deployed model's weights do not change. What it "learns" in a conversation is gone when the context is cleared. Today's workarounds are all outside the weights: long contexts, retrieval ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)), memory files an agent writes and re-reads ([Tools and Agents](/ai/llms/tools-and-agents/)). Updating weights from experience runs into **catastrophic forgetting** (new learning overwrites old), and into safety, privacy and audit problems. Research directions include small plug-in modules per user or task (LoRA-like, [Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/)), training at test time on the context, and memory layers designed to be written sparsely. METR's 2026 agent evaluations note that agents learn much less from experience than people do. This is widely regarded as the largest gap between current systems and human-like competence, and no approach has yet won.

## Where things stand

<!-- callout-dated -->

**As of December 2026.**

| Line | Status | Confidence |
| --- | --- | --- |
| Looped transformers | In released open models (2 to 4 passes over a block). Reported, not confirmed in detail, in at least one closed flagship. | Mechanism: high. Frontier use: reported. |
| State-space models | Research and niche domains; hybrids in some long-context designs. | High. |
| Diffusion language models | Commercial for speed-sensitive uses; behind on general capability. | High; speed figures are vendor claims. |
| JEPA and world models | Active in video and robotics; complements, not replacements. | High. |
| Continual learning | Open problem; products rely on context, retrieval and memory files. | High. |

The pattern to remember: ideas that work get absorbed as components (looped blocks inside a transformer, state-space layers beside attention, diffusion heads on a multimodal model). The autoregressive transformer is still the frame they are fitted into.

<!-- /callout-dated -->

## Try it yourself

TODO-TRY generation-modes

<!--SPEC
Stage 760×400. Three modes showing the same 12-token sentence being
produced.

- **One at a time.** Tokens appear left to right, one per frame; a counter shows 12 model passes.
- **All at once, refined.** All 12 positions start masked. In each of four rounds, the positions with the highest (pre-scripted) confidence are filled, shown `new`; one early choice is revised in a later round, shown `warn` then `done`. Counter: 4 passes.
- **Looping.** A single token position with a block of three layers drawn once and a loop arrow. Field: passes (1 to 5). Each pass refines a small `bars` distribution over the next token from flat to peaked (scripted values). Counter: stored layers 3, effective depth 3 × passes.

All content is scripted for illustration and labelled as such; no model runs. SPEC-->

## Papers

- {% include paper.html id="gu-2023" compact=true %}, "Mamba: Linear-Time Sequence Modeling with Selective State Spaces". Read sections 1 and 3.
- {% include paper.html id="geiping-2025" compact=true %}, "Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach". Read sections 1 to 3; the first looped model trained at language-model scale.
- {% include paper.html id="nie-2025" compact=true %}, "Large Language Diffusion Models" (LLaDA). Read sections 1 and 2.
- {% include paper.html id="lecun-2022" compact=true %}, "A Path Towards Autonomous Machine Intelligence". A position paper; read sections 2 and 4 for the argument against pure next-token prediction.

Supporting references, cited in one line each (see `80-papers.md`):

{% include paper.html id="dehghani-2018" %}

## Check yourself

<details class="check">
<summary>A looped model improves on reasoning benchmarks and not on factual recall. Why is that the expected result?</summary>
<p>Extra passes add computation over the same weights; facts are stored in weights, and there are no more of those.</p>
</details>

<details class="check">
<summary>What do state-space models give up compared with attention?</summary>
<p>Direct access to any earlier token. Everything must pass through a fixed-size running state.</p>
</details>

<details class="check">
<summary>Why can diffusion language models be faster?</summary>
<p>They fill many positions per model pass, so the number of passes is small and does not grow with the length of the output.</p>
</details>

<details class="check">
<summary>What can a deployed LLM not do that a new employee does in their first month?</summary>
<p>Retain what it learned on the job in a lasting form. Its weights do not update.</p>
</details>
