---
title: "CPU, NVIDIA GPU or Apple Silicon"
description: "One script that runs on all three, what a GPU is good at and when it makes things slower, how to get the most out of a plain CPU, and what is different on a Mac. With timings from a real M1 Max."
level: Beginner
time: 30 min
kind: guide
requires:
  python: [torch]
prereqs:
  - /ai/pytorch/training/
next:
  - /ai/pytorch/debugging/
---

## Why it matters

You don't need a GPU to learn PyTorch, or to do useful work with it. Every program in this section runs on the CPU of an ordinary laptop. But one day a training run will take four hours, and somebody will tell you to "just use the GPU". Sometimes that makes it ten times faster. Sometimes it makes it **slower**, and nobody warned you.

This page shows how to write code that runs anywhere, and how to tell in advance which machine will win.

## The mental model

### Step 1: Two kitchens

A CPU is a kitchen with eight very good cooks. Each of them can do anything, right away. A GPU is a canteen across the street with thousands of cooks who all do the same thing at the same time. It is unbeatable for a thousand plates of pasta. For one fried egg, the walk across the street takes longer than the egg.

A large matrix product is a thousand plates of pasta. Adding 1 to a single number is an egg.

### Step 2: Two memories

An NVIDIA card has its own memory. A tensor lives in one or the other, and an operation needs all of its inputs in the same place:

- `model.to(device)` moves the weights. It changes the model you have.
- `x = x.to(device)` gives you a **copy** over there. Without the `x =`, nothing happens.

An Apple chip has a single memory that both parts share, so a large model fits as long as your Mac has room for it. PyTorch still treats the two as separate places, and you still have to write `.to(device)`.

### Step 3: The CPU writes orders, the GPU works through them

When you write `y = x @ w` with tensors on the GPU, the CPU puts a note on a pile and goes straight on to the next line. The GPU works through the pile. That is good: neither waits for the other. It ends as soon as you want to **see** a number. `print(loss)`, `loss.item()`, `.cpu()` and `if loss > 3:` all make the CPU stand still until the pile is done.

{% include viz.html type="device-timeline" title="Who waits for whom" caption="The upper lane is Python on the CPU, the lower lane is the GPU. Pick a case and step through it. Look at how much of the lower lane is empty." %}

## One script for every machine

The short function `pick_device` is all you need, and a `.to(device)` for the model and for everything that goes into it:

```python
"""One training script for a plain CPU, an NVIDIA card and an Apple chip."""
import torch
import torch.nn.functional as F
from torch import nn


def pick_device() -> torch.device:
    """The GPU of this machine if there is one PyTorch can use, else the CPU."""
    if torch.accelerator.is_available():
        return torch.accelerator.current_accelerator()      # cuda, mps, xpu ...
    return torch.device("cpu")


if __name__ == "__main__":
    device = pick_device()
    torch.manual_seed(0)
    x = torch.randn(4096, 32)                               # the data waits in ordinary memory
    y = (x[:, 0] * x[:, 1] > 0).long()

    model = nn.Sequential(nn.Linear(32, 256), nn.ReLU(), nn.Linear(256, 2)).to(device)
    optimiser = torch.optim.AdamW(model.parameters(), lr=3e-3)
    for epoch in range(15):
        for rows in torch.randperm(len(x)).split(256):
            xb, yb = x[rows].to(device), y[rows].to(device)  # one batch at a time crosses over
            loss = F.cross_entropy(model(xb), yb)
            optimiser.zero_grad()
            loss.backward()
            optimiser.step()

    with torch.inference_mode():
        right = (model(x.to(device)).argmax(dim=1) == y.to(device)).float().mean()
    print("trained on:", next(model.parameters()).device.type)
    print("learned it:", right.item() > 0.95)
```

```text
trained on: cpu
learned it: True
```

