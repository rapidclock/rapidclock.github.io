---
title: "PyTorch"
layout: section
permalink: /ai/pytorch/
description: "Learn the library that most neural networks are written in by using it: tensors, gradients, training, pretrained models and fine-tuning, on a plain CPU, an NVIDIA card or an Apple chip."
---

PyTorch does three things. It calculates with blocks of numbers, like NumPy. It tells you how to change any number to get a better result. And it does both on whatever chip you have. Everything else, the layers, the optimisers, the data loaders, is built from those three.

These pages get you used to it by doing. Each one has small, complete programs that you can copy and run, and their real output. Most take a few seconds on a laptop **without a GPU**. They show the mistakes too, because in PyTorch many mistakes don't stop the program. What a neural network is, and why it learns, is in [Neural Networks](/ai/neural-networks/). If that is new to you, read there up to [Training in Practice](/ai/neural-networks/training-in-practice/) first. The full list of functions is in the [official documentation](https://docs.pytorch.org/docs/stable/).

## Where to start

The first five pages are the base, and they build on each other. After that, take what you need.

| I want to ... | Page |
| --- | --- |
| understand shapes, types and why my tensors don't fit together | [Tensors](/ai/pytorch/tensors/) |
| know what `backward()` does, and use it for more than networks | [Gradients](/ai/pytorch/gradients/) |
| write my own network | [Building Models](/ai/pytorch/models/) |
| feed it a CSV file, texts or photos | [Feeding It Data](/ai/pytorch/data/) |
| train it, and copy a complete script | [Training](/ai/pytorch/training/) |
| use my GPU or my Mac, or get by with a CPU | [CPU, NVIDIA GPU or Apple Silicon](/ai/pytorch/devices/) |
| find out why it doesn't learn | [Finding the Bug](/ai/pytorch/debugging/) |
| predict from a table, or recognise pictures | [Networks for Tables and Images](/ai/pytorch/tables-and-images/) |
| work with text or measurements over time | [Networks for Sequences](/ai/pytorch/sequences/) |
| save a model, or continue a run that stopped | [Saving and Loading](/ai/pytorch/saving/) |
| use a model that somebody else trained | [Using Pretrained Models](/ai/pytorch/pretrained/) |
| teach such a model my own task | [Fine-Tuning](/ai/pytorch/fine-tuning/) |
| wait less, or fit more into memory | [Making It Faster](/ai/pytorch/faster/) |
| train on more than one GPU | [Several GPUs](/ai/pytorch/several-gpus/) |
| put a model into a service or an app | [Shipping a Model](/ai/pytorch/shipping/) |

In a hurry? [PyTorch for This Track](/ai/images/pytorch/) is a single page with just enough to read the programs in this track.

## Install it

You need Python 3.11 or newer. The pages were written and run with PyTorch 2.16.

| Your computer | Command |
| --- | --- |
| **Mac with an Apple chip** | `pip install torch torchvision` (the GPU is included) |
| **Linux without a GPU** | `pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu` (a tenth of the download) |
| **Linux with an NVIDIA card** | `pip install torch torchvision` |
| **Windows without a GPU** | `pip install torch torchvision` |
| **Windows with an NVIDIA card** | `pip install torch torchvision --index-url https://download.pytorch.org/whl/cu132` |

For AMD cards and everything else, the [selector on pytorch.org](https://pytorch.org/get-started/locally/) shows the right line. Then ask what it has found:

```python
import torch

print(torch.__version__)
print(torch.accelerator.current_accelerator() if torch.accelerator.is_available() else "cpu")
```

The first line is the version. The second is `mps` on a Mac, `cuda` with an NVIDIA card, and `cpu` otherwise. All three are fine for these pages. If you have such a chip or card and still see `cpu`, [CPU, NVIDIA GPU or Apple Silicon](/ai/pytorch/devices/) says what to check. Some of them also need `pip install scikit-learn`, for a set of small handwritten digits that comes with it. A few later pages use more. This installs all of it: `pip install safetensors transformers peft onnx onnxscript onnxruntime torchao fastapi httpx2`.

**Your numbers may differ a little from the ones shown.** The programs fix the random numbers, so on the same computer you get the same result each time. But another chip rounds differently, and after a few hundred steps that shows. If the page says 95.7% and you see 95.3%, all is well. If you see 40%, it isn't.

## When not to use it

For a table with a few thousand rows, scikit-learn is quicker to write and often better. To run a finished language model, take a program made for it, such as llama.cpp or Ollama. And for ordinary calculations with arrays, [NumPy](/languages/frameworks/python/numpy-scipy/) is lighter. PyTorch pays off when something has to **learn**, or when the calculation is large and you have a GPU.
