---
title: Model Distillation
layout: section
permalink: /ai/distillation/
description: "Train a smaller model from a larger model's predictions, measure what it picked up and decide whether to deploy it."
---

How much can a smaller model learn from a larger one? Start with [softmax](/ai/math/softmax-and-likelihood/), [gradient descent](/ai/math/gradient-descent/) and [NumPy](/ai/math/numpy/). Follow one ticket from the teacher’s second choice to the student’s first update. Train a router, then explore what changes when you can inspect hidden states, when the student writes its own reply and when the teacher gives you only worked answers.

Compare [a 90-byte classifier](/ai/distillation/packing-a-student/) with a simple rule. Move on to a [full-vocabulary decoder](/ai/distillation/generative-student/) and then a [handwriting service](/ai/distillation/handwritten-digits/) that must recognise new digits without forgetting old ones. Reuse the folder from [Model Abliteration](/ai/abliteration/) for the two small checkpoints. The full handwriting project uses a separate public archive. Every program also has an offline rehearsal. Bring your evidence to the [release workshop](/ai/distillation/release-workshop/).