On a Mac with an Apple chip the first line says `mps`, on a machine with an NVIDIA card `cuda`. **MPS** stands for Metal Performance Shaders, Apple's library for work on the GPU. You will also see the older way of asking, and it still works: `torch.cuda.is_available()` and `torch.backends.mps.is_available()`.

Two habits make this painless. Pick the device **once**, at the top. And if you make a tensor inside `forward`, make it where the input is: `torch.zeros(n, device=x.device)`.

## When does the GPU win?

These are real timings from a MacBook Pro with an M1 Max (8 fast cores, 32 GB, PyTorch 2.16), in milliseconds. Other programs were running, so take them as a rough guide. A newer chip or an NVIDIA card moves the point where the GPU takes over. It doesn't remove it.

| The work | CPU | GPU | |
| --- | --- | --- | --- |
| add 1 to one number | 0.0015 | 0.19 | CPU, 130 times |
| multiply two 256 x 256 matrices | 0.03 | 0.30 | CPU, 10 times |
| multiply two 1024 x 1024 matrices | 1.2 | 1.2 | a draw |
| multiply two 4096 x 4096 matrices | 78 | 16 | GPU, 5 times |
| one training step, small network, batch of 16 | 1.2 | 1.5 | CPU, just |
| the same network, batch of 256 | 1.9 | 2.0 | a draw |
| the same network, batch of 32,768 | 56 | 11 | GPU, 5 times |
| one training step, ResNet-18, 32 photos | 621 | 90 | GPU, 7 times |
| one training step, language model, 10 million weights | 381 | 67 | GPU, 6 times |

Each trip there and back costs about a quarter of a millisecond, whatever is in it. (Back means that you wait for the result, as we did after each line of the table.) If the work itself takes less, stay on the CPU. That gives a simple rule. Networks for tables and other small jobs: use the CPU. Photos, sound, text: use the GPU. And if you do use it, give it large batches.

{% include drill.html id="pytorch-where" %}

You can run the same measurement on your own machine: [bench_devices.py](/assets/labs/pytorch/bench_devices.py) needs `torch` and `torchvision`, and takes a few minutes.

### Do not ask all the time

A hundred matrix products on that Mac, one after the other:

| | Time |
| --- | --- |
| let them run, ask for the result at the end | 6.4 ms |
| `.item()` after each one | 42 ms |

It is the same work. The second version walks across the street a hundred times. In a training loop, that is the friendly `print(loss.item())` in every step. Print every fiftieth, or add up `loss.detach()` on the GPU and look once per epoch.

### Take the time properly

The pile fools your stopwatch too. If you stop it right after the last line, you have measured how long it takes to **write the orders**: 4.0 ms on that Mac, where the work really took 6.5. Call `torch.accelerator.synchronize()` before you read the clock. And don't count the first round, because that is when the GPU gets its programs ready.

## Only a CPU

Many models in daily use run on a CPU: anything with tables, small networks for text and images, and a single request now and then. There are three things to try, and the order matters.

```python
"""What this CPU can do for you: threads, 16-bit numbers, and no recording."""
import os
import time

import torch
from torch import nn


def milliseconds(work, repeats: int = 15) -> float:
    work()
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        work()
        times.append(time.perf_counter() - start)
    return sorted(times)[repeats // 2] * 1000


if __name__ == "__main__":
    print("cores:", os.cpu_count(), "  threads PyTorch uses:", torch.get_num_threads(),
          "  instructions:", torch.backends.cpu.get_cpu_capability())
    model = nn.Sequential(nn.Linear(1024, 2048), nn.ReLU(), nn.Linear(2048, 2048), nn.ReLU(), nn.Linear(2048, 10)).eval()
    x = torch.randn(512, 1024)

    everyone = torch.get_num_threads()
    torch.set_num_threads(1)
    print(f"one thread           {milliseconds(lambda: model(x)):7.1f} ms")
    torch.set_num_threads(everyone)
    print(f"all threads          {milliseconds(lambda: model(x)):7.1f} ms")
    with torch.inference_mode():
        print(f"+ inference_mode     {milliseconds(lambda: model(x)):7.1f} ms")
        with torch.autocast("cpu", dtype=torch.bfloat16):
            print(f"+ bfloat16           {milliseconds(lambda: model(x)):7.1f} ms")
```

