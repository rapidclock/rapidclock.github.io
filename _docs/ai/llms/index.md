---
title: "Large Language Models"
layout: section
permalink: /ai/llms/
description: "GPT-1, 2 and 3, then what turns a raw model into a product: instruction tuning, data, pre-training, fine-tuning, retrieval, tools and evaluation."
---

The same network, made a thousand times larger and trained on the internet, turned out to do things nobody trained it to do. These pages follow that story through GPT-3, then cover what turns a raw model into something useful: instruction tuning, data, [model pre-training](/ai/llms/model-pre-training/), [advanced pre-training techniques](/ai/llms/advanced-pre-training/), adaptation, retrieval, tools and honest evaluation.

To **train a base model**, start with [three weather reports](/ai/llms/model-pre-training/). Trace a prediction by hand and train a small transformer. Then [change its reading list](/ai/llms/advanced-pre-training/) and measure what it forgets. In the [PyTorch workshop](/ai/llms/model-pre-training/#lab-3-can-you-trust-a-packed-batch) check every gradient and reproduce a restart. With that same decoder, [investigate a failed training run](/ai/llms/training-dynamics/) and [test a synthetic corpus](/ai/llms/synthetic-data/) on a CPU or GPU. Use the [budget exercise](/ai/llms/advanced-pre-training/#workshop-would-you-start-the-full-run) to plan your [first run on stories](/ai/capstone/pre-training/).
