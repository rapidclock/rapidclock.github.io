---
title: Model Distillation
layout: section
permalink: /ai/distillation/
description: "Train a smaller model from a larger model's predictions, measure what it picked up and decide whether to deploy it."
---

How much can a smaller model learn from a larger one? Start with [softmax](/ai/math/softmax-and-likelihood/), [gradient descent](/ai/math/gradient-descent/) and [NumPy](/ai/math/numpy/). Follow one ticket from the teacher’s second choice to the student’s first update. Train a router, then explore what changes when you can inspect hidden states, when the student writes its own reply and when the teacher gives you only worked answers.

The [handwriting project](/ai/distillation/handwritten-digits/) tests the method on previously unseen writers. The last workshop brings back [model abliteration](/ai/abliteration/) for a release decision on a trained transformer. Both use [PyTorch](/ai/images/pytorch/) on a CPU. The [teacher project](/ai/distillation/pretrained-teacher/) reuses a small pretrained model. The full handwriting study uses public data. Each program also has a local run without a paid API or a model download.
