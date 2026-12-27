---
title: "Large Language Models"
layout: section
permalink: /ai/llms/
description: "GPT-1, 2 and 3, then what turns a raw model into a product: instruction tuning, data, pre-training, fine-tuning, retrieval, tools and evaluation."
---

The same network, made a thousand times larger and trained on the internet, turned out to do things nobody trained it to do. These pages follow that story through GPT-3, then cover what turns a raw model into something useful: instruction tuning, data, [model pre-training](/ai/llms/model-pre-training/), [advanced pre-training techniques](/ai/llms/advanced-pre-training/), adaptation, retrieval, tools and honest evaluation.

To **train a base model**, start with [three weather reports](/ai/llms/model-pre-training/). Trace a prediction by hand and train a small transformer. Then [change its reading list](/ai/llms/advanced-pre-training/) and measure what it forgets. In the [PyTorch workshop](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch) check every gradient and reproduce a restart. With that same decoder, [investigate a failed training run](/ai/llms/training-dynamics/) and [test a synthetic corpus](/ai/llms/synthetic-data/) on a CPU or GPU. Use the [budget exercise](/ai/llms/advanced-pre-training/#workshop-would-you-start-the-full-run) to plan your [first run on stories](/ai/capstone/pre-training/).

For a longer experiment, keep the same Chicago weather archive throughout the four lessons.

1. [Train on five years and evaluate on a sixth](/ai/llms/model-pre-training/#lab-4-what-did-the-model-learn-from-six-winters). Investigate a suspiciously perfect score.
2. [Choose a model size under a fixed budget](/ai/llms/advanced-pre-training/#lab-5-how-much-model-can-you-afford). Check the gradient calculation on two processes.
3. [Compare four optimisers and transfer a rate to a wider model](/ai/llms/training-dynamics/#workshop-change-one-set-of-weights).
4. [Train two writers and audit their reports](/ai/llms/synthetic-data/#workshop-let-two-models-write-the-tags). Decide whether generated text was worth its cost.

Then try **continuous prose** on the same laptop. [Race the transformer against a table](/ai/llms/model-pre-training/#lab-6-can-a-transformer-beat-a-table), [plant a copying task in the text](/ai/llms/synthetic-data/#workshop-plant-a-copying-task-in-prose), [trace when the skill appears](/ai/llms/training-dynamics/#workshop-when-does-copying-emerge) and [try to fool the model with a second clue](/ai/llms/advanced-pre-training/#workshop-can-the-model-find-the-right-clue). Keep a separate score for how well it still predicts the original prose.
