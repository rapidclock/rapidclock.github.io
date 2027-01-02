---
title: AI and LLMs
layout: section
permalink: /ai/
description: From the maths behind machine learning to how large language models work and where the field stands in December 2026. Search, Monte Carlo methods, classical machine learning, neural networks, transformers and a GPT you build yourself, then image generators and models that see, every idea built by hand.
---

This track takes you from the maths behind machine learning to how a large language model works and where the field stands in December 2026. It is a map, not a corridor: follow the shortest route to building your own GPT, read section by section, or jump to what you need and let each page tell you what it builds on.

You need to be comfortable reading Python. You do not need any background in machine learning, statistics or calculus. If you can work with fractions and solve 3x + 2 = 11, the [maths section](/ai/math/) builds everything else, one page at a time. Every page starts from a concrete situation and builds one idea at a time. Most then give you something to play with, and walk you through building the idea yourself, a few lines at a time, with something to run and something to break. From the first page to a GPT of your own, the code uses plain Python and NumPy and nothing else, so nothing hides inside a framework, and one early page teaches all of NumPy you will need. The pre-training labs, the image and multimodal projects, the model workshops and the capstone also use PyTorch. Both are in the [Toolkit](/ai/toolkit/), and [PyTorch](/ai/pytorch/) is a course of its own there that you can leave out until you need it. The pretrained labs use two small public checkpoints and the Transformers library. Each has an offline rehearsal once the basic packages are installed.

Every term is explained where it first appears, and the [glossary](/ai/glossary/) has them all in one place.

{% include learning-map.html track="ai" %}

## How to read it

The map above shows every page and what it builds on. Some ways through it:

- **Depth first, to a working GPT.** 30 pages, about 11 hours of reading. It is exactly what the last of them, a GPT written from scratch, needs. If you type every build on the way, you will have written gradient descent, logistic regression, a neural network with backpropagation, an autograd engine, word vectors, a tokenizer, attention, a transformer block and a GPT.
- **Practitioner.** 16 pages, about five hours, for engineers who use LLM APIs and want a correct mental model without the calculus or the code.
- **Know your maths already?** Skip to [Learning from Data](/ai/ml/learning-from-data/). Later pages link back to the exact maths page they rely on, so you can fill gaps as you meet them.
- **To PyTorch, hands on.** 15 pages, about seven hours. [This part of the Toolkit](/ai/pytorch/) gets you used to the library with small programs that run on a laptop: your own networks, training, pretrained models, fine-tuning, and the CPU, NVIDIA and Apple chips. If you can program and want to build something soon, you can start there and look up the theory as you meet it.
- **To your own image generator, or your own vision-language model.** 13 and 11 pages, about five and a half hours and about five, once you know the basics of neural networks. Both end with a complete project on public data: a model that draws what you type, and one that answers questions about real photos.
- **To Monte Carlo methods.** 29 pages, about 14 hours: the probability pages, then [estimating, simulating and sampling](/ai/monte-carlo/) from a die roll to Bayesian models, tree search and three projects. It needs none of the machine learning sections, but some pages use logarithms, matrices or gradients. Each page names the maths pages it builds on.
- **To changing a model safely.** 56 pages, about 42 hours. In [Model Abliteration](/ai/abliteration/) trace a decision through a pretrained transformer and test what else a weight edit changes. In [Model Distillation](/ai/distillation/) teach a smaller [story generator](/ai/distillation/generative-student/), investigate a [handwriting model that forgets](/ai/distillation/updating-a-student/) and diagnose a [speech recogniser that fails under interference](/ai/distillation/field-assessment/). The section introductions include separate time estimates for independent projects.
- **To a language model of your own.** The [capstone](/ai/capstone/) is one project in thirteen pages, about nine hours of reading and a weekend of training. It uses nearly every other section, so it comes last: you clean a public dataset, build and train a small modern transformer, teach it to chat, test it, safeguard it, give it eyes and teach it a subject of your own. Then you try three ideas of the largest models on it: experts, working written before the answer, and a search and a calculator.
- **Section by section.** All 209 pages in the order of the map, about 115 hours of reading. Each section finishes one layer of the field before the next begins, the way a university course would run. The search, Monte Carlo and PyTorch sections stand apart from the main line: read them in place, later, or not at all.
- **Side quests.** Short, self-contained branches: classical AI, simulation and error bars, computer vision, sequence models before attention, working with data, pre-training, safety engineering, and what makes a 2026 model fast to serve. Pick them from the route menu on the map.

The time shown on each page is for reading it and using its visual. Building the program yourself and trying the exercises roughly doubles it, and it is where most of the learning happens.

<div class="callout callout-tip" markdown="1">
**Five ideas carry the whole track.** Describe things as vectors. Score a guess with a loss. Follow the gradient downhill. Test on data the model has not seen. Predict the next token, and let every token look at every other to do it. If you finish able to find those five inside a system you have never seen, the track has done its job.
</div>

Papers matter in this field, and several of the important ones are short and readable. Where an idea comes from a paper, the page explains the paper in plain words and says which parts are worth your time. The [reading list](/ai/reading-list/) collects them.
