---
title: Model Abliteration
layout: section
permalink: /ai/abliteration/
description: "Find a direction inside a model, remove it for one prediction, then edit a layer and test what else changed."
---

A support desk holds ordinary tickets because of an old tag. Begin with [vectors](/ai/math/vectors/) and [NumPy](/ai/math/numpy/). Work out which way the tag moves a pair of numbers. Before changing the model, try swapping those numbers between two runs. You will meet a strong signal the model ignores and a weak one that changes its answer.

Use [matrices](/ai/math/vectors-and-matrices/) to save an edit and [singular values](/ai/math/rank-and-svd/) to handle overlapping effects. Move from a transformer you train yourself to a [pretrained language model](/ai/abliteration/pretrained-model/). Follow a message through an attention head, test what a sparse feature explains and [edit a story generator](/ai/abliteration/decoder-intervention/). Keep the Python files together. The two full studies download about 18 MB and 5 MB respectively after package installation. Reuse both checkpoints in [Model Distillation](/ai/distillation/).

## Set up Python

The first exercises in both this section and [Model Distillation](/ai/distillation/) need only Python and NumPy. If you want to try the ideas before installing anything, start with the interactive ticket in [Removing a Direction](/ai/abliteration/removing-a-direction/#try-it-yourself).

Create an empty folder for your experiments. Open a terminal in that folder. With Python 3.11 or 3.12 installed, run these commands one at a time on macOS or Linux.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install numpy
.venv/bin/python -c "import numpy as np; print(np.array([3, 1]) @ np.array([1, -1]))"
```

On Windows with Python 3.12, use `py -3.12 -m venv .venv` for the first line and `.\.venv\Scripts\python.exe` in place of `.venv/bin/python` for the others. The first command creates a private Python environment. The next installs NumPy there. The last should print **2** because it multiplies corresponding entries and adds 3 and −1.

Whenever a lesson says `python direction.py`, run `.venv/bin/python direction.py` or `.\.venv\Scripts\python.exe direction.py` from that same folder. Use the same replacement for `python -m pip` when a later exercise introduces PyTorch. If you get `ModuleNotFoundError`, repeat the short check above and check which Python ran the file. Avoid naming your own files `numpy.py` or `torch.py` because Python can import them instead of the package.

For a guided build, save the pieces in order in a plain text file with the indicated `.py` name. Alternatively, use the **Python** tab under **In code** for the whole program. Keep an unchanged copy for comparison. An `assert` checks a prediction and stays silent when it passes. If it stops the program, print the two values just above the failing line and compare them with your prediction.

## How to check an experiment

Before opening an answer, write down the original decision, the change you expect and one thing that should stay the same. For example, removing a forwarding tag should let a public billing ticket through while a private copy stays on hold. If the result surprises you, print one ticket at each step before reading the average. Keep that ticket as a test.

In later workshops the same habit gives you a **baseline** (the unchanged run), a **control** (a trial with a predictable result) and a **paired comparison** (the same examples before and after). The [final audit](/ai/abliteration/paired-audit/) includes a worked submission and a replay script. Try your own investigation before opening them.

## What to keep as you work

Keep the original inputs, the exact layer and token you changed, the before-and-after scores and at least one case where a control failed. The [four-way experiment](/ai/abliteration/four-way-mediation/) will ask you to reconcile two measurements of the same head. Later you will test the edit [after fine-tuning](/ai/abliteration/fine-tuning-an-edit/) and give a second engineer a [replayable audit](/ai/abliteration/paired-audit/).

The 22 lessons total about 15 hours of guided study. For independent work, allow another 4–6 hours to reproduce the pretrained measurements with a second template, 4–6 hours to extend the [superposition study](/ai/abliteration/reproducing-superposition/) and 4–6 hours for the final investigation on an unfamiliar model. These are planning estimates. Move on when you can explain what the intervention changed and which competing explanation still fits.