On a server CPU from Intel with four cores (a Xeon that has special instructions for 16-bit numbers) this prints:

```text
cores: 4   threads PyTorch uses: 4   instructions: AVX512
one thread              43.7 ms
all threads             18.5 ms
+ inference_mode        18.8 ms
+ bfloat16               3.5 ms
```

- **Threads.** PyTorch uses all the fast cores without being asked. Going from one to four made this about 2.4 times faster, not 4. It depends on the work, too. On the M1 Max, this program took 4.6 ms with one thread and 4.7 with eight, but a training step of ResNet-18 with 8 photos went from 384 ms to 183. If you start several programs next to each other, give each of them fewer threads with `torch.set_num_threads`, or they fight over the cores. Eight data loader workers and eight threads on eight cores are too many.
- **`inference_mode`.** Not much faster here, but it stops keeping what only training needs, so it uses less memory.
- **bfloat16.** Here it was five times faster, because this chip has instructions for it. **On a chip that doesn't, it is a disaster.** On the CPU of the M1 Max, the same switch made this program six times slower, and the language model from the table 100 times: 39 seconds instead of 0.4 for one step. Never switch it on without a stopwatch.

If that isn't enough, there is [compiling and smaller numbers](/ai/pytorch/faster/), and [an ONNX file or 8-bit weights](/ai/pytorch/shipping/) for a finished model. And there are three things that help on any machine: a smaller model, smaller pictures, and starting from a [pretrained model](/ai/pytorch/fine-tuning/) so that you need fewer steps.

**Installing.** On Linux, `pip install torch` brings several gigabytes of NVIDIA libraries with it. If you have no such card, get the small version: `pip install torch --index-url https://download.pytorch.org/whl/cpu`.

## Apple Silicon

It works out of the box: `pip install torch` on an M1 or later, macOS 15 or newer for the GPU, and nothing else to set up. These are the differences that you will meet.

**No 64-bit decimals.** The Apple GPU doesn't have them, and NumPy makes them by default:

```text
TypeError: Cannot convert a MPS Tensor to float64 dtype as the MPS framework doesn't support float64. Please use float32 instead.
```

Write `torch.tensor(array, dtype=torch.float32)`, and it won't happen.

**A few operations are missing.** You then get an error that names the operation. Set `PYTORCH_ENABLE_MPS_FALLBACK=1` in the terminal **before** you start Python, and PyTorch does just that step on the CPU. It costs two trips each time, so watch the speed if it happens in the middle of a loop.

**The memory is shared with everything else.** That Mac with 32 GB recommends at most 27 GB for the GPU. PyTorch goes beyond that before it gives up, and the Mac starts to swap to disk. So the first sign of too large a batch isn't an error. It is a computer that gets very slow. Look at the memory pressure in Activity Monitor.

**16-bit numbers save memory, not always time.** On the GPU of the M1 Max, bfloat16 made training **slower** (90 ms became 110 for ResNet-18), and float16 was exactly as fast as 32 bits. Newer chips may differ. Measure first.

**Other numbers, not wrong numbers.** The same seed gives different random numbers on `mps` than on `cpu`. If you need the same start on every machine, make the random tensor on the CPU and move it.

What a Mac can't do: anything that needs CUDA itself, such as some quantisation packages and most training over several GPUs. If a project's instructions say "requires CUDA", they mean it.

## NVIDIA

We had no NVIDIA card for these pages, so there are no timings here. The names and advice come from PyTorch's documentation.

