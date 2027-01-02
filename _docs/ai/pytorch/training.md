---
title: "Training"
description: "The five lines at the heart of every training script, what goes wrong without each of them, which loss wants what, how to find a learning rate, and one complete script to copy."
level: Beginner
time: 30 min
kind: guide
requires:
  python: [torch, sklearn]
prereqs:
  - /ai/pytorch/gradients/
  - /ai/pytorch/models/
  - /ai/pytorch/data/
next:
  - /ai/pytorch/devices/
---

## Why it matters

Keras has `model.fit()`. PyTorch doesn't. You write the loop yourself, and that puts people off at first. It is about ten lines, it is nearly the same in every project, and because it is yours you can change any part of it: two networks at once, a loss that you made up, a check after every tenth step.

The loop is the easy part. Knowing whether it **works** is harder, because a broken loop also runs to the end and also prints a loss.

## The mental model

### Step 1: Five lines

```python
scores = model(x)                      # 1. predict
loss = F.cross_entropy(scores, y)      # 2. one number: how wrong was that?
optimiser.zero_grad()                  # 3. forget the slopes of the last batch
loss.backward()                        # 4. new slopes, one for each weight
optimiser.step()                       # 5. move each weight a little
```

Each line has one job, and you can tell what happens without it:

| Leave out | What you see |
| --- | --- |
| `zero_grad()` | the slopes of all earlier batches pile up. It learns, badly, and jumps around (in the script below another line hides that) |
| `backward()` | no slopes, so no weight moves. The validation loss stays the same to the last digit. The training loss only wobbles, because each batch holds other examples |
| `step()` | the slopes are there and nobody uses them. It looks the same as without `backward()` |

### Step 2: The model has two moods

Dropout switches off random parts of the network while it learns. Batch normalisation uses the average of the current batch. Both must behave differently once you **use** the network. `model.train()` and `model.eval()` flip that switch. They don't train anything, and they don't evaluate anything.

`eval()` doesn't stop PyTorch from recording either. That is the other switch, `torch.inference_mode()`. When you measure, you want both.

### Step 3: Three piles of data

- **Training**: the network learns from these.
- **Validation**: you look at these while you work, to choose the size of the network, the learning rate, and the moment to stop.
- **Test**: you look once, at the end.

Why the third? If you try fifty settings and keep the best one, you have picked the one that suits the validation pile, partly by luck. Its score there is a little too good. Only data that had no part in any choice gives you an honest number.

## A complete script

Handwritten digits, 8 by 8 pixels. This has everything that a small project needs. Copy it, and change the parts you need:

