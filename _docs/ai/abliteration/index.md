---
title: Model Abliteration
layout: section
permalink: /ai/abliteration/
description: "Find a direction inside a model, remove it for one prediction, then edit a layer and test what else changed."
---

A support desk holds ordinary tickets because of an old tag. Begin with [vectors](/ai/math/vectors/) and [NumPy](/ai/math/numpy/). Work out which way the tag moves a pair of numbers. Before changing the model, try swapping those numbers between two runs. You will meet a strong signal the model ignores and a weak one that changes its answer.

Use [matrices](/ai/math/vectors-and-matrices/) to save an edit and [singular values](/ai/math/rank-and-svd/) to handle overlapping effects. Move from a transformer you train yourself to a [pretrained language model](/ai/abliteration/pretrained-model/). Follow a message through an attention head, test what a sparse feature explains and [edit a story generator](/ai/abliteration/decoder-intervention/). Keep the Python files together. The two full studies download about 18 MB and 5 MB respectively after package installation. Reuse both checkpoints in [Model Distillation](/ai/distillation/).

## What to keep as you work

Keep the original inputs, the exact layer and token you changed, the before-and-after scores and at least one case where a control failed. The [four-way experiment](/ai/abliteration/four-way-mediation/) will ask you to reconcile two measurements of the same head. Later you will test the edit [after fine-tuning](/ai/abliteration/fine-tuning-an-edit/) and give a second engineer a [replayable audit](/ai/abliteration/paired-audit/).

The 22 lessons total about 15 hours of guided study. For independent work, allow another 4–6 hours to reproduce the pretrained measurements with a second template, 4–6 hours to extend the [superposition study](/ai/abliteration/reproducing-superposition/) and 4–6 hours for the final investigation on an unfamiliar model. These are planning estimates. Move on when you can explain what the intervention changed and which competing explanation still fits.
