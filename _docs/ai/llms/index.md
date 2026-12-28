---
title: "Large Language Models"
layout: section
permalink: /ai/llms/
description: "GPT-1, 2 and 3, then what turns a raw model into a product: instruction tuning, data, pre-training, fine-tuning, retrieval, tools and evaluation."
---

The same network, made a thousand times larger and trained on the internet, turned out to do things nobody trained it to do. These pages follow that story through GPT-3, then cover what turns a raw model into something useful: instruction tuning, data, [model pre-training](/ai/llms/model-pre-training/), [advanced pre-training techniques](/ai/llms/advanced-pre-training/), adaptation, retrieval, tools and honest evaluation.

## Follow the pre-training experiments

The sidebar groups material by topic. For a first run, follow the sequence below instead. Each row ends with something you can check before spending more time training. The reading estimates exclude installation and time spent running experiments.

| Start here | What to do before moving on |
| --- | --- |
| [Prepare text](/ai/llms/training-data/#step-9-split-by-document-and-keep-test-sets-out) and [start with three messages](/ai/llms/model-pre-training/) | Draw an input and target row. Explain which tokens the model can see and which guesses count. |
| [Lab 1](/ai/llms/model-pre-training/#lab-1-find-the-prediction-that-went-wrong) → [Advanced Pre-training](/ai/llms/advanced-pre-training/) through [Lab 2](/ai/llms/advanced-pre-training/#lab-2-can-one-bank-learn-two-meanings) | Find the word that gets worse. Give a second meaning to `bank` without losing the first. The two labs use the same NumPy program. |
| [Lab 3](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch) → [Optimisation](/ai/llms/training-dynamics/) → [Synthetic Data](/ai/llms/synthetic-data/) | Use PyTorch to check the gradients and restart. Diagnose an oversized update and a missing sensor code. Read each topic through its first experiment, saving its named workshops for later. |
| [Lab 4](/ai/llms/model-pre-training/#lab-4-what-did-the-model-learn-from-six-winters) → [Lab 5](/ai/llms/advanced-pre-training/#lab-5-how-much-model-can-you-afford) → [optimiser comparison](/ai/llms/training-dynamics/#workshop-change-one-set-of-weights) → [two writers](/ai/llms/synthetic-data/#workshop-let-two-models-write-the-tags) | Use the same Chicago measurements to choose a model size, compare update rules and decide whether generated tags add value. |
| [Lab 6](/ai/llms/model-pre-training/#lab-6-can-a-transformer-beat-a-table) → [plant a copying task](/ai/llms/synthetic-data/#workshop-plant-a-copying-task-in-prose) → [trace the updates](/ai/llms/training-dynamics/#workshop-when-does-copying-emerge) → [test context](/ai/llms/advanced-pre-training/#workshop-can-the-model-find-the-right-clue) | Measure whether copying transfers to new positions and survives a distraction. Check what happened to ordinary reading. |
| [Budget a run](/ai/llms/advanced-pre-training/#workshop-would-you-start-the-full-run) → [plan the story project](/ai/capstone/the-plan/) | Predict cost, run the rehearsal, interrupt it and defend a decision to continue or stop. |

**What carries over?** Keep the scripts, original data and your notes. Each command creates fresh weights unless it explicitly resumes a saved state. A shared decoder means the same design. A shared checkpoint means the same learned numbers and training history. Reusing an experiment folder does not transfer a skill between models.

For each run, record the prediction you made beforehand, the one change you tried, the data split, seed, device, scored targets, result by group and next decision. When comparing two runs, circle every field that differs. Two unexplained differences mean you still have work to do before attributing the result to one of them.