```python
"""A complete training script: 1,797 handwritten digits, a small network, about two seconds on a laptop."""
import copy

import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn
from torch.utils.data import DataLoader, TensorDataset, random_split

EPOCHS, BATCH, RATE = 30, 64, 3e-3


def make_loaders() -> tuple[DataLoader, DataLoader, DataLoader]:
    digits = load_digits()
    x = torch.tensor(digits.data, dtype=torch.float32) / 16      # 64 brightness values between 0 and 1
    y = torch.tensor(digits.target)                              # 0 to 9, whole numbers
    parts = random_split(TensorDataset(x, y), [1200, 297, 300], generator=torch.Generator().manual_seed(0))
    return tuple(DataLoader(part, batch_size=BATCH, shuffle=(n == 0)) for n, part in enumerate(parts))


def train_one_epoch(model: nn.Module, loader: DataLoader, optimiser, schedule) -> float:
    model.train()
    total = 0.0
    for x, y in loader:
        loss = F.cross_entropy(model(x), y)      # 1. predict and measure
        optimiser.zero_grad()                    # 2. forget the last batch
        loss.backward()                          # 3. find the slopes
        nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimiser.step()                         # 4. move the weights
        schedule.step()
        total += loss.item() * len(y)
    return total / len(loader.dataset)


@torch.inference_mode()
def measure(model: nn.Module, loader: DataLoader) -> tuple[float, float]:
    model.eval()
    loss = right = 0.0
    for x, y in loader:
        scores = model(x)
        loss += F.cross_entropy(scores, y, reduction="sum").item()
        right += (scores.argmax(dim=1) == y).sum().item()
    return loss / len(loader.dataset), right / len(loader.dataset)


def main() -> None:
    torch.manual_seed(0)
    train, check, test = make_loaders()
    model = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Dropout(0.2), nn.Linear(128, 10))
    optimiser = torch.optim.AdamW(model.parameters(), lr=RATE, weight_decay=0.01)
    schedule = torch.optim.lr_scheduler.OneCycleLR(optimiser, max_lr=RATE, total_steps=EPOCHS * len(train))

    best_loss, best_weights = float("inf"), None
    print("epoch  train loss  check loss  check right")
    for epoch in range(1, EPOCHS + 1):
        train_loss = train_one_epoch(model, train, optimiser, schedule)
        check_loss, check_right = measure(model, check)
        if check_loss < best_loss:
            best_loss, best_weights = check_loss, copy.deepcopy(model.state_dict())
        if epoch in (1, 2, 5, 10, 20, 30):
            print(f"{epoch:5}  {train_loss:10.3f}  {check_loss:10.3f}  {check_right:11.1%}")

    model.load_state_dict(best_weights)
    print(f"test, looked at once: {measure(model, test)[1]:.1%}")


if __name__ == "__main__":
    main()
```

```text
epoch  train loss  check loss  check right
    1       2.299       2.283        21.5%
    2       2.256       2.220        39.4%
    5       1.434       1.136        83.2%
   10       0.240       0.218        94.6%
   20       0.100       0.120        98.0%
   30       0.084       0.109        98.0%
test, looked at once: 95.7%
```

Four things in there are easy to overlook:

- **`total += loss.item() * len(y)`**. The last batch is smaller, so a plain average of the batch losses would be slightly off. And `.item()` turns the loss into an ordinary number. Without it, you keep the record of every batch alive.
- **`copy.deepcopy(model.state_dict())`**. `state_dict()` doesn't copy. It hands you the live weights, and they move on with the next step. Without the copy, your "best" weights are always the last ones.
- **The loss while learning is higher than in the check** in the middle of the run (0.240 against 0.218). That isn't a mistake. Dropout makes the task harder while training, and the training loss is an average over the epoch, most of it from before the network got that good.
- **`clip_grad_norm_(..., 1.0)`** is a seat belt. If all the slopes taken together are longer than 1, it shortens them, so one strange batch can't throw the network far off. It also hides a fault. Delete `zero_grad()` here, and the result is as good as before, because the pile of old slopes is cut down to 1 each time. Delete the clipping as well, and only about 90% are right.

## Which loss?

The question decides the loss, and the loss decides the shape and type of the target. Most of the errors in this area come from the second column:

| You predict | Output and target | Loss |
| --- | --- | --- |
| a number | both `(batch,)`, both float | `F.mse_loss`, or `F.l1_loss` if a few values are far off |
| one of K classes | scores `(batch, K)`, target `(batch,)` with **whole numbers** 0 to K-1 | `F.cross_entropy` |
| yes or no, or several tags at once | scores and target `(batch, tags)`, both **float** | `F.binary_cross_entropy_with_logits` |
| one of K classes at each position | `flatten` both, padding marked with -100 | `F.cross_entropy` |