- **Install the right build.** On Linux, `pip install torch` includes CUDA. On Windows it gives you the **CPU version**. There you need `pip install torch --index-url https://download.pytorch.org/whl/cu132`, and the [selector on pytorch.org](https://pytorch.org/get-started/locally/) shows the current line for your system. You don't install CUDA yourself. A recent driver is enough.
- **Check.** `torch.cuda.is_available()` should be `True`. If it is `False`, print `torch.__version__`: a `+cpu` at the end means that you have the wrong build.
- **`nvidia-smi`** in a terminal shows how busy the card is. If it sits at 20%, the GPU is waiting for your data loader.
- **`pin_memory=True`** in the loader and `x.to(device, non_blocking=True)` let the copy run while Python goes on.
- **16-bit numbers** are worth it here on nearly every card since 2020. See [Making It Faster](/ai/pytorch/faster/).

### Out of memory

`torch.OutOfMemoryError` means that the batch, the weights, the slopes and the optimiser's notes don't fit together. In this order:

1. Is something left over from before? A crashed notebook cell keeps its tensors. Restart it.
2. Do you add up `loss` instead of `loss.item()`? Then the record of every step stays alive.
3. Halve the batch, and add up the slopes of two of them. [Making It Faster](/ai/pytorch/faster/) shows how.
4. Then come 16-bit numbers and checkpointing, on the same page.

`torch.accelerator.max_memory_allocated()` tells you the highest point so far.

## Mistakes that bite

- **`x.to(device)` on a line of its own.** For a tensor, that makes a copy and throws it away. For a model, it works.
- **Two devices in one operation.** `Expected all tensors to be on the same device, but found at least two devices, mps:0 and cpu!` Usually it is a tensor that was made inside `forward`, or a mask or a mean kept as a plain attribute. Use `register_buffer`, and it moves along with the model.
- **The optimiser first, `.to(device)` afterwards.** Move the model first and make the optimiser second. That order is always right.
- **`.numpy()` on a GPU tensor.** NumPy only knows ordinary memory: `x.detach().cpu().numpy()`.
- **Moving the whole dataset batch by batch when it would fit.** If all of it takes 200 MB, move it once at the start and leave out the loader.
- **Saving on a GPU, loading elsewhere.** `torch.load(path, map_location="cpu")` works on any machine.

## Your turn

You have a network for a table with 40 columns, batches of 32 rows, and a hidden layer of width 64. A colleague wants to rent a GPU to make it faster. What do you expect? How would you find out in two minutes? And what could you change so that the GPU does win?

<details class="check">
<summary>An answer</summary>
<p>Expect the GPU to lose. The matrices are tiny, and each step pays for several trips. To find out, take the time for 200 steps on both, skip the first few, and call <code>synchronize()</code> before you read the clock. With far larger batches, 50,000 rows for example, the GPU would win per row. But then there are far fewer steps per epoch, so the learning rate and the number of epochs need another look. For a table that trains in a minute, the honest answer is to leave it on the CPU.</p>
</details>

## Check yourself

<details class="check">
<summary>Your training loop is on the GPU, but nvidia-smi shows 15% use. What are the two usual reasons?</summary>
<p>The data loader is too slow, so the GPU has nothing to do. Or the pieces of work are too small, or are broken up by <code>.item()</code> and <code>print</code>, so that it keeps waiting for the next order.</p>
</details>

<details class="check">
<summary>A matrix product on the GPU takes 0.02 ms according to time.time(), no matter how large the matrix is. What did you measure?</summary>
<p>How long it takes to write the order. The work hadn't been done yet when you read the clock.</p>
</details>

<details class="check">
<summary>A script works on your Mac's CPU. With mps it stops with a message about float64. Where did the 64-bit numbers come from?</summary>
<p>Almost always from NumPy or pandas, whose decimals have 64 bits. Turn them into <code>float32</code> when you make the tensor.</p>
</details>

<details class="check">
<summary>bfloat16 is five times faster on one CPU and a hundred times slower on another. How can that be?</summary>
<p>One has instructions that multiply such numbers directly. The other has to unpack each number, calculate, and pack it again, in slow general code. The switch only says what you want. The chip decides what it costs.</p>
</details>