```python
"""What each loss wants from you: the shape and type of the target decide."""
import torch
import torch.nn.functional as F

if __name__ == "__main__":
    torch.manual_seed(0)
    features = torch.randn(4, 16)                # what the last hidden layer hands over, for 4 examples

    # A number: the price of a flat.
    price = torch.nn.Linear(16, 1)(features).squeeze(1)
    print("a number      ", tuple(price.shape), F.mse_loss(price, torch.tensor([1.2, 0.8, 2.0, 1.1])).shape)

    # One of several: which digit. Scores for each class, and the NUMBER of the right class.
    scores = torch.nn.Linear(16, 10)(features)
    digit = torch.tensor([3, 0, 9, 9])
    print("one of ten    ", tuple(scores.shape), tuple(digit.shape), digit.dtype, F.cross_entropy(scores, digit).shape)

    # Any number of tags: a photo with a dog and a beach. A 0.0 or 1.0 for each tag.
    tags = torch.nn.Linear(16, 5)(features)
    present = torch.tensor([[1, 0, 1, 0, 0], [0, 0, 0, 0, 0], [0, 1, 0, 0, 1], [1, 0, 0, 0, 0]]).float()
    print("any of five   ", tuple(tags.shape), tuple(present.shape), present.dtype, F.binary_cross_entropy_with_logits(tags, present).shape)

    # One of several, at every position: the next word. Examples and positions become one long list.
    words = torch.nn.Linear(16, 50)(torch.randn(4, 7, 16))
    following = torch.randint(50, (4, 7))
    following[0, 5:] = -100                      # padding: do not count these
    print("at each place ", tuple(words.shape), tuple(following.shape), F.cross_entropy(words.flatten(0, 1), following.flatten()).shape)
```

```text
a number       (4,) torch.Size([])
one of ten     (4, 10) (4,) torch.int64 torch.Size([])
any of five    (4, 5) (4, 5) torch.float32 torch.Size([])
at each place  (4, 7, 50) (4, 7) torch.Size([])
```

`cross_entropy` wants the **raw scores**. It does the softmax by itself. If you add one, it still runs and still learns, only worse. [Finding the Bug](/ai/pytorch/debugging/) shows what that looks like.

If none of them fits, write your own. A loss is any calculation that ends in one number and has slopes. A pizza shop promises a delivery time. Ten minutes too early is fine, ten minutes too late is an angry customer:

```python
"""A loss of your own: a pizza that comes too late is worse than one that comes too early."""
import torch
from torch import nn


def squared(guess: torch.Tensor, truth: torch.Tensor) -> torch.Tensor:
    return ((guess - truth) ** 2).mean()


def late_hurts(guess: torch.Tensor, truth: torch.Tensor) -> torch.Tensor:
    late = truth - guess                                   # positive: it came later than we said
    return torch.where(late > 0, 9 * late, -late).mean()   # each late minute counts nine times


if __name__ == "__main__":
    torch.manual_seed(0)
    distance = torch.rand(2000, 1) * 8                                          # kilometres
    minutes = 15 + 3 * distance + 5 * torch.distributions.Exponential(1.0).sample((2000, 1))

    for loss_function in (squared, late_hurts):
        model = nn.Linear(1, 1)
        optimiser = torch.optim.AdamW(model.parameters(), lr=0.1)
        for _ in range(6000):
            loss = loss_function(model(distance), minutes)
            optimiser.zero_grad()
            loss.backward()
            optimiser.step()
        with torch.inference_mode():
            promise = model(torch.tensor([[4.0]])).item()
            late = (minutes > model(distance)).float().mean().item()
        print(f"{loss_function.__name__:11} for 4 km we promise {promise:4.1f} minutes, and {late:.0%} come late")
```

```text
squared     for 4 km we promise 32.0 minutes, and 37% come late
late_hurts  for 4 km we promise 38.6 minutes, and 10% come late
```

It is the same network and the same data. The squared error aims for the average, and with a few very late pizzas that leaves many customers waiting. The second one counts a late minute nine times, so it moves its promise until only about one in ten comes late.

## Which optimiser, which learning rate?

Start with `torch.optim.AdamW`. It gives each weight a step size of its own, and it forgives a lot. `SGD` with momentum can end up slightly better for image networks, if you have the time to tune it.

The learning rate matters more than anything else you can set. Try powers of ten before you try anything clever:

```python
"""The learning rate, from far too small to far too large."""
import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn


def final_loss(rate: float, x: torch.Tensor, y: torch.Tensor) -> tuple[float, float]:
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10))
    optimiser = torch.optim.AdamW(model.parameters(), lr=rate)
    for _ in range(10):
        for rows in torch.randperm(1200).split(64):
            loss = F.cross_entropy(model(x[rows]), y[rows])
            optimiser.zero_grad()
            loss.backward()
            optimiser.step()
    with torch.inference_mode():
        scores = model(x[1200:])
        return F.cross_entropy(scores, y[1200:]).item(), (scores.argmax(dim=1) == y[1200:]).float().mean().item()


if __name__ == "__main__":
    digits = load_digits()
    x, y = torch.tensor(digits.data, dtype=torch.float32) / 16, torch.tensor(digits.target)
    for rate in [1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0]:
        loss, right = final_loss(rate, x, y)
        print(f"rate {rate:<7g} loss {loss:6.2f}  right {right:4.0%}  {'#' * round(right * 40)}")
```

```text
rate 1e-05   loss   2.29  right  15%  ######
rate 0.0001  loss   2.04  right  65%  ##########################
rate 0.001   loss   0.46  right  88%  ###################################
rate 0.01    loss   0.27  right  93%  #####################################
rate 0.1     loss   0.46  right  89%  ####################################
rate 1       loss   2.11  right  19%  ########
```

There is a wide valley between 0.001 and 0.1, and a cliff on each side. On the left, the network learns correctly but far too slowly: with 1e-5 it takes more than 900 epochs to get where 1e-3 is after 10. On the right, it steps over the target each time, and where it ends is luck. On another computer your last line may well say 28%. Pick a value from the middle of the valley, and if in doubt the smaller one. Good first guesses are 1e-3 for a small network from nothing, and 1e-5 to 1e-4 for [fine-tuning](/ai/pytorch/fine-tuning/).

A **schedule** changes the rate along the way: start small while the weights are still random, go up, and end small so that it can settle. `OneCycleLR` in the script does that. Call `schedule.step()` once per batch for this one. Others, such as `ReduceLROnPlateau`, are called once per epoch, and this one wants to see the loss: `schedule.step(check_loss)`.

## Before you train on everything

Take 32 examples and try to learn them by heart. A healthy network can do that in a few seconds. If it can't, something is broken, and more data won't fix it.

```python
"""Before you train on everything: can the network learn 32 examples by heart?"""
import torch
import torch.nn.functional as F
from sklearn.datasets import load_digits
from torch import nn


def by_heart(model: nn.Module, x: torch.Tensor, y: torch.Tensor, steps: int = 200) -> list[float]:
    optimiser = torch.optim.AdamW(model.parameters(), lr=3e-3)
    losses = []
    for _ in range(steps):
        loss = F.cross_entropy(model(x), y)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
        losses.append(loss.item())
    return losses


if __name__ == "__main__":
    digits = load_digits()
    x, y = torch.tensor(digits.data[:32], dtype=torch.float32) / 16, torch.tensor(digits.target[:32])

    torch.manual_seed(0)
    healthy = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10))
    broken = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10), nn.ReLU())    # a ReLU too many
    for name, model in [("healthy", healthy), ("broken", broken)]:
        losses = by_heart(model, x, y)
        print(f"{name:8} first {losses[0]:.2f}   after 50 {losses[49]:.3f}   after 200 {losses[-1]:.3f}")
    print(f"a guess among ten should cost {torch.tensor(10.0).log().item():.2f}")
```

```text
healthy  first 2.32   after 50 0.072   after 200 0.003
broken   first 2.31   after 50 0.851   after 200 0.794
a guess among ten should cost 2.30
```

Look at the first loss as well. A network that knows nothing should be as wrong as a guess, and for ten classes that is 2.30. If it starts at 27, the inputs are too large. One fault doesn't show here: an answer that has leaked into the input. The new network doesn't know yet where to look. You see that one a few epochs later, when the validation loss falls to almost nothing.

The broken network has a ReLU after its last layer, so it can't give a score below zero. It even learns a little. On the full data you might have blamed the data.

## Reading the two curves

| Training loss | Validation loss | It means | Try |
| --- | --- | --- | --- |
| falls | falls | it's learning | keep going |
| falls | turns and rises | it learns the training examples by heart | stop there, get more data, augment, dropout, a smaller network |
| both flat and high | | it isn't learning | the test with 32 examples, then the learning rate |
| falls, then `nan` | `nan` | the steps are too large | a lower rate, `clip_grad_norm_` |
| jumps up and down | jumps | the steps are too large, or the batches too small | half the rate |

You don't have to write all of it yourself forever. `transformers` has a `Trainer`, and Lightning takes over the loop, the save points and the devices. They are easier to use, and easier to fix, once you have written the loop by hand a few times.

## Mistakes that bite

- **`model.eval()` once, and never `train()` again.** After the first check, dropout stays off for the rest of the training. Put `model.train()` at the top of each training epoch, as the script does.
- **A softmax or a ReLU on the last layer.** Both losses for classes want raw scores.
- **Shapes `(64, 1)` and `(64,)` in `mse_loss`.** They get stretched to 64 by 64, and the network learns to predict the average. There is a warning. Read it.
- **Choosing with the test pile.** If you look at it after each experiment, it is a second validation pile.
- **Judging by one run.** With other random starting weights, the result moves by a percent or more. If two settings are that close, run each with three to five seeds before you pick one.
- **Accuracy as the only number.** With 2% fraud, "never fraud" is 98% right. Look at how many of the frauds you caught.

## Your turn

First, one step of training and one measurement, line by line:

{% include drill.html id="pytorch-step" %}

Now with the real program. The script above runs for a fixed 30 epochs. Set `EPOCHS` to 100, and make it stop as soon as the validation loss hasn't improved for 5 epochs. When does it stop, and what is the test result? Try it before you open the answer.

<details class="check" markdown="1">
<summary>The change, and what happens</summary>

Put `best_epoch = 0` before the loop, and in the loop:

```python
        if check_loss < best_loss:
            best_loss, best_weights, best_epoch = check_loss, copy.deepcopy(model.state_dict()), epoch
        elif epoch - best_epoch >= 5:
            print("no better for 5 epochs, stopping at", epoch)
            break
```

It stops at epoch 48 with 96.7% on the test pile. With 30 epochs it never stops early: the schedule makes the steps smaller and smaller towards the end, and the validation loss keeps creeping down. The length of the schedule and the patience belong together.

</details>

## Check yourself

<details class="check">
<summary>The validation loss is the same after every epoch. Not nearly the same: the same to the last digit. Name three possible reasons.</summary>
<p>There is no <code>backward()</code>, or no <code>step()</code>, or the optimiser holds other weights than the ones the model uses, for example because a layer was replaced after the optimiser was made. A learning rate of zero from a schedule would do it too.</p>
</details>

<details class="check">
<summary>What does model.eval() change, and what does torch.inference_mode() change?</summary>
<p><code>eval()</code> changes how dropout and batch normalisation behave, so it changes the <strong>answers</strong>. <code>inference_mode()</code> stops the recording, so it changes <strong>speed and memory</strong> and leaves the answers alone.</p>
</details>

<details class="check">
<summary>A classifier for 100 classes starts with a loss of 4.6. Is that good or bad?</summary>
<p>It is as it should be: the logarithm of 100 is 4.6, the price of a blind guess. A much larger number would mean that it starts out sure of wrong answers, usually because the inputs are not scaled.</p>
</details>

<details class="check">
<summary>Your validation loss rises from epoch 12, but the validation accuracy still goes up a little. How can that be?</summary>
<p>Accuracy only asks which class is first. The loss also asks how sure the network was. It gets a few more right, and at the same time it becomes far too sure about the ones it gets wrong. If you use the percentages, stop at epoch 12. If you only use the winner, the later weights may be better.</p>
</details>
